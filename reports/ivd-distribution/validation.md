# IVD 승인 문서 배포·로트 적용 검증 기록

2026-11-25 (Asia/Seoul). **가상 제품 · 검토용 예시**. 구현과 검증은 로컬에서 진행했으며 기관 제출·원격 푸시·외부 배포를 하지 않았습니다.

## 변경 파일

- `backend/ivd_distribution.py`: 승인 문서·범위 검증, 배포 계획/새 버전, 부서 확인·상태, 충돌 제한, 실제 적용·선형 정정·불일치 검토, 문서/로트 상세 API
- `backend/ivd_distribution_models.py`: 배포 계획·확인·적용 개정본·검토 이벤트 4개 모델
- `backend/ivd_audit.py`: 선택된 시장·로트의 배포/확인/실제 적용/불일치 검토 노드와 미해결 항목을 기존 감사 동결에 연결
- `backend/main.py`, `migrations/env.py`, `migrations/versions/0011_ivd_document_distribution.py`: 라우터·메타데이터·마이그레이션
- `frontend/src/DistributionWorkspace.tsx`: 한국어 문서·계획·부서·로트·실제/정정·CAPA 연결 화면
- `frontend/src/main.tsx`, `IVDWorkspace.tsx`, `PMSWorkspace.tsx`, `AuditWorkspace.tsx`: 화면 경로와 상세 이동, 감사 노드 한국어 이름
- `scripts/demo_ivd_distribution.py`, `verify_ivd_distribution.py`: HTTP 데모·저장 ZIP/검토 ID/버전 대조
- `tests/test_ivd_distribution.py`, `test_migrations.py`, `test_platform.py`, `test_postgres_integration.py`: 기능 검증, 마이그레이션 보존, 세션 연결, 최신 head 기대값
- `README.md`, `docs/ivd-document-distribution.md`, 이 폴더의 결과·ZIP·매니페스트

이전 작업의 미커밋 IVD 파일도 현재 작업 트리에 있습니다. 이번 작업은 기존 기능과 자료를 재사용했고 원격으로 푸시하지 않았습니다.

## 실제 테스트·실행

- 전체 pytest: **114 passed, 4 skipped, 64 warnings in 53.61s**, 종료 코드 0 (`test-results.txt`). 제외된 4개는 PostgreSQL 전용입니다. 경고는 기존 SQLAlchemy·Starlette 등에서 발생합니다.
- 배포+마이그레이션 집중 테스트 **15개 통과**. 이후 기간 종료 다음날에도 과거 실제 기록을 현재 적용 기준으로 오인하지 않도록 경계 조건을 추가했고, 배포 테스트 **5개 재통과 / 5.54초** (`boundary-tests.txt`).
- SQLite 기존 DB에 마이그레이션 적용: **0011 (head)**. 0010 감사 동결본 보존 업·다운그레이드 테스트 통과.
- TypeScript `--noEmit` 성공. Vite **38 모듈 / 6.41초**, 종료 코드 0 (`frontend-build.txt`).
- 실제 HTTP API에서 `demo_ivd_distribution.py` 성공. 승인·배포·부서 확인·실제 불일치·CAPA 연결·정정·감사 동결을 실행했습니다.
- `verify_ivd_distribution.py`: 정상 ZIP **4개**가 서버 저장 ZIP과 바이트 단위 일치, 별도 저장 manifest로 검사 CLI 모두 **0**. 실제 불일치/정정 버전, 이전 ID, CAPA 연결, 시장 분리 확인 (`artifact-checks.json`).
- 배포 화면 HTML HTTP **200**, 빌드 자산 참조 확인. 브라우저 직접 조작 결과와는 구분합니다.
- 기능 테스트에서 정정 전후 기존 출고·회수 목록이 동일함을 확인했습니다. 불일치 등록은 출고를 갱신하거나 회수를 자동 생성하지 않습니다.

## 시연 값

### HIV

- 기존 불만 `4955534e-1304-4cb3-a86a-9eaacc50122e`, 로트 `4c2c6fb9-91ac-41c4-b9d9-1b03068bfdb2`를 재사용했습니다.
- 배포 계획 `efa1e97b-917d-4c80-b150-503ae77455be` **v1**, 생산·품질 두 부서 확인 후 적용 가능.
- 승인 변경 요청 `1dc9fd38-0517-435a-9335-cf55b3a6d1e0`의 EU 최종 패키지에서 예정 설명서 **r3**, 실제 확인 구개정 설명서 **r2** → **버전 불일치**.
- 기존 CAPA `f1419163-0bbe-433a-bd4c-f00b6f2d15f1`와 변경 요청을 불일치 검토 근거에 연결했습니다.
- 불일치 적용 기록 `7a301c99-43cf-41c0-8329-bf78e9621e78` v1을 보존하고, 합성 확인 자료의 수동 정정은 `42d83fae-1243-478d-948c-dad536d8b26a` **v2 / r3 일치**로 추가했습니다. 실제 포장을 시스템이 자동 교체했다는 의미가 아닙니다.
- 감사 미해결은 **1→0**, 배포 관련 추적 노드는 **11→13**. 이전 ZIP을 다시 내려받아 동일한 바이트임을 확인했습니다.

