# 부분 격리 해제·재출고 검증

**가상 제품 · 검토용 예시.** 기존 재고 원장, 로트 보류, 처분/문서 정정 실행, 문서 배포·실제 적용, 출고 승인·부분 출고, 감사 ZIP을 재사용합니다. 위치 단위로만 관리하던 재고에 실물 표찰을 가진 보관 단위와 QA 부분 해제 이력을 연결했습니다.

## 요구사항 정의표

근거 파일은 `tests/test_ivd_partial_releases.py`입니다.

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| PREL-001 | 격리25에서 폐기10, 해제12/출고8/가용4/격리3, 기존 ZIP·전표 보존 | `test_hiv_partial12_ship8_available4_quarantine3_and_old_zip` |
| PREL-002 | 혼재 재고 해제 제한, 정정 확인·해제 수량 초과 거부 | `test_mixed_unit_and_corrected_scope_overrun_are_rejected` |
| PREL-003 | 다른 활성 보류가 있으면 부분 해제 승인 제한 | `test_second_active_hold_prevents_release_and_new_hold_requarantines` |
| PREL-004 | 승인 후 신규 보류 적용 시 잔량 재격리·출고 차단 | `test_new_hold_requarantines_released_units_and_blocks_shipment` |
| PREL-005 | 발효일을 넘는 예정일 변경 시 구체적 근거 차이·잔량 재검토, 과거 전표 보존 | `test_document_change_moves_remaining_to_review_and_preserves_slip` |
| PREL-006 | 두 요청의 동시 해제로 같은 수량을 이중 해제하지 않음 | `test_concurrent_partial_release_and_new_hold_shipping_boundary[two_releases]` |
| PREL-007 | 신규 보류/출고의 양쪽 선행 순서를 실제 병렬 연결로 검증 | 같은 테스트의 `hold_first`, `shipment_first` 매개변수 |
| PREL-008 | 전표 입력 정정도 보관 단위·해제 승인 잔량과 함께 대사 | `test_partial_shipment_correction_updates_unit_and_preserves_original` |
| PREL-009 | QA 권한 거부, 최신 실제 적용·단위 재확인 → 잔량 재승인 → 새 출고 승인 | `test_new_application_requires_unit_reconfirmation_qa_and_new_shipping_approval` |
| PREL-010 | 0015 재고15 보존·0016 테이블 추가·이력 있는 downgrade 거부 | `tests/test_migrations.py::test_partial_release_migration_preserves_existing_stock_and_history` |

## 보관 단위와 수량 대사

처음에는 현재 장부·실물 확인이 일치한 격리 재고를 창고 위치의 미할당 수량 내에서 단위별로 배정합니다. 단위 코드는 같은 위치에서 유일합니다. 표찰과 증빙으로 실물 구분을 확인하지 못하면 `재고 구분 확인 필요`이며 QA 해제 승인은 거부됩니다. 혼재를 해결한 뒤 QA의 `/identify` 확인을 남길 수 있습니다.

단위별 정정 확인에는 유효한 문서 정정 실행 ID, 승인 문서 개정본, 최신 실제 적용 기록, 증빙 개정본과 확인 수량을 저장합니다. 확인 수량은 현재 단위 실재고 이하여야 합니다. 같은 정정 실행의 과거 확인 범위를 다른 단위에 다시 배정할 수 없도록 단위별 최대 확인 수량을 합산해 실행 수량과 대조합니다. 실행이 정정되어 더 이상 유효한 최신 기록이 아니면 재검토를 요구합니다.

```
보관 단위 현재 잔고 = 현재 격리 + 현재 가용
해제 승인 미출고량 = 해제 승인 수량 − 해당 승인분 유효 출고량
출고 가능량 = min(현재 단위 가용량, 해제 승인 미출고량, 출고 승인 미출고량)
위치 장부 = 보관 단위별 현재 잔고 합계 + 미할당 재고
HIV: 25 − 폐기10 − 추가 출고8 = 장부7 = 가용4 + 격리3
```

범위별 정정 확인은 **작업/확인 이력**이며 현재 재고와 더하지 않습니다. 화면의 작업 확인 이력은 보관 단위별 최대 확인 범위를 합한 값으로, 같은 단위의 반복 확인을 중복 가산하지 않습니다. 현재 단위 잔고가4가 됐다면 재확인도4개에 대해 등록하며, 과거12개 확인·해제와8개 출고 기록은 유지합니다. 최신 확인 수량은 `latest_confirmed_quantity`, 과거 범위는 `confirmed_work_quantity`로 나뉩니다.

