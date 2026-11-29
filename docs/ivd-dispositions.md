# 격리 재고 처분 승인·실행·수량 대사

**가상 제품 · 검토용 예시.** 기존 보류/창고 원장, 부분 출고 승인, 문서 배포 및 실제 적용, CAPA, 회수, 감사 ZIP을 재사용합니다. 새 테이블은 처분 요청, 실행 개정본, 처분 이력 3개입니다. 외부 AI·실제 물류 전송·기관 제출 없이 실행합니다.

## 요구사항 정의표

근거 파일: `tests/test_ivd_dispositions.py`, `tests/test_migrations.py`.

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| DISP-001 | 서버 QA 권한, 위조한 검토자 이름 무시, 승인/실행 분리 | `test_qa_required_partial_execution_reservation_and_idempotency` |
| DISP-002 | 부분4+6 실행, 승인 초과 거부, 동일 실행 재사용·키 충돌 | 위 테스트 |
| DISP-003 | 미실행 예약 취소·가용 수량 복원, 예약 중 보류 해제 제한 | `test_cancel_unexecuted_reservation_and_release_blocked_until_cancel` |
| DISP-004 | 실행 입력 정정은 원본 유지, 유효 최신 실행만 집계, 과거 ZIP 보존 | `test_execution_correction_preserves_original_and_frozen_zip` |
| DISP-005 | 승인 문서/새 적용 기록 확인, 격리 유지, 다른 보류·기존 승인 출고 차단 | `test_document_rework_keeps_stock_and_other_hold_blocks_shipping` |
| DISP-006 | 예약 수량을 수동 격리 확인으로 줄이는 우회 거부 | `test_reserved_quantity_cannot_be_removed_by_manual_count` |
| DISP-007 | 실제 병렬 QA 승인 두 건 중 초과 예약 거부 | `test_actual_concurrent_disposition_approvals_do_not_overreserve` |
| DISP-008 | 실행/취소, 승인/해제 동시 요청의 트랜잭션 정합성 | `test_disposition_and_release_share_the_same_transaction_lock` 2개 매개변수 |
| DISP-009 | 공급사 반송 차감, 정정 QA 권한, 실행 증빙 필수 | `test_supplier_return_and_correction_require_qa_and_proof` |
| DISP-010 | 0014 재고25/원장 보존, 0015 신규 테이블, 이력 있는 downgrade 거부 | `test_disposition_migration_preserves_inventory_and_guards_downgrade` |

기존 HOLD-004의 국내/EU 원장 분리와 HOLD-006의 출고/보류 직렬화 테스트도 계속 사용합니다.

## 상태·권한·수량

`초안 → 승인 대기 → 승인 → 실행 확인 완료` 순서입니다. 승인 대기에서 QA가 사유를 남겨 반려할 수 있습니다. 실행 전 또는 부분 실행 후 미실행 잔량을 취소할 수 있고, 이미 실행된 사실은 취소하지 않습니다. 반려·취소·실행 정정 사유는 각각 별도 이력으로 보존합니다.

QA 승인/반려 및 실행 입력 정정은 **서버 설정 `IVD_QA_TOKENS`의 Bearer 자격**이 필요합니다. 요청 본문 `reviewer`를 QA 권한으로 신뢰하지 않고 인증된 계정명을 결정에 저장합니다. 설정이 비어 있으면 403입니다. UI 토큰은 메모리에만 두고 저장소·내보내기·브라우저 저장소에 기록하지 않습니다. 이번 범위는 로컬 자격 확인이며 회사 SSO·권한 관리 UI는 구현하지 않았습니다. 일반 요청·실행 확인자는 기존 모듈의 기명 수동 기록 방식을 유지합니다.

수량은 창고·위치의 `StockPosition` 한 행을 기준으로 검증합니다.

```
유효 실행 수량 = 부분 실행별 정정 체인의 마지막 개정본 수량 합계
유효 미실행 예약 = 승인 상태 요청의 (승인 수량 − 유효 실행 수량) 합계
추가 처분 가능 수량 = 현재 격리 수량 − 유효 미실행 예약 수량
폐기·반송 실행 후 장부/실물/격리 = 직전 수량 − 이번 실행 수량
```

