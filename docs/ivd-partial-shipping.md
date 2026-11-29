# IVD 부분 출고 · 회수 수량 대사

기존 출고 요청·문서 검증·승인을 확장합니다. 새 승인 시스템을 중복 생성하지 않고 `ShipmentAuthorization`의 요청/승인 1:1 제약을 1:N으로 완화했습니다. 전표·승인·문서의 과거 스냅샷은 보존하며 모든 데모는 **가상 제품 · 검토용 예시**입니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_partial_shipping.py`) |
|---|---|---|
| PART-001 | 100 승인→A40/B35→25 취소, 0·초과 출고 거부, 같은 키/다른 수량·거래처 충돌 | `test_partial_100_40_35_cancel_25_and_idempotency` |
| PART-002 | 입력 정정·실제 반품 구분, 회수 v1/과거 ZIP 보존, 새 회수 개정본 | `test_correction_recall_versions_and_return_are_separate` |
| PART-003 | 실제 출고일의 발효 조건 재검토, 첫 전표 승인 근거 불변 | `test_actual_day_change_rechecks_remaining_and_preserves_first_basis` |
| PART-004 | 동일 제품·로트 번호의 시장별 잔량 분리 | `test_partial_quantities_are_market_separated` |
| PART-005 | 독립 DB 연결의 동시 출고 초과 방지 | `test_real_concurrent_quantity_boundary[two_shipments]` |
| PART-006 | 출고·미출고 취소 동시 처리에서 한도 보장 | `test_real_concurrent_quantity_boundary[ship_and_cancel]` |
| PART-007 | 같은 키의 실제 동시 재전송 전표 1개 | `test_real_concurrent_quantity_boundary[same_key_retry]` |
| PART-008 | 기존 연결 보존, 1:N 전환, 이력 손실이 생기는 다운그레이드 차단 | `tests/test_migrations.py::test_partial_shipping_migration_preserves_old_authorization_and_relaxes_cardinality` |

## 수량 계산·트랜잭션

**남은 출고 가능 수량 = 승인 수량 − 누적 유효 출고 수량 − 취소한 미출고 수량**

- 승인 수량은 최신 명시 승인 스냅샷의 수량입니다. 기존 0012 승인에는 저장 판정의 요청 수량을 사용합니다.
- 누적 유효 출고는 해당 요청에 연결된 실제 `Shipment.quantity`의 합입니다. 승인만 받은 수량은 포함하지 않습니다.
- 취소는 별도 불변 취소 원장의 양수 합계입니다. 실제 출고나 반품이라고 기록하지 않습니다.
- 실물 반품은 별도 수량이며 출고량을 줄이거나 출고 가능 잔량을 복원하지 않습니다.
- 양수가 아닌 새 출고·취소·반품 수량은 거부합니다. 출고·취소·입력 정정은 각각 같은 제품 행 쓰기 잠금을 획득한 **동일 DB 트랜잭션 안**에서 합계와 잔량을 조회·검증·저장합니다. 여러 전표/취소의 합을 별도의 메모리 캐시에 계산하지 않습니다.
- 부분 출고/취소 이력이 생기면 승인 요청의 총수량 변경은 금지합니다. 예정일 변경과 남은 수량의 재검토·재승인은 가능합니다. 입력 정정으로 잔량이 다시 생기면 보류하여 재검토를 요구합니다.

수량상 잔량이 있더라도 문서 승인 상태가 보류라면 출고할 수 없습니다. 상태는 승인→부분 출고→전량 출고이며, 미출고 취소로 잔량을 소진하면 출고·취소 마감입니다. 이미 승인된 요청에 연결된 전표는 수정해서 다른 요청이나 승인을 참조하게 하지 않습니다.

`POST /record`는 명시적인 `quantity`를 받습니다. 이전 API 호출과의 호환을 위해 생략하면 당시 남은 수량 전량을 사용합니다. 새 화면은 항상 수량을 명시합니다. 동일 멱등 키·동일 본문은 같은 전표를 반환하고 수량·거래처·날짜·전표 등이 다르면 409입니다. 전표/행 번호의 기존 유일 제약과 전표당 승인 연결 유일 제약은 유지합니다.

## 전표마다 문서·증빙 재검증

각 전표를 기록하기 직전에 기존 `grounds()` 검증을 재사용합니다. 실제 출고일이 승인 기준일과 다르면 그 실제 날짜로 발효 조건을 다시 계산해 판정을 남기고, 예정일 변경·명시 재승인을 요구합니다. 같은 문서가 적용되더라도 날짜 변경을 자동 승인하지 않는 보수적인 내부 절차입니다. 실제 출고일은 현재 이전만 허용합니다.

배포 계획·부서 확인·실제 적용·증빙 개정본·정책이 달라져도 잔량만 보류/재검토합니다. 이미 기록한 전표의 승인 ID, 당시 판정·문서/증빙 개정본, 실제 출고일·수량은 원본 스냅샷에 남습니다. 새 승인으로 기존 전표의 승인 ID를 덮어쓰지 않습니다. `approval_basis`에서 그 전표가 사용한 판정·승인을 조회합니다.

## 미출고 취소·입력 정정·실제 반품 구분

1. **미출고 취소**: 아직 나가지 않은 잔량만 취소합니다. 수량·사유·검토자·확정 시각을 저장하고 Shipment를 생성하거나 줄이지 않습니다. 보류 상태에서도 이미 승인됐던 미출고 잔량을 취소할 수 있습니다.
2. **입력 정정**: 요청에 실제 연결된 전표의 최신 개정 번호를 제시해야 합니다. 정정 전후 수량, 사유, 검토자, 시각, 선택 증빙을 새 `ShipmentAdjustment`와 기존 `ShipmentRevision`에 저장합니다. 원본 승인 연결은 유지하고 `Shipment.quantity`만 최신 유효 수량으로 갱신합니다. 증량은 잔량 범위 내에서만, 감량은 이미 연결된 실제 반품량보다 적어지지 않게 제한합니다. 0으로의 정정은 잘못 입력한 전표의 유효 수량을 0으로 만드는 것이며 원본은 지우지 않습니다.
3. **실제 반품**: 기존 회수 API의 실물 입고 `RecallReceipt`에 연결합니다. 제품·시장·로트·거래처와 유효 출고량, 입고 실물량을 검증합니다. 현장 처리량을 실물 반품으로 계산하지 않습니다. 같은 입고를 여러 요청에 초과 배분할 수 없고, 이미 정정된 입고의 이전 ID는 거부합니다. 출고 반품 연결이 있는 입고는 별도 대사 없이 기존 입고 정정 API로 바꾸지 못하게 보호합니다.

과거 승인 없는 CSV 전표는 기존 정정 API를 그대로 사용합니다. 승인 연결 전표는 이 기능의 명시적 정정 API를 사용합니다. 물류 취소나 실물 재입고를 입력 오류라고 처리하지 않습니다.

## 회수 대상과 감사

회수 대상 계산은 기존 `target_snapshot()`을 재사용하고 실제 유효 Shipment만 거래처·로트·시장별 합산합니다. 취소 원장·승인 잔량은 집계하지 않습니다. 대상 확정 뒤 전표가 정정되면 현재 집계와 당시 스냅샷의 차이를 기존 회수 화면에서 표시합니다. 새 개정본 확정은 기존 `/confirm-targets`에서 검토 사유와 미리보기 fingerprint를 확인한 후 수행합니다. 이전 개정본을 수정하지 않습니다. 출고 쓰기/정정과 회수 대상 확정은 제품→회수 순서의 잠금을 공유해 확정 시점의 수량을 보호합니다.

요청 상세에 전표별 최초/유효 수량, 취소·정정·반품 원장, 당시 승인 근거, 연결된 회수 검토와 대상 개정본을 제공합니다. 회수 상세의 전표 링크는 원본·정정 이력·승인 스냅샷으로 이동합니다.

감사 ZIP의 기존 `shipping_request` 스냅샷에 수량 대사, 전표별 승인 근거, 취소/정정/반품 이력, 관련 회수 대상 개정본을 포함합니다. 기존 ZIP 포맷·매니페스트·SHA-256 검사를 재사용합니다. 원본 정정 뒤에도 이전 ZIP은 그때 저장된 JSON에서 생성합니다. AI 호출이나 키가 필요하지 않습니다.

## API

| 경로 | 내용 |
|---|---|
| `POST /ivd/shipping-requests/{id}/record` | 기존 경로 확장. quantity, customer, shipped_on, slip_no, line_no, reviewer, reason. 멱등 키 필수 |
| `POST /ivd/shipping-requests/{id}/cancel-remaining` | quantity, reviewer, reason. 멱등 키 필수 |
| `POST /ivd/shipping-requests/{id}/shipments/{shipment_id}/corrections` | quantity, expected_revision, reason, reviewer, 선택 evidence_ids. 멱등 키 필수 |
| `POST /ivd/shipping-requests/{id}/returns` | 기존 receipt_id, quantity, reason, reviewer. 멱등 키 필수 |
| `GET /ivd/shipments/{shipment_id}` | 전표·원본 승인·정정/개정 이력 |
| `GET /ivd/shipping-requests/{id}` | quantity_balance, 여러 shipment_links, cancellations, corrections, returns, related_recalls 추가 |
| `GET /ivd/recalls/{id}` | source_shipments로 유효 전표·정정 상세 이동 |

부서 확인·문서 적용 정정·잔량 재검증·재승인과 회수 입고/대상 확정은 기존 API를 그대로 사용합니다.

## Mermaid ERD

```mermaid
erDiagram
  ShippingRequest ||--o{ ShippingApproval : explicit_reviews
  ShippingRequest ||--o{ ShipmentAuthorization : many_slips
  ShippingApproval ||--o{ ShipmentAuthorization : many_slips_per_approval
  Shipment ||--o| ShipmentAuthorization : shipment_id_unique
  Shipment ||--o{ ShipmentRevision : original_and_corrections
  ShippingRequest ||--o{ ShippingCancellation : unshipped_only
  ShippingRequest ||--o{ ShipmentAdjustment : entry_corrections
  Shipment ||--o{ ShipmentAdjustment : shipment_id
  ShippingRequest ||--o{ ShipmentReturn : separate_actual_returns
  RecallReceipt ||--o{ ShipmentReturn : receipt_id
  Recall ||--o{ RecallRevision : frozen_target_versions
  AuditCase ||--o{ AuditPackage : frozen_quantity_reconciliation
  ShippingCancellation {
    string id PK
    string request_id FK
    int quantity
    string request_key UK
    json snapshot "사유·검토자·시각·취소 전 대사"
  }
  ShipmentAdjustment {
    string id PK
    string request_id FK
    string shipment_id FK
    int version "shipment_id+version UNIQUE"
    string request_key UK
    json snapshot "정정 전후 수량·사유·검토자·확정 시각"
  }
  ShipmentReturn {
    string id PK
    string request_id FK
    string receipt_id FK
    int quantity
    string request_key UK
    json snapshot "기존 실물 입고·거래처·사유"
  }
```

회수 대상에 포함된 전표/개정본과 감사 복사본은 기존 JSON 스냅샷 참조입니다. 이 연결을 새 SQL 외래 키라고 표시하지 않습니다. 거래처는 기존 원장의 거래처 문자열을 재사용합니다.

## 마이그레이션·실행·테스트

0013은 기존 승인 연결 행을 보존한 채 request_id·approval_id의 유일 제약만 제거하고 3개 원장 테이블을 추가합니다. shipment_id·멱등 키 유일 제약은 유지합니다. SQLite는 Alembic batch로 보존 복사합니다. 여러 전표 또는 신규 취소/정정/반품 이력이 있으면 0012의 1:1 제약으로 자동 다운그레이드하지 않고 오류로 중단합니다. 원장을 삭제해 맞추지 않습니다.

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널: 기존 Python 의존성 환경
python scripts/demo_ivd_partial_shipping.py
python scripts/verify_ivd_partial_shipping.py
python scripts/verify_audit_zip.py reports/ivd-partial-shipping/hiv-75-target.zip --manifest reports/ivd-partial-shipping/hiv-75-target-manifest.json
python -m pytest tests -q -p no:cacheprovider
# 프런트 빌드·로컬 제공
cd frontend
node node_modules/typescript/bin/tsc --noEmit
node build.mjs
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

화면은 `http://localhost:8080/?shipping=1`, 전표 상세는 `?shipping=1&shipment=ID`, 회수 상세는 `?recall=1&id=ID`입니다. 스크립트는 `IVD_API_URL`, `IVD_DEMO_REPORT_ROOT`를 지원합니다. PMS 데모의 실제 제품·문서·로트 도우미를 재사용하고 매번 새 로트를 생성해 이전 시연을 덮어쓰지 않습니다.

## 3분 데모

1. **0:00–0:45 HIV** — 합성 로트에 100개를 승인하고 A40/B35를 기록합니다. 25개를 미출고 취소해 **100−75−25=0**을 확인합니다. 실제 회수 대상은 A40/B35, 합계75입니다.
2. **0:45–1:30 HIV 후속 대사** — 이 상태의 `hiv-75-target.zip`을 동결합니다. 합성 입력 오류 B35→30을 검토 확정하면 최신 집계는70, 이전 확정은75, 차이는−5입니다. 새 회수 v2를 확정합니다. A의 실제 회수5를 기존 입고로 연결해도 유효 출고70·취소25·잔량5는 유지됩니다. 잔량5는 입력 감량으로 생긴 수량이며 반품5에서 생긴 수량이 아닙니다.
3. **1:30–2:15 COVID** — 11/25의 기존 표시 r8 기준으로40개를 기록합니다. 11/26 발효 새 표시 r9로 남은60개가 보류되는 것을 확인합니다. 실제 적용 증빙·예정일을 재검토하고 명시 재승인 후60개를 기록합니다. 첫 전표의 r8 승인 근거는 그대로입니다.
4. **2:15–3:00** — 요청→회수 대상→정정 전표 링크로 역추적하고 4개 감사 ZIP을 검사합니다. 동시성 테스트의 초과/중복 방지 결과도 확인합니다.

데모 날짜는 실행일 기준으로 계산되며 문서 개정 번호는 기존 자료에 따라 증가합니다. 이번 실제 값·생성 경로·환경 제한은 `reports/ivd-partial-shipping/validation.md`에 기록합니다. 외부 배포·기관 제출·원격 푸시는 하지 않습니다.
