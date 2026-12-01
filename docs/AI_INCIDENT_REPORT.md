# AI 품질 사고 추적 · 로컬 구현 보고

2026-11-30 / 합성 데이터 · 모의 평가 / 현업 리뷰 미실시.

## 직접 변경한 API와 DB

- `backend/ai_incidents.py`: 사고 등록·목록·상세, 영향 범위 확정, 대상 QA 재검토, 조사·CAPA 연결,
  필수 회귀 등록, 종결·재개, Markdown·JSON 내보내기.
- 새 테이블: `ivd_ai_incidents`, `ivd_ai_incident_scopes`, `ivd_ai_incident_targets`,
  `ivd_ai_incident_events`, `ivd_ai_incident_preventions`.
- `(incident_id, draft_id)` 유일 제약으로 영향 수와 재검토 대상을 중복 생성하지 않습니다.
  범위 개정본과 사건 이벤트는 추가 이력으로 보존합니다. 같은 멱등 키의 다른 요청은 409입니다.
- `backend/rollout.py`: 앞 단계의 미완성 연결을 보완했습니다. 범위별 계획·기준·QA 그룹,
  요청 배정, 중단, 결과 격리, QA 검토, 기준 버전 재생성 원본/대상 ID를 저장합니다.
- `backend/security.py`, `backend/ivd_impact_reviews.py`: 기존 작업 등록·워커·초안 저장 경로에
  배정·입력 개정본 고정과 중단 검사를 연결했습니다. QA 결정 JSON에 원본 `draft_id`를 저장합니다.
  중단과 결과 저장은 기존 `impact.guard` 트랜잭션 잠금을 공유합니다.
- `backend/ai_versions.py`: 사고 재발 방지 필수 사례가 미포함·실패하거나 고정 입력/근거가
  평가와 다르면 승인 게이트를 차단합니다. 기존에 승인된 안전 기준 버전의 복귀와 새 수정
  후보의 평가를 구분합니다. 사고 종결은 활성화와 별도 QA 결정입니다.
- `backend/qa_feedback.py`: 변경 전 평가에서 통과하되 새 합성 보류 사례에서 로트 항목을
  누락하는 `conditional_omit_lot` 모의 설정을 추가했습니다. 실제 모델 정확도를 주장하지 않습니다.

## 검증 규칙

1. 제품·시장 접근 권한은 기존 서버 권한 및 ORM 범위 검사로 목록·상세·내보내기에 적용합니다.
2. 문서·근거·초안·평가·확정본은 ID와 저장된 개정본으로 연결합니다. 파일명과 시각으로
   영향 관계를 확정하지 않습니다. 연결 정보가 없는 결과는 확인 필요로 표시합니다.
3. 범위 확정 후 늦게 완료된 결과뿐 아니라 기존 초안에 새로 연결된 확정/내보내기도 신규
   발견으로 표시합니다. 검토자의 범위 개정본에 추가하기 전에는 기존 확정 범위를 바꾸지 않습니다.
4. 정정은 원본 `Regeneration` 관계를 가진 새 검토 개정본에서 QA 승인합니다. 기존 확정본과
   내보내기 스냅샷은 수정하지 않습니다. 중단된 후보 초안의 기존 확정 API 우회도 차단합니다.
5. 원인 확정은 근거가 필요하며 관찰 사실·원인 가설과 구분합니다. CAPA는 같은 제품·시장만
   연결할 수 있습니다. 미완료 대상·신규 발견·미종결 CAPA·진행 중 문제 버전 작업은 종결을 막습니다.
6. QA가 채택한 피드백만 회귀 사례로 등록하며, 기존 확정 데이터셋을 복사한 새 버전을 동결합니다.
   실패/통과 여부는 동일 입력과 근거 개정본의 구조·ID 평가입니다. 설명 의미는 QA 판단입니다.

## 변경 파일

- 신규: `backend/rollout.py`, `backend/ai_incidents.py`, `frontend/src/IncidentWorkspace.tsx`.
- 신규 마이그레이션: `migrations/versions/0022_rollout.py`, `0023_ai_incidents.py`.
- 연결: `backend/main.py`, `backend/security.py`, `backend/ivd_impact_reviews.py`,
  `backend/ai_versions.py`, `backend/qa_feedback.py`, `migrations/env.py`.
- 화면: `frontend/src/main.tsx`, `ImpactReviewWorkspace.tsx`, `ShadowWorkspace.tsx`.
- 검증: `tests/test_ai_incidents.py`, `tests/test_platform.py`, `tests/test_postgres_integration.py`,
  `scripts/demo_ai_incidents.py`, `scripts/verify_ai_incidents.py`.
- 문서: `README.md`, 본 보고서. 생성한 파일은 `reports/incidents/demo-433ba721/`.

## 실행 명령

```bash
python -m alembic upgrade head
python -m pytest tests -q -p no:cacheprovider
python -m pytest tests/test_ai_incidents.py -q -p no:cacheprovider
python scripts/demo_ai_incidents.py
python scripts/verify_ai_incidents.py reports/incidents/demo-433ba721
cd frontend
npm run build
```

