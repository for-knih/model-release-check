# IVD 감사 증빙 패키지 검증 결과

검증일: 2026-11-25 (Asia/Seoul). **가상 제품 · 검토용 예시**. 구현·마이그레이션·HTTP 시연·파일 검사를 로컬에서 실행했습니다. 원격 푸시·기관 제출·외부 배포는 하지 않았습니다.

## 변경 파일

- `backend/ivd_audit.py`: 범위 검증, 사건 타임라인, 자료 상태, 질문/답변, 기존 보완 요청 연결, 동결·비교·ZIP 다운로드·저장본 대조 API
- `backend/ivd_audit_models.py`: 감사 범위·추가 이력·불변 패키지 모델
- `backend/audit_zip.py`: 결정적으로 생성하는 ZIP·매니페스트·파일별 검증
- `backend/main.py`: 감사 라우터 등록
- `migrations/versions/0010_ivd_audit.py`, `migrations/env.py`: 신규 3개 테이블 마이그레이션
- `frontend/src/AuditWorkspace.tsx`, `main.tsx`, `PMSWorkspace.tsx`: 한국어 추적 화면, 동결본 조회·비교·ZIP 파일 검사, 불만 상세 진입 링크
- `scripts/demo_ivd_audit.py`, `verify_ivd_audit.py`, `verify_audit_zip.py`: 기존 자료 재사용 데모, 저장본 대조 및 변조 파일 검사, 독립 ZIP CLI
- `tests/test_ivd_audit.py`, `tests/test_migrations.py`, `tests/test_platform.py`, `tests/test_postgres_integration.py`: 기능·마이그레이션·테스트 세션 연결·현재 head 기대값
- `README.md`, `docs/ivd-audit.md`: 요구사항 표·ERD·API·실행·검사·3분 데모

이전 회수·추세·시장별 보고 개발 파일도 미커밋 상태로 함께 존재합니다. 이번 작업은 해당 기능을 삭제하거나 다시 작성하지 않고 재사용했습니다.

## 실제 검증 결과

- 최종 전체 회귀: **108 passed, 4 skipped, 63 warnings in 35.04s**, 종료 코드 0 (`test-results.txt`). 제외된 4개는 PostgreSQL 전용입니다. 경고는 기존 SQLAlchemy·Starlette 등의 사용 방식이며 실패가 아닙니다.
- 감사+마이그레이션 집중 검증: **15개 통과**. 완료된 원본 패키지의 편집 보호를 재사용한 추가 조건도 감사 테스트 6개에서 통과했습니다.
- `python -m alembic current`: **0010 (head)**. SQLite 기존 데이터에 마이그레이션을 적용했고, 0009 보고 근거 데이터 보존 업·다운그레이드를 테스트했습니다.
- TypeScript `--noEmit` 성공. Vite **37 모듈, 1.42초**, 종료 코드 0 (`frontend-build.txt`).
- 실제 로컬 FastAPI HTTP 데모 성공. 프런트 `/ ?audit=1`에 해당하는 페이지 HTTP 200과 빌드 자산 참조를 확인했습니다.
- 정상 ZIP 5개 모두 별도 manifest로 CLI 검사 **종료 코드 0**, 다시 다운로드한 저장 동결본 ZIP과 바이트 단위 일치.
- `summary.md`를 제거한 ZIP: 파일별 **missing**, CLI **1**.
- `trace.json`을 변경한 ZIP: 파일별 **changed**, CLI **1**.
- 보완 처리 전 동결 ZIP을 보완 종결 뒤 다시 내려받아도 동일했습니다. 동일 확정 요청 재전송은 같은 패키지 ID입니다. 같은 키·다른 본문은 409 테스트 통과.
- 다른 제품 로트, 같은 제품의 다른 시장 증빙 인용, 다른 시장 보완 패키지, 범위 밖 기록 인용 거부 테스트 통과.

`artifact-checks.json`, `zip-verification.json`, `tampered-missing-check.json`, `tampered-changed-check.json`에 파일별 결과가 있습니다. `tampered-*.zip`은 의도적으로 손상시킨 검증용 파일이며 전달용 정상 패키지가 아닙니다.

## 시연에서 확인한 값

