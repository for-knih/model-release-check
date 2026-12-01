# 로컬 전환 리허설과 업무 복구 검증 보고

합성 데이터 · 로컬 전환 리허설 측정값. 실제 운영 복구 목표나 SLA가 아닙니다.

## 구현한 API와 DB

- `backend/rehearsals.py`: 실행 등록, 별도 시도, 단계 실행·복구, QA 결정, 현재/고정 증빙 내보내기 API. 제품·시장 범위 및 별도 QA 역할·자기 승인 차단과 기존 감사 트랜잭션을 사용합니다.
- `0027_rehearsals.py`: 실행·시도·단계·QA 증빙 4개 테이블. 실행/시도/결정의 멱등 키, 실행별 시도 버전, 시도별 단계명, 시도별 최종 결정에 고유 제약을 둡니다. 기준·후보 앱/스키마·마이그레이션 버전, 코드 SHA, 단계별 시작/종료·실패·SQL·API 결과를 저장합니다.
- `backend/baseline_reporting_v0025.py`: 현재 앱을 import하지 않는 0025 보고·증빙 호환 기준 컴포넌트. 구 스키마에서 기존 기한·증빙 조회와 합성 신규 보고 등록을 지원합니다. 전체 과거 PMS 배포 빌드를 복원한 것은 아닙니다.
- `backend/migration_validation.py`: 기존 SQL 대사에 0025→0025 복원 대조 옵션을 추가하고 업무 전환 목표를 0026으로 고정했습니다. 관리 DB head 0027과 업무 DB 0026을 구분합니다.
- `backend/security.py`: 현재 연결 DB에 실제 존재하는 테이블만 권한 참조 탐색 대상으로 사용해 구 스키마 업무 프로세스와 호환합니다.
- `backend/qms_software.py`, `backend/main.py`, `migrations/env.py`: 기존 검증 패키지에서 리허설 이력 연결 및 라우터/마이그레이션 등록.
- `frontend/src/RehearsalWorkspace.tsx`, `main.tsx`, `SoftwareValidationWorkspace.tsx`, `MigrationValidationWorkspace.tsx`: 단계 결과, 재시도·새 후보, SQL/API 상세, QA와 고정 증빙 화면.
- `scripts/run_transition_rehearsal.py`, `demo_transition_rehearsal.py`, `probe_baseline_recovery.py`, `verify_transition_rehearsal.py`, `tests/test_rehearsals.py`: 실제 CLI/HTTP 데모, 별도 프로세스 기준 API, 독립 SQL 검사, 자동 테스트.
- README: 요구사항/테스트 추적, 실행 흐름·ERD·API·CLI·3분 데모. 기존 테스트 fixture와 PostgreSQL head 기대값도 0027에 맞췄습니다.

실패 후에는 후보 DB를 그대로 두고 전환 직전 0025 백업을 별도 파일로 복원합니다.
복원 SQL만으로 완료하지 않고 기준 앱 API의 기존 건·확정 기한·증빙 개정본·신규 등록이
모두 통과해야 업무 복구 완료입니다. 실패한 전환은 복구 성공 뒤에도 승인할 수 없습니다.
새 후보는 이전 실행 ID를 참조한 새 실행으로 검증합니다.

## 실제 실행 증빙

```powershell
python -m pytest tests/test_rehearsals.py -q
python -m pytest tests -q
python scripts/demo_transition_rehearsal.py
python scripts/verify_transition_rehearsal.py reports/rehearsals/demo-a88695bd
node frontend/node_modules/typescript/bin/tsc --noEmit -p frontend/tsconfig.json
# frontend 폴더에서
node build.mjs
```

개별 리허설 테스트 **2 passed**, 45.53초 (`reports/rehearsal-initial.txt`).
전체 회귀 **210 passed, 4 skipped**, 594.35초. PostgreSQL 환경 미설정으로 4개를 건너뛰었으며, 56개 비치명적 deprecation 경고가 있습니다 (`reports/rehearsal-regression.txt`).
독립 SQLite/파일 검증 **21/21**, 실제 실행 중 API/정적 화면 HTTP 확인 **8/8**.
TypeScript 검사와 Vite production build 성공(51 modules).

