# IVD 출고 전 문서 적용 검증 · 로컬 결과

검증일 2026-11-25 (Asia/Seoul). 모든 데모·내보낸 문서는 **가상 제품 · 검토용 예시**입니다. 실제 물류 전송·기관 제출·원격 푸시는 수행하지 않았습니다.

## 변경 파일

- `backend/ivd_shipping.py`: 내부 정책, 출고 요청·예정일 변경, 문서별 검증·보류, 명시 승인, 승인 연결 출고·멱등, CAPA 연결
- `backend/ivd_shipping_models.py`: 정책·요청·판정·승인·출고 승인 연결·이벤트 6개 모델
- `backend/ivd.py`: 증빙 개정 등록과 승인 검사의 제품 행 잠금 공유
- `backend/ivd_recall.py`: 기존 출고의 승인 연결/과거 이력 라벨, 승인 연결 출고를 과거 수량 정정으로 우회 변경하는 동작 거부
- `backend/ivd_audit.py`: 출고 요청·시장·기준일·판정·증빙·승인·출고 연결 동결, 명시 로트 범위의 원본 로트/패키지 포함
- `backend/main.py`, `migrations/env.py`, `migrations/versions/0012_ivd_shipping_gate.py`: 라우터·메타데이터·6개 신규 테이블, 기존 Shipment 행 보존
- `frontend/src/ShippingWorkspace.tsx`, `main.tsx`, `RecallWorkspace.tsx`, `DistributionWorkspace.tsx`, `AuditWorkspace.tsx`: 한국어 통합 상세, 보완/재검증·명시 승인·출고·감사 이동, 과거 이력 라벨
- `scripts/demo_ivd_shipping.py`, `verify_ivd_shipping.py`: 실제 HTTP 데모와 ZIP·판정·시장·ID 검사
- `tests/test_ivd_shipping.py`, `test_migrations.py`, `test_platform.py`, `test_postgres_integration.py`: 검증·동시성·마이그레이션·세션·head 기대값
- `README.md`, `docs/ivd-shipping-gate.md`, 이 폴더의 감사 ZIP·JSON·Markdown·로그

이전 개발 파일도 미커밋 상태로 작업 트리에 있습니다. 이번 작업은 실제 기존 모델/API를 재사용했으며 원격으로 공개하거나 푸시하지 않았습니다.

## 실제 실행·테스트

- 전체 pytest: **123 passed, 4 skipped, 66 warnings in 43.65s**, 종료 코드 0 (`test-results.txt`). 4개는 PostgreSQL 전용으로 통과 계산에서 제외했습니다. 경고는 기존 SQLAlchemy·Starlette 사용 방식 등입니다.
- 출고 전용 기능 테스트 **8개 통과**. 독립 연결을 쓰는 파일 기반 SQLite에서 승인 중 증빙 쓰기가 승인 커밋까지 대기하고, 이후 출고 단계에서 바뀐 증빙을 발견하는 실제 동시 실행도 포함합니다.
- 기존 출고 17개 수량·전표를 담은 마이그레이션 fixture가 0011→0012→0011에서도 유지됨을 확인했습니다. 새 승인 연결 행을 과거 데이터에 자동 생성하지 않았습니다.
- 실제 로컬 DB 마이그레이션: **0012 (head)**.
- TypeScript `--noEmit`: 성공. Vite **39 모듈 / 1.55초**, 종료 코드 0 (`frontend-build.txt`).
- `demo_ivd_shipping.py`: 실제 FastAPI HTTP로 보류·보완·재검증·명시 승인·출고 기록·감사 ZIP 전체 흐름 성공.
- `verify_ivd_shipping.py`: ZIP **4개** 모두 저장된 동결본과 바이트 단위 일치, 별도 manifest로 SHA-256 CLI **0**, 요청·승인·출고 ID 연결 및 시장별 버전 확인 (`artifact-checks.json`).
- 과거 승인 없는 출고 **8건**을 보존했고 API에서 모두 ‘과거 출고 기록 · 승인 이력 없음’을 표시했습니다. 새 출고는 요청·승인 연결 ID를 표시합니다.
- 프런트 `http://localhost:8080/?shipping=1`의 HTML HTTP **200**과 빌드 자산 참조를 확인했습니다. 실제 브라우저 조작 검증과 구분합니다.

## HIV 데모 값

- 기존 제품 IVD-HIV-DEMO, EU 로트·승인 문서·CAPA·변경 이력 재사용.
- 예정 **Rev.03**, 최초 실제 **Rev.02** → **내부 승인 보류**.
- 출고 요청 `645305d8-dd3d-42b8-9bc0-00fca104d117`, 기준일 **2026-11-25**, 수량 **17개**.
- 최초 불일치 적용 `7bf11a0c-51d1-4bbb-94c6-487bab4ef48d`, 보완 후 적용 `db1a6f70-b694-4250-a863-bdcf2a57f2ba`.
- 새 합성 증빙 개정본과 실제 적용 재확인 뒤 **승인 대기**. 자동 승인하지 않고 검토자가 명시 승인.
- 승인 `f48f1d9c-a9a9-42db-8903-937dad481030`, 출고 `e3e46864-07bd-448b-ace5-a3322d3edec0`.
- 상태 **hold → awaiting_approval → approved → shipped**. 판정 2개, 명시 승인 1개, 출고 연결 1개.
- 같은 요청·승인·출고 키의 재전송은 같은 ID. 승인 전 출고 기록은 409.
- 보완·원본 정정 뒤에도 기존 보류 ZIP 바이트 동일. CAPA 연결과 최초 보류 사유도 이전 판정에 남습니다.

