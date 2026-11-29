# RA·QA 검토자 피드백과 AI 회귀 평가

가상 제품 · 검토용 예시. **현업자 리뷰 미실시**. 합성 QA 계정으로 작성·검증한 기록이며 실제 RA·QA 실무자가 제품 적합성이나 설명의 정확성을 검토한 기록이 아니다.

## 연결 구조와 구현 범위

기존 `ChangeRequest → ImpactReview → ImpactDraft`를 재사용한다. 영향 후보·배포 계획·로트 적용 기록은 기존 `compute()`와 버전 규칙에서 계산되고, 초안의 문서·근거 스키마 검사는 기존 `validate_draft()`를 사용한다. 제품·시장 인가, 요청자 식별, 업무 감사 기록, 트랜잭션 잠금도 기존 보안 모듈을 거친다. 기존 쇼핑몰 분류 평가와 의료 문서의 구조가 다르므로 별도의 의료 문서 사례 테이블을 두고, 기존 검증기와 요청 fingerprint를 재사용했다.

QA는 저장된 초안 항목을 한 번 검토한다. `adopt / modify / insufficient`와 사유, 수정 문장, 여러 오류 유형, 원본 설명의 근거 부합 여부를 기록한다. 동일 초안/항목의 같은 피드백은 기존 ID를 반환하고 다른 내용은 409로 거부한다. 원본 피드백을 덮어쓰려면 새 초안에서 다시 검토해야 한다. 서버 검증에서 거부되어 원문이 저장되지 않은 AI 응답은 검증 오류로 남으며, 피드백은 저장된 유효 항목을 대상으로 한다.

QA가 회귀 사례에 사용할 피드백을 명시적으로 채택한다. 근거 부족 상태는 보완 전 채택을 제한한다. 하나의 피드백은 하나의 `RegressionCase`로 등록되고, 동일 사례를 여러 데이터셋 버전에 연결할 수 있다. 기대 결과는 버전별 `DatasetEntry.expected`로 관리한다. 작성자는 새 기대 결과 버전을 제안하고 QA가 확정한다. 기존 보안 정책에 따라 데이터셋 작성자 자신의 확정은 거부되므로 별도 QA 계정을 사용한다.

## 요구사항 정의표

|ID|검증 조건|근거 테스트|
|---|---|---|
|QA-FB-001|초안·수정안·사유·당시 인용·모델/프롬프트·QA 추적|`test_feedback_duplicate_scope_and_sql_no_double_count`|
|QA-FB-002|수정 문장 필수, 동일 항목 중복/내용 충돌 방지|위 테스트, `test_invalid_reference_schema_empty_summary_and_mock_errors`|
|QA-FB-003|제품·시장 밖 자료 조회/저장/내보내기 거부|`test_real_foreign_evidence_and_revoked_grants_are_not_counted`, `test_adopt_freeze_compare_and_preserve_dataset`|
|QA-FB-004|채택된 피드백만 사례 등록, 동일 피드백 사례 1개|`test_adopt_freeze_compare_and_preserve_dataset`, `test_insufficient_counts_and_qa_permission`|
|QA-FB-005|확정 데이터셋·참조 고정, 기대 수정은 새 버전|`test_adopt_freeze_compare_and_preserve_dataset`, `demo_qa_feedback.py`|
|QA-FB-006|동일 데이터·근거·평가 코드로 기준/후보 비교|`test_adopt_freeze_compare_and_preserve_dataset`|
|QA-FB-007|모의 누락·과잉·범위 밖 근거·형식 오류 분리|`test_invalid_reference_schema_empty_summary_and_mock_errors`|
|QA-FB-008|다중 오류 중복 집계 방지·분모 0 명시|`test_feedback_duplicate_scope_and_sql_no_double_count`, `test_invalid_reference_schema_empty_summary_and_mock_errors`|
|QA-FB-009|원문/개인식별정보 없는 일반 집계 내보내기|`test_insufficient_counts_and_qa_permission`|
|QA-FB-010|이전 보안 자료 보존·이력 있는 다운그레이드 제한|`test_qa_migration_preserves_prior_security_data_and_guards_downgrade`|
|QA-FB-011|저장 트랜잭션에서도 현재 QA 역할 재검사|`test_feedback_commit_rechecks_current_qa_role`|

