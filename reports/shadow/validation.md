# PMS·RA AI 섀도 평가와 품질 모니터링 완료 보고

검증일 2026-11-29 (Asia/Seoul). **합성 데이터 · 모의 평가 / 현업 리뷰 미실시**. 실행·검증은 로컬에서 진행했다. 원격 푸시는 별도 후속 사용자 요청에 따른다.

## 구현과 변경 파일

이전 단계에서 진행 중이던 후보 승인·활성화·롤백을 완료하고 섀도 실행을 연결했다.

신규: `backend/ai_versions.py`, `backend/shadow.py`, `backend/shadow_worker.py`, `migrations/versions/0020_ai_versions.py`, `0021_shadow.py`, `frontend/src/ShadowWorkspace.tsx`, `scripts/shadow_predict.py`, `scripts/demo_shadow.py`, `scripts/verify_shadow.py`, `tests/test_ai_versions.py`, `tests/test_shadow.py`, `docs/shadow.md`.

수정: `backend/security.py`, `ivd_impact_reviews.py`, `qa_feedback.py`, `main.py`, `migrations/env.py`, `0018_security.py`, `frontend/src/main.tsx`, `ImpactReviewWorkspace.tsx`, `tests/test_platform.py`, `test_postgres_integration.py`, `.env.example`, README.

핵심 통제:
- 모델·프롬프트·스키마·추론 설정을 불변 버전으로 저장한다. API 키 필드는 없으며 추가 키를 거부한다.
- 필수 사례/새 근거 판단/설정 변경을 재검사하고 별도 QA만 승인·보류한다. 활성 포인터와 감사는 동일 트랜잭션이며 epoch CAS와 멱등 키로 중복·동시 전환을 막는다.
- 같은 계정·요청 ID는 같은 표본·업무 job·후보 Pair를 반환한다. 표본 정책·해시 bucket·양쪽 설정·문서와 증빙·서버 후보를 등록 시 고정한다.
- 업무 초안은 기존 AIJob/ImpactDraft 경로, 후보는 도구·운영 DB 접속 정보가 없는 별도 예측 프로세스에서 실행한다. 부모 후보 워커도 비교/시도/감사 외 ORM 쓰기를 거부한다.
- 시간 초과·한도 미실행·취소·재시도를 따로 저장한다. 성공/실패와 처리 시간, 실패 이유를 업무 초안과 분리한다.
- 제품·시장·기간 인가 후 SQL로 요청 수·실행/비교/QA 수와 후보 누락/과잉/잘못된 근거 지표를 집계한다. QA 이력 join으로 분모를 불리지 않는다.
- QA 비교 판정과 원문·구조 차이를 구분하며 신호는 기존 후보 승인/보류/복귀 화면에 연결한다. 자동 활성화·자동 롤백은 하지 않는다.
- 확정 보고서에 당시 표본·버전·개정본·지표·비교·QA·신호와 연결 결정 이력을 복사한다. 현재 권한은 다운로드 때 다시 확인한다.

## 테스트·로컬 검증

- 최종 전체 pytest: **199 passed, 4 skipped, 64 warnings / 176.73초** (`../shadow-regression.txt`).
- 별도 관련 테스트: **19 passed / 72.25초** (`../shadow-final-targeted.txt`).
- 정상 경로 격리 프로세스의 시작까지 포함한 10초 제한이 부하 중 한 번 초과되어 검증용 정상 정책을 30초로 조정했다. timeout 자체는 별도 1ms 정책으로 실제 종료·실패 처리와 업무 보존을 검사했다. 위 결과는 최종 수정 후 결과다.
- 실제 SQLite 다중 연결/두 스레드 활성화 경쟁: 하나 성공·하나 409, 동일 요청 재전송은 같은 전환 ID.
- 0019의 기존 job을 0021로 올려 version_id/settings_snapshot을 null로 보존하고 FK 정합성을 확인했다. 신규 이력이 있는 다운그레이드는 거부한다.
- TypeScript 검사 성공, Vite **46 modules** 빌드 성공 (`../shadow-frontend-build.txt`).
- 원래 로컬 DB는 백업 후 **0021 head**로 갱신했다. 데모는 별도 DB를 사용한다.
- 실제 ASGI API + 후보 subprocess로 전체 데모를 실행했다. 별도 verifier가 SQL 분자/분모, 고정 입력 해시, 누락 집합, 보류 링크, G/B/G 전환과 작업 핀, 보고서와 DB 일치, FK 오류 0을 확인했다.
- 실제 HTTP: 업무/후보 조회 200, 권한 있는 감사 보고서 200, 다른 시장 404, 익명 401, 프런트엔드 정적 페이지 200. 상세는 `live-http.json`.

## 데모 지표와 분모

정상 정책은 서로 다른 변경 요청 2개를 관찰한다. 같은 요청 ID의 재전송은 추가 관찰로 세지 않는다. 내용과 응답은 합성 오류 주입 시나리오다.

