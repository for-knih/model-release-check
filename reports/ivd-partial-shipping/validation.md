# IVD 부분 출고·회수 대사 검증 결과

검증일: **2026-11-26 (Asia/Seoul)**. 모든 데모·ZIP은 **가상 제품 · 검토용 예시**입니다. 실제 물류 전송·기관 제출·외부 배포·원격 푸시는 하지 않았습니다.

## 변경 파일

- `backend/ivd_shipping.py`: 기존 출고 등록을 부분 수량으로 확장, 수량 대사, 잔량 취소, 입력 정정, 기존 실물 회수 연결, 전표 상세, 잔량 재검토·전표별 승인 근거
- `backend/ivd_shipping_models.py`: 요청/승인 1:N 연결, 미출고 취소·전표 입력 정정·실물 반품 연결 모델
- `backend/ivd_recall.py`: 출고/회수 확정의 제품→회수 잠금 순서, 전표 상세 연결, 실물 반품이 연결된 입고의 무검토 정정 제한
- `migrations/versions/0013_ivd_partial_shipping.py`: 기존 승인 연결 보존, request_id/approval_id 유일 제약 완화, 3개 원장 추가, 위험한 다운그레이드 제한
- `frontend/src/ShippingWorkspace.tsx`, `RecallWorkspace.tsx`: 수량 대사·여러 전표·취소/정정/반품·회수 개정본·원본 승인 역추적
- `tests/test_ivd_partial_shipping.py`, `test_migrations.py`, `test_postgres_integration.py`: 업무·실제 동시성·데이터 보존·최신 head 검증
- `scripts/demo_ivd_partial_shipping.py`, `verify_ivd_partial_shipping.py`: 실제 로컬 HTTP 데모·저장 ZIP/수량 대조
- `README.md`, `docs/ivd-partial-shipping.md`, 이 폴더의 ZIP·문서·매니페스트·스크린샷·로그

감사 기능은 기존 `ivd_audit.trace()`가 호출하는 출고 상세에 수량 원장·전표·회수 개정본을 포함하도록 재사용했습니다. 새 감사 시스템이나 중복 출고 모델을 만들지 않았습니다. 이전 개발 파일도 작업 트리에 미커밋 상태로 존재합니다.

## 실제 테스트·실행 결과

- 전체 회귀: **131 passed, 4 skipped, 62 warnings in 101.90s**, 종료 코드 0 (`test-results.txt`). 제외된 4개는 PostgreSQL 전용입니다. 기존 SQLAlchemy·Starlette 사용 방식 등의 경고가 있습니다.
- 거래처가 다른 멱등 재요청 거부, 한도를 넘는 입력 증량 정정 거부를 추가 확인한 마지막 집중 실행: **19 passed, 1 warning in 30.08s** (`focused-tests.txt`). 부분 출고 7개 실행(동시성 3종 포함)+마이그레이션 12개입니다.
- 독립 연결을 쓰는 실제 파일 기반 SQLite 경합: 동시 70+70 출고, 70 출고와 50 취소에서는 한 작업만 성공해 승인 100 한도를 유지했습니다. 동일 키 동시 60 출고는 두 응답이 같은 전표 ID를 반환하고 유효 출고는 60개였습니다.
- SQLite 기존 로컬 DB: **0013 (head)**. 기존 승인 연결을 보존하고 동일 요청·승인에 두 전표를 연결할 수 있음을 마이그레이션 테스트로 확인했습니다.
- TypeScript `--noEmit` 성공. Vite **39 모듈 / 3.35초**, 종료 코드 0 (`frontend-build.txt`).
- 실제 HTTP 데모에서 출고·취소·정정·회수 새 개정본·실물 반품 연결·잔량 재검토·재승인·감사 ZIP을 실행했습니다.
- 정상 ZIP **4개**가 서버 저장본과 바이트 단위 일치했고, 별도 manifest를 사용한 SHA-256 CLI 종료 코드가 모두 **0**입니다 (`artifact-checks.json`).
- 프런트 HTML HTTP **200** 확인. 최초 검사 때 정적 서버가 내려가 있었으나 8080 로컬 서버를 시작한 뒤 전체 산출물 검사를 다시 성공했습니다.

