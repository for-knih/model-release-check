# IVD 로트 출고 전 문서 적용 검증

출고 요청을 문서 배포·부서 확인·실제 적용·증빙 개정본과 연결합니다. 서버 검증 통과는 **승인 대기**이며 검토자의 명시적 내부 승인이 있어야 새 출고 기록을 등록할 수 있습니다. 외부 물류 전송·기관 제출은 하지 않으며 모든 시연은 **가상 제품 · 검토용 예시**입니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_shipping.py`) |
|---|---|---|
| SHIP-001 | 계획 없음·미확인 필수 부서·겹치는 계획은 보류하고 ID/원인 반환 | `test_no_plan_missing_departments_and_conflicting_plan_blockers` |
| SHIP-002 | 실제 문서가 같아도 확인 증빙이 없으면 통과하지 않음 | `test_missing_proof_is_not_a_pass` |
| SHIP-003 | 명시 승인 전 출고 거부, 요청·승인·출고 멱등, 과거 CSV 조회 유지 | `test_explicit_approval_then_record_idempotency_and_legacy_history` |
| SHIP-004 | 승인 시점 적용 근거 변경은 새 판정 재검토 요구 | `test_changed_ground_at_approval_requires_another_review` |
| SHIP-005 | 승인 후 증빙 개정 감지·출고 거부·과거 ZIP 보존 | `test_approval_stale_after_proof_revision_blocks_shipping_and_preserves_zip` |
| SHIP-006 | 동일 로트 번호의 KR/EU 기준 독립·예정일 경계 재검증 | `test_market_and_scheduled_date_boundaries_are_independent` |
| SHIP-007 | 필수 문서 정책 개정 시 이전 승인 재검토 | `test_policy_revision_invalidates_prior_approval` |
| SHIP-008 | 승인 트랜잭션과 증빙 개정의 실제 동시 실행 직렬화 | `test_approval_transaction_serializes_concurrent_evidence_revision` |
| SHIP-009 | 과거 출고 원본·수량을 유지하며 0012 업/다운그레이드 | `tests/test_migrations.py::test_shipping_migration_preserves_legacy_shipment_rows` |

## 적용 기준과 판정

`ShippingPolicy`는 제품·시장별 필수 문서 유형 목록(ifu=사용설명서, labeling=표시사항)을 불변 버전으로 저장합니다. 최신 숫자 버전을 적용하고 정책이 없으면 보류합니다. 요구 목록은 비어 있을 수 없습니다. 정책은 내부 설정이며 법정 출고 기준을 자동 확정하는 기능이 아닙니다.

출고 예정일을 포함하는 유효 기간과 정확한 제품·시장·로트 ID를 가진 계획을 문서 유형별로 찾습니다. 계획이 없거나 둘 이상이면 **배포 기준 확인 필요**입니다. 미확정/확인 대기 계획도 같은 날짜와 로트를 주장하면 임의로 최신 계획을 선택하지 않고 보류합니다. 계획이 하나여도 적용 가능/종료한 확정 이력이 아니거나 해당 개정본의 필수 부서 확인이 빠졌으면 보류합니다. 종료 계획은 저장된 역사적 유효 기간을 삭제하지 않는 기존 배포 규칙을 재사용합니다.

실제 적용은 로트·문서 유형의 최신 확인 개정본에서 가져옵니다. 최신 확인의 작업일이 예정일 이후라면 그 날짜의 적용을 확인한 것으로 계산하지 않습니다. 예정/실제 문서 ID가 다르면 **버전 불일치**, 실제 확인이 없으면 **적용 미확인**, 동일하고 증빙·부서 확인까지 갖춰졌으면 **일치**입니다. 같은 제품의 증빙이 빠졌거나 참조 증빙에 새 개정본이 생겼으면 재확인을 요구합니다. 과거 증빙을 삭제하거나 새 요약을 과거 원본으로 대체하지 않습니다.

각 판정에 정책 ID/버전, 요청 버전·기준일, 계획 ID/버전/정의·확인 이력, 실제 적용 ID/버전/스냅샷, 증빙 ID/개정본/당시 최신 ID, 문서별 상태와 보류 사유를 보존합니다. 보완은 기존 문서 적용 API에서 증빙과 실제 기록을 추가/정정한 뒤 출고 요청을 재검증합니다. 이전 판정·보류 사유는 그대로 조회됩니다.

같은 실물 로트 번호라도 기존 로트 모델의 KR/EU 행을 분리해 정확한 시장의 로트 ID를 사용합니다. 한 시장의 계획을 다른 시장 기준으로 가져오지 않습니다.

## 승인·출고의 변경 확인과 멱등성

승인은 검토자가 확인한 **최신 판정 ID**와 사유를 명시해 요청합니다. 승인 트랜잭션 안에서 제품 행 잠금을 획득한 뒤 실제 기준을 다시 계산하고 저장된 근거 해시와 비교합니다. 요청·정책·계획/상태/부서 확인·실제 적용 버전·증빙 최신 개정본 중 하나라도 바뀌면 새 판정을 저장하고 409와 최신 상세를 반환합니다. 재계산이 통과여도 자동 승인하지 않고 새 판정에 대한 명시적 검토가 필요합니다.

문서 배포·실제 적용·정책 변경은 같은 제품 잠금을 사용합니다. 증빙 등록에도 같은 제품 행 쓰기 잠금을 추가해 승인 중 새 증빙 개정본이 끼어들지 않게 했습니다. 파일 기반 SQLite의 독립 연결 두 개로 실제 동시 승인/증빙 쓰기를 테스트했습니다. 증빙 쓰기는 승인 커밋까지 기다리고, 이후 출고 등록은 바뀐 증빙을 발견해 거부합니다.

승인 후 출고 등록도 같은 잠금 안에서 다시 계산합니다. 승인 근거가 달라졌으면 요청을 보류/승인 대기로 돌리고 재검토·재승인을 요구합니다. 실제 출고일은 승인 예정일과 같고 현재 이전이어야 합니다. 다른 날짜에 기록하려면 예정일 변경→재검증→재승인해야 합니다. 요청 수량 전량을 한 출고 행으로 기록하며 부분 출고는 이번 범위에 포함하지 않습니다.

요청·승인·출고 API는 `Idempotency-Key`를 요구합니다. 동일 키·동일 본문은 기존 ID를 반환하고 동일 키·다른 본문은 409입니다. DB에서 승인당 판정 ID, 출고 연결당 요청·승인·출고 ID와 멱등 키가 유일하므로 재전송으로 중복 이력을 만들지 않습니다. 예정일/수량 변경은 요청 버전을 증가시키고 새 검증을 남깁니다. 승인·판정 이력은 삭제하지 않습니다.

## 과거 출고 호환성

0012는 기존 `ivd_shipments`를 다시 만들거나 승인 ID로 채우지 않습니다. 신규 `ShipmentAuthorization`이 기존 출고·새 요청·승인을 연결합니다. 연결 없는 기존/CSV 과거 기록은 **과거 출고 기록 · 승인 이력 없음**, 승인 연결 기록은 **내부 승인 연결 출고 기록**으로 API와 화면에 표시합니다.

기존 CSV 미리보기·중복 제거·등록은 과거 이력 입력 경로로 유지합니다. 해당 경로는 승인된 운영 출고 경로가 아니며, CSV를 넣어도 출고 요청이 승인되거나 완료되지 않습니다. 새 요청의 운영 이력은 `/shipping-requests/{id}/record`에서만 연결합니다. 실제 계정 권한을 가진 운영 시스템에서는 과거 이력 입력과 신규 출고 권한을 별도로 제한해야 합니다. 이번 포트폴리오 데모는 기존과 같은 명시적 담당자 입력을 사용합니다.

승인 연결 출고는 기존 과거 수량 정정 API로 변경하지 못하게 했습니다. 기존 승인 없는 출고의 정정은 유지합니다. 새 승인 연결 출고의 취소·분할·수량 정정 워크플로는 별도 범위입니다.

## API·화면·감사 ZIP

| API | 기능 |
|---|---|
| `POST /ivd/shipping-policies` | product_id, market, version, required_types, reason, reviewer |
| `GET /ivd/shipping-policies` | 제품·시장별 내부 설정 버전 |
| `POST /ivd/shipping-requests` | 제품·로트·시장·예정일·수량·요청자와 최초 서버 검증 |
| `GET /ivd/shipping-requests` | product_id·market 필터 목록 |
| `GET /ivd/shipping-requests/{id}` | 문서별 판정·증빙·요청/승인/출고 이력 |
| `POST /ivd/shipping-requests/{id}/revise` | scheduled_on, quantity, reason, reviewer로 변경·재검증 |
| `POST /ivd/shipping-requests/{id}/verify` | 증빙 보완 뒤 재검증 |
| `POST /ivd/shipping-requests/{id}/approve` | verification_id, reason, reviewer와 멱등 키 |
| `POST /ivd/shipping-requests/{id}/record` | customer, slip_no, line_no, shipped_on, reason, reviewer와 멱등 키 |
| `POST /ivd/shipping-requests/{id}/capa-links` | capa_id, reason, reviewer. 같은 제품·시장 검증 |

```json
{
  "product_id": "IVD-HIV-DEMO",
  "lot_id": "등록된 EU 로트 ID",
  "market": "EU",
  "scheduled_on": "2026-11-25",
  "quantity": 17,
  "requester": "출고 요청자",
  "reviewer": "기록 담당자"
}
```

화면은 `http://localhost:8080/?shipping=1`, 상세는 `?shipping=1&request=ID`입니다. 최신 문서별 예정/실제 버전·증빙·보류 사유·계획/적용 ID, 보완 화면 이동, 재검증·명시 승인·예정일 변경·출고 등록·이전 판정/승인을 한 화면에 제공합니다. 기존 회수 화면에는 승인 이력 라벨과 새 요청 이동 링크를 추가했습니다.

