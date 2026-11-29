# 부분 격리 해제·재출고 검증 보고서

2026-11-26 · **가상 제품 · 검토용 예시**. 실제 구현, SQLite 마이그레이션, API 시연, 한국어 브라우저 화면, ZIP 무결성을 로컬에서 검증했습니다. 외부 배포·원격 푸시·실제 물류 전송은 수행하지 않았습니다.

프로젝트 경로: `C:/Users/정준하/Documents/Codex/2026-11-22/model-release-check-ai-ai-1/outputs/model-release-check`.

## 변경 파일

- 신규 `backend/ivd_partial_release_models.py`: 보관 단위, 정정 범위 확인 개정본, QA 부분 해제, 해제 승인 연결 전표, 단위별 이력 모델 5개.
- 신규 `backend/ivd_partial_releases.py`: 혼재/확인 범위·수량·QA 검증, 격리↔가용 이동, 잔량 재검토/재격리/재승인, 단위·출고 수량 대사 API.
- 신규 `migrations/versions/0016_ivd_partial_releases.py`: 기존 재고·출고·처분 보존, 신규 테이블/제약, 이력 있는 downgrade 제한.
- 수정 `backend/ivd_shipping.py`: 부분 해제 승인 ID를 받는 기존 요청·검증·명시 승인·부분 출고 재사용, 실제 출고일의 근거 변경 비교, 전표에 당시 해제/단위/문서/증빙 복사.
- 수정 `backend/ivd_holds.py`, `backend/ivd_dispositions.py`: 같은 제품→로트 잠금, 신규 보류 시 재격리, 위치 전체 처분/정정으로 단위 재고를 우회하지 못하도록 보호, 이미 해제한 정정분을 미해제 수량에 중복 포함하지 않음.
- 수정 `backend/ivd_audit.py`, `backend/audit_zip.py`: 단위/정정/QA 해제/출고·재검토 스냅샷, Markdown 상세, 내보내기 형식3 및 이전 형식 보존.
- 수정 `backend/main.py`, `migrations/env.py`: 라우터·메타데이터 등록.
- 신규 `frontend/src/PartialReleaseWorkspace.tsx`. 수정 `main.tsx`, `HoldWorkspace.tsx`, `DispositionWorkspace.tsx`, `ShippingWorkspace.tsx`, `AuditWorkspace.tsx`: 단위·해제·출고 추적과 원본 기록 이동.
- 신규 `tests/test_ivd_partial_releases.py`. 수정 `tests/test_platform.py`, `tests/test_migrations.py`, `tests/test_postgres_integration.py`.
- 신규 `scripts/demo_ivd_partial_releases.py`, `scripts/verify_ivd_partial_releases.py`, `docs/ivd-partial-releases.md`. 수정 `README.md`: 요구사항 정의표, ERD, 수량식, 실행·마이그레이션·3분 데모.

## 실제 검증 결과

| 검증 | 결과 | 증빙 |
|---|---|---|
| 전체 pytest | **163 passed, 4 skipped**, 143.81초 | `tests.txt` |
| 최종 부분 해제+처분 집중 테스트 | **19 passed**, 30.69초 | `final-targeted-tests.txt` |
| TypeScript/Vite | 성공, **42 modules**, 1.50초 | `frontend-build.txt` |
| 로컬 마이그레이션 | **0016 (head)** | `migration.txt` |
| API 시연 | HIV 수량/원본 근거·COVID 시장별 발효 경계/보존 통과 | `demo.json`, `demo-log.txt` |
| ZIP·수량 오프라인 검사 | **4개 ZIP matches=true** | `verification.json` |
| 최종 API 재조회 | 현재 가용4/격리3·원본 처분/실행 연결·동결 ZIP4개 바이트 동일 | `live-check.json` |
| 브라우저 | HIV 장부7/격리3/가용4, 작업확인12/해제12/출고8 표시; 전표의 해제/실행 ID 역추적; 국내 재검토 표시 | `hiv-screen.jpg`, `covid-kr-screen.jpg` |

동시성 테스트는 SQLite 파일 DB의 독립 연결과 실제 병렬 HTTP 요청을 사용했습니다. 동일 단위에 대한 두 해제 승인 중 초과 요청 거부, 보류 선행 시 출고 거부, 출고 선행 시 해당 전표 보존 후 남은 수량 재격리를 각각 검증했습니다. 단순 모의 잠금만 검사한 결과가 아닙니다. 전체 테스트의 4건 건너뜀은 PostgreSQL 전용 통합 테스트입니다. 경고는 기존 anyio/TestClient deprecated API 사용 경고입니다.

## 데모에서 확인한 수량·개정본

### HIV EU