테스트 파일은 `tests/test_qa_feedback.py`다. 기존 보안·영향평가·출고·격리·마이그레이션 테스트도 전체 회귀로 실행한다.

## Mermaid ERD

```mermaid
erDiagram
  IVD_CHANGES ||--o{ IVD_IMPACT_REVIEWS : existing
  IVD_IMPACT_REVIEWS ||--o{ IVD_IMPACT_DRAFTS : existing
  IVD_IMPACT_DRAFTS ||--o{ IVD_QA_FEEDBACK : unique_draft_item
  IVD_QA_FEEDBACK ||--o{ IVD_QA_FEEDBACK_ERRORS : unique_error_type
  IVD_QA_FEEDBACK ||--o| IVD_QA_REGRESSION_CASES : unique_feedback
  IVD_QA_REGRESSION_CASES ||--o{ IVD_QA_DATASET_ENTRIES : referenced
  IVD_QA_REGRESSION_DATASETS ||--o{ IVD_QA_DATASET_ENTRIES : unique_case_per_dataset
  IVD_QA_REGRESSION_DATASETS ||--o{ IVD_QA_REGRESSION_DATASETS : parent_version
  IVD_QA_REGRESSION_DATASETS ||--o{ IVD_QA_REGRESSION_RUNS : frozen_dataset_only
  IVD_PRODUCTS ||--o{ IVD_QA_FEEDBACK : scoped_product_market
  SECURITY_ACCOUNTS ||--o{ SECURITY_EVENTS : actor_snapshot
```

0019 마이그레이션은 6개 테이블을 추가한다. 기존 문서/증빙/보안 테이블은 바꾸지 않는다. 데이터셋은 family/version, 피드백은 draft/item_index, 회귀 사례는 feedback_id, 연결은 dataset/case에 유일 제약을 둔다. 데이터가 남아 있는 신규 테이블은 파괴적인 다운그레이드를 거부한다.

## 무엇을 자동 평가하는가

영향 항목의 최소 단위는 **문서 개정본 ID·배포 계획 ID·로트 적용 기록 ID**다. 합성 정답은 데모가 실제 생성한 원본 세 ID를 독립적으로 지정한다. 테스트 정답을 서버 탐지 결과에서 복사해 만들지 않는다.

- 서버 규칙: 원래 영향 검토에서 계산·저장한 후보와 규칙 버전을 고정해 기대 집합과 비교한다. `frozen_server_rule_output_replay`로 표시하며 최신 운영 DB의 연결을 다시 탐색한 결과로 가장하지 않는다.
- AI 구조: `document_revision_id`, `reason`, `evidence_ids`, `missing_information`, `impact_item_ids` 스키마를 검사하고 기존 근거 검증기를 재사용한다. `impact_item_ids`는 평가용 모의 응답의 구조화된 포함 목록이다.
- 누락/과잉: 기대 영향 ID 집합과 예측 집합의 차집합 크기다. 근거가 기대에서 빠졌는지도 별도로 기록한다.
- 허용 범위 밖 근거: 고정된 허용 근거 목록에 없는 인용 발생 건수다.
- 기준 통과→후보 실패: 구조 검증 통과 사례가 후보에서 구조 검증 실패가 된 case_id 목록이다. 설명 의미 정확도의 회귀를 자동으로 판단했다는 뜻이 아니다.
- 설명 부합: 원본 초안에 대한 QA 판단 `supports / does_not_support / not_assessed`를 추적한다. 수정안이나 새 평가 응답의 의미 정확성은 자동으로 확정하지 않으며 `new_explanation_judgement=not_assessed`다.

기준·후보는 하나의 frozen dataset과 같은 참조 개정본·평가 코드 SHA-256을 공유한다. 참조 ID·개정본은 실행 conditions에도 기록한다. 원본 증빙 Rev.2가 생겨도 확정 데이터셋의 Rev.1 참조와 기대 결과는 유지한다. 기대 결과를 수정하려면 새 데이터셋 버전을 만들어 확정한다.

이번 비교는 **모의 어댑터의 오류 주입**이다. complete/omit_lot/extra/invalid_evidence/malformed 변형을 실제 실행한다. 원래 QA 기대값은 모의 어댑터에 전달하지 않는다. 모델·프롬프트 버전 문자열은 추적 메타데이터이며 실제 동작 변형은 variant와 behavior fingerprint로 분리한다. 실제 외부 모델 호출은 0회이고, 학습이나 미세조정은 하지 않는다.

