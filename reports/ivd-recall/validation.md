# 로트 출고·회수 관리 검증 기록

2026-11-25 / **가상 제품 · 검토용 예시**. 원격 푸시·배포·실제 통보/기관 제출 없음.

- 신규: `backend/ivd_recall.py`, `backend/ivd_recall_models.py`, `migrations/versions/0007_ivd_recall.py`, `frontend/src/RecallWorkspace.tsx`, `tests/test_ivd_recall.py`, `scripts/demo_ivd_recall.py`, `docs/ivd-recall.md`.
- 연결 변경: `backend/ivd_pms.py`, `backend/main.py`, `migrations/env.py`, `tests/test_platform.py`, `tests/test_migrations.py`, `frontend/src/PMSWorkspace.tsx`, `frontend/src/main.tsx`, `README.md`.
- 회수 완료 시 전체 pytest **85 passed, 65 warnings in 31.07s**. 후속 추세 포함 최종 **92 passed**. 이 폴더 [test-results.txt](test-results.txt)는 회수 완료 당시 로그입니다.
- TypeScript/Vite 빌드 성공. 마이그레이션 0007 적용·왕복·기존 PMS 보존 검증. 후속 추세 0008도 별도 적용했습니다.
- SQLite 별도 연결 두 스레드에서 수량을 동시에 등록했을 때 `[201,409]`로 초과 거부. 동일 키의 동시 요청은 `[201,201]`과 동일 입고 ID이며 누적은 한 번입니다. 직접 DB 상한 위반도 CHECK가 거부합니다.
- HIV HTTP: 대상 **200**, 실물 **150**, 현장 **40**, 미해결 **10**, 실물 회수율 **75%**, 예외 근거·검토자·시점 확인 후 내부 종결. 부분 입고 35→30의 원본 연결 정정, 같은 키 재전송 같은 ID, CSV 재등록 추가 0행, CAPA 효과성 불변.
- COVID HTTP: 대상 **v1 100 → v2 120(+20)**. 기존 v1 보존. 미통보·미회신 거래처와 잔량 사유로 내부 종결 **409**, 상태 종결 검토 유지.
- 브라우저에서 시장·거래처별 **60→80(+20)** 개정 차이와 미회신 종결 사유 표시를 확인했습니다. 브라우저 파일 선택 검증은 자동화 연결이 중단되어 완료하지 못했습니다. CSV 미리보기·재등록은 API 테스트 및 실제 HTTP 시연으로 검증했습니다.
- 산출물: [HIV JSON](hiv-recall.json), [HIV Markdown](hiv-recall.md), [COVID JSON](covid-recall.json), [COVID Markdown](covid-recall.md), [통보 초안](hiv-notice-draft.md), [수량·ID 요약](demo.json). CSV도 같은 폴더에 있습니다.

재현: `python -m alembic upgrade head`, `python scripts/demo_ivd_recall.py`, `python -m pytest tests/test_ivd_recall.py tests/test_migrations.py -q -p no:cacheprovider`.

Docker/PostgreSQL/Redis/RQ 실제 통합, 실물 회수·실제 고객 연락·시장별 법적 회수 절차는 미검증입니다. SQLite 동시성·조건부 수량 갱신·DB CHECK는 검증했습니다.
