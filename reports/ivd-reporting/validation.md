# IVD 시장별 보고 검토 검증 기록

검증일: 2026-11-25 (Asia/Seoul). **가상 제품 · 검토용 예시**, 모든 데모 기간은 **가상 내부 규칙**입니다.

## 변경 파일

- API·저장: `backend/ivd_reporting.py`, `backend/ivd_reporting_models.py`, `backend/main.py`
- 마이그레이션: `migrations/versions/0009_ivd_market_reporting.py`, `migrations/env.py`
- 한국어 화면: `frontend/src/MarketReportingWorkspace.tsx`, `PMSWorkspace.tsx`, `RecallWorkspace.tsx`, `TrendsWorkspace.tsx`, `main.tsx`
- 검증: `tests/test_ivd_reporting.py`, `tests/test_migrations.py`, `tests/test_platform.py`, `tests/test_postgres_integration.py`
- 실행·산출물 검사: `scripts/demo_ivd_reporting.py`, `scripts/verify_ivd_reporting.py`
- 문서: `README.md`, `docs/ivd-market-reporting.md`, 이 폴더의 JSON·Markdown·로그

이전 로컬 회수·추세 기능의 미커밋 파일도 저장소에 있습니다. 이번 구현은 그 기능의 원본 조회·증빙 검증을 재사용했습니다. 원격 푸시는 수행하지 않았습니다.

## 실제 실행 결과

- `python -m pytest tests -q`: **101 passed, 4 skipped, 62 warnings in 43.08s**, 종료 코드 0. `test-results.txt`에 전체 로그를 저장했습니다. 제외된 4개는 PostgreSQL 전용 테스트입니다. 경고는 기존 SQLAlchemy·FastAPI 사용 방식과 Windows pytest 캐시 쓰기 제한 등이 포함됩니다.
- `python -m alembic current`: **0009 (head)**. 로컬 SQLite에 적용했으며, 업그레이드·다운그레이드 보존 테스트도 전체 회귀에 포함됩니다.
- TypeScript `--noEmit`: 성공. `node build.mjs`: **36 모듈, 3.38초**, 종료 코드 0 (`frontend-build.txt`).
- 실제 HTTP API에서 `python scripts/demo_ivd_reporting.py`: 두 제품의 전체 흐름·JSON/Markdown 생성 성공.
- `python scripts/verify_ivd_reporting.py`: 내보낸 5개 JSON이 현재 저장된 보고서와 정확히 일치, 모의 제출·이전 제출본 연결·시장 분리·알림 중복 방지 확인 (`artifact-checks.json`).
- 브라우저 `http://localhost:8080/?reporting=1&id=f492f4ea-b2c1-442a-9b53-ff06900fbdcb`: 국내·EU 작업함, 초기/후속 기산 이유·시각, v2 모의 제출·v3 후속 초안, 내보내기 링크 확인. 제출본에는 당시 초기 기한과 원인 조사 중 항목이 유지됩니다.

## 시연 값과 보고서

| 예시 | 관측 결과 |
|---|---|
| HIV 국내 | 규칙 v2, 5영업일 → **2026-11-30 10:00 +09:00** |
| HIV EU | 규칙 v1, 3달력일 → **2026-11-23 02:00 +01:00**. 국내 변경 전후 EU 전체 상세 동일 |
| COVID 초기 | 기산·규칙 누락 → 미확정, 자료 등록 후 규칙 v1·달력 v1 → **2026-11-25 10:00 +09:00** |
| COVID 초기 제출 | 보고서 v2, **모의 제출**. 같은 멱등 키 재전송은 동일 제출 이력 |
| COVID 후속 | 규칙 v3, 선택 시각 기준 4영업일 → **2026-12-01 14:48:24.274701 +09:00**, 보고서 v3 초안 |
| 내부 알림 | 첫 작업 4건, 같은 작업 재실행 신규 **0건 / 기존 4건 재사용** |
| 외부 전송 | **0건** |

기산 예시는 2026-11-20 금요일 10:00 +09:00이며, 11월 23일 월요일은 테스트용 가상 휴일입니다. 후속 기산은 모의 제출 등록 시각을 사용합니다. 실제 등록 시각이 초기 기한 이후인 점은 제출 이력의 `after_recorded_deadline=true`로 표시하고 숨기지 않습니다.

- `hiv-kr-internal.{json,md}`: 국내 보고서 `41ebfa3f-74f2-47e3-a238-d325cf35e717`, v1
- `hiv-eu-internal.{json,md}`: EU 보고서 `f2d9cb50-06eb-4fd8-932f-6583296191a0`, v1
- `covid-unconfirmed.{json,md}`: 미확정 초안 `97b0d516-8b44-4a7d-9293-169149c17919`, v1
- `covid-initial-mock.{json,md}`: 초기 모의 제출본 `228fca78-b036-472e-b3a9-3091739de188`, v2
- `covid-followup-draft.{json,md}`: 후속 초안 `85932f2e-f2c7-4161-8f99-1f3f2d7e9609`, v3
- `demo.json`: 사건·보고서 ID, 기한, 불변성 검사 결과

## 재실행 명령

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_reporting.py
python scripts/verify_ivd_reporting.py
python -m pytest tests -q
```

이 환경에서는 번들 Python을 사용하고 로컬 설치 패키지 경로 `../../work/packages`를 `PYTHONPATH`에 지정했습니다. 일반 설치 환경은 기존 `requirements.txt`를 설치하면 됩니다.

## 미검증·환경 제한

- 이번 0009의 PostgreSQL 대상 테스트는 기존 네이티브 클러스터가 복구/시작 중에 머물러 연결하지 못했습니다. 첫 시도의 연결 실패는 기능 테스트 성공으로 계산하지 않았습니다. 이전 `reports/integration/validation.md`의 0008 PostgreSQL 결과와 구분합니다.
- Docker 엔진이 없어 Compose 서비스 전체와 Redis/RQ의 실제 통합은 이번에 실행하지 못했습니다. 시장별 보고 기능은 동기 API와 멱등 내부 알림 작업으로 실행되며, 알림 주기 실행 스케줄러는 별도 운영 설정이 필요합니다.
- 공식 등록 출처를 재사용했지만 실제 시장별 보고 조항의 적용·법정 기한은 확인하지 않았습니다. 담당자의 확인 전에는 실제 판단으로 자동 확정하지 않습니다.
- 외부 AI 호출·기관 제출·이메일 발송·외부 배포·원격 푸시는 수행하지 않았습니다. 가상 내부 규칙과 수동 입력만으로 검증했습니다.
