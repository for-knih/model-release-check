# IVD 로트 출고 추적·회수 관리

기존 `Lot`의 제품 개정본·당시 패키지 스냅샷, 불만·CAPA 연결, 증빙과 검토자 기록을 재사용합니다. 두 예시와 보고서는 **가상 제품 · 검토용 예시**이며 합성 거래처·출고·회수 자료입니다. 실제 회수의 법적 절차나 기관 보고 여부를 자동 판단하지 않습니다. 통보 초안 다운로드와 담당자의 실제 통보 이력 기록만 제공하며 이메일 발송·기관 제출은 없습니다. AI 키는 필요 없습니다.

## 실행·마이그레이션

기존 환경에서 저장소 루트 기준:

```bash
pip install -r requirements.txt
python -m alembic upgrade head
python -m alembic current
QUEUE_MODE=thread python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

PowerShell에서는 `$env:QUEUE_MODE='thread'`를 별도로 설정한 뒤 `python -m uvicorn ...`을 실행합니다. 기본 DB는 SQLite `local.db`, PostgreSQL은 `DATABASE_URL`로 선택합니다. Compose를 사용할 수 있는 환경은 `docker compose up --build -d`로 실행하며 시작 마이그레이션의 최신 버전은 `0007`입니다. `0007`은 출고 원본/정정본, 회수 검토/대상 개정본/거래처/수량 계정/입고 정정 원장/예외 결정/감사 이력/보고서 테이블을 추가합니다. 기존 로트·불만·CAPA·문서를 변경하지 않습니다.

```bash
cd frontend
npm ci
npm run build
cd ..
python -m http.server 8080 --bind 127.0.0.1 --directory frontend/dist
```

화면 `http://localhost:8080/?recall=1`, API 문서 `http://localhost:8000/docs`. 불만·CAPA 화면의 ‘이 불만·CAPA에서 회수 검토 생성’ 링크를 사용할 수도 있습니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_recall.py`) |
|---|---|---|
| REC-001 | CSV 필수 값·수량·날짜·제품/시장/로트와 중복 전표/행 검증, 등록 전 오류 표시 | `test_csv_preview_errors_duplicate_file_and_original_after_correction` |
| REC-002 | 같은 파일 재등록은 0행 추가, 출고 정정 후 원본 파일 재등록도 원래 수량으로 덮어쓰지 않음 | 위 CSV 테스트 |
| REC-003 | 타 제품 로트와 잘못된 시장 선택 거부, 통보 초안 다운로드로 통보일이 확정되지 않음 | `test_other_product_lot_rejected_and_notice_does_not_notify` |
| REC-004 | 부분 회수 누적·원본 연결 정정·키 재전송, DB에서 수량 상한 강제 | `test_partial_receipts_corrections_and_replay` |
| REC-005 | 출고 정정 차이 표시, 새 대상 v2에서도 v1과 처리 누적 보존, 기존 통보·회신은 구 개정본으로 식별 | `test_target_revision_preserved_after_shipping_change_and_old_notice_stale` |
| REC-006 | 미회신·미해결·증빙 누락은 종결 제한, 잔량 예외의 수량/근거/검토자/시점 저장, CAPA 판정 독립 | `test_closure_blockers_exception_and_separate_capa_effectiveness`, `test_missing_processing_evidence_blocks_closure` |
| REC-007 | 서로 다른 동시 입고는 초과 요청 거부, 같은 키 동시 요청은 동일 ID | `test_real_concurrent_receipts_cannot_exceed_target` (두 매개변수) |
| REC-008 | 오래된 미리보기와 기처리 수량 미만으로의 대상 축소 거부 | `test_stale_preview_and_reduction_below_processed_are_rejected` |
| DB-007 | 마이그레이션 왕복과 기존 PMS 보존, 회수 수량 CHECK 존재 | `tests/test_migrations.py::test_recall_migration_preserves_pms_and_quantity_constraint` |

## CSV와 정정

CSV 헤더 순서:

```csv
product_id,lot_number,customer,market,shipped_on,quantity,slip_no,line_no
IVD-HIV-DEMO,등록된-로트번호,가상 거래처 A,EU,2026-11-24,100,DEMO-SLIP-001,1
IVD-HIV-DEMO,등록된-로트번호,가상 거래처 B,EU,2026-11-24,80,DEMO-SLIP-001,2
```