승인만으로는 장부를 차감하지 않습니다. 각 부분 실행 시 예약을 소진하고 같은 트랜잭션에서 음수 재고와 승인 초과를 막습니다. 부분 실행 후 취소하면 남은 예약만 반환합니다. 입력 정정은 QA가 `previous_id`로 유효한 원본 실행을 지정하고 새 개정본을 만듭니다. 원장에는 차이만 기록합니다. 취소된 건의 정정으로 실행 수량을 늘릴 수 없고, 해제된 재고를 정정하려면 새 보류 검토가 필요합니다. 실제 폐기의 물리적 취소나 공급사에서 돌아온 반품은 입력 정정으로 처리하지 않습니다.

문서 정정 실행은 재고를 차감하지 않습니다. 승인 시점의 실제 적용 ID 목록과 비교하여 **승인 후 교체한 최신 적용 기록**, 승인된 설명서/표시사항 개정본, 필수 부서 확인, 실제 적용 증빙을 확인합니다. 이전 적용 기록과 새 문서/증빙 개정본을 실행 스냅샷에 보존합니다. 문서 정정 후 해제 검토 중인 위치는 추가 처분 승인을 제한하여 같은 재고를 다시 처리하지 않도록 합니다. 이 제한은 수량 산식과 별도로 화면/API에 표시합니다. 부분 문서 정정에는 개별 실행별 확인 기록을 남깁니다.

보류 해제는 기존 절차에서 검토자가 결정합니다. 미실행 예약이 남아 있거나 문서 정정의 최신 적용 근거가 바뀌면 해제를 제한합니다. 다른 활성 보류가 남으면 차단을 유지하며 모두 해제해도 출고 문서·증빙 검증과 명시적 승인이 필요합니다. 창고 폐기·공급사 반송 합계와 거래처의 실물 회수·현장 처리 합계는 별도로 조회합니다.

모든 승인·실행·취소·수동 재고 정정·보류 해제는 기존 **제품 → 시장별 로트 안전 행** 잠금 순서를 따릅니다. 잠금 후 현재 상태와 예약을 다시 조회합니다. 현재 원장은 시장별 로트에 할당된 독립 재고이며, 여러 시장이 공유하는 물리 재고 풀은 없습니다. 같은 시장·위치의 여러 보류/요청은 하나의 위치 잔량을 공유합니다. 제품 잠금은 같은 제품의 시장 간 작업도 직렬화하지만 수량은 섞지 않습니다.

## API

등록/실행에는 `Idempotency-Key`가 필요합니다. 같은 키·본문은 기존 ID, 다른 수량·증빙 등 다른 본문은 409입니다. 승인 재전송은 기존 결정을 반환하며 예약을 다시 만들지 않습니다.

| API | 용도 |
|---|---|
| `POST /ivd/dispositions` | position_id, product_id, lot_id, market, hold_id, capa_id(선택), kind, quantity, reason, evidence_ids, requester, reviewer |
| `POST /ivd/dispositions/{id}/submit` | 초안에서 승인 대기로 전환 |
| `POST /ivd/dispositions/{id}/approve` | QA Bearer 자격으로 승인·예약·당시 증빙 동결 |
| `POST /ivd/dispositions/{id}/reject` | QA 사유 필수 반려 |
| `POST /ivd/dispositions/{id}/cancel` | 사유 필수 미실행 예약 취소 |
| `POST /ivd/dispositions/{id}/executions` | quantity, executed_at, evidence_ids, reason, reviewer; 문서 정정은 document_id/application_id 추가 |
| 같은 executions API의 `previous_id` | 원본을 연결한 새 실행 개정본. QA Bearer 자격 필수, 전체 대체 수량 입력 |
| `GET /ivd/dispositions?position_id=…`, `/{id}` | 승인·실행·정정·취소 이력·수량 대사 |
| `GET /ivd/inventory/positions/{id}/disposition-balance` | 현재 격리·예약·가용 수량·유형별 실행·문서 해제 검토량 |

처분 유형은 `destroy`(폐기), `supplier_return`(공급사 반송), `document_rework`(문서 정정 후 재검토)입니다. 제품·로트·시장·위치·보류/CAPA 범위와 등록 증빙을 서버가 대조합니다. 모든 자료는 합성 문서 메타데이터이며 실제 기술·성능 내용을 새로 만들지 않습니다.

