# PMS·RA AI 섀도 평가와 품질 모니터링

**합성 데이터 · 모의 평가. 현업 리뷰 미실시.** 문서의 의미 정확도나 실제 외부 모델 성능을 검증한 결과가 아니다.

## 기존 기능과 연결

실제 구현된 변경 요청·ImpactReview 스냅샷·ImpactDraft, QA 회귀 데이터셋·검증기, 제품/시장 권한, 보안 감사와 작업 큐를 사용한다. 미완성이던 AI 후보 버전 승인·활성화·복귀도 이번 흐름에 필요한 범위로 연결했다.

- `backend/ai_versions.py`: 변경 불가능한 모델/프롬프트/스키마/추론 설정, 별도 QA 근거 판단·승인/보류, 제품·시장별 활성 포인터, epoch CAS 전환·복귀.
- `backend/shadow.py`: 고정 표본·입력·두 설정, 별도 후보 작업·시도 이력·QA 비교·SQL 품질 신호·확정 보고서.
- 기존 `security.AIJob`: 등록 당시 설정을 고정하고 업무용 ImpactDraft를 생성한다. 후보는 이 함수나 업무 초안 저장 함수를 호출하지 않는다.

관리형 provider는 현재 **mock만 지원**한다. 실제 Hugging Face 설정을 모의 평가만으로 승인하지 않도록 제한했다. API 키는 설정 스키마에 없고 추가 키는 거부한다. 기존 선택 HF 어댑터의 실제 호출은 이번 검증에 포함하지 않았다.

## 요구사항 추적표

|ID|조건|검증 근거|
|---|---|---|
|SH-001|요청 ID 재처리 시 표본·입력·버전 유지|`test_real_shadow_comparison_qa_hold_signal_and_historical_report`, `test_sampling_limits_source_scope_and_read_only_worker`|
|SH-002|업무 초안 정상 생성·후보 지연/실패 분리|`test_timeout_retries_and_revoked_permission_preserve_business`, 실제 격리 프로세스 데모|
|SH-003|같은 문서·증빙·후보 목록의 고정 개정본|첫 테스트의 증빙 Rev.2 등록 후 기존 스냅샷/해시 일치|
|SH-004|후보 작업 중복/재시도·한도/미실행 기록|위 세 테스트의 Pair 유일 제약·시도 이력·한도 차단|
|SH-005|후보 워커 업무·QA·활성 설정 쓰기 차단|`test_sampling_limits_source_scope_and_read_only_worker`|
|SH-006|제품·시장·철회·원문 범위 변경 접근 차단|위 두 범위/철회 테스트 및 기존 보안 테스트|
|SH-007|SQL 분자/분모·최소 표본·내부 신호|첫 비교 테스트와 `scripts/demo_shadow.py`|
|SH-008|QA 비교와 기존 후보 보류 연결|첫 비교 테스트의 review → signal → ReleaseDecision|
|SH-009|버전 전환 후 확정 비교 보존|첫 비교 테스트 및 데모의 G→B→G 후 동일 보고서|
|SH-010|기존 큐 데이터와 마이그레이션 보존|`test_migration_preserves_legacy_jobs_and_guards_shadow_history`|
|AI-V-001|필수 사례·새 근거 판단이 미충족이면 적용 보류|`tests/test_ai_versions.py`|
|AI-V-002|자기 승인·설정 변경·동시 활성화·재전송 검사|위 테스트의 설정 변조/403/실제 두 스레드 경쟁/동일 전환 ID|

## ERD와 제약

