# 추가 검증: PostgreSQL·브라우저 CSV·Docker Compose

2026-11-25 / 로컬 검증 / 가상 제품 · 검토용 예시. 원격 푸시·외부 배포 없음.

## 확인 결과

| 항목 | 실제 결과 |
|---|---|
| 브라우저 CSV 파일 선택 | 실제 file input에서 `hiv-shipments.csv` 선택 완료 |
| 브라우저 미리보기 | 2·3·4행이 기존 전표·행의 중복으로 표시, 신규 0행 |
| 브라우저 등록 | **신규 0행 / 중복 제외 3행**, 수량 추가 집계 없음 |
| PostgreSQL | **16.16**, loopback 55439, 애플리케이션 DB **UTF8**, 한글 왕복 성공 |
| 실제 PG 마이그레이션 | **0008 head**, 전용 스키마에서 0006→0008→0006→0008 및 기존 데이터 보존 통과 |
| 실제 PG 전용 테스트 | **4개 통과**: 마이그레이션 왕복, 서로 다른 동시 입고 초과 거부, 같은 키 동시 입고 동일 ID, 동시 신호 동일 ID |
| PG 대상 IVD 테스트 묶음 | **46 passed, 1 warning in 74.06s**. 기존에 SQLite를 명시 생성하는 동시성 테스트도 포함되므로 46개 전부가 PG 전용 테스트라는 의미는 아님 |
| 기본 SQLite 전체 회귀 | **92 passed, 4 skipped, 61 warnings in 33.00s**. 제외된 4개는 PG 환경변수가 없을 때만 제외되는 위 PG 전용 테스트 |
| 실제 PG HTTP 데모 | 별도 API 8010에서 PMS·CAPA·회수·추세·보고서 내려받기 완료 |
| Compose 구성 | 공식 Compose **v5.8.0**, 공식 checksums.txt SHA-256 일치, `config --quiet` **종료 0** |
| Compose 전체 구동 | **미완료**. Docker 엔진/데몬 미설치로 `docker_engine` 파이프 없음 |

브라우저 증빙: [browser-csv.jpg](browser-csv.jpg). 로그: [PostgreSQL 대상 테스트](postgres-tests.txt), [SQLite 전체 회귀](sqlite-tests.txt).

## PostgreSQL에서 확인한 수치

- HIV CAPA: 설명서 변경·로트 당시 문서 보존·별도 실행/효과성 증빙·평가 대기→통과.
- COVID CAPA: 기준 미달→재조치→계획 v2→통과, 이전 결과 보존.
- HIV 회수: 대상 **200**, 실물 **150**, 현장 **40**, 미해결 **10**, 실물 회수율 **75%**, 예외 판단 후 내부 종결.
- COVID 회수: **v1 100→v2 120(+20)**, 이전 개정본 보존, 거래처 미회신으로 종결 **409**.
- HIV 추세: 접수 **7**, 사건 **6**, 출고 **1,000**, **6건/1,000개**, 반복 **2개 로트**, 기존 CAPA 연결, 재탐지 동일 신호 ID.
- COVID 추세: 분모 누락 보고서는 산출 불가로 고정. 정정 후 보고서 **1건/1,000개**, 재분류 후 최신 **2건/1,000개**, 과거 보고서 불변.
- 기존 평가 API도 실제 PG + HTTP에서 **202→succeeded**, 같은 요청 키 재사용, 시나리오 정확도 **60%→85%**, 환불 재현율 **100%→60%**, 보류 검토 저장을 확인. [evaluation-http.json](postgres/evaluation-http.json).

실제 PostgreSQL HTTP 산출물은 기존 SQLite 데모와 섞지 않고 다음 위치에 저장했습니다.

- [PMS 데모 요약](postgres/ivd-pms/demo.json)
- [HIV 회수 보고서](postgres/ivd-recall/hiv-recall.md), [COVID 회수 보고서](postgres/ivd-recall/covid-recall.md)
- [HIV 추세 보고서](postgres/ivd-trends/hiv-trend.md)
- [COVID 정정 전](postgres/ivd-trends/covid-before.md), [정정 후](postgres/ivd-trends/covid-after.md)
- [보고서·근거 ID 대조 결과](postgres/ivd-trends/artifact-checks.json)

