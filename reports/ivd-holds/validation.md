# 로트 보류·격리 검증 기록

2026-11-26 · 가상 제품 · 검토용 예시.

0014 마이그레이션, 6개 보류/재고 테이블, `backend/ivd_holds.py`, 기존 출고·CSV 우회 차단·감사 연계, `frontend/src/HoldWorkspace.tsx`, `tests/test_ivd_holds.py`, 데모/검증 스크립트, `docs/ivd-lot-holds.md`를 추가했습니다.

보류 단계 전체 테스트는 **142 passed, 4 skipped**, 집중 보류/회수 테스트는 **19 passed**였습니다. 이어진 처분 단계에서 보류·처분·마이그레이션 33건도 재검증했습니다.

HIV 입고100, A40/B35 기출고75, 창고25 격리, 회수 검토 대상75를 확인했습니다. 보류 중 출고는 보류 ID를 포함한 409입니다. COVID 국내 보류 두 건의 공유 격리는20이며40으로 합산하지 않았고, 한 건만 해제해도 출고를 차단했습니다. EU는 독립 출고 후 잔량15, 국내도 모두 해제·문서 재검증·재승인 후 잔량15를 확인했습니다. 당시 ZIP과 정정 후에도 이전 ZIP 바이트가 일치했습니다.

`python scripts/demo_ivd_holds.py`, `python scripts/verify_ivd_holds.py`, `python -m alembic upgrade head`, `python -m pytest tests -q -p no:cacheprovider`로 재현합니다. 생성한 ZIP은 `hiv-isolated25-shipped75.zip`, `covid-one-hold-remains.zip`, `covid-released-reapproved.zip`입니다. 현재 데모의 HIV 재고는 후속 처분 기능 시연으로15이며 이 폴더의 동결 ZIP은 당시25를 유지합니다.

PostgreSQL 전용 4건과 Compose 구동은 환경 제약으로 미검증이며 원격 푸시·외부 전송은 수행하지 않았습니다. 정확한 당시 ID와 값은 `demo.json`/`verification.json`, 실제 테스트 출력은 `tests.txt`/`focused-tests.txt`에 보존했습니다.
