# 격리 재고 처분 검증 보고서

2026-11-26 · 가상 제품 · 검토용 예시. 로컬 SQLite/API/브라우저로 검증했고 외부 배포·원격 푸시·실제 폐기/반송/기관 전송은 수행하지 않았습니다.

## 변경 파일

- 신규: `backend/ivd_disposition_models.py`, `backend/ivd_dispositions.py` — 처분 요청/QA 예약/부분 실행/정정/취소/수량 대사 API와 3개 테이블.
- 신규: `migrations/versions/0015_ivd_dispositions.py` — 기존 재고·출고 보존, 처분 이력이 있는 downgrade 제한.
- 수정: `backend/main.py`, `migrations/env.py`, `backend/ivd_holds.py` — 라우터·메타데이터 등록, 예약 중 해제/수동 재고 축소 제한, 잠금 후 최신 상태 재조회.
- 수정: `backend/ivd_audit.py`, `backend/audit_zip.py` — 처분/승인/실행/정정/잔량 스냅샷, Markdown 상세, 과거 ZIP 렌더러 버전 보존.
- 신규: `frontend/src/DispositionWorkspace.tsx`. 수정: `HoldWorkspace.tsx`, `AuditWorkspace.tsx`, `main.tsx` — 격리 위치에서 처분 상세 이동, QA 자격 입력, 수량·승인·실행 이력.
- 신규: `tests/test_ivd_dispositions.py`. 수정: `tests/test_platform.py`, `tests/test_migrations.py`, `tests/test_postgres_integration.py`.
- 신규: `scripts/demo_ivd_dispositions.py`, `scripts/verify_ivd_dispositions.py`, `docs/ivd-dispositions.md`. 수정: `.env.example`, `compose.yaml`, `README.md`.
- 이번 흐름에 재사용한 직전 보류 기능: `ivd_hold_models.py`, `ivd_holds.py`, 0014, `HoldWorkspace.tsx`, 보류 데모/검증 스크립트와 테스트. 상세는 `docs/ivd-lot-holds.md`.

## 실제 테스트

| 검증 | 실제 결과 | 로그 |
|---|---|---|
| 전체 pytest | **152 passed, 4 skipped**, 72.29초 | `tests.txt` |
| 보류·처분·마이그레이션 재검증 | **33 passed**, 20.50초 | `final-targeted-tests.txt` |
| ZIP 상세/이전 형식·처분 | **15 passed**, 13.95초 | `export-tests.txt` |
| 최종 실행 시각 검증을 포함한 처분 테스트 | **9 passed**, 16.97초 | `approval-time-tests.txt` |
| TypeScript + Vite | 성공, 41 modules, 1.53초 | `frontend-build.txt` |
| 로컬 마이그레이션 | `alembic current` = **0015 (head)** | `migration.txt` |
| HTTP 데모·오프라인 ZIP/수량 검사 | 통과, ZIP 3개 모두 matches=true | `demo.json`, `verification.json` |
| 브라우저 | 격리/장부15, 폐기10, 문서 정정15 표시. QA 자격 없는 승인 거부 표시 | `hiv-screen.jpg`, `covid-screen.jpg`, `qa-denied-screen.jpg` |

전체 테스트의 건너뜀 4건은 PostgreSQL 전용 통합 테스트입니다. SQLite 파일 DB에서 서로 다른 연결을 쓰는 실제 병렬 요청으로 초과 예약, 실행/취소, 승인/해제 정합성을 검증했습니다. 경고는 기존 TestClient/anyio deprecated API 경고입니다. 전체 테스트 뒤 실행 시각 검증을 보강했고 해당 모듈 9건을 다시 통과했습니다.

## 실제 HTTP 시연 값

- **HIV EU**: 격리25 → 폐기10 승인 → 4+6 부분 실행 → 장부/실물/격리 **15**. 폐기 승인과 실제 실행 ID는 별도입니다. 동일 실행 재전송은 기존 실행 ID를 반환했습니다.
- 남은15는 설명서 **Rev.03**의 승인 문서와 새 적용 확인 `a4689f41-c8b5-4c86-acee-2ff8fa9e7b76`에 연결했습니다. 재고 차감 없이 보류 해제 검토에 올라갔으며, 해제 승인 전 출고는 **409**와 보류 ID를 반환했습니다.
- HIV 보류 `ccc7b8b8-8647-4d1c-a00a-6c723144b581`, 위치 `8cb19bf9-bc5f-4d20-a527-882dafa58c9a`. 기출고 A40/B35에 대한 회수 **검토 대상75**는 창고 처분10과 섞이지 않았습니다. 실제 거래처 회수75를 의미하지 않습니다.
- **COVID-19 국내**: 격리15에 10개씩 두 요청을 병렬 승인 → **200/409**, 예약10/추가 가능5. 미실행 예약 취소 후 **예약0/추가 가능15**. 보류 `a3229360-52a5-4281-b09c-00d738a60282`.
- 동결 전후 원본 정정에도 이전 ZIP 바이트가 같음을 확인했습니다. 새 Markdown 형식 적용 시에도 이전 형식의 저장 ZIP 3개를 다시 내려받아 일치함을 확인한 후, 새 패키지는 버전2 렌더러로 생성했습니다.
- 정확한 요청·실행·패키지 ID 전체는 `demo.json`에 있습니다. 최종 API 데모는 실제 현재 시각으로 실행하여 실행 시각 ≥ QA 승인 시각을 검증했습니다.

## 보고서·실행 명령

ZIP, 별도 신뢰 매니페스트, JSON 추적표, Markdown 요약을 같은 폴더에 생성했습니다.

- `reports/ivd-dispositions/hiv-before25.zip`
- `reports/ivd-dispositions/hiv-destroy10-rework15.zip`
- `reports/ivd-dispositions/covid-concurrent-reservation-cancelled.zip`

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
$env:IVD_QA_TOKENS='{"local-disposition-qa":"가상 QA 검토자"}'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
$env:IVD_QA_DEMO_TOKEN='local-disposition-qa'
python scripts/demo_ivd_dispositions.py
python scripts/verify_ivd_dispositions.py
python -m pytest tests -q -p no:cacheprovider
```

이 환경의 Python은 `C:/Users/정준하/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`이며 프로젝트 루트에서 `$env:PYTHONPATH=(Resolve-Path ../../work/packages).Path`로 설치된 의존성을 사용했습니다. UI는 빌드 후 로컬 8080 정적 서버로 검증했습니다. 사용자 일반 환경에서는 프로젝트 requirements와 frontend 의존성을 설치한 Python/npm을 사용합니다.

## 미검증·범위

- Docker 엔진/CLI를 사용할 수 없어 Compose 서비스 구동을 검증하지 못했습니다. 이번 실행에는 동작하는 PostgreSQL 테스트 URL이 없어 PostgreSQL 잠금·마이그레이션 통합 테스트 4건은 건너뛰었습니다.
- QA는 로컬 서버 설정 토큰→계정명 방식으로 권한을 검증합니다. 실제 조직 SSO/계정 발급과 운영 권한 관리는 범위에 포함하지 않았습니다.
- 창고 원장은 시장별로 할당된 독립 재고입니다. 시장 간 공유 물리 재고 풀은 기존 모델에 없으며 이번 데모에서도 사용하지 않았습니다.
- 합성 증빙 메타데이터를 사용했습니다. 실제 폐기·공급사 반송 증명서 파일, 창고/물류 시스템 연결, 외부 AI 호출은 수행하지 않았습니다. 실제 원본 파일이 없는 항목은 ZIP 매니페스트의 제공 불가 목록에 이유를 남깁니다.