부분 해제 승인은 수량을 격리→가용으로 이동하며 원장 총수량은 바꾸지 않습니다. 내부 이동은 `StockMovement.delta=0`과 전후 격리/가용 수량을 기록합니다. 실제 출고만 장부·단위 가용·실물 수량을 차감합니다. 미확인3개와 거래처 회수 검토 대상75개, 창고 폐기10개는 각자 별도 이력입니다. 실제 반품은 자동 가용 재고로 가산하지 않습니다.

## 보류와 출고 검증

로트 보류 자체를 전체 해제하지 않습니다. 부분 해제 승인은 **원본 보류의 특정 보관 단위·수량**에만 적용됩니다. 다른 활성 보류가 있으면 승인/출고가 차단됩니다. 보관 단위 관리 재고는 해제 승인 ID 없는 기존 위치 전체 출고로 우회할 수 없습니다. 구분된 재고를 기존 위치 전체 처분으로 차감하거나 단위 수량보다 적게 장부/실물을 정정하는 것도 제한합니다.

기존 제품→시장별 로트 안전 행의 잠금 순서에서 다음 작업을 함께 검증합니다.

- QA 해제 승인과 동시 승인: 최신 확인 범위·기승인 수량·현재 격리 수량을 잠금 후 다시 조회합니다. 같은 승인 재전송은 기존 결정을 반환합니다.
- 출고 등록: 실제 출고일의 정책, 시장별 발효 문서, 필수 부서 확인, 실제 적용·증빙 최신 개정본, 보관 단위 확인 증빙, 활성 보류를 재검증합니다. 실제 가용량과 출고 승인 잔량을 모두 검사합니다.
- 신규 보류 또는 근거 개정: 남은 가용분을 재격리하고 `needs_review`로 전환합니다. 기준 정책·문서/적용/증빙 ID와 전후 개정본을 `changes`와 이력에 남깁니다. QA가 현재 잔량의 새 확인 근거를 검토한 뒤 재승인해야 합니다. 이어 기존 출고 요청도 다시 검증·명시 승인해야 합니다.
- 전표 입력 정정: 원본 승인 근거를 유지하고 차이만 단위·위치 원장에 반영합니다. 재검토 중 반영된 감소 정정의 복원분은 격리로 돌려놓습니다. 실제 추가 출고와 입력 정정을 혼동하지 않습니다.

현재 원장은 시장별로 할당된 독립 재고입니다. 시장 간 공유 물리 재고 풀은 기존 모델에 없습니다. 같은 위치의 모든 단위·해제·출고·보류는 같은 잠금 범위 안에 있으며, DB 제약으로 단위 잔고=격리+가용 및 음수 금지를 보강합니다. PostgreSQL 실행 환경은 이번 검증에서 사용할 수 없었으며 동시성은 SQLite 파일 DB의 별도 연결/병렬 요청으로 검증했습니다.

## API·화면

QA 승인·식별 재확인·잔량 재승인에는 기존 `IVD_QA_TOKENS`에 등록된 Bearer 자격이 필요합니다. 본문의 검토자 이름을 QA 권한으로 사용하지 않습니다. 증빙은 등록된 동일 제품의 ID/개정본이어야 합니다.

| API | 기능 |
|---|---|
| `POST /ivd/storage-units` | position_id, code, quantity, identified, evidence_ids, reason, reviewer. Idempotency-Key 필수 |
| `GET /ivd/storage-units/{id}` | 식별 상태·현재 수량·확인/재고 이동 이력 |
| `POST /ivd/storage-units/{id}/identify` | QA가 실물 구분 재확인, 증빙·사유 저장 |
| `POST /ivd/storage-units/{id}/corrections` | execution_id, quantity, document_id, application_id, evidence_ids, previous_id. Idempotency-Key 필수 |
| `POST /ivd/partial-releases` | unit_id, correction_id, quantity, requester, basis_date, evidence_ids, reason. Idempotency-Key 필수 |
| `POST /ivd/partial-releases/{id}/approve` | QA 사유 검토·부분 이동 승인 |
| `POST /ivd/partial-releases/{id}/revalidate` | QA가 correction_id·basis_date·증빙·사유로 잔량 재승인 |
| `GET /ivd/partial-releases/{id}` | 승인·원본 실행·현재 잔량·연결 전표·재검토 이력 |
| `GET /ivd/lots/{id}/partial-release-summary` | 로트의 현재 격리/가용·확인/승인/출고 이력·단위 목록 |
| 기존 `POST /ivd/shipping-requests` | `release_approval_id` 선택 인자 추가. 부분 해제분은 필수 지정 |
| 기존 출고 `/verify`, `/approve`, `/record` | 같은 해제 승인·단위에 연결된 검증/승인/부분 출고 |