## 재현 설정

`tests/test_platform.py`는 `TEST_POSTGRES_URL`이 있으면 테스트별 고유 PG 스키마를 생성하고 종료 시 그 스키마만 제거합니다. 기존 public 스키마의 데모 자료는 보존합니다. PG 검증은 전용 로컬 테스트 DB를 사용합니다.

```powershell
$env:TEST_POSTGRES_URL='postgresql+psycopg://USER:PASSWORD@127.0.0.1:PORT/TEST_DATABASE'
python -m pytest tests/test_ivd.py tests/test_ivd_changes.py tests/test_ivd_pms.py tests/test_ivd_recall.py tests/test_ivd_trends.py tests/test_postgres_integration.py -q -p no:cacheprovider

$env:IVD_API_URL='http://127.0.0.1:8010'
$env:IVD_DEMO_REPORT_ROOT='reports/integration/postgres'
python scripts/demo_ivd_pms.py
python scripts/demo_ivd_recall.py
python scripts/demo_ivd_trends.py
python scripts/verify_ivd_trends.py
```

환경변수를 생략하면 기존 API 8000과 `reports/` 경로를 그대로 사용합니다. 비밀번호는 저장소·보고서에 포함하지 않았습니다.

## 환경 처리와 남은 범위

PostgreSQL은 [공식 Windows 배포 안내](https://www.postgresql.org/download/windows/)가 연결하는 [EDB 바이너리](https://www.enterprisedb.com/download-postgresql-binaries)를 작업 폴더에 내려받아 실행했습니다. 한글 경로에서 UTF8 클러스터 초기화가 실패해 기본 시스템 클러스터만 SQL_ASCII로 초기화하고, 검증용 애플리케이션 DB는 template0로부터 **UTF8**로 별도 생성했습니다. 실제 테스트와 HTTP 데모는 이 UTF8 DB에서 실행했습니다. 시스템 서비스로 설치하지 않았습니다.

전체 레거시 AI 테스트까지 PG로 강제 전환한 첫 실행은, API가 잠근 행을 동일 호출 안의 동기 worker mock이 다시 잠그는 테스트 구조 때문에 대기하여 중단했습니다. IVD 대상 테스트 묶음과 실제 HTTP의 개발용 비동기 thread 경로는 완료했습니다. 이 결과를 전체 AI 테스트의 PG 이식 완료로 표시하지 않습니다.

Compose 실행 파일은 [공식 Docker Compose 릴리스](https://github.com/docker/compose/releases/tag/v5.8.0)에서 받았으며 공식 체크섬으로 확인했습니다. 구성은 postgres/migrate/redis/api/web/worker 6개 서비스 모두 유효했습니다. 실제 데몬 연결은 다음 오류로 실패했습니다.

```text
failed to connect to the docker API at npipe:////./pipe/docker_engine
open //./pipe/docker_engine: The system cannot find the file specified.
```

Docker Desktop/엔진이 설치·실행되어야 `docker compose up --build` 및 Redis/RQ를 포함한 컨테이너 전체 구동을 검증할 수 있습니다. 이번 검증의 PG API는 `QUEUE_MODE=thread`이며 Redis/RQ 구동 검증으로 계산하지 않습니다. 기존 SQLite API 8000과 UI 8080은 유지했습니다.

검증용 PostgreSQL/API 서버는 실행 세션을 종료한 뒤 `pg_isready`의 **no response**로 종료를 확인했습니다. 기본 `pg_ctl stop`은 Windows 토큰 권한으로 거부됐고, 서버 로그에는 제한 토큰/일부 autovacuum worker 시작 경고가 있었습니다. 따라서 이 결과는 짧은 로컬 기능 검증이며 네이티브 Windows 장기 운영·서비스 관리 적합성을 검증한 결과는 아닙니다. 기존 SQLite API 8000과 UI 8080은 유지했습니다. [요약 JSON](checks.json).

검증 세션 종료 후 기본 SQLite API와 정적 UI가 응답하지 않아 재실행했습니다. 최종 확인은 **API 8000 /docs = 200, UI 8080 = 200**입니다. 기존 `local.db`와 데모 자료는 그대로 사용했습니다.