## COVID-19 데모 값

같은 실물 로트 번호 **SHIP-COVID-91b8a30c**를 시장별 로트 ID로 구분했습니다.

| 시장 | 최초 예정일 | 최초 예정 문서 | 날짜 변경 뒤 기준 | 최종 상태 |
|---|---|---:|---|---|
| 국내 | 2026-11-25 | r6 | 변경 없음 · r6 | 승인 대기 |
| EU | 2026-11-25 | r7 | 2026-11-27 · 새 발효 r8 / 실제 r7 | 보류 |

- 국내 요청 `0d407b29-8533-4673-8951-2c6f5f13fbb7`.
- EU 요청 `14c46f1e-6e4b-4c32-85a8-bb67e314fa84`.
- EU 11/25 판정으로 명시 승인 `68a84daa-68fe-49dc-8cf7-7cc136fd4f92`를 저장한 뒤 예정일을 11/27로 변경했습니다. 요청 v2·새 판정은 r8과 실제 r7의 불일치로 보류합니다. 이전 승인은 이력으로 보존되며 출고 연결은 생성하지 않았습니다.
- 국내 판정은 EU 날짜 변경의 영향을 받지 않습니다.

## 생성한 감사 ZIP

프로젝트 루트 기준 `reports/ivd-shipping/`에 저장했습니다. 각 파일에 대응하는 `.json`, `.md`, `-manifest.json`도 있습니다.

| ZIP | 동결 패키지 ID | 바이트 | 포함된 출고 상태 |
|---|---|---:|---|
| `hiv-hold.zip` | 1fcf30eb-6358-436e-9b22-ae3d640da7c4 | 125271 | 보류, 승인 0개 |
| `hiv-shipped.zip` | 1eee044c-edba-40f0-ba73-a552f36161e5 | 127192 | 판정 2개·승인 1개·출고 연결 1개 |
| `covid-kr.zip` | fcfd887d-d0b8-4ca6-8f54-496b798cf1e1 | 19068 | 승인 대기 |
| `covid-eu.zip` | 72144b1e-3926-4cb7-b7a0-9c6768208856 | 23614 | 날짜 변경 보류·이전 승인 1개 보존 |

기존 ZIP 포맷·SHA-256 검사기를 그대로 사용했습니다. 등록되지 않은 증빙 바이너리는 원본 사본으로 만들지 않고 기존 `unavailable.json`에 제한을 표시합니다.

## 실행 명령

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_shipping.py
python scripts/verify_ivd_shipping.py
python scripts/verify_audit_zip.py reports/ivd-shipping/hiv-shipped.zip --manifest reports/ivd-shipping/hiv-shipped-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

이 Windows 환경에서는 번들 Python과 기존 `../../work/packages` 의존성 경로를 사용했습니다. 일반 환경은 `requirements.txt`를 설치합니다. API 127.0.0.1:8000, 기존 정적 프런트 127.0.0.1:8080에서 실행했습니다.

## 미검증·운영 범위

- 로컬 브라우저 도구가 이 채팅에서 unavailable로 반환돼 화면 클릭·입력·이동을 직접 시각 검증하지 못했습니다. TypeScript/Vite·HTML 제공과 같은 기능의 API/HTTP 데모는 검증했습니다.
- 이번 0012 PostgreSQL 실서버·Docker 전체 통합은 미검증입니다. 기존 PostgreSQL 복구 지연과 Docker 엔진 부재가 있었고 4개 PG 테스트를 성공으로 표시하지 않았습니다. 동시성은 실제 SQLite 독립 연결로 검증했습니다.
- CSV는 기존 과거 이력 입력 호환 경로이며 승인된 신규 운영 출고 경로가 아닙니다. 승인 없는 CSV를 넣어도 요청 완료나 승인 이력으로 연결하지 않습니다. 실제 운영 계정별 과거 입력 권한 분리는 이번 범위가 아닙니다.
- 계정 인증·전자서명 대신 기존과 같은 명시적 검토자 입력을 재사용했습니다. 부분 출고, 승인 연결 출고의 취소·수량 정정은 범위 밖입니다.
- 실제 포장·물류 실행, 규제 적합성, 기관 제출, 외부 AI 호출은 검증하지 않았습니다. 내부 합성 설정과 등록 증빙을 이용한 포트폴리오 시연입니다. AI 키 없이 검증·승인·내보내기까지 실행했습니다.