기존 로트 원장에서 번호·시장·제품을 확인한 값으로 바꿉니다. 출고일은 실제 기록일 기준 오늘까지, 신규 출고 수량은 양의 정수입니다. 같은 전표에 여러 행을 등록할 수 있으므로 **전표 번호 + 행 번호**가 전역 유일 식별자입니다. 파일 내 같은 식별자 반복은 오류로 반환하고 전체 등록을 막습니다. DB에 있는 원본과 같은 식별자·내용은 중복으로 표시해 건너뜁니다. 같은 식별자의 다른 내용은 충돌로 처리하여 정정 API 사용을 요구합니다.

미리보기는 행 번호별 오류·중복과 파일 해시를 반환합니다. 등록은 같은 파일·해시로 재검증한 뒤 한 트랜잭션으로 저장합니다. 동시 등록도 DB 유일 제약이 중복 집계를 막습니다. 원본은 불변이며 출고 수량 정정은 `expected_version`과 사유·검토자를 받아 새 개정본을 만듭니다. 최초 CSV를 다시 올려도 정정 후 수량을 원래 값으로 되돌리지 않습니다. 수량 0 정정은 출고 취소를 나타낼 수 있습니다.

## 대상·수량·검토 규칙

- `준비 중 → 대상 확정 → 회수 진행 → 종결 검토 → 내부 종결`. 완료 전 자료를 추가하면 다시 회수 진행 상태에서 종결 검토를 요청합니다.
- 대상은 선택한 제품의 등록 로트와 해당 시장으로 정해집니다. `markets`를 명시하면 선택 로트의 시장 집합과 일치해야 하며 생략하면 로트에서 확정합니다. 거래처·시장·로트별 출고 전표/행/정정 개정 ID와 대상 수량, 당시 확정 제품명·문서 패키지를 스냅샷으로 보존합니다.
- 확정은 미리보기 지문과 현재 출고 기록을 비교합니다. 같은 지문 재전송은 같은 개정본이며, 출고가 바뀌었으면 409입니다. 이후 출고 정정/추가가 있으면 차이를 표시하고 검토자가 새 대상 개정본을 확정해야 합니다. v1/v2의 거래처별 전후 수량과 차이를 별도로 조회합니다.
- 새 대상은 기존 처리 누적을 이어받고 과거 대상 참조는 보존합니다. 이미 처리된 수량보다 작은 대상으로 축소하는 요청은 거부합니다. 잘못된 처리 원장이면 원본에 연결한 정정을 먼저 검토합니다. 새 대상 개정본에는 통보·회신을 새로 확인해야 하며 이전 개정본의 회신을 자동 승계해 완료로 계산하지 않습니다.
- **실물 회수 + 현장 처리 ≤ 대상**을 SQL 조건부 갱신과 `ck_recall_quantity_limit` DB CHECK로 강제합니다. 회수 건의 직렬화 갱신을 첫 쓰기로 수행해 SQLite/PostgreSQL에서 같은 건의 입고·개정·종결을 순서대로 처리합니다. 출고 정정도 해당 제품의 회수 잠금을 사용합니다.
- 입고는 부분 수량을 여러 번 추가할 수 있습니다. `(recall_id, Idempotency-Key)`가 같고 본문이 같으면 기존 입고 ID를 반환하고, 본문이 다르면 409입니다. 화면은 실패 시 같은 키를 유지하고 성공 후 다음 부분 회수를 위한 새 키를 만듭니다.
- 입고 정정은 마지막 정정본 `previous_id`와 **정정 후 해당 입고 건의 절대 수량**을 받습니다. 이전 수량과의 차이만 누적에 반영합니다. 원본과 모든 정정본을 보존하고 같은 원본을 둘로 정정하는 것은 DB 유일 제약으로 거부합니다.
- 통보일은 초안 생성일이 아닙니다. 담당자가 실제 통보일·회신 기한·담당자·근거를 기록할 때만 확정됩니다. 거래처 회신에는 내용·담당자·증빙을 기록하고, 미해결 수량은 사용 완료/소재 미확인 등의 사유와 근거를 계정별로 연결합니다. 사유 기록은 수량을 회수로 바꾸지 않습니다.
- 종결은 현재 대상의 미통보·미회신, 출고 변경, 처리 원장/누적 불일치, 처리 증빙 누락, 미해결 수량의 예외 미검토를 ID와 사유로 반환합니다. 예외에는 현재 잔량과 같은 수량·판단 사유·근거·검토자·결정 시점이 필요합니다. 잔량은 예외 후에도 ‘미해결’로 남으며 실물 회수율에 포함하지 않습니다.
- 실물 회수율은 `실물 회수 / 대상 수량`입니다. 현장 처리와 미회수 예외를 더해 실물 회수율을 높이지 않습니다. 내부 종결은 CAPA 효과성의 통과나 종결을 자동으로 바꾸지 않습니다. 양쪽 상세와 보고서에 근거 링크·ID가 있습니다.
- 내부 종결한 기록은 변경하지 않습니다. 사후 출고 정정은 기존 종결 결정의 기준을 바꾸지 않고 변경 경고로 표시합니다. 추가 범위가 필요하면 원본 불만/CAPA에서 후속 회수 검토를 생성합니다.