## HIV 수량 시연

요청 **fbd54bc4-745f-4d4b-b81c-100c2c47dee3**, 승인 수량 **100개**.

| 단계 | 유효 출고 | 미출고 취소 | 출고 가능 잔량 | 별도 실물 반품 |
|---|---:|---:|---:|---:|
| 거래처 A40/B35, 잔량25 취소 | 75 | 25 | 0 | 0 |
| B 입력 수량 35→30 정정 | 70 | 25 | 5 | 0 |
| A의 실제 반품5를 기존 입고에 연결 | 70 | 25 | 5 | 5 |

- A 전표 `84304ff8-7199-4db7-8d3c-45d8854c2efc`, B 전표 `3625723b-9442-49bc-817d-6a719d19d3cc`.
- 회수 검토 `8715e132-a14e-42d0-bc79-459286c90c60`의 **v1은 A40+B35=75개**입니다. 승인100 중 나가지 않은25개는 대상에 포함하지 않았습니다.
- 입력 정정 뒤 미리보기는 B35→30, 차이 **−5개**를 표시했습니다. 검토 후 새 **v2는 A40+B30=70개**, 이전 v1 전체 스냅샷은 동일했습니다.
- 실물 반품 입고 `dd743583-63ef-49be-89f0-aaf55916dee0`의 5개를 별도 연결했습니다. 실물 반품으로 출고량을 65로 줄이거나 잔량을 10으로 늘리지 않았습니다.
- 정정으로 열린5개는 재검토가 필요한 상태로 남겼습니다. 이미 취소한25개를 다시 복원하지 않았습니다.
- 정정/반품 이후에도 최초 75개 감사 ZIP을 다시 다운로드했을 때 바이트가 같았습니다.

## COVID-19 시연

요청 **1f6078a2-e2b8-42ad-ba28-c47dac1d7b9d**, 승인 수량100개.

1. **2026-11-25, 표시 r8** 근거로 거래처 C에 **40개** 기록.
2. **2026-11-26, 표시 r9** 발효 기준으로 남은60개 등록을 시도하면 서버가 실제 날짜로 재검증하고 **보류**했습니다.
3. 실제 적용 확인·예정일 변경·재검토·명시 재승인 후 **60개**를 기록했습니다.
4. 최종 수량은 **유효 출고100 / 취소0 / 잔량0**입니다. 첫 전표의 당시 r8 승인 근거·ID는 그대로였습니다.

첫 전표 `477f7ad0-506b-4c8f-961f-ee100f912390`, 두 번째 `53824d2c-1ff8-4b3b-bbad-fb130cfef44d`입니다. 합성 내부 발효 기준이며 실제 법정 기한 판단이 아닙니다.

## 생성 감사 ZIP

