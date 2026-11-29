# RA·QA 피드백과 AI 회귀 평가 완료 보고

가상 제품 · 검토용 예시. 로컬 합성 데이터와 계정만 사용했다. **현업자 리뷰 미실시**. 외부 AI 호출, 원격 푸시와 외부 배포는 하지 않았다.

## 구현한 흐름

기존 변경 요청 → ImpactReview의 규칙 기반 후보/배포 계획/로트 적용 → ImpactDraft → 항목별 QA 피드백 → QA 채택 → 회귀 사례 → 데이터셋 확정 → 같은 조건의 기준·후보 비교를 연결했다.

피드백에는 원본 문장, 수정 문장과 이유, 제품·시장, 인용 원문·근거 개정본, 원본 모델·프롬프트와 생성 설정, QA 계정을 저장한다. `adopt / modify / insufficient`와 네 오류 유형, 원본 설명에 대한 사람의 판단을 기록한다. 수정 문장은 modify에서만 허용하고 사유를 필수로 받는다. 같은 draft/item의 같은 요청은 기존 ID를 재사용하며 다른 내용은 409다. 거부된 AI 원문의 범위 밖 자료를 다시 저장하지 않도록 저장된 유효 초안 항목만 피드백 대상으로 삼았다.

기존 `security`를 통해 신규 API의 목록·원본·저장·보고서·집계에 같은 제품/시장 검사를 적용했다. 새 QA 업무는 저장 트랜잭션에서도 현재 QA 역할을 확인한다. 빈 제품/시장 할당의 SQL 조건이 항상 false가 되도록 기존 ORM 필터도 보강했다.

## API와 DB 변경

신규 `backend/qa_feedback.py`:

- `POST /ivd/impact-drafts/{id}/feedback`, GET `/ivd/impact-reviews/{id}/feedback` 및 `/ivd/review-feedback/{id}`.
- `POST /ivd/review-feedback/{id}/adopt`, `/regression-case`와 `/export`.
- 데이터셋 생성/목록/상세, `/versions`, `/freeze`, `/runs` 및 실행 이력 조회.
- `GET /ivd/qa-feedback-summary`와 `/export`, 평가 결과 JSON·Markdown 내보내기.

마이그레이션 `0019_qa_feedback.py`의 테이블:

|테이블|저장 내용·제약|
|---|---|
|ivd_qa_feedback|초안 항목 원본·수정·당시 참조·QA; unique(draft_id,item_index)|
|ivd_qa_feedback_errors|다중 오류; PK(feedback_id,error_type)|
|ivd_qa_regression_cases|입력 변경과 원본 근거·QA 피드백; unique(feedback_id)|
|ivd_qa_regression_datasets|제품·시장·family/version·parent·확정 스냅샷|
|ivd_qa_dataset_entries|버전별 기대 영향·근거·판정 사유; PK(dataset_id,case_id)|
|ivd_qa_regression_runs|조건·평가 코드 해시·모의 결과·회귀 사례; unique(signature)|

확정 데이터셋은 사례와 문서/증빙의 명시적 ID·개정본을 고정한다. 기대 결과 수정은 draft 새 버전으로 제안하고 별도 QA가 확정한다. 기존 보안·제품·문서·출고 테이블과 이력은 보존했다. 데이터가 남아 있으면 파괴적인 다운그레이드를 거부한다.

## 직접 변경한 파일

신규: `backend/qa_feedback.py`, `migrations/versions/0019_qa_feedback.py`, `frontend/src/QAFeedbackWorkspace.tsx`, `tests/test_qa_feedback.py`, `scripts/demo_qa_feedback.py`, `scripts/verify_qa_feedback.py`, `docs/qa-feedback.md`.

수정: `backend/main.py`, `backend/ivd_impact_reviews.py`, `backend/security.py`, `migrations/env.py`, `frontend/src/ImpactReviewWorkspace.tsx`, `frontend/src/main.tsx`, `tests/test_platform.py`, `tests/test_postgres_integration.py`, `README.md`.

기존 검증기 validate_draft, fingerprint, 영향 검토 스냅샷/규칙 버전과 보안 감사 트랜잭션을 재사용했다. 기존 쇼핑몰 라벨 분류 평가를 의료 문서 평가로 가장하지 않고 도메인별 구조를 분리했다. 다른 미커밋 기능은 그대로 보존했다.

## 실제 테스트·실행 결과

- 최종 전체 pytest: **192 passed, 4 skipped, 59 warnings / 264.19초**. 로그 `../qa-feedback-regression.txt`.
- 신규 피드백 테스트 **7개** 통과: 중복, 권한·실제 타 제품 근거 거부, 빈 할당, 집계 중복·0분모·근거 부족, 고정 데이터셋/새 버전, 모의 누락·과잉·잘못된 근거·형식 오류, 마이그레이션과 트랜잭션의 QA 역할 철회를 포함한다. 로그 `../qa-feedback-tests.txt`.
- 초기 전체 실행에서 오류 유형 필터의 상관 서브쿼리 문제를 발견해 `.correlate(Feedback)`로 수정했다. 타 제품 근거는 정보 노출 없이 422로 거부되며 테스트도 그 계약에 맞췄다. 위 최종 전체 결과는 수정 후 결과다.
- TypeScript `tsc --noEmit` 성공, Vite **45 modules** 빌드 성공. 로그 `../qa-feedback-frontend-build.txt`.
- 기존 로컬 DB를 **0019 head**로 마이그레이션했다. 실제 localhost HTTP 집계/데이터셋 조회 **200**, 집계 분모 0에서 `modification_rate=null` 확인. `live-http.json`.
- 새 업무 흐름은 별도 SQLite DB에서 실제 ASGI API를 enforce 모드로 끝까지 실행했다. 준비 자료만 test-only legacy 모드이고 QA 저장·채택·확정·평가·내보내기는 권한 검사 대상이다.
- 별도 검증 스크립트가 실행/데이터셋 ID, 다이제스트, 현재 평가 코드 해시, 명시적 근거 개정본, 회귀 산술, SQL DISTINCT 집계, 일반 집계에 원문/QA 이름이 없음을 독립적으로 확인했다. `verification.json`의 검사 모두 true.