감사에 `shipping_request` 노드를 추가해 당시 모든 판정·보류 사유·시장·기준일·문서/증빙 개정본·명시 승인·출고 ID를 동결합니다. 기존 ZIP 생성기와 SHA-256 검사기를 재사용합니다. 이후 실제 원본·증빙을 정정해도 이전 ZIP은 저장된 스냅샷에서만 내려받습니다. AI 요약은 사용하지 않으며 검증·승인·내보내기 모두 AI 키 없이 실행합니다.

## Mermaid ERD

```mermaid
erDiagram
  Product ||--o{ ShippingPolicy : product_id
  Product ||--o{ ShippingRequest : product_id
  Lot ||--o{ ShippingRequest : lot_id
  ShippingRequest ||--o{ ShippingVerification : request_id
  ShippingRequest ||--o{ ShippingApproval : request_id
  ShippingVerification ||--o| ShippingApproval : verification_id_unique
  Shipment ||--o| ShipmentAuthorization : shipment_id_unique
  ShippingRequest ||--o| ShipmentAuthorization : request_id_unique
  ShippingApproval ||--o| ShipmentAuthorization : approval_id_unique
  ShippingRequest ||--o{ ShippingEvent : request_id
  AuditCase ||--o{ AuditPackage : frozen_shipping_snapshot
  ShippingPolicy {
    string id PK
    string product_id FK
    string market "product_id+market+version UNIQUE"
    int version
    json snapshot "필수 문서 유형·승인자·내부 사유"
  }
  ShippingRequest {
    string id PK
    string lot_id FK
    int version
    json spec "시장·예정일·수량·요청자"
    string state
    string request_key UK
  }
  ShippingVerification {
    string id PK
    string request_id FK
    int version "request_id+version UNIQUE"
    json snapshot "문서/증빙 개정본·기준일·보류 사유·근거 해시"
  }
  ShippingApproval {
    string id PK
    string verification_id FK
    string request_key UK
    json snapshot "승인자·시각·판정 버전·근거 해시"
  }
  ShipmentAuthorization {
    string id PK
    string shipment_id FK
    string request_id FK
    string approval_id FK
    string request_key UK
  }
```