|항목|분자 / 분모 또는 실제 값|
|---|---|
|표본 대상|2 / 등록 2|
|비교 완료|2 / 대상 2|
|후보 누락|2개 항목 / 비교 완료 2건|
|후보 필수 로트 누락|2개 / 비교 완료 2건|
|과잉 / 허용 범위 밖 근거|0 / 0개 (비교 분모 2건)|
|후보 실행 실패율|0 / 2 = 0%|
|QA 비교 완료|1 / 비교 완료 2|
|최소 표본 전|1 / 최소 2 → 판정 보류|
|독립 timeout 정책|G 기준 실패 2/실행 2, B 기준 실패 1/실행 1; 모두 비교 완료 0|
|timeout 후 업무 초안|3건 보존, 후보 실패를 업무 실패로 바꾸지 않음|
|모의 모델 처리 시간|기준 80.67ms / 후보 5.85ms|
|후보 프로세스 전체 시간|2992.58ms (시작/모듈 로딩 포함)|

처리 시간은 mock_delay_ms로 지연을 주입한 모의 함수의 실측이며 실제 모델 속도 벤치마크가 아니다. 후보 프로세스 전체 시간은 기준보다 빠르다고 주장하지 않는다.

회귀 세트에서 G는 전체 1/3, 후보 A는 2/3이나 필수 로트 사례가 실패한다. 합성 정책은 비필수 개요서 사례의 알려진 실패를 허용하므로 이 비교가 가능하다. QA가 누락 근거를 보고 후보 A를 보류했다. 수정 B는 3/3 및 필요한 근거 판단을 통과해 별도 QA 승인·활성화했고, 모의 이슈 뒤 이전 승인 G로 복귀했다.

## 고정 ID와 전환

- 비교 요청: f83f19dc-950f-4b15-beb1-61373aede720, 9be3f37c-c952-40ee-93c3-d7e4784e5cbf
- 기준 G: `fefea04e-3a61-4806-995a-6e52f533c260`
- 후보 A: `14a8de7c-c020-4c55-9d7f-27d9bfda97dd`
- 수정 B: `e9ffc0e5-4d3c-4ef5-8f5a-c4db35c29ff4`
- 내부 신호: `8f7575d3-af32-45b2-9a49-3a294b8cd35d`
- 보류 결정: `2ee5b185-1bed-4ba0-9215-662b9514b8d9`
- 확정 보고서: `36606d92-a168-43dc-af06-4057998b55f2`

전환은 activate(G, epoch 1) → activate(B, epoch 2) → rollback(G, epoch 3)이다. 활성화 전·후·복귀 후 업무가 각각 G/B/G를 사용했고 과거 초안·QA·확정 비교는 그대로 보존됐다.

## 산출물과 실행 명령

`C:\Users\정준하\Documents\Codex\2026-11-22\model-release-check-ai-ai-1\outputs\model-release-check\reports\shadow\demo-3a864e64`

`shadow-report.json/md`, `version-history.json/md`, `demo.json`, `verification.json`과 별도 `demo.db`가 있다. 최신 경로는 `latest.json`으로 확인한다. `local.tokens.json`은 로컬 합성 인증 전용이며 gitignore 대상이다. DB·비공개 파일도 커밋하지 않는다.

```powershell
python -m alembic upgrade head
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_shadow.py
python scripts/verify_shadow.py
python -m backend.shadow_worker baseline BUSINESS_JOB_ID
python -m backend.shadow_worker candidate PAIR_ID
```

이 환경은 기존 번들 Python과 work/packages의 PYTHONPATH를 사용했다. API는 localhost:8000, UI는 localhost:8080에서 데모 DB로 실행했다. `?shadow=1&request=f83f19dc-950f-4b15-beb1-61373aede720`와 `?ai_versions=1`로 접근한다. 로그인에는 위 데모 폴더의 무작위 합성 author/qa/auditor 토큰을 사용하며 원문 토큰은 보고서에 포함하지 않았다.

## 환경상 미검증·제한

- PostgreSQL 전용 통합 4개는 건너뜀. PostgreSQL 잠금·DDL 실제 적용은 별도 검증 대상이다.
- Redis/RQ 실제 서비스 연결은 미검증. 로컬 별도 프로세스와 실제 timeout 종료·SQL 한도·재시도는 검증했다.
- 실제 외부 AI 호출 **0회**. 관리형 provider는 mock 전용이다. 의미 정확도·실제 모델 지연·임상/규제 적합성은 검증하지 않았다.
- 현업자 리뷰 **미실시**. QA 기록은 합성 계정의 시나리오 기록이다.
- 브라우저 클릭 자동화는 미실시. UI 타입/빌드·정적 HTTP·실제 API 경로를 검증했다.
- OS/컨테이너 샌드박스·운영 네트워크 차단·MFA/실제 IdP 연동을 검증한 결과가 아니다. 워커 종료 후 claim 회수는 다음 워커에서 처리하며 별도 watchdog은 구성하지 않았다.

상세 요구사항·ERD·승인/섀도 API·집계 SQL·3분 데모는 `docs/shadow.md`와 README에 정리했다.
