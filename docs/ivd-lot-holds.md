# 로트 품질 보류·창고 격리·해제 검토

가상 제품 · 검토용 예시. 실제 출고·규제 보고를 자동 수행하지 않으며 AI 키가 필요하지 않습니다.

불만·품질 신호·CAPA의 기존 ID로 보류를 요청합니다. 요청만으로는 차단하지 않고 검토자가 **보류 적용**을 확정하면 해당 제품·시장·로트의 출고 및 승인된 요청의 잔량 출고를 차단합니다. 보류 ID와 사유를 409 응답으로 반환합니다. 이전 전표와 당시 승인 근거는 보존합니다.

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_holds.py`) |
|---|---|---|
| HOLD-001 | HIV 입고100, A40/B35, 격리25, 회수75; 보류 멱등 재전송 | `test_hiv_stock25_isolation_outbound75_and_recall_link` |
| HOLD-002 | 재고 원장 누락 시 해제 제한; 확인된 빈 창고는 개시0 허용 | `test_inventory_missing_release_blocked_and_zero_opening` |
| HOLD-003 | 이중 보류도 재고20을 한 번만 집계; 모두 해제 후 문서 재검증·재승인 | `test_double_holds_no_double_count_release_does_not_unblock_other_hold` |
| HOLD-004 | 국내/EU 재고·보류 독립, 창고 잔량 초과 거부 | `test_market_separation_and_warehouse_insufficient_quantity` |
| HOLD-005 | 실물 차이 조사·정정 이력·당시 증빙 개정본·과거 ZIP 보존 | `test_quarantine_correction_release_snapshot_and_frozen_zip` |
| HOLD-006 | 동시 출고/보류에서 먼저 잠근 작업에 따라 후속 작업 재검증 | `test_real_ship_hold_order_is_serialized`의 hold/shipment 매개변수 |
| HOLD-007 | 과거 CSV 경로를 이용한 보류 우회 금지 | `test_hold_blocks_legacy_csv_bypass` |
| HOLD-008 | CAPA·품질 신호 원본 재사용 | `test_hold_reuses_capa_or_signal_source`의 두 매개변수 |
| HOLD-009 | 기존 데이터 유지, 0014 신규 테이블·빈 상태 downgrade | `tests/test_migrations.py::test_hold_migration_preserves_existing_records_and_downgrade` |

## 수량과 잠금 기준

- **장부 재고 = 확인된 개시 재고 + 입고 − 창고에 연결된 유효 출고 ± 검토 확정한 정정**입니다. 같은 위치를 여러 보류에 연결해도 위치별 최신 격리 수량은 한 번만 합산합니다. 마지막 보류 해제 후 현재 격리 합계는 0이며 과거 확인 수량과 증빙은 이력으로 남습니다.
- 미출고 잔량 취소는 출고 요청 잔량에만 반영하고 창고 재고로 더하지 않습니다. 실제 반품도 자동 입고하지 않으며 기존 회수·반품 기록을 유지합니다. 창고 입고는 별도 근거로 등록합니다.
- 기존 로트는 재고를 추정하지 않습니다. 원장이 없으면 `재고 확인 필요`로 표시합니다. 입고/개시 또는 보류 적용 후 재고 추적을 활성화하며 이후 원장 없는 출고는 차단합니다. 이전 미추적 로트의 기존 승인 출고 흐름은 호환성을 유지합니다. 재고 추적 로트의 새 CSV 출고는 거부하고 승인 요청 경로를 사용합니다. 기존 CSV 재전송은 중복 수량을 만들지 않습니다.
- 제품 잠금 → 시장별 로트 안전 행의 UPDATE 잠금을 같은 트랜잭션에서 사용합니다. 출고·보류 적용·해제·입고·정정이 같은 순서로 직렬화됩니다. 제품 잠금은 서로 다른 시장도 잠시 직렬화하지만 판정과 수량은 시장별 로트 ID로 분리됩니다. SQLite 파일 DB에서 두 선행 순서를 실제 병렬 요청으로 검증했습니다. PostgreSQL의 동시 실행은 이번 환경에서 검증하지 못했습니다.
- 출고 창고가 하나면 자동 선택하고 여러 곳이면 `stock_position_id`가 필요합니다. 전표와 창고 이동은 한 트랜잭션으로 저장합니다. 창고 연결이 없는 과거 전표의 정정은 재고를 추정하지 않고 확인 개정본을 무효화해 새 대사를 요구합니다.
- 격리 확인은 확인자·오프셋 포함 일시·동일 제품 증빙 개정본을 저장합니다. 실물과 장부가 다르면 조사 사유가 필수이며 해제 전 장부 정정과 새 실물 확인이 필요합니다. 정정은 이전 확인 ID를 명시해 별도 개정본으로 남깁니다.
- 기출고가 있으면 기존 회수 검토와 대상 개정본 확정이 해제의 필수 확인입니다. 회수 종결과 보류 해제는 별도 결정입니다. 해제 검토 이후 재고·격리 근거가 바뀌면 새 검토를 요구합니다. 다른 활성 보류가 남으면 출고 차단은 유지합니다. 해제는 문서 승인으로 간주하지 않으며 품질 기준 세대를 바꾸어 기존 출고 승인 근거를 재검증하게 합니다.

## API

모든 변경 요청의 검토자 필드는 `reviewer`입니다. 등록된 증빙 ID를 사용합니다.

| API | 기능 |
|---|---|
| `POST /ivd/quality-holds` | 원본 `source_kind` complaint/signal/capa, `source_id`, 제품·시장·로트·사유·요청자, Idempotency-Key |
| `GET /ivd/quality-holds[?product_id=…&market=…]`, `/{id}` | 보류·해제 제한·재고·적용 당시 기출고·전체 이력 |
| `POST /ivd/quality-holds/{id}/apply` | 보류 적용·기출고 스냅샷·승인 잔량 차단 |
| `POST /ivd/inventory/receipts` | 창고·위치 입고 또는 `kind: opening` 개시 잔고, Idempotency-Key |
| `GET /ivd/inventory/lots/{lot_id}` | 위치별 장부·실물·격리·미확인 차이·이력·원장 |
| `POST /ivd/inventory/positions/{id}/quarantine-counts` | 실물·격리 확인 또는 previous_id를 지정한 정정 |
| `POST /ivd/inventory/positions/{id}/adjustments` | expected_version·증빙·사유로 장부 정정, Idempotency-Key |
| `POST /ivd/quality-holds/{id}/confirm-isolation` | 위치별 실물 격리 확인 |
| `POST /ivd/quality-holds/{id}/recall-review` | 기존 회수 API로 기출고 대상 검토 연결 |
| `POST /ivd/quality-holds/{id}/release-review` | investigation_result·difference_disposition·evidence_ids·사유 |
| `POST /ivd/quality-holds/{id}/release` | 명시적 검토자 결정·당시 증빙 동결, 재전송 시 기존 결정 반환 |

기존 `/shipping-requests/{id}/verify`, `/approve`, `/record`와 `/recalls/{id}/target-preview`, `/confirm-targets`를 재사용합니다. 감사 수집기는 보류·위치별 확인 이력·재고 이동·기출고 및 연결 회수 ID를 기존 JSON/Markdown/ZIP에 포함합니다.

```mermaid
erDiagram
  Product ||--o{ Lot : market_scope
  Lot ||--o| LotSafety : lock_epoch_and_quality_generation
  Lot ||--o{ QualityHold : multiple_active_holds
  Complaint ||--o{ QualityHold : source_id
  QualitySignal ||--o{ QualityHold : source_id
  Capa ||--o{ QualityHold : source_id
  QualityHold ||--o{ HoldEvent : immutable_decisions
  QualityHold }o--o| Recall : existing_review
  Lot ||--o{ StockPosition : unique_warehouse_location
  StockPosition ||--o{ StockMovement : receipt_shipment_correction
  StockPosition ||--o{ QuarantineCount : unique_position_version
  QuarantineCount ||--o| QuarantineCount : previous_id
  Shipment ||--o| StockMovement : shipment_debit
  ShippingRequest ||--o{ ShipmentAuthorization : preserved_basis
  AuditCase ||--o{ AuditPackage : frozen_holds_inventory_recall
```

source_kind/source_id는 서로 다른 원본 종류를 참조하므로 서버에서 실재·제품·시장 범위를 검증합니다. 알려진 불만 로트 및 신호에 포함된 로트도 대조합니다. 증빙은 등록된 제품 개정본의 메타데이터를 복사하며 원문 파일이 없는 경우 기존 매니페스트에 사본 제공 불가 이유가 남습니다.

## 실행·마이그레이션·3분 데모

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_holds.py
python scripts/verify_ivd_holds.py
python scripts/verify_audit_zip.py reports/ivd-holds/hiv-isolated25-shipped75.zip --manifest reports/ivd-holds/hiv-isolated25-shipped75-manifest.json
python -m pytest tests -q -p no:cacheprovider
cd frontend
npm run build
```

0014는 기존 출고/승인/회수 행을 변경하지 않고 6개 테이블을 추가합니다. 보류·원장 이력이 있으면 감사 자료 손실을 막기 위해 downgrade를 거부합니다. 프런트 로컬 실행은 기존 README의 정적 서버 또는 Vite 명령을 사용합니다. 화면은 `http://localhost:8080/?holds=1`입니다.

1. **0:00–1:00 HIV**: `reports/ivd-holds/demo.json`의 HIV 보류 ID를 조회합니다. 입고100, A40/B35 기출고75, 장부·실물·격리25와 회수 ID를 확인합니다. 연결된 출고 요청에서 잔량 출고를 시도하면 보류 ID와 409 사유를 확인할 수 있습니다.
2. **1:00–2:00 COVID-19**: 국내 보류 두 건의 공유 격리20이 40으로 합산되지 않는지, 하나 해제 후 남은 보류가 출고를 막는지 감사 ZIP `covid-one-hold-remains.zip`으로 확인합니다. 같은 로트 번호의 EU는 별도 로트 ID·원장·승인으로 5개를 출고합니다.
3. **2:00–3:00 해제·감사**: 두 보류 해제 후 기존 승인을 그대로 사용할 수 없어 재검증·재승인한 이력과 국내/EU 잔고 각15를 확인합니다. `verify_ivd_holds.py`로 세 ZIP의 매니페스트와 수량을 검사합니다. HIV 확인 정정 및 COVID 해제 후에도 이전 동결 ZIP의 바이트가 같음을 데모가 검증합니다.

전체 업무는 등록된 합성 데이터와 수동 검토로 실행합니다. AI 호출·이메일·기관 제출·원격 푸시는 수행하지 않습니다.