## 데모에서 확인한 값

|항목|실제 값|
|---|---|
|제품·시장|IVD-HIV-DEMO / EU|
|독립적으로 지정한 기대 영향|설명서 개정본·배포 계획·로트 적용 기록, 3개|
|서버 규칙의 고정 결과 재현|누락 0 / 과잉 0|
|기준 모의 complete|스키마 1/1 / 누락 0 / 과잉 0 / 범위 밖 근거 0 / 구조 통과 1|
|후보 모의 omit_lot|스키마 1/1 / 누락 1 / 과잉 0 / 범위 밖 근거 0 / 구조 통과 0|
|기준 통과 → 후보 실패|1개 사례|
|SQL 수정률|수정 1 / 검토 1 = 100%|
|여러 오류 유형|영향 누락 1, 설명 불일치 1; 전체 분모는 1|
|근거 개정 후 기존 확정 세트|그대로 보존|
|동일 피드백·사례 재등록|기존 ID 재사용|
|다른 시장의 원본/평가 내보내기|404로 거부|
|실제 외부 모델 호출|0회|
|현업자 리뷰|리뷰 미실시|

변경 요청 `ce6fd868-6d99-4672-a040-0decef98d6e8` → 검토 `98c1cfde-e0fd-4674-931c-04db124599d7` → 초안 `be733155-05b4-48a9-87da-44dffbd02239` → 피드백 `8ed32d7f-245a-435a-a390-91cd7002ac1d` → 사례 `2136eabc-2372-4ab9-9a2e-ead725a9d967` → 데이터셋 `aba0af8b-bb96-4dfd-80e5-0eabcdcee029` v1 → 실행 `fd170ee6-c23d-4079-bf4d-ae4a881d5bca`.

데이터셋 다이제스트 `30b4e81249fa6da014946ada7589aa40ae90ce8ccf96609c28a310d91f985d0d`.
평가 코드 `qa-regression-v1`, SHA-256 `e4f760c17206020d36b2b75c4500e6c6773961b2da07d2eab7374fe76d4a0ef9`.

모의 어댑터에는 QA 기대값을 전달하지 않고 고정 입력과 variant만 전달했다. 모델/프롬프트 버전명과 실제 동작 fingerprint는 따로 기록한다. 이번 수치는 오류 주입 모의 평가이며 실제 모델 성능이나 설명 정확도 수치가 아니다. 원본 QA 의미 판단은 보존하되 새 응답의 의미 적합성은 `not_assessed`로 남긴다.

## 산출물 경로

`C:\Users\정준하\Documents\Codex\2026-11-22\model-release-check-ai-ai-1\outputs\model-release-check\reports\qa-feedback\demo-d2c9b11f`

- `feedback.json`, `feedback.md`: 원본·수정·근거·합성 QA 추적.
- `regression.json`, `regression.md`: 동일 조건의 기준·후보와 회귀 사례.
- `summary.json`, `summary.md`: 원문·개인식별정보 없는 SQL 집계.
- `frozen-dataset.json`, `verification.json`, `demo.json`.
- `demo.db`: 별도 합성 DB (gitignore).
- `local.tokens.json`: 로컬 합성 인증 값 (gitignore; 보고서/로그에 원문 미포함).

최신 경로는 `latest.json`으로 다시 조회할 수 있다.

## 실행 명령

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

이 환경에서는 번들 Python과 기존 `work/packages` PYTHONPATH를 사용했다. 프런트엔드는 기존 frontend 실행 명령을 사용하며 `?qa_feedback=1&review=검토ID` 또는 영향평가 화면의 QA 패널로 진입한다. 데모 DB의 화면을 직접 열려면 API의 DATABASE_URL을 위 demo.db로 지정한 뒤 해당 합성 계정으로 접속한다.

## 남은 미검증 항목

- PostgreSQL 전용 테스트 4개는 실행 환경상 건너뛰었다. PostgreSQL 실제 적용/동시성 검증은 별도다.
- 외부 AI 호출·실제 모델/프롬프트 성능 비교는 하지 않았다. 이번 비교는 첫 모의 회귀 기준 결과다.
- 설명과 근거의 의미 적합성을 자동 판정하지 않았다. 현업 QA 리뷰도 **리뷰 미실시**다.
- 새 화면은 타입 검사·빌드와 API 흐름을 검증했으며 브라우저 클릭 자동화는 수행하지 않았다.
- 서버 규칙 평가는 과거에 계산된 후보·규칙 스냅샷의 재현이다. 최신 운영 데이터로 규칙을 다시 탐색한 별도 엔진 비교는 이번 범위에 없다.
- 기존 로컬 보안 공급자/MFA·스캐너·운영 스토리지에 대한 미검증 범위는 이전 보안 문서를 따른다.

현업 리뷰용 질문: ‘판단에 필요한 근거가 보이는가’, ‘수정하기 어려운 단계가 있는가’, ‘다음 평가에 꼭 넣어야 할 사례가 무엇인가’.