## API 예시

모든 URL 앞에는 `http://localhost:8000`을 붙이며 `Authorization: Bearer <local token>`을 사용한다. 요청의 reviewer 대신 서버 계정을 기록한다.

```http
POST /ivd/impact-drafts/DRAFT_ID/feedback
Content-Type: application/json

{
  "reviewer": "server-account",
  "item_index": 0,
  "action": "modify",
  "corrected_text": "설명서 개정 시 배포 계획과 로트 실제 적용 기록을 함께 재검토한다.",
  "reason": "로트 적용 기록의 재검토 이유가 누락되어 근거와 대조함",
  "evidence_ids": ["DOC_REV_ID", "EVIDENCE_REV_ID"],
  "error_types": ["missing_impact", "explanation_mismatch"],
  "human_judgement": "does_not_support"
}
```

응답은 id, draft_id/item_index, 원본 초안과 수정안, 제품·시장, 당시 references, QA, model_id/prompt_version, adopted 상태를 포함한다. 같은 내용 재전송은 `reused=true`, 다른 내용은 409다. 다른 범위 ID는 404 또는 허용 목록 검증의 422로 거부한다.

```http
POST /ivd/review-feedback/FEEDBACK_ID/adopt
{"reviewer":"server-account","reason":"QA가 회귀 사례로 채택"}

POST /ivd/qa-regression-datasets
{"reviewer":"server-account","product_id":"IVD-HIV-DEMO","market":"EU","name":"가상 설명서 QA 회귀"}

POST /ivd/review-feedback/FEEDBACK_ID/regression-case
{"reviewer":"server-account","dataset_id":"DATASET_ID","impact_item_ids":["DOC_REV_ID","PLAN_ID","LOT_APPLICATION_ID"],"evidence_ids":["DOC_REV_ID","EVIDENCE_REV_ID"],"reason":"세 기록의 재검토가 필요"}

POST /ivd/qa-regression-datasets/DATASET_ID/freeze
{"reviewer":"server-account","reason":"사례와 참조 개정본 확정"}

POST /ivd/qa-regression-datasets/DATASET_ID/runs
{"reviewer":"server-account","baseline":{"variant":"complete","model_version":"mock-baseline-v1","prompt_version":"mock-prompt-v1"},"candidate":{"variant":"omit_lot","model_version":"mock-candidate-v2","prompt_version":"mock-prompt-v2"}}
```

기준·후보에서 같은 조건으로 재실행하면 기존 실행 ID를 재사용한다. GET `/ivd/qa-regression-datasets/{id}/runs`는 이력을, GET `/ivd/qa-regression-runs/{id}`는 결과를 조회한다. `/export?format=json|markdown`으로 평가 또는 피드백을 내보낸다. 기존 영향 검토 GET의 원본·인용은 계속 조회할 수 있다.

기대 결과 변경은 작성자가 다음처럼 제안하고 별도 QA가 확정한다.

```http
POST /ivd/qa-regression-datasets/DATASET_ID/versions
{"reviewer":"server-account","overrides":{"CASE_ID":{"impact_item_ids":["DOC_REV_ID","PLAN_ID","LOT_APPLICATION_ID"],"evidence_ids":["DOC_REV_ID"],"reason":"새 버전의 기대 근거 확정"}}}
```

## SQL 집계와 개인정보 범위

GET `/ivd/qa-feedback-summary?product_id=IVD-HIV-DEMO&market=EU&start=2026-11-01&end=2026-11-30&error_type=missing_impact`는 서버가 인가한 범위를 적용한 뒤 SQL로 집계한다. 기간은 UTC 날짜이며 종료일을 포함한다. 반환 필드는 제품·시장·날짜·오류 유형과 건수·수정률뿐이다. 원문·수정 문장·리뷰 사유·검토자 이름은 일반 집계와 `/qa-feedback-summary/export`에 없다.