이 작업 환경에서는 캐시된 Python 실행 파일과 `work/packages`의 의존성을 사용했습니다.
표준 설치 환경은 기존 `requirements.txt`를 사용합니다. README에 로컬 DB·서버 실행과
합성 계정 접속, 요구사항/테스트 매핑, ERD, API 예시, 3분 데모 절차를 기록했습니다.

## 실제 결과와 산출물

- 추가 통합 테스트: 3개 통과. 중복 재검토, 시장 범위 거부, 늦은 결과·확정 링크 발견,
  범위 개정본 보존, 중단 후 배정, 재생성, 필수 회귀 차단, 원본 내보내기 보존을 확인했습니다.
- 전체 1차 회귀: **202 passed / 4 skipped** (`reports/incident-regression.txt`).
- 별도 DB 독립 검증: **11/11 통과** (`verification.json`).
- 실제 Uvicorn HTTP 검사: **5/5 통과** (`http-verification.json`).
- TypeScript 타입 검사와 Vite 프로덕션 빌드 통과. 정적 화면·번들 HTTP 검사 통과
  (`frontend-verification.json`). 브라우저 클릭 자동화는 하지 않았습니다.
- 0021 → 0023 업그레이드 후 기존 합성 문서 ID `MIGRATION-DOC`, Rev.02, 본문 보존 확인
  (`migration-upgrade-verification.json`). 새 DB의 전체 마이그레이션도 head 0023 확인.

데모 사고 ID: `58b928cc-7472-48f2-bc7a-c496b5c9f142`.

- 영향 대상 **2건**: 미확정 초안 1건, 확정·내보낸 결과 1건. 같은 결과의 이력은 중복 집계하지 않았습니다.
- 중단 뒤 다음 요청의 사용 버전이 기준 버전 `653329e6-d737-49e6-85d6-0bf0cd38303d`와 일치했습니다.
- 원본 확정본: `496a3109-f0c2-4639-9ab5-b916ae026863`.
- 정정 확정본: `8e60d291-5e3b-4a30-9545-072384d150be`.
- 필수 회귀 사례: `3687aabf-c383-4176-aae1-7a95278f4764`.
- 새 데이터셋: `341a601f-4dba-4a57-9af2-cd9071d9492e` (기존 3사례 + 사고 1사례).
- 실패 후보 평가: `bd0cf1f0-62e4-4e61-911a-809a966e45c3`: 필수 사례 실패·신규 회귀·사고 게이트로 차단.
- 수정 후보 평가: `61d87ddb-18fc-4410-b0ae-1b8a8badcfe6`: **4/4 통과**, 누락 0, 과잉 0, 범위 밖 근거 0.
- 수정 후보 별도 QA 승인: `1adc81a5-7b43-41df-b482-6431fdc82bf8`. 활성화와 사고 종결을 자동 연결하지 않았습니다.
- 원본 내보내기 SHA-256: `e72cc42cadd0530b75757c3e36499f4672ebff3e8afabacb7de7c65023304afe`.
  정정 후 원본 DB 스냅샷 및 파일 바이트 보존을 확인했습니다.

보고서: `reports/incidents/demo-433ba721/incident-report.md`, `incident-report.json`.
정정·평가: `corrected-final.json`, `corrective-evaluation.json`.
원본: `original-export.json`. 실행 요약: `summary.json`.

## 미검증 항목

- PostgreSQL 전용 통합/동시 잠금 4개 테스트는 환경 설정이 없어 건너뛰었습니다. SQLite 로컬 검증입니다.
- 실제 외부 AI 호출, 실제 조직 문서/규제 판단, 실제 현업 검토는 수행하지 않았습니다(리뷰 미실시).
- Redis/RQ를 별도 프로세스로 배포하는 검증과 실제 인증 공급자 연동은 이번에 수행하지 않았습니다.
  로컬 데모는 기존 DB 작업 등록 및 워커 함수를 사용했습니다.
- 화면 타입·빌드·HTTP 제공은 검증했으나 브라우저 클릭 흐름은 별도 검증하지 않았습니다.
- 제한 적용 중단 후 슬롯 자동 종료·재개방은 구현 범위 밖입니다. 보존한 중단 상태에서 사고 조사를 진행합니다.

외부 배포·기관 제출·원격 푸시는 하지 않았습니다.

최종 전체 재실행: **202 passed / 4 skipped / 62 deprecation warnings**, 263.66초.
로그: `reports/incident-regression-final.txt`. 기존 Starlette TestClient 관련 경고이며 실패는 없습니다.
사고 재개 멱등성과 중단 초안 확정 차단을 포함한 최종 코드로 통과했습니다.

현재 로컬 API는 `127.0.0.1:8000`, 화면은 `http://127.0.0.1:8080/?incidents=1`입니다.
합성 QA 계정으로 접속한 뒤 위 사고 ID를 선택하면 저장된 범위와 정정·평가 이력을 볼 수 있습니다.