## API

| 메서드·경로 (`/ivd` 접두사) | 기능 |
|---|---|
| POST `/shipments/preview` | multipart `file`, 행 오류·중복·파일 해시 |
| POST `/shipments/import` | multipart `file, expected_hash, reviewer`, 전부 검증 후 등록 |
| GET `/shipments?product_id=&lot_id=` | 출고 현재값·원본부터의 개정 이력 |
| POST `/shipments/{id}/corrections` | 검토자·수량·사유·기준 버전으로 정정 |
| POST/GET `/recalls` | 불만/CAPA에서 생성, `product_id,capa_id,complaint_id` 필터 |
| GET `/recalls/{id}` | 출고 차이·시장별/거래처별 대사·모든 대상 개정본·종결 제한 |
| GET `/recalls/{id}/target-preview` | 현재 출고 후보·수량 차이·확정 지문 |
| POST `/recalls/{id}/confirm-targets` | `expected_fingerprint,reason,reviewer`로 새 대상 확정 |
| GET `/recalls/{id}/partners/{partner}/notice` | 확정 제품명/로트/사유/연락처 통보 초안 Markdown |
| POST `/recalls/{id}/partners/{partner}/notification` | 실제 통보일·회신 기한·담당·증빙 |
| POST `/recalls/{id}/partners/{partner}/response` | 현재 개정본 회신·미해결 사유/수량/증빙 |
| POST `/recalls/{id}/receipts` | `Idempotency-Key`, 부분 회수/현장 처리/원본 연결 정정 |
| POST `/recalls/{id}/accounts/{account}/exception` | 미회수 잔량의 검토 결정 |
| POST `/recalls/{id}/start-closure-review`, `/close` | 제한 원인 조회 후 명시적 내부 종결 |
| POST `/recalls/{id}/exports` | 초안 또는 종결 시점의 고정 보고서 생성 |
| GET `/recall-exports/{id}?format=json|markdown` | 상태·미해결·기준 버전·결정 포함 다운로드 |

입고 예:

```bash
curl -X POST http://localhost:8000/ivd/recalls/RECALL_ID/receipts \
  -H 'Content-Type: application/json' -H 'Idempotency-Key: partial-return-01' \
  -d '{"reviewer":"가상 검토자","account_id":"CURRENT_ACCOUNT_ID","physical":20,"onsite":0,"previous_id":null,"evidence_ids":["EVIDENCE_ID"],"reason":"첫 부분 회수 원장 확인"}'
```

## ERD

```mermaid
erDiagram
    PRODUCT ||--o{ LOT : registered_product_revision
    LOT ||--o{ SHIPMENT : market_lot
    SHIPMENT ||--|{ SHIPMENT_REVISION : immutable_original_and_corrections
    COMPLAINT |o--o{ RECALL : origin
    CAPA |o--o{ RECALL : separate_effectiveness
    RECALL ||--o{ RECALL_REVISION : unique_recall_version
    RECALL_REVISION ||--o{ RECALL_ACCOUNT : unique_revision_scope
    LOT ||--o{ RECALL_ACCOUNT : frozen_package_reference
    RECALL ||--o{ RECALL_PARTNER : unique_market_customer
    RECALL ||--o{ RECALL_RECEIPT : unique_recall_idempotency_key
    RECALL_ACCOUNT ||--o{ RECALL_RECEIPT : quantity_ledger
    RECALL_RECEIPT |o--o| RECALL_RECEIPT : unique_previous_correction
    RECALL_ACCOUNT ||--o| RECALL_EXCEPTION : unresolved_review
    RECALL ||--o{ RECALL_EVENT : actor_action_time
    RECALL ||--o{ RECALL_EXPORT : frozen_json_markdown
```