```mermaid
erDiagram
  IVD_PRODUCTS ||--o{ IVD_AI_VERSIONS : scoped_settings
  IVD_AI_VERSIONS ||--o{ IVD_AI_VERSION_EVALUATIONS : regression_proof
  IVD_QA_REGRESSION_DATASETS ||--o{ IVD_AI_RELEASE_POLICIES : mandatory_cases
  IVD_AI_VERSION_EVALUATIONS ||--o{ IVD_AI_BASIS_JUDGEMENTS : append_versions
  IVD_AI_VERSION_EVALUATIONS ||--o{ IVD_AI_RELEASE_DECISIONS : separate_QA
  IVD_AI_ACTIVE_SETTINGS ||--o{ IVD_AI_VERSION_TRANSITIONS : epoch_CAS
  IVD_AI_VERSIONS ||--o{ SECURITY_AI_JOBS : pinned_settings
  IVD_AI_VERSIONS ||--o{ IVD_SHADOW_POLICIES : candidate
  IVD_IMPACT_REVIEWS ||--o{ IVD_SHADOW_REQUESTS : frozen_input
  SECURITY_AI_JOBS ||--o| IVD_SHADOW_REQUESTS : office_job
  IVD_SHADOW_REQUESTS ||--o{ IVD_SHADOW_PAIRS : unique_request_candidate
  IVD_SHADOW_PAIRS ||--o{ IVD_SHADOW_ATTEMPTS : unique_pair_number
  IVD_SHADOW_PAIRS ||--o{ IVD_SHADOW_REVIEWS : append_QA_versions
  IVD_SHADOW_POLICIES ||--o{ IVD_SHADOW_SIGNALS : unique_assessment
  IVD_SHADOW_SIGNALS }o--o| IVD_AI_RELEASE_DECISIONS : explicit_manual_link
  IVD_SHADOW_POLICIES ||--o{ IVD_SHADOW_REPORTS : frozen_comparisons
```

0020은 AI 설정/승인/전환 8개 테이블과 기존 AIJob의 nullable version_id/settings_snapshot을 추가한다. 기존 job의 두 값은 null로 보존하고 과거 설정을 꾸며 넣지 않는다. 0018의 과거 job 테이블 정의는 당시 스키마로 고정해 새 DB에서도 컬럼이 이중 생성되지 않도록 했다. 0021은 섀도 7개 테이블을 추가한다. 신규 업무 데이터가 있으면 파괴적인 다운그레이드를 제한한다.

핵심 제약은 계정+요청 키 유일, Pair(request_id,candidate_id) 유일, Attempt(pair_id,number) 유일, Scope(product_id,market) 유일, Transition(scope_id,epoch) 및 멱등 키 유일이다. 별도 QA의 결정과 활성화는 별도 기록이다. 승인 후 설정·평가·근거 판단·현재 활성 버전이 달라지면 전환을 거부한다.

## 선택과 실행 경로

표본 bucket은 `SHA256(request_key + '|' + policy_id)` 앞 16자리의 정수를 10000으로 나눈 나머지다. `bucket < sample_basis_points`일 때 선택한다. 요청 등록 시 정책 버전·bucket·임계값·선택 여부를 저장한다. 같은 계정/요청 ID를 재전송하면 당시 등록을 반환하므로 이후 정책이나 활성 버전이 바뀌어도 선택을 다시 하지 않는다. 같은 키에 다른 영향 검토가 오면 409다.

관리형 AI 작업 큐와 기존 동기 초안 경로 모두 정책을 연결한다. 기존 동기 초안은 업무 결과를 보존하는 AIJob과 비교 작업을 기록하고 결과의 shadow_request_id로 이동할 수 있다. 큐 작업은 원래 job ID에 연결하므로 중복 업무 작업을 만들지 않는다. 정책이 없으면 기존 흐름은 그대로 동작한다.

업무 워커는 현재 활성 버전을 요청 등록 시 복사한다. 후보 설정은 섀도 정책에 복사한다. 두 워커는 같은 input_snapshot_digest의 변경·문서·증빙 개정본·영향 후보를 사용한다. 새 증빙 Rev.2가 생겨도 기존 ID의 Rev.1은 유지한다. 동일 ID가 다른 제품으로 재배정되거나 현재 접근이 철회되면 원문/결과 조회와 실행을 제한한다.