- 이전 격리25에서 **폐기10**을 실행한 기록을 재사용했습니다. 남은 **15**를 실물 식별한12개 단위와 미확인3개 단위로 구분했습니다.
- 정정 실행 `973c60c2-96a6-4baa-92f0-92438b0da959`와 설명서 **Rev.03**, 실제 적용·증빙 개정본에12개 범위 확인을 연결했습니다.
- QA 부분 해제 **12**, 기존 출고 요청·검증·승인 후 실제 출고 **8**. 현재 **장부7 = 가용4 + 격리3**입니다. 확인12와 해제12는 이력이며 현재 재고에 더하지 않습니다.
- QA 해제 ID `e2746156-359e-4833-8b70-cc5e4434d562`, 출고 요청 `e511f66b-2867-4c62-a422-3f8f3cef82d5`, 전표 `c7503a80-755a-41fe-873c-8989da3beb26`.
- 로트 `83a3ec22-37ba-4e36-98a0-f8fc3639dd66`. 실물 구분 단위 `95f5624c-455c-4773-a40c-84c407ec2bc2`, 미확인 단위 `a909564b-f11c-4fc7-9a4e-340fe8d32a38`.
- 원본 기출고 A40/B35 **75**와 당시 승인 근거는 보존됐고 회수 **검토 대상75**도 그대로입니다. 이는 실제 회수 완료75를 뜻하지 않습니다. 창고 폐기10과 별도 이력입니다.

### COVID-19 국내/EU

- 같은 로트 번호 `PARTIAL-COVID-554f389b`에서 국내/EU의 보관 단위·문서·해제/출고 승인을 각각 만들었습니다.
- 국내 표시사항 **Rev.06**에서 **Rev.10**, 발효일 **2026-11-27**인 새 계획을 등록했습니다. 출고 예정일을 그 날짜로 변경하자 기존 승인 잔량 **12**가 **needs_review**, 가용0·재격리12로 전환됐습니다. 미확인3과 함께 국내 현재 격리는15입니다.
- 이것은 **출고 예정일 변경을 통한 발효 경계 검증**입니다. 실제 시계를 미래로 바꾸거나 11월27일의 실제 출고가 이미 발생했다고 기록하지 않았습니다.
- EU는 별도 표시사항 **Rev.09**로8개 출고 후 **가용4/격리3**을 유지했고, EU의 QA 승인과 과거 출고 전표 근거가 바뀌지 않았습니다.
- 국내 해제 `7e901cf2-795d-4dfa-a647-444b8f788b37`, EU 해제 `1b4985bc-1b1c-4ed7-821f-434382756a10`, EU 전표 `50c71a9e-a250-40ea-ad49-e0e5da0e1ea2`.

## 감사 ZIP 경로

다음 ZIP, 같은 이름의 Markdown·JSON·신뢰 매니페스트를 `reports/ivd-partial-releases/`에 생성했습니다.

- `reports/ivd-partial-releases/hiv-before-release.zip`
- `reports/ivd-partial-releases/hiv-released12-shipped8.zip`
- `reports/ivd-partial-releases/covid-before-boundary.zip`
- `reports/ivd-partial-releases/covid-kr-review-eu-preserved.zip`

동결 뒤 실제 출고·재검토가 추가돼도 이전 ZIP 바이트가 같았고, 최종 서버 재시작 후에도4개를 다시 내려받아 디스크 파일과 비교했습니다. 사본은 등록 메타데이터이며 원본 실물 증명서 파일이 없는 항목은 매니페스트에 이유를 남깁니다.

## 실행 명령

프로젝트 루트에서 설치된 의존성을 가진 Python으로 실행합니다.

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
$env:IVD_QA_TOKENS='{"local-disposition-qa":"가상 QA 검토자"}'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
$env:IVD_QA_DEMO_TOKEN='local-disposition-qa'
python scripts/demo_ivd_partial_releases.py
python scripts/verify_ivd_partial_releases.py
python scripts/verify_audit_zip.py reports/ivd-partial-releases/hiv-released12-shipped8.zip --manifest reports/ivd-partial-releases/hiv-released12-shipped8-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

이번 환경에서는 `C:/Users/정준하/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`와 `$env:PYTHONPATH=(Resolve-Path ../../work/packages).Path`로 기존 의존성을 사용했습니다. 프런트는 `node node_modules/typescript/bin/tsc --noEmit`, `node build.mjs` 후 8080 정적 서버에서 검증했습니다.

## 미검증 항목·범위

- Docker 실행 환경과 동작하는 PostgreSQL 테스트 URL을 사용할 수 없어 Compose/운영 PostgreSQL 동시성은 미검증입니다. PostgreSQL 전용4건을 건너뛴 사실을 위 결과에 포함했습니다.
- 실제 창고 표찰·문서 교체·원본 증빙 파일·물류 시스템과의 연동은 합성 자료로 시연했습니다. AI 호출·기관 제출·외부 전송은 수행하지 않았습니다.
- QA 권한은 기존 서버 설정 토큰→계정명 방식으로 검증했습니다. 회사 SSO·운영 계정 관리는 포함하지 않았습니다.
- 기존 원장은 시장별 할당 재고이며 시장 간 공유 물리 재고 풀은 없습니다. 같은 위치의 물리 재고는 단위 식별자와 공통 잠금 아래 관리했습니다.