`SHIPMENT`는 `(slip_no,line_no)` 유일, `SHIPMENT_REVISION`은 `(shipment_id,version)` 유일입니다. `RECALL_ACCOUNT`는 시장·거래처·로트의 스코프와 개정본 조합으로 유일하며 물리/현장 처리 수량의 비음수·합계 상한을 DB가 검사합니다. 거래처 통보/회신은 현재값과 모든 변경 전후 감사 이력을 함께 보존합니다. 대상 개정본 스냅샷은 변경하지 않습니다.

## 3분 데모

```bash
python scripts/demo_ivd_recall.py
python -m pytest tests -q -p no:cacheprovider
```

스크립트는 실행 중인 HTTP API를 호출합니다. 로컬 DB에 기존 PMS 예시가 없으면 `scripts/demo_ivd_pms.py`를 먼저 실행해 HIV/COVID의 불만·CAPA·당시 로트를 만든 뒤 재사용합니다.

1. **0:00–0:40 HIV EU** — 이전 설명서 동봉 불만/CAPA의 기존 로트를 선택합니다. 여러 거래처의 CSV를 미리보기·등록하고 재등록 시 신규 0행임을 확인합니다. 거래처별 합계 **200개**로 대상을 확정합니다.
2. **0:40–1:40 HIV** — 초안 다운로드 시 통보일은 미기재입니다. 담당자가 실제 통보·회신을 기록합니다. 부분 회수 40개와 35개 중 후자를 30개로 원본 연결 정정합니다. 다른 거래처 처리를 포함하여 **실물 150 / 현장 40 / 미해결 10**, 실물 회수율 **75%**입니다. 미해결 10개는 사용 완료라는 합성 회신·근거로 별도 예외 검토하고 내부 종결합니다. CAPA 효과성 결과가 바뀌지 않았음을 확인합니다.
3. **1:40–2:30 COVID-19 KR** — 로트 표기 누락의 기존 불만/CAPA에서 대상 **100개 v1**을 확정합니다. 전표 정정 +20개 등록 → 기존 대상과 차이 확인 → **120개 v2** 확정. v1 원본 출고·수량은 유지됩니다.
4. **2:30–3:00 COVID-19** — 한 거래처만 통보·회신을 기록합니다. 종결 검토 화면에 나머지 거래처의 미통보/미회신과 미해결 수량이 표시되고 종결 API는 **409**입니다. 미완료 상태도 보고서로 내보내며 사유가 함께 포함됩니다.

최초 데모의 파일: `reports/ivd-recall/hiv-shipments.csv`, `covid-shipments.csv`, `hiv-notice-draft.md`, `hiv-recall.{json,md}`, `covid-recall.{json,md}`, `demo.json`. 같은 DB에서 여러 번 실행하면 기존 로트의 추가 합성 출고도 대상에 포함되므로 이후 총수량은 누적될 수 있습니다. 각 전표는 고유 식별자를 쓰며 같은 파일 재등록은 중복 집계하지 않습니다.

## 로컬 검증과 한계

CSV 중복·잘못된 제품/시장·부분 회수·입고 정정·대상 개정본 보존·실제 SQLite 별도 연결의 동시 요청·DB CHECK·종결 제한·마이그레이션 왕복을 테스트합니다. 초안과 종결 보고서 모두 AI 없이 생성합니다. Docker가 없는 환경에서 Compose/PostgreSQL/Redis/RQ 실제 통합은 미검증입니다. PostgreSQL용 스키마와 SQL 조건부 갱신은 포함하지만 해당 서버에서의 동시성 실행은 별도 확인이 필요합니다. 실제 고객 연락·실물 회수·기관 제출·규제 절차는 수행하지 않았습니다. 원격 푸시·외부 배포는 하지 않습니다.