```sql
-- 바인딩 파라미터를 사용한다. 제품/시장 할당 조건을 가장 먼저 적용한다.
SELECT COUNT(DISTINCT f.id) AS reviewed_item_count,
       COUNT(DISTINCT CASE WHEN f.action = 'modify' THEN f.id END) AS modified_item_count,
       COUNT(DISTINCT CASE WHEN f.action = 'insufficient' THEN f.id END) AS insufficient_item_count
FROM ivd_qa_feedback AS f
WHERE ((f.product_id = :assigned_product AND f.market = :assigned_market))
  AND f.created_at >= :start_utc
  AND f.created_at < :end_exclusive_utc;

SELECT e.error_type, COUNT(DISTINCT f.id) AS reviewed_item_count,
       COUNT(DISTINCT CASE WHEN f.action = 'modify' THEN f.id END) AS modified_item_count
FROM ivd_qa_feedback AS f
JOIN ivd_qa_feedback_errors AS e ON e.feedback_id = f.id
WHERE f.product_id = :assigned_product AND f.market = :assigned_market
GROUP BY e.error_type;
```

여러 오류가 붙어도 첫 집계의 분모/분자는 같은 항목을 한 번만 센다. 오류 필터는 해당 오류가 있는 피드백을 EXISTS로 선택한다. 유형별 표에서는 선택된 피드백에 함께 붙은 오류 유형도 각각 보인다. 수정률은 modified_item_count / reviewed_item_count이며 분모 0은 null과 ‘집계 데이터 없음’이다. 할당이 빈 계정은 SQL false 조건으로 0건이다.

## 실행·테스트·3분 데모

기존 로컬 Python 환경과 프런트엔드 실행 방식을 사용한다.

```powershell
$env:APP_ENV='local'
$env:SECURITY_MODE='enforce'
$env:EXTERNAL_AI_APPROVED='false'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
python -m pytest tests/test_qa_feedback.py -q -p no:cacheprovider
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_qa_feedback.py
python scripts/verify_qa_feedback.py
```

화면은 기존 `?impact_reviews=1` 아래 QA 피드백 패널 또는 `?qa_feedback=1&review=REVIEW_ID`로 연다. 로컬 합성 계정으로 인증해야 한다. 화면에서 기간·오류 유형 집계, 원본/수정/인용 비교, 기대 결과 JSON 새 버전, 기준/후보 평가와 보고서 다운로드를 제공한다.

1. **0:00–0:40** 합성 설명서 변경 요청을 등록하고 서버 후보의 설명서·배포 계획·로트 적용 기록을 확인한다. mock_omit_lot_reason 초안에는 배포 계획 사유만 있다.
2. **0:40–1:20** QA가 인용 원문과 실제 적용 기록을 확인해 설명을 수정한다. 두 오류 유형을 기록하고 회귀 평가용으로 채택한다.
3. **1:20–2:00** 작성자가 만든 데이터셋에 QA가 사례를 연결·확정한다. 입력·기대 세 항목·근거 개정본이 고정된다.
4. **2:00–2:40** 같은 조건에서 complete 기준과 omit_lot 후보를 실행한다. 서버 규칙 누락 0, 기준 누락 0/통과 1, 후보 누락 1/통과 0, 기준 통과→후보 실패 1건을 확인한다.
5. **2:40–3:00** 수정 1/검토 1=100%, 오류 유형별 각 1건을 확인한다. 원문 없는 집계와 회귀 보고서를 내보내고, 근거가 개정돼도 frozen 데이터셋은 그대로인지 확인한다.

`demo_qa_feedback.py`는 별도 SQLite DB에서 기존 API를 실제 ASGI로 실행한다. 합성 자료 준비만 테스트 모드이고 피드백·사례·확정·평가·내보내기는 enforce 모드다. `reports/qa-feedback/latest.json`이 최신 경로를 가리키며 feedback/summary/regression의 JSON·Markdown과 원본 DB가 생성된다. 합성 토큰은 ignored `local.tokens.json`에만 두고 로그/일반 보고서에는 쓰지 않는다.

## 현업 리뷰용 질문 (리뷰 미실시)

1. 판단에 필요한 근거가 보이는가?
2. 수정하기 어려운 단계가 있는가?
3. 다음 평가에 꼭 넣어야 할 사례가 무엇인가?

실제 실무자에게 질문한 답변이나 수용성 결과는 아직 없으며, 합성 QA 입력으로 이를 대신했다고 표현하지 않는다.