기존 요청에서 release_approval_id를 생략하면 과거 멱등 키의 요청 해시와 기존 출고 동작을 유지합니다. 새 기능을 적용한 재고에서만 보관 단위 출고 검증을 적용합니다. 출고 전표와 `ReleasedShipment.snapshot`에는 당시 QA 승인, 정정 실행, 문서/증빙, 출고 검증이 복사됩니다.

화면은 `http://localhost:8080/?partial_releases=1&lot=시장별로트ID`입니다. 보류/처분 상세의 부분 해제 링크 → 단위별 확인 → QA 해제 → 기존 출고 요청 화면 → 실제 전표로 이동할 수 있습니다. 직접 연결 예시는 `reports/ivd-partial-releases/demo.json`에 있습니다.

## ERD·마이그레이션

```mermaid
erDiagram
  Lot ||--o| LotSafety : shared_transaction_lock
  StockPosition ||--o{ StorageUnit : unique_position_code
  StorageUnit ||--o{ UnitCorrection : immutable_confirmation_versions
  DispositionExecution ||--o{ UnitCorrection : verified_work_scope
  UnitCorrection ||--o{ PartialRelease : qa_quantity_limit
  StorageUnit ||--o{ PartialRelease : quarantine_to_available
  PartialRelease ||--o{ ReleasedShipment : approved_scope_debit
  Shipment ||--o| ReleasedShipment : unique_shipment_id
  StorageUnit ||--o{ UnitEvent : movements_and_reviews
  PartialRelease o|--o{ UnitEvent : qa_and_recheck_history
  StockPosition ||--o{ StockMovement : internal_transfer_or_shipping
  AuditCase ||--o{ AuditPackage : frozen_release_shipping_evidence
```

0016은 기존 재고/출고/승인/처분을 변경하지 않고 5개 테이블을 추가합니다. 기존 재고에 단위를 추정해서 넣지 않습니다. 단위/해제 이력이 있으면 downgrade를 거부합니다. ZIP은 새 내보내기 형식3을 동결 시점에 기록하고 이전 형식1/2의 바이트 생성을 유지합니다.

## 실행·3분 데모

프로젝트 루트에서 실행합니다. 자격은 가상 로컬 데모용 예시입니다.

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
$env:IVD_QA_TOKENS='{"local-disposition-qa":"가상 QA 검토자"}'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
$env:IVD_QA_DEMO_TOKEN='local-disposition-qa'
python scripts/demo_ivd_partial_releases.py
python scripts/verify_ivd_partial_releases.py
python scripts/verify_audit_zip.py reports/ivd-partial-releases/hiv-released12-shipped8.zip --manifest reports/ivd-partial-releases/hiv-released12-shipped8-manifest.json
python -m pytest tests -q -p no:cacheprovider
cd frontend
npm run build
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

1. **0:00–1:00 HIV 범위**: 기존25개 격리에서 폐기10 이후 남은15개를 재사용합니다. 구분된12개 단위와 미확인3개 단위, 정정 실행/승인 문서/확인 증빙을 조회합니다. QA가12개만 해제한 이력을 봅니다.
2. **1:00–2:00 재출고**: 승인분12에 기존 출고 요청·검증·명시 승인을 연결해8개 출고를 확인합니다. 로트 현재 장부7/가용4/격리3과 작업 확인12/해제12/출고8을 구분합니다. 이전 폐기10과 기출고75/회수 검토75를 각각 역추적합니다.
3. **2:00–3:00 COVID·감사**: 같은 로트 번호의 국내/EU 재고를 봅니다. 국내 예정일을 새 표시사항 발효일로 넘기면 승인 잔량12가 재격리·재검토로 전환됩니다. EU는8개 출고 후 가용4와 기존 승인/전표를 유지합니다. ZIP4개를 검증하고 전후 동결 패키지를 조회합니다.

COVID 데모는 **예정일 변경을 통한 발효 경계 검증**입니다. 실제 시스템 시각을 미래로 바꾸거나 미래 실제 출고를 등록하지 않습니다. 모든 문서/증빙은 합성 메타데이터이며 AI 키·실제 물류·외부 제출이 필요하지 않습니다.
