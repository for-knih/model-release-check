# 의료기기 변경 영향평가 · 구조화 AI 검토 초안

**가상 제품 · 검토용 예시.** 기존 FastAPI·SQLAlchemy·Alembic·React와 변경 요청, 시장별 기준 패키지, 문서/증빙 개정본, 배포 계획·로트 적용, 검토 이력·Markdown/JSON 내보내기를 재사용합니다. 변경 검토 기록을 확정하며 제품 변경·규제 승인이나 출고를 자동 승인하지 않습니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_impact_reviews.py`) |
|---|---|---|
| IMP-001 | 내부 규칙으로 문서 후보와 배포/로트 ID를 계산, 잘못된 모의 인용 거부 | `test_candidates_links_and_mock_invalid_ids_manual_review_without_ai_key` |
| IMP-002 | Pydantic·문서/근거 범위 검증, 유효 ID와 내용 정확성 분리 | `test_partial_schema_validation_and_foreign_ids_and_content_not_claimed` |
| IMP-003 | 선택한 제품·시장·문서만 공급자 입력에 포함 | `test_provider_receives_only_selected_scope_and_failure_does_not_remove_candidates` |
| IMP-004 | 부분 실패·시간 초과·비 JSON 응답에도 후보 보존 | `test_partial_response_transport_error_and_non_json_leave_server_candidates` |
| IMP-005 | 근거 개정 후 충돌·재검토, 중복 확정 재사용, 과거 보고서 보존 | `test_evidence_revision_conflict_idempotent_confirmation_and_past_preservation` |
| IMP-006 | 형식 통과율·문서 누락/과잉·잘못된 근거를 독립 집계 | `test_baseline_evaluation_separates_schema_coverage_and_reference_validity` |
| IMP-007 | 국내/EU 결정 분리, 시장 밖 인용 거부, 연결 규칙 부재는 수동 확인 | `test_market_isolation_and_manual_missing_rule` |
| IMP-008 | 실제 병렬 확정 재전송 및 근거 개정/확정 직렬화 | `test_real_concurrent_confirmation_and_revision`의 2개 매개변수 |
| IMP-009 | 0016 과거 변경 보존·0017 기본값·이력 보호 | `tests/test_migrations.py::test_structured_impact_migration_preserves_old_change_requests` |

## 면접에서 설명할 구조

1. **후보와 초안 분리**: 기존 `ImpactRule`의 필드/시장/섹션별 최신 버전으로 `calculate_candidates()`를 재사용합니다. 사용설명서는 `ifu_document → labeling` 내부 연결 규칙을 사용합니다. 기존 자료에서 사용설명서/표시사항을 `Document.section=labeling`으로 관리하므로 배포 계획의 `document_type=ifu/labeling`이 실제 문서 용도를 구분합니다. 문서 개정본 ID를 참조하는 같은 제품·시장 배포 계획과 실제 로트 적용을 서버가 연결합니다. AI가 후보를 추가하거나 누락해도 서버 후보 목록은 변경되지 않습니다.
2. **범위별 스냅샷**: `ImpactReview`에 변경 요청·시장, 기준 제품/패키지 개정본, 규칙 버전, 후보, 선택 문서 및 인용 원문을 저장합니다. 실제 AI 입력에는 해당 시장의 변경 내용, 후보 식별자/이유, 선택 문서 원문, 그 문서에 연결된 증빙 메타데이터만 넣습니다. 다른 시장의 전체 변경 상세를 그대로 보내지 않습니다.
3. **두 단계 검증**: 각 항목을 Pydantic으로 검사한 다음 `document_revision_id`가 선택된 서버 후보인지, `evidence_ids`가 현재 검토의 허용 문서/증빙 ID인지 검사합니다. 허용 집합은 DB의 실제 제품·시장 연결에서 만듭니다. 없는 ID/다른 제품/시장/선택 밖 개정본은 집합 밖이므로 거부됩니다. 공용 자료가 실제로 두 시장에 연결돼 있으면 각 시장에서 사용할 수 있습니다.
4. **내용 검토는 사람**: ID가 유효해도 그 문장이 원문으로 뒷받침된다는 의미는 아닙니다. 모든 초안에 `content_validated=false`를 남깁니다. 화면에 인용 원문/문서 섹션/개정본을 보여주고 검토자가 `개정 필요 / 유지 / 추가 확인`과 사유를 따로 저장합니다. 연결이 없는 수동 후보는 추가 확인으로 기록할 수 있습니다.
5. **실패 격리**: 공급자 호출은 DB 잠금 밖에서 수행합니다. 실패와 부분 검증 오류를 `ImpactDraft`에 보존하며 변경 요청·후보·수동 결정은 삭제하지 않습니다. API 키 없이 수동 결정·확정·보고서가 동작합니다.
6. **충돌과 이력**: 규칙 변경은 전역 검토 가드, 문서/증빙/제품·배포 변경은 제품 잠금을 사용합니다. 확정은 가드→제품 순으로 잠그고, 화면이 받았던 토큰과 현재 규칙·제품/패키지·문서·증빙·배포/로트 상태의 해시를 비교합니다. 달라지면409입니다. 가드는 로컬 포트폴리오에서 규칙과 확정의 동시 변경을 단순하게 직렬화하는 보수적 설계입니다.
7. **불변 확정**: `ImpactReviewFinal`과 기존 `ChangeExport`에 당시 검토·초안·판단·원문을 복사합니다. 같은 멱등 키·본문 재전송은 기존 확정 ID를 반환하고 다른 본문은409입니다. 같은 검토의 별도 키 확정도 중복 생성하지 않습니다. 이후 근거 개정은 현재 화면의 `needs_review`만 바꾸며 과거 보고서와 결정은 당시 값으로 남습니다.

`Document`는 제품/섹션 단위의 개정 번호를 사용하므로 새 문서 생성은 같은 제품·섹션을 참조하는 검토에 보수적으로 재검토 표시를 합니다. 증빙은 제품/증빙 키별 개정을 대조합니다. 시장별 결정 자체는 별도 저장됩니다. 과거 로트 자료를 검토하기 위해 선택한 개정본과 현재 자료의 최신 번호는 서로 다를 수 있으며, 선택한 원문과 현재 레지스트리의 개정 상태를 함께 보존합니다.

## DB·ERD

0017은 기존 `ivd_changes`에 시장별 문서 변경 전후 ID 배열인 `document_changes`를 추가합니다. 기존 행은 `[]`로 보존합니다. 신규 테이블은 검토 스냅샷·초안 시도·불변 확정·트랜잭션 가드 4개입니다. 결정/이력과 내보내기는 기존 `ChangeEvent`, `ChangeExport`를 재사용합니다. 신규 문서 변경 또는 검토 이력이 있으면 downgrade를 제한합니다.

```mermaid
erDiagram
  Product ||--o{ ProductRevision : baseline
  Product ||--o{ ChangeRequest : document_changes_json
  ChangeRequest ||--o{ ChangeMarket : unique_change_market
  ImpactRule ||--o{ ImpactReview : frozen_rule_versions
  ChangeMarket ||--o{ ImpactReview : unique_change_market_version
  Document ||--o{ DistributionPlan : actual_reference
  DistributionPlan ||--o{ LotDocumentApplication : original_lot_history
  ImpactReview ||--o{ ImpactDraft : provider_attempts_and_item_errors
  ImpactReview ||--o| ImpactReviewFinal : unique_review_id
  ImpactReviewFinal ||--|| ChangeExport : frozen_json_markdown
  ChangeRequest ||--o{ ChangeEvent : decisions_and_confirmations
```

문서·규칙·연결 레코드는 검토 JSON에 ID와 당시 개정본을 복사합니다. ERD의 규칙/문서 연결은 이런 스냅샷 참조를 포함합니다. 실제 FK는 `ImpactReview.change_id`, `ImpactDraft.review_id`, `ImpactReviewFinal.review_id/export_id`이며 확정 키와 검토 ID는 DB 유일 제약으로 보호합니다.

## API와 실제 요청·응답 예시

FastAPI 문서: `http://localhost:8000/docs`. AI 응답 스키마: `GET /ivd/impact-draft-schema`. 전체 실제 ID/본문/응답은 `reports/impact-reviews/api-examples.json`에 있습니다.

| API | 기능 |
|---|---|
| 기존 `POST /ivd/changes` | `document_replacements: {시장: {기준문서ID: 제안개정본ID}}` 추가. 제품/시장 기준 패키지와 상위 개정본 검증 |
| 기존 `POST /ivd/change-rules` | field, market, section, version, reason의 불변 내부 연결 규칙 |
| `POST /ivd/changes/{change_id}/impact-reviews` | market, selected_document_ids, reviewer로 서버 후보 및 검토 버전 생성 |
| `GET /ivd/changes/{change_id}/impact-reviews` | 시장별 검토 버전 조회 |
| `GET /ivd/impact-reviews/{review_id}` | 고정 후보·인용 원문·초안 시도·결정·이력·현재 재검토 여부 |
| `POST /ivd/impact-reviews/{review_id}/drafts` | provider manual/mock/huggingface, mock_invalid_evidence, reviewer |
| `POST /ivd/impact-reviews/{review_id}/decisions` | expected_token, candidate_id, choice revise/keep/additional_check, reason, evidence_ids, reviewer |
| `POST /ivd/impact-reviews/{review_id}/confirm` | expected_token, reason, reviewer + Idempotency-Key. 항목 결정 누락·기준 변경 검사 |
| `GET /ivd/impact-review-finals/{id}` | 당시 검토와 기존 ChangeExport 다운로드 주소 |
| `GET /ivd/impact-reviews/{id}/validation-baseline` | 고정 합성 응답9개 기준 결과. 실제 모델 정확도 아님 |
| 기존 `GET /ivd/change-exports/{id}?format=json/markdown` | 당시 스냅샷 보고서 |

실제로 생성한 검토의 모의 초안 요청:

```http
POST /ivd/impact-reviews/af2ec9eb-3b2d-4024-96ef-085c095e8107/drafts
Content-Type: application/json

{"reviewer":"가상 RA 검토자","provider":"mock","mock_invalid_evidence":true}
```

실제 응답의 핵심 필드:

```json
{
  "status": "invalid",
  "schema_pass": true,
  "items": [],
  "errors": [{"item_index":0,"field":"evidence_ids","code":"evidence_out_of_scope","id":"MOCK-NOT-IN-SCOPE"}],
  "invalid_evidence_count": 1,
  "method": "mock",
  "mock": true,
  "ai_used": false,
  "content_validated": false
}
```

즉 **형식은 통과했지만 근거는 거부**한 결과입니다. 요청·응답 예시는 시연 당시 기록이며, 이미 확정한 검토에서는 기존 결과를 조회해 확인하면 됩니다.

수동 결정에는 조회한 토큰을 그대로 보냅니다.

```json
{
  "reviewer": "가상 RA 검토자",
  "expected_token": "GET 응답의 token",
  "candidate_id": "1aa5c0de-2477-471f-b420-46d51a140744",
  "choice": "revise",
  "reason": "인용 원문과 배포·로트 개정본을 대조한 검토 사유",
  "evidence_ids": ["1aa5c0de-2477-471f-b420-46d51a140744"]
}
```

근거 개정 후 이전 화면으로 저장하면 `409`와 `needs_review: true`, 새 검토 버전을 생성하라는 메시지를 반환합니다. 현재 화면의 결정 초안과 확정된 과거 기록을 섞지 않습니다.

## 합성 기준 평가와 한계

`data/impact_review_validation.json`에9개 사례의 예상 영향 문서·근거 키와 모의 응답을 기록했습니다. 실제 실행 시 `id-map.json`으로 DB ID에 연결합니다. 정상, 누락, 무관 문서, 잘못된 근거, 타 제품, 타 시장, 근거 개정, 응답 형식 오류, 빈 근거를 포함합니다.

- **스키마 통과율** = 모든 항목이 Pydantic 스키마를 통과한 사례 수 /9. 빈 items는 형식상 유효하지만 별도 누락1로 집계합니다.
- **누락/과잉** = 사례의 예상 문서 ID 집합과 모의 응답 ID 집합의 차이입니다. 검증에서 제거하기 전 응답을 비교하므로 잘못된 문서를 숨기지 않습니다.
- **유효하지 않은 근거 수** = 현재 검토의 허용 ID 집합 밖 근거의 출현 건수입니다. 빈 근거는 스키마 오류이며 존재하지 않는 ID1건으로 꾸며 집계하지 않습니다.
- **근거 개정**은 ID 존재 여부와 별개입니다. 과거 ID는 당시 범위에서 유효할 수 있지만 현재 검토는 재검토 대상입니다. 실제409/과거 보존은 API 데모와 테스트에서 별도로 검증합니다.

첫 구조화 구현의 기준 결과는 **7/9 = 77.8%, 문서 누락2·과잉2, 잘못된 근거3**입니다. 오류를 의도적으로 넣은 고정 합성 응답의 검증 결과이며 모델 성능·의학적 정확도가 아닙니다. 문장 근거 부합도는 자동 측정하지 않았습니다. 기존 일반 요약 프롬프트를 교체하지 않았고 새 `impact-draft-v1` 어댑터의 첫 기준으로 저장했습니다. 이후 어댑터/프롬프트 변경 시 같은9개 사례와 동일 ID 매핑으로 비교할 수 있습니다.

외부 Hugging Face는 기존 `HF_ANALYSIS_MODEL_ID` 또는 `HF_MODEL_ID`, `HF_TOKEN` 설정을 재사용합니다. 테스트는 가짜 공급자이며 로컬 데모는 mock/manual만 사용했습니다. **실제 외부 모델 호출은0회, 실제 응답 품질은 미검증**입니다. 입력 문서의 지시는 자료로만 취급하고 도구 호출을 제공하지 않습니다.

## 실행·3분 데모

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_impact_reviews.py
python scripts/evaluate_impact_drafts.py
python scripts/verify_impact_reviews.py
python -m pytest tests -q -p no:cacheprovider
cd frontend
npm run build
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

화면 `http://localhost:8080/?impact_reviews=1`. `demo.json`의 EU/KR review ID를 입력하거나 `&review=ID`로 엽니다. 신규 검토는 제품·시장·검토 완료 패키지 → 제안 문서/내부 규칙 → 문서 변경 요청 → 선택 문서의 검토 버전 순으로 화면에서도 생성할 수 있습니다.

1. **0:00–1:00**: 가상 HIV 사용설명서 개정 요청, 기준 제품/문서·규칙 버전을 조회하고 서버 영향 문서와 배포/로트 원본 ID를 확인합니다.
2. **1:00–2:00**: `모의 AI 응답 · invalid`, `schema_pass=true`, 잘못된 인용 ID 오류를 봅니다. 인용 문서 섹션을 펼쳐 원문과 검토 문장을 대조하고 저장된 ‘개정 필요’ 사유를 확인합니다.
3. **2:00–3:00**: EU/KR의 별도 결정과 당시 Markdown/JSON을 조회합니다. EU 근거1→2 개정으로 현재 재검토/409가 표시되지만 과거 보고서와 KR 결정은 유지됨을 확인합니다. 하단9사례 지표를 실제 모델 정확도와 구분해 설명합니다.