후보 예측은 별도 Python 프로세스에서 실행한다. stdin에 허용된 스냅샷·모의 설정만 전달하고, 프로세스 환경에서 서비스 DB URL·API 토큰을 제거한다. 후보 프로세스는 빈 SQLite URL을 사용하며 도구 호출이 없다. 부모 워커의 ORM 쓰기도 ShadowPair/Attempt·내부 잠금·감사 이벤트로 제한한다. 업무 초안·QA 결정·활성 설정을 쓰려 하면 403이다. 이는 같은 OS 계정 전체를 차단하는 컨테이너 샌드박스나 네트워크 방화벽을 뜻하지 않는다.

후보 deadline은 **프로세스 시작·모듈 로딩 포함 전체 시간**이다. 프로세스가 늦으면 종료하고 timeout을 기록한다. 모델 함수 안에서 잰 processing_ms와 프로세스 전체 wall_ms는 분리한다. 모의 지연은 추론 설정 mock_delay_ms로 주입하므로 실모델 속도 벤치마크가 아니다.

동시 실행은 제품·시장별 SQL 잠금/실행 건수로 제한한다. 초과 건은 not_executed/concurrency_limit로 남긴다. 만료된 실행 claim은 다음 워커에서 failed/worker_lease_expired로 정리한다. 부모 워커 장애에 대한 별도 주기적 watchdog은 구성하지 않았다. 같은 Pair 재호출은 완료 작업을 다시 만들지 않는다. 명시적 retry만 동일 입력·후보로 새 Attempt를 만들며 실제 시도는 최대 3회다.

## API 예시

모든 업무 API는 기존 로컬 Bearer 인증과 제품·시장 할당을 사용한다. reviewer는 서버 계정으로 기록한다.

```http
POST /ivd/shadow-policies
{"reviewer":"server-account","product_id":"IVD-HIV-DEMO","market":"EU","candidate_id":"CANDIDATE_A_ID","sample_basis_points":10000,"minimum_samples":2,"timeout_ms":30000,"concurrency_limit":1,"maximum_failure_rate":0.2,"maximum_missing_items":0,"required_kinds":["lot_application"],"reason":"합성 내부 검토 기준"}

POST /ivd/impact-reviews/REVIEW_ID/shadow-jobs
{"reviewer":"server-account","request_id":"stable-request-001"}
```

202 응답은 업무 job_id, 선택 여부, Pair ID, 두 설정·입력 해시를 포함한다. `POST /ivd/shadow-requests/{id}/dispatch`는 업무·후보를 별도 로컬 프로세스 또는 RQ에 등록한다. 후보 큐 등록 실패는 not_executed/queue_registration_failed이며 업무 큐 결과를 취소하지 않는다. 업무 큐 등록 자체가 실패하면 503으로 재요청을 안내한다. 같은 ID의 dispatch가 중복되어도 워커의 상태 CAS가 중복 실행을 막는다.

```http
GET /ivd/shadow-requests/REQUEST_ID
POST /ivd/shadow-pairs/PAIR_ID/retry
{"reviewer":"server-account","reason":"고정 요청 재시도"}

POST /ivd/shadow-pairs/PAIR_ID/reviews
Idempotency-Key: review-001
{"reviewer":"server-account","verdict":"baseline_preferred","reason":"로트 적용 항목을 원문과 대조","evidence_ids":["DOC_REVISION_ID"],"expected_token":"COMPARISON_TOKEN"}

GET /ivd/shadow-policies/POLICY_ID/summary?start=2026-11-01&end=2026-11-30
POST /ivd/shadow-policies/POLICY_ID/analyze
{"reviewer":"server-account","reason":"내부 품질 신호 검토"}
```

QA 선택은 baseline_preferred / candidate_preferred / equal / hold다. 문서·근거 원문은 별도 영역으로 보여주고 자동 구조 차이와 사람의 판단을 구분한다. hold는 기록은 있으나 QA 완료 건수에서는 제외한다.

신호는 기존 후보 검토 화면으로 연결된다. 시스템이 후보를 자동 승인·보류·활성화·복귀시키지 않는다.