## ERD

```mermaid
erDiagram
  Lot ||--o| LotSafety : shared_lock
  Lot ||--o{ StockPosition : market_allocated_inventory
  StockPosition ||--o{ StockMovement : append_only_ledger
  StockPosition ||--o{ QuarantineCount : preserved_count_revisions
  StockPosition ||--o{ Disposition : reserve_under_same_lock
  QualityHold ||--o{ Disposition : source_hold
  Capa o|--o{ Disposition : optional_action
  Disposition ||--o{ DispositionExecution : partial_execution
  DispositionExecution ||--o| DispositionExecution : unique_previous_id
  Disposition ||--o{ DispositionEvent : qa_decisions_and_cancellations
  LotDocumentApplication ||--o{ DispositionExecution : referenced_in_snapshot
  Document ||--o{ LotDocumentApplication : approved_revision
  AuditCase ||--o{ AuditPackage : frozen_disposition_and_balance
```

approval와 execution JSON은 당시 증빙·문서·적용 개정본을 복사합니다. 원본의 정정은 기존 감사 패키지에 영향을 주지 않습니다. 각 실행 키와 원본 실행의 후속 개정본은 DB 유일 제약으로 보호합니다.

## 실행·마이그레이션

프로젝트 루트에서 기존 의존성을 설치한 Python 환경으로 실행합니다. 아래 자격은 가상 로컬 예시이며 회사 자격이 아닙니다.

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
$env:IVD_QA_TOKENS='{"local-disposition-qa":"가상 QA 검토자"}'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
$env:IVD_QA_DEMO_TOKEN='local-disposition-qa'
python scripts/demo_ivd_dispositions.py
python scripts/verify_ivd_dispositions.py
python scripts/verify_audit_zip.py reports/ivd-dispositions/hiv-destroy10-rework15.zip --manifest reports/ivd-dispositions/hiv-destroy10-rework15-manifest.json
python -m pytest tests -q -p no:cacheprovider
# 프런트
cd frontend
npm run build
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

기존 격리 데모의 HIV25를 재사용하고, 없거나 이미 처분됐다면 `demo_ivd_holds.py`로 새 합성 사례부터 만듭니다. 0015는 기존 로트/원장/출고 행을 변경하지 않습니다. 처분 이력이 있으면 downgrade는 거부합니다. Compose를 사용할 경우 `.env.example`을 복사하고 `IVD_QA_TOKENS`를 설정합니다. 로컬에서는 SQLite로 검증했으며 PostgreSQL/Compose 실행은 환경 제약으로 미검증입니다.

## 3분 데모

1. **0:00–1:00 HIV**: `reports/ivd-dispositions/demo.json`의 position_id/hold_id로 `http://localhost:8080/?dispositions=1&position=…&hold=…`를 엽니다. 폐기10의 승인, 실행4+6과 현재 장부/격리15를 확인합니다. 보류 화면의 해당 창고 링크에서도 같은 상세로 이동합니다.
2. **1:00–2:00 설명서 재검토**: 문서 정정15의 승인 문서 Rev.03·새 실제 적용 기록·교체 전 ID·실행 증빙을 조회합니다. 해제 검토 대기 상태에서 출고는 409이며 보류 ID가 반환됩니다. 연결된 회수 대상은 A40/B35 합계75로 유지됩니다.
3. **2:00–3:00 COVID-19·감사**: 격리15에 처분10 두 건을 동시에 승인한 응답은 200/409입니다. 승인 후 가용5, 미실행 예약 취소 후 가용15를 확인합니다. QA 토큰 없이 승인하면 화면에 403 사유가 표시됩니다. ZIP 세 개를 검증하여 전후25/15와 과거 동결 내용 보존을 확인합니다.

내보내기: `reports/ivd-dispositions/{hiv-before25,hiv-destroy10-rework15,covid-concurrent-reservation-cancelled}.zip`. 같은 이름의 Markdown, JSON, 별도 신뢰 매니페스트가 있습니다. 합성 증빙은 메타데이터 사본이며 실물 폐기증명서 파일을 제공하지 않는 이유는 기존 매니페스트에 표시됩니다.