### COVID-19

동일 실물 로트 번호 **DIST-COVID-39406bb1**에 국내·EU의 독립 로트 원장 행을 사용합니다.

| 시장 | 승인 표시사항 | 발효일 | 11/25 상태 | 발효일 당일 |
|---|---:|---|---|---|
| 국내 | r4 | 2026-11-23 | 적용 미확인 | 적용 미확인 |
| EU | r5 | 2026-11-27 | 미발효 | 적용 미확인 |

- 국내 계획 `d361334b-166b-4673-84d1-5995d4751e04`, 로트 `6bd57568-ad6b-4d38-a451-f7b07a40df2b`
- EU 계획 `50644c9f-951d-45fc-b718-573d77f9a7c1`, 로트 `c47d9ee9-6a14-4145-941e-980ef693eb92`
- 두 시장의 실제 적용은 미확인으로 남기며, 부서 확인만으로 실제 포장 적용을 자동 인정하지 않았습니다.
- 감사의 미해결 5건(KR)/4건(EU)은 이 새 합성 사건에서 CAPA·효과성·회수·보고 검토가 미연결인 항목과 국내 실제 적용 미확인입니다. EU 미발효를 불일치로 표시하지 않았습니다.

## 생성 ZIP 경로

모든 경로는 프로젝트 루트 기준 `reports/ivd-distribution/`입니다.

| ZIP | 동결 패키지 ID | 바이트 |
|---|---|---:|
| `hiv-mismatch.zip` | 9aedf69c-5cef-4164-9c3a-ef98c6075264 | 122305 |
| `hiv-corrected.zip` | 9d4404bc-38a8-462a-b1dd-987563952e68 | 122603 |
| `covid-kr.zip` | 529413ae-fbf1-422a-9ffe-1a207eb99477 | 17011 |
| `covid-eu.zip` | 387a3530-330e-4e0f-9135-4a098253e710 | 17460 |

각 ZIP과 같은 이름의 `.json`, `.md`, `-manifest.json`도 생성했습니다. `demo.json`에는 원본·계획·시장·적용·감사 ID와 실제 버전 차이가, `hiv-diff.json`에는 두 감사 동결본의 차이가 있습니다. 사본은 기존 등록 합성 문서와 증빙 메타데이터이며 원본 시험 바이너리가 없는 항목은 기존 ZIP의 `unavailable.json`에 남깁니다.

## 재실행

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_distribution.py
python scripts/verify_ivd_distribution.py
python scripts/verify_audit_zip.py reports/ivd-distribution/hiv-mismatch.zip --manifest reports/ivd-distribution/hiv-mismatch-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

이 환경은 번들 Python 및 기존 `../../work/packages` 의존성 경로를 사용했습니다. 일반 환경은 `requirements.txt`를 설치합니다. API 127.0.0.1:8000, 기존 정적 프런트 127.0.0.1:8080을 사용했습니다.

## 미검증·제약

- 로컬 브라우저 도구가 이 채팅에서 unavailable로 반환돼 화면 클릭·입력·이동의 시각 검증은 미완료입니다. TypeScript·Vite·HTTP와 대응 API를 검증했습니다.
- 이번 0011 PostgreSQL 실서버·Docker Compose 전체 통합은 미검증입니다. 기존 네이티브 PostgreSQL 복구 지연과 Docker 엔진 부재가 있으며 4개 PG 전용 테스트를 성공으로 계산하지 않았습니다.
- 기존 로트 모델은 시장별 행입니다. 한 ID에 국내·EU 문서 적용을 덮어쓰지 않고 같은 로트 번호의 시장별 ID로 분리했습니다. 로트 범위는 등록 로트 ID 집합이며 미래 미등록 로트를 자동 포함하지 않습니다.
- 문서의 내부 검토 완료는 규제기관 승인이나 실제 배포·물리적 포장 적용의 증명이 아닙니다. 실제 적용은 담당자가 등록한 합성 증빙을 기반으로 시연했습니다.
- 외부 AI, 전자서명/계정 권한 확장, 실제 규제 적합성, 외부 기관 제출은 검증하지 않았습니다. 기존과 같은 명시적 검토자 입력을 재사용합니다. AI 키 없이 모든 데모를 실행했습니다.