프로젝트 루트 기준 **reports/ivd-partial-shipping/**. 같은 이름의 JSON·Markdown·별도 매니페스트도 있습니다.

| ZIP | 패키지 ID | 바이트 | 동결한 값 |
|---|---|---:|---|
| `hiv-75-target.zip` | d6266c3a-54e9-4a68-a32d-216db709ee4e | 29900 | 출고75·취소25·잔량0, 회수 v1 75 |
| `hiv-corrected-return.zip` | 77f19088-704b-4097-ab5b-77d4a89efff6 | 34753 | 출고70·취소25·잔량5·반품5, 회수 v1/v2 |
| `covid-remaining-hold.zip` | 2a1244d1-5349-4ad3-b217-475638e6e05f | 27410 | 첫40·잔량60 보류, 첫 전표 승인 근거 |
| `covid-completed.zip` | 49ed7e2f-74c8-4ad3-a87c-0b152c607f67 | 29572 | 40+60=100, 서로 다른 당시 승인 근거 |

## 실제 브라우저 확인

이번에는 in-app browser 접근이 가능해 다음을 직접 확인했습니다 (`browser-checks.json`).

- 요청 상세 **100−70−25=잔량5**, 실제 반품5 별도 표시.
- B 전표 **최초35 / 현재30개 · v2** 표시.
- 요청 상세에서 회수 v2로 이동.
- 회수 화면에 전표별 A40/B30, **v1→v2 B35→30(-5)**, 대상70·실물5·미해결65 표시.
- 회수의 B 전표 링크를 눌러 정정·원본 전표·당시 승인 근거 상세로 이동.

스크린샷: `browser-quantity.jpg`, `browser-recall.jpg`. 화면에서 추가 출고·취소 같은 쓰기 작업은 반복하지 않았으며, 그 변경 동작은 HTTP 데모와 pytest에서 검증했습니다.

## 재실행 명령

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_partial_shipping.py
python scripts/verify_ivd_partial_shipping.py
python scripts/verify_audit_zip.py reports/ivd-partial-shipping/hiv-75-target.zip --manifest reports/ivd-partial-shipping/hiv-75-target-manifest.json
python -m pytest tests -q -p no:cacheprovider
# 프런트 디렉터리에서 빌드 후
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

이 환경은 번들 Python과 기존 `../../work/packages` 의존성을 `PYTHONPATH`로 사용했습니다. 일반 환경은 기존 `requirements.txt`를 설치합니다. 로컬 API8000·프런트8080을 사용했습니다.

## 미검증·범위 제한

- 이번 0013 PostgreSQL 실서버·Docker 전체 통합은 미검증입니다. 기존 PostgreSQL 복구 지연·Docker 엔진 부재가 있었고 PG 전용4개를 통과로 계산하지 않았습니다. 동시 수량 제한은 실제 SQLite 독립 연결에서 확인했습니다.
- 실제 물류·기관 제출·전자서명·계정별 권한 분리는 미검증이며 기존 명시적 담당자 입력을 재사용했습니다. AI 호출 없이 실행했습니다.
- 실제 날짜가 승인 기준일과 다르면 조건이 같아도 예정일 확인·명시 재승인을 요구하는 보수적 내부 절차입니다. 자동 과거 승인이나 자동 회수 생성은 없습니다.
- 연결된 실물 반품이 있는 입고를 정정하려면 별도의 대사 검토가 필요합니다. 현재 API는 그 입고의 무검토 정정을 막습니다. 취소 원장의 취소 철회는 이번 범위가 아닙니다.
- 여러 부분 전표 또는 신규 취소·정정·반품 이력이 있는 DB를 0012로 자동 축소하지 않습니다. 이력을 지워 다운그레이드하지 않도록 차단합니다.
- ZIP의 문서·증빙은 기존 합성 본문/메타데이터입니다. 원본 시험 바이너리·실제 규제 적합성을 새로 검증하지 않았습니다.

## 2026-11-26 재검증

사용자 재검증 요청으로 전체 pytest를 다시 실행해 **131 passed, 4 skipped, 63 warnings in 102.94s**를 확인했습니다 (`reverification-tests.txt`). DB는 **0013 head**, 감사 ZIP 4개는 저장본과 일치하고 SHA-256 CLI 0입니다. TypeScript 및 Vite 최종 빌드는 **39 모듈 / 2.31초**로 통과했습니다.

브라우저에서 수량 대사·회수 v2 연결·B35→30 표시와 콘솔 오류 없음도 재확인했습니다. 현재 보류와 과거 통과 판정이 함께 표시돼 혼동할 수 있는 부분에 ‘이전 저장 판정이며 잔량 출고 전 재검증·재승인이 필요’ 안내를 추가하고, 새 빌드를 다시 불러와 안내 표시를 확인했습니다. PostgreSQL 전용 4개와 Docker 통합은 이번에도 검증하지 않았습니다.
