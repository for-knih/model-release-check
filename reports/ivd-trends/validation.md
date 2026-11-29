# 불만 추세·품질 신호 최종 검증

2026-11-25 (Asia/Seoul) / **가상 제품 · 검토용 예시**.

## 변경 파일

- 신규 서버: `backend/ivd_trends.py`, `backend/ivd_trend_models.py`
- 마이그레이션: `migrations/versions/0008_ivd_trends.py`, `migrations/env.py`
- 화면: `frontend/src/TrendsWorkspace.tsx`, `PMSWorkspace.tsx`, `RecallWorkspace.tsx`, `main.tsx`
- API 연결: `backend/main.py`
- 테스트: `tests/test_ivd_trends.py`, `tests/test_migrations.py`, `tests/test_platform.py`
- 실행·검증: `scripts/demo_ivd_trends.py`, `scripts/verify_ivd_trends.py`
- 문서·보고서: `docs/ivd-trends.md`, `README.md`, `reports/ivd-trends/`
- 앞선 회수 기능 변경과 검증은 [회수 검증 기록](../ivd-recall/validation.md)에 있습니다. 두 기능을 모두 로컬에서 구현하고 원격 푸시는 하지 않았습니다.

## 실행한 명령

```bash
python -m alembic upgrade head
python -m alembic current
python -m pytest tests -q -p no:cacheprovider --tb=short
cd frontend
node node_modules/typescript/bin/tsc --noEmit
node build.mjs
cd ..
python scripts/demo_ivd_recall.py
python scripts/demo_ivd_trends.py
python scripts/verify_ivd_trends.py
```

실제 환경은 번들 Python + 로컬 `work/packages` 의존성, SQLite `local.db`, loopback FastAPI 8000과 정적 UI 8080입니다. 표준 설치·실행 명령은 README에 있습니다.

## 실제 결과

- 전체 **92 passed, 66 warnings in 20.95s**, [로그](test-results.txt). 경고는 Starlette/AnyIO TestClient deprecated alias/timeout 관련입니다.
- Alembic **0008 (head)**. 업/다운그레이드·기존 회수 테이블/데이터 보존 테스트 포함.
- TypeScript 종료 0, Vite **35 modules**, 최종 빌드 **2.38초** 성공.
- HIV: 접수 **7**, 검토 중복 제외 사건 **6**, 분모 **1,000**, **6건/1,000개**, 반복 **2개 로트**. 비율/다중 로트 신호를 만들고 재탐지 동일 ID 확인. 다중 로트 신호는 조사 후 기존 CAPA `f1419163-0bbe-433a-bd4c-f00b6f2d15f1`에 연결.
- COVID: 같은 사건의 접수 2건을 사건 1건으로 처리. 로트 미확인 접수는 별도 표시. 출고 자료 누락 보고서 v1은 비율 산출 불가·보류. 출고 500→1,000 정정 후 최신 **1건/1,000개**, 보고서 v2 확정. 중복을 별도 사건으로 재분류하면 최신 **2건/1,000개**, 고정 v2 **1건/1,000개**, 고정 v1은 여전히 분모 누락.
- JSON 파일과 저장된 보고서의 ID·버전·내용 일치를 HTTP로 대조하고, 근거 사건→로트 역추적을 검증합니다. [artifact-checks.json](artifact-checks.json).
- 브라우저에서 접수 7/사건 6/분모 1,000/비율 6, 두 로트별 표, 자동 규칙 관측값과 별도의 ‘조치 연결’ 검토 상태, 실제 원본 불만·CAPA 링크를 확인했습니다. [화면](hiv-dashboard.jpg).

## 보고서 경로

- [HIV JSON](hiv-trend.json) · [HIV Markdown](hiv-trend.md)
- [COVID 분모 누락 v1 JSON](covid-before.json) · [Markdown](covid-before.md)
- [COVID 수량 정정 v2 JSON](covid-after.json) · [Markdown](covid-after.md)
- [데모 설정·규칙/신호/보고서 ID](demo.json)
- 이전 작업: [HIV 회수 보고서](../ivd-recall/hiv-recall.md) · [COVID 회수 보고서](../ivd-recall/covid-recall.md)

## 미검증 항목

Docker 미설치로 Compose/PostgreSQL/Redis/RQ 실제 통합은 미검증입니다. 실제 PostgreSQL의 동시 요청은 실행하지 않았으며 SQLite의 회수 동시 등록은 별도 연결로 검증했습니다. 외부 AI 호출은 없고 이 확장의 모든 계산·탐지·보고서는 서버에서 처리합니다. 실제 고객 연락·실물 회수·임상적 품질 신호·통계적 유의성·법정 보고 판단은 검증하지 않았습니다. 원격 푸시·외부 배포·기관 제출은 하지 않았습니다.

마지막 보고서 목록 연결 변경 후 추세 테스트 **6 passed in 6.35s**와 TypeScript/Vite 빌드를 다시 확인했습니다. 실제 HTTP 보고서 목록 200과 저장된 HIV 보고서 ID 조회도 확인했습니다.