정책·계획·문서/증빙의 스냅샷 참조와 감사 패키지의 복사본은 JSON 연결입니다. 기존 `Shipment`에는 새 필수 컬럼이나 허구의 과거 승인 FK를 추가하지 않습니다.

## 실행·테스트·3분 데모

프로젝트 루트의 기존 Python 환경과 `requirements.txt`를 사용합니다.

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_shipping.py
python scripts/verify_ivd_shipping.py
python scripts/verify_audit_zip.py reports/ivd-shipping/hiv-shipped.zip --manifest reports/ivd-shipping/hiv-shipped-manifest.json
python -m pytest tests -q -p no:cacheprovider
# 프런트 빌드
cd frontend
node node_modules/typescript/bin/tsc --noEmit
node build.mjs
```

0012는 정책·요청·판정·승인·출고 연결·이벤트 **6개 테이블**을 추가합니다. 기존 출고 데이터는 그대로 유지합니다. 스크립트는 `IVD_API_URL`, `IVD_DEMO_REPORT_ROOT`를 지원하며 PMS 예시가 없으면 기존 데모부터 실행합니다.

1. **0:00–0:45 HIV**: 예정 Rev.03/실제 Rev.02를 등록하고 출고 요청을 생성합니다. 버전 불일치로 내부 승인 보류, 승인 전 출고 기록 409를 확인합니다. 기존 CAPA와 연결해 보류 감사 ZIP을 동결합니다.
2. **0:45–1:30 HIV**: 합성 보완 증빙 새 개정본과 실제 적용 확인을 등록합니다. 재검증은 승인 대기로만 전환합니다. 검토자가 판정 ID·사유를 확인해 명시 승인한 뒤 17개 출고 기록을 등록합니다. 요청·승인·출고 재전송이 같은 ID를 사용하는지 확인하고 최종 감사 ZIP을 내보냅니다.
3. **1:30–2:15 COVID**: 동일 실물 로트 번호의 국내·EU 기준을 분리합니다. 11/25 예정일의 국내 r6/EU r7을 확인합니다. EU r8 발효일은 11/27이며, 승인 후 예정일을 11/27로 변경하면 실제 r7과 달라 다시 보류되고 기존 승인은 이력으로 남습니다.
4. **2:15–3:00**: 보류/출고 완료/국내/EU ZIP을 검사합니다. 이전 HIV 보류 ZIP이 그대로이고 과거 출고 8건에는 승인 이력 없음이 표시됩니다. 테스트에서 승인 시점과 출고 시점의 근거 변경·동시 증빙 개정을 확인합니다.

합성 문서 숫자는 기존 등록 개정본에 따라 증가할 수 있습니다. 이번 로컬 실제 값은 `reports/ivd-shipping/demo.json`과 `validation.md`에 있습니다. 내부 승인·수동 출고 이력 등록은 실제 물류 전송·출하 실행을 의미하지 않습니다.