```http
POST /ivd/ai-versions/CANDIDATE_ID/decisions
Idempotency-Key: hold-001
{"reviewer":"server-account","evaluation_id":"VERSION_EVALUATION_ID","decision":"hold","reason":"필수 로트 항목 누락","expected_token":"VERSION_REVIEW_TOKEN"}

POST /ivd/shadow-signals/SIGNAL_ID/link
{"reviewer":"server-account","decision_id":"HOLD_DECISION_ID","reason":"섀도 근거를 기존 보류 결정에 연결"}

POST /ivd/shadow-policies/POLICY_ID/reports
Idempotency-Key: report-001
{"reviewer":"server-account","reason":"당시 비교 확정"}
GET /ivd/shadow-reports/REPORT_ID/export?format=markdown
```

연결 이력은 누적하고 확정 보고서는 당시 정책·버전·표본·비교·QA·신호·보류 링크를 복사한다. 이후 버전 활성화/복귀나 새 QA 판단으로 과거 보고서를 덮어쓰지 않는다. 다운로드 시에는 현재 권한과 원문 범위를 다시 검사한다.

## SQL 분자·분모

정책은 특정 후보·제품·시장에 속하며 기간은 UTC 날짜다. 같은 후보라도 업무 기준 버전이 바뀌면 그룹을 분리한다. Request→Pair는 요청+해당 후보의 유일 제약으로 1행이며 QA 이력은 최신 판정 scalar subquery를 사용해 중복 join하지 않는다.

```sql
SELECT r.baseline_version_id, r.market,
       COUNT(r.id) AS registered_requests,
       SUM(CASE WHEN r.selected THEN 1 ELSE 0 END) AS target_count,
       SUM(CASE WHEN p.state='succeeded' AND j.status='succeeded' THEN 1 ELSE 0 END) AS comparison_completed_count,
       SUM(CASE WHEN p.state='failed' THEN 1 ELSE 0 END) AS candidate_failed_count,
       SUM(CASE WHEN p.state IN ('failed','succeeded') THEN 1 ELSE 0 END) AS candidate_executed_denominator,
       SUM(CASE WHEN p.state='succeeded' AND j.status='succeeded' THEN p.missing_count ELSE 0 END) AS candidate_missing_item_count
FROM ivd_shadow_requests r
LEFT JOIN ivd_shadow_pairs p ON p.request_id=r.id AND p.candidate_id=:candidate_id
JOIN security_ai_jobs j ON j.id=r.job_id
WHERE r.policy_id=:policy_id
  AND r.product_id=:assigned_product AND r.market=:assigned_market
  AND r.created_at>=:start_utc AND r.created_at<:end_exclusive_utc
GROUP BY r.baseline_version_id,r.market;
```

- 비교 지표 분모: 업무와 후보가 모두 성공한 **비교 완료 요청 수**.
- 후보 실패율 분모: 최신 Pair 상태가 succeeded 또는 failed인 **실제로 실행한 요청 수**. 큐 대기·동시 한도 미실행·권한 취소는 제외하고 별도 수치로 표시.
- 재시도: 한 요청의 최신 Pair 결과는 한 번 집계하고 과거 실패 Attempt 수를 별도로 보존.
- 품질 표본 부족: 비교 완료 수가 minimum_samples 미만이면 판정 보류.
- 실패율 표본 부족: 실제 실행 수가 minimum_samples 미만이면 실패율 판정 보류. 비교가 0건이어도 실행 실패가 충분하면 실패율 신호는 만들 수 있다.
- 자동 누락/과잉: 고정 서버 후보 ID 집합과 구조화된 응답 포함 ID 집합의 차이이며 의미 적합성은 자동 채점하지 않는다. 실패/미실행을 ‘모든 항목 누락’으로 바꾸지 않는다.

## 버전 승인·복귀 API와 조건

`POST /ivd/ai-versions`에는 모델 ID, prompt_revision/prompt_text, response_schema_version, 제한된 추론 설정과 baseline_id/parent_id를 저장한다. 설정 수정 API는 없으며 수정은 새 후보로 등록한다. `POST /ai-versions/{id}/evaluations`는 기존 확정 회귀 데이터셋·정책·검증기를 호출하고 설정/근거 개정본/평가 코드 해시를 고정한다.