실제 데모는 임시 localhost Uvicorn 서버에 CLI가 HTTP 요청하고 격리된 업무 DB를 사용했습니다.
기준·후보 업무 검사는 별도 Python 프로세스에서 ASGI TestClient로 실제 API를 호출했습니다.
가상 QA 계정이 작성자와 별도로 결정했으며 **현업자 리뷰 미실시**입니다.

| 시나리오 | SQL/업무 검증 | 최종 결과 |
|---|---|---|
| 실패 v1 | 기존 4건 중 1건 증빙 연결 누락 검출, 후보 API 차단 | 전환 실패 · 복구 완료, QA 보류 |
| 같은 요청 재전송 | 같은 실행·시도 ID 반환 | 추가 단계/결정 없음 |
| 실패 v1 새 시도 | 별도 DB/시도2, 이전 실패 보존 | 전환 실패 · 복구 완료 |
| 정상 v2 새 실행 | 기존 4건 불일치 0, 신규 보고 API 통과 | 별도 QA 승인 완료 |
| 복원 증빙 API 장애 | 복원 DB/SQL 통과, 증빙 API HTTP 503 | 전환 실패 · 업무 복구 실패 |

실패 v1의 장애 감지→필수 업무 검증 완료 실측 **2.7222904초**.
새 시도는 **2.9354447초**. 업무 복구 실패 사례에는 완료 시간이 없습니다.
전체 저장 건수는 **실행 3 / 시도 4 / 단계 33 / QA 결정 4**입니다.
기존 확정 기한 **2026-11-24 10:00 KST**는 보존되고 신규 건은 **11-26 10:00 KST**입니다.
복원 API 신규 등록은 복원 후 의도적으로 추가한 1건이며 기존 4건 보존 SQL과 구분합니다.
후보 v1/v2는 합성 장애 프로파일 식별자입니다. 실제 소스 해시와 커밋 식별자를 저장하며
서로 다른 과거/신규 배포 이미지를 실행했다고 주장하지 않습니다.

## 주요 ID와 파일

- 실패 실행 `9e26050e-7a85-4a66-9254-d08b2d3dc56c`, 시도 `6d9c287c-c0fc-4936-b9eb-598a0c91da00`.
- 새 후보 정상 실행 `dc19ecae-8dde-4deb-914e-730311167b23`, 승인 시도 `625872a5-cf09-4a52-8d13-567e4f32372b`.
- `reports/rehearsals/demo-a88695bd/summary.json`, `verification.json`, `live-http-verification.json`.
- 각 `failed-v1/`, `failed-replay/`, `retry-v1/`, `fixed-v2/`, `recovery-api-outage/` 아래 `rehearsal.json` 및 `rehearsal.md`.
- DB: `reports/migration-sandboxes/7c35420d-7a8b-4909-8ae6-57efc8c52537/rehearsals/{실행ID}/{시도ID}/`에 전환 직전 백업·보존 후보·별도 복원 파일. 임의 외부 DB는 받지 않습니다.
- 로컬 UI: `http://127.0.0.1:8080/?rehearsal=1&attempt=625872a5-cf09-4a52-8d13-567e4f32372b`.

## 미검증 범위

PostgreSQL 전환·복구(환경변수 미설정), 전체 과거 PMS 배포 이미지 복구, 실제 첨부 바이너리
복원, 운영 동시 쓰기/장애조치, 브라우저 클릭 시연, 현업 QA 리뷰는 수행하지 않았습니다.
기준 API의 증빙 검증은 등록 메타데이터와 개정본 조회입니다. 외부 AI 키는 사용하지 않았고
기관 제출·원격 푸시·외부 배포는 수행하지 않았습니다.