| 정상 ZIP | 감사 패키지 | 파일 수 | 타임라인 | 미해결 |
|---|---|---:|---:|---:|
| `hiv-eu-audit.zip` | d4c8946d-43ee-437f-a086-0b4d59920d0d · v1 | 19 | 72 | 0 |
| `covid-before.zip` | 1a8a138b-3cf4-4b61-a414-ee94feddd703 · v1 | 16 | 65 | 2 |
| `covid-after.zip` | 4921021a-7ca5-476a-ac9e-89e6d1324aa9 · v2 | 16 | 68 | 0 |
| `covid-kr.zip` | dd759336-41db-43f4-9428-8c51b1694593 · v1 | 15 | 47 | 0 |
| `covid-eu.zip` | c8dec5e8-44d9-4400-aeae-9a22415a28b6 · v1 | 4 | 8 | 5 |

HIV 기존 불만 `4955534e-1304-4cb3-a86a-9eaacc50122e`에서 당시 로트 문서 패키지 `e0ae977c-f50b-4f36-a2d3-015305abac5f`, CAPA `f1419163-0bbe-433a-bd4c-f00b6f2d15f1`, 변경 요청 `1dc9fd38-0517-435a-9335-cf55b3a6d1e0`, 최종 개정 패키지 `a3906c34-f197-4f86-ad9e-eaf3a9f61e69`를 역추적했습니다. ‘이 로트의 설명서 개정본’ 질문에 해당 로트·문서·CAPA·최종 패키지 기록을 인용해 검토 답변을 저장했습니다.

COVID 기존 사건의 국내는 가상 보고 필요, EU는 가상 보고 불필요로 각각 기록했습니다. 두 시장 합산 범위에서는 보완 요청 1건+미답변 질문 1건이 해결돼 **2→0**입니다. 보완 전후 `covid-diff.json`에 기존 보완 상태 변경, 새 검토 이벤트, 답변 추가를 보존했습니다. 새 증빙 ID는 `demo.json`에 있습니다.

COVID EU 단독 범위의 **5개 미해결**은 오류를 숨긴 것이 아닙니다. 원본 사건은 국내 로트·문서에 연결되어 있어 EU 단독 증빙으로 로트·문서·CAPA·효과성·회수를 자동 전용하지 않았습니다. EU에는 사건 식별과 EU 보고 검토를 내보내고 나머지는 미연결로 표시합니다. 기존 제출본이 없는 시장에는 제출을 새로 만들어 완료라고 표시하지 않습니다. 같은 사건의 기존 제출본이 연결되면 `internal_report` 노드에 당시 결정·기한·수동 제출 이력이 포함됩니다.

## 실행 명령

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_audit.py
python scripts/verify_ivd_audit.py
python scripts/verify_audit_zip.py reports/ivd-audit/covid-after.zip --manifest reports/ivd-audit/covid-after-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

이 Windows 환경은 번들 Python과 `PYTHONPATH=../../work/packages`의 기존 의존성을 사용했습니다. 일반 설치 환경은 프로젝트 `requirements.txt`를 설치합니다. API는 127.0.0.1:8000, 프런트는 127.0.0.1:8080에서 제공했습니다.

## 미검증·제약

- 이번 채팅에서 로컬 브라우저 접근 도구가 unavailable로 반환돼 실제 화면 조작·ZIP 업로드 UI의 시각 검증은 하지 못했습니다. 화면 코드는 TypeScript/Vite 빌드와 HTTP 제공을 확인했고 동일 파일 검사 API는 테스트와 HTTP 데모에서 확인했습니다.
- 이번 0010의 PostgreSQL 실서버·Docker Compose 전체 실행은 미검증입니다. 이전 단계의 네이티브 PostgreSQL은 복구 지연이 있었고 Docker 엔진은 없습니다. 4개 PG 전용 테스트를 통과로 계산하지 않았습니다.
- 기존 저장 자료는 합성 문서 본문·증빙 메타데이터입니다. 시험 원본 바이너리는 없어 `unavailable.json`에 미제공 이유를 남깁니다. 원본 자료 적합성, 실제 규제 판단, 서명·공인 타임스탬프는 검증하지 않았습니다.
- SHA-256 일치는 파일 변경 감지이며 서명/진위 인증이 아닙니다. 별도 manifest 보관 또는 서버 저장 동결본 대조가 필요합니다.
- 이번 기능에서 외부 AI는 사용하지 않았습니다. API 키 없이 전체 흐름을 실행했습니다. 인증·권한별 사용자 계정 대신 기존과 같은 명시적 검토자 입력을 재사용한 포트폴리오 데모입니다.