`POST /ai-version-evaluations/{id}/judgements`로 새 응답의 근거 부합을 별도 QA가 판단한다. 필수 사례 실패, 미완료 평가, 필요한 근거 판단 대기/미충족은 적용을 보류한다. 전체 통과 건수가 높아도 이 제한을 우회하지 않는다.

`POST /ai-versions/{id}/activate`는 승인 결정 ID와 expected_active_version_id/expected_epoch를 다시 검사한다. 전환과 감사는 같은 트랜잭션이며 멱등 키가 같은 전환을 재사용한다. `POST /ai-active-settings/{id}/issues` 후 `/rollback`으로 이전에 승인·적용된 호환 버전에 복귀한다. 다른 범위·스키마·설정 변조·현재 활성 충돌은 거부한다. 이전 결과·QA·작업의 모델/프롬프트는 그대로 유지한다.

## 실행·검증 명령

```powershell
$env:APP_ENV='local'
$env:SECURITY_MODE='enforce'
$env:EXTERNAL_AI_APPROVED='false'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# frontend: 기존 npm run dev / 빌드 방식
python -m backend.shadow_worker baseline BUSINESS_JOB_ID
python -m backend.shadow_worker candidate PAIR_ID
python -m pytest tests/test_ai_versions.py tests/test_shadow.py -q -p no:cacheprovider
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_shadow.py
python scripts/verify_shadow.py
```

dispatch의 기본은 로컬 별도 프로세스다. Redis/RQ를 쓰려면 `SHADOW_QUEUE_MODE=rq`, `REDIS_URL`과 기존 RQ worker를 설정한다. RQ 실제 연결은 이번 로컬 검증에 포함하지 않았다. 로컬 stdin 예측 프로세스·timeout 종료·SQL admission은 실제 실행했다.

데모는 별도 SQLite DB에 저장하며 최신 경로는 `reports/shadow/latest.json`이다. 화면은 `?shadow=1`, 기존 영향평가의 ‘섀도 비교’ 링크, 또는 `?ai_versions=1`을 사용한다. 데모 데이터의 화면을 보려면 API DATABASE_URL을 해당 demo.db로 지정한다. 무작위 합성 토큰은 ignored local.tokens.json에만 있고 보고서에 노출하지 않는다.

## 3분 데모

1. **0:00–0:35** 검토된 초기 G와 고정 QA 회귀 세트 확인. 선택 개요서 2건 실패를 허용하는 합성 정책에서 G는 필수 로트 사례를 통과한다. 후보 A는 전체 2/3으로 G의 1/3보다 높지만 필수 로트 항목을 누락한다.
2. **0:35–1:15** 동일 요청을 등록·재전송해 같은 표본/업무 job/Pair ID인지 확인한다. 업무 G 초안은 정상이고 후보 A는 별도 프로세스에서 누락 1건을 반환한다. 모의 모델 처리 약 80ms→5ms와 전체 격리 프로세스 약 수 초를 구분한다.
3. **1:15–1:45** 1건에서는 최소 2건 미달로 판정 보류. 두 번째 완료 뒤 누락 2/비교 2, 실패율 0/실행 2, QA 완료 1건을 확인한다. QA가 원문과 로트 기록을 대조해 기준 우세를 저장한다.
4. **1:45–2:20** 내부 신호를 후보 A의 명시적 보류 결정에 연결한다. 1ms timeout 정책에서는 후보 실패 후에도 업무 초안이 남는다.
5. **2:20–3:00** 비교를 동결하고 수정 B를 별도 QA가 승인·활성화한 뒤 모의 이슈로 G로 복귀한다. 업무의 버전 G/B/G, 전환 epoch 1/2/3, 과거 비교 보고서의 동일성을 확인한다.

시연용 정책·지연·판정은 실제 의료기기 품질 기준이나 임상·규제 적합성 기준이 아니다. 실제 외부 AI·의미 정확도·현업 리뷰·운영 환경 검증은 별도다.
