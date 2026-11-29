# 의료기기 PMS·RA / IVD 보안 강화 완료 보고

가상 제품 · 검토용 예시. 검증일: 2026-11-27 (Asia/Seoul). 외부 AI 호출·기관 제출·원격 푸시·배포 없음.

## 적용한 통제

- `/ivd`의 기존 목록·상세·검색·내보내기·ZIP·AI 결과에 공통 Bearer 인증과 역할·제품/시장 쌍 검사를 적용했다. ORM 조회와 `ivd.get`에서도 범위를 확인한다. 허용되지 않은 자료는 404 또는 목록 제외이며, 혼합 범위 기록은 보수적으로 접근을 거부한다.
- 작성자·QA·감사자·관리자 역할을 구분하고, 변경 확정·해제·출고 승인·감사 동결에는 QA를 요구한다. 관리자는 자동 QA가 아니다. 신규 원본의 요청자를 서버 계정으로 기록하고 자기 승인을 거부한다. 승인 트랜잭션의 flush에서도 활성 계정·현재 범위·QA·소유권을 다시 확인한다.
- 기존 문서/증빙 token, Product 및 재고 잠금, 멱등 제약을 유지했다. 보안 적용 상태에서 동시 확정이 하나의 최종 기록을 재사용하고 근거 개정 후 새 확정이 충돌하는지 검사했다.
- AI는 현재 선택 문서와 허용 근거를 사용한다. 외부 IVD AI는 서버가 승인한 설정에서만 켜지고, 구조화 초안에는 제한된 발췌만 전송한다. 실제 도구를 제공하지 않고 입력 내 지시는 데이터로 처리한다. ID 검증과 의미 적합성은 별개다. 권한을 철회하면 대기 작업을 취소하고, 호출 중 철회되면 결과를 저장하지 않는다.
- PDF·UTF-8 text 5MB 제한과 비공개 UUID 저장 경로를 추가했다. 검사 결과가 없거나 실패하면 pending/rejected이고 다운로드를 막는다. 선택 ClamAV INSTREAM 어댑터를 추가했지만 실제 서비스 호출은 검증하지 않았다. 첨부는 AI 입력에 자동 포함되지 않는다.
- 로그인 실패·권한 변경·열람·다운로드·AI·승인·ZIP 이벤트를 기록한다. 업무 쓰기와 해당 감사 이벤트는 같은 트랜잭션이다. 감사 이벤트 ORM 수정/삭제와 DB 트리거 우회를 통한 일반 SQL 수정/삭제를 거부한다. DB 소유자의 권한을 제한하는 외부 WORM 솔루션은 아니다.
- ZIP은 다운로드 시 다시 범위를 확인하고 기존 동결 개정본과 파일 매니페스트를 사용한다. 별도 신뢰 매니페스트 외에 `--sha256-file`로 ZIP 자체의 별도 기준 해시도 비교한다.

## 직접 변경한 파일

신규:
- `backend/security.py`: 계정·할당·소유권·감사·파일·AI 작업 모델, 공통 API/ORM 통제와 API.
- `backend/security_worker.py`: 저장된 요청자와 검토를 재조회하는 로컬 작업 실행 진입점.
- `migrations/versions/0018_security.py`: 5개 보안 테이블과 감사 불변 트리거. 기존 업무 테이블/이력은 유지.
- `frontend/src/SecurityGate.tsx`: 메모리 기반 로컬 인증 화면과 인증된 다운로드.
- `scripts/bootstrap_security.py`, `scripts/demo_security.py`, `scripts/verify_security_restore.py`.
- `tests/test_security.py`, `tests/conftest.py`, `docs/security.md`.

수정:
- `backend/main.py`: 공통 통제 설치와 보안 라우터 등록.
- `backend/ivd.py`: 원본 로딩 범위 검사, 외부 AI 명시적 활성화.
- `backend/ivd_changes.py`: 기존 IVD AI 외부 전송 설정 검사.
- `backend/ivd_dispositions.py`: 기존 QA dependency에서 인증된 서버 계정 사용.
- `backend/ivd_impact_reviews.py`: AI 실행/저장 전 재인가, 발췌 제한, 유효 항목만 저장.
- `frontend/src/main.tsx`, `migrations/env.py`, `scripts/verify_audit_zip.py`.
- `tests/test_platform.py`, `tests/test_postgres_integration.py`: 테스트 Session/신규 migration head 및 명시적 레거시 도메인 테스트 환경.
- `.env.example`, `.gitignore`, `README.md`.

앞 단계의 미커밋 파일은 그대로 보존했다. 전체 git diff에 보이는 다른 IVD 기능 전체를 이번에 새로 작성했다는 의미는 아니다.

## 실제 검증 결과

- 전체 pytest: **185 passed, 4 skipped**. 최종 로그: `../security-regression.txt`.
- 보안 통합 테스트: **12 passed**. 로그: `../security-targeted.txt`. 제품/시장 분리, 자기 승인, 관리자 권한, 권한 철회, 첨부, ZIP 권한, 불변 감사, 백업, 동시 확정, 근거 개정, 운영 인증 미설정을 확인했다.
- 기존 동시 재고·출고·해제·증빙 개정 테스트도 전체 회귀에 포함한다. 기존 도메인 테스트는 명시적인 test-only legacy 모드이며, 이를 인증 검증 결과로 계산하지 않는다. 보안 테스트는 enforce 모드다.
- TypeScript 검사 성공, Vite **44 modules**, **1.77초** 빌드 성공.
- 실제 로컬 DB를 Alembic **0018**로 갱신했고 신규 계정은 무작위 합성 토큰의 해시로 저장했다.
- 실제 HTTP: 익명 `/ivd/products` **401**. 작성자·QA·감사자·관리자 합성 계정 각각 인증 및 할당 제품 조회 **200**. 결과 `live-http.json`.
- TestClient의 실제 ASGI API 데모: 설명서 변경 → 영향 후보 → 모의 AI 잘못된 근거 **1건** 거부 → 수동 대조 → 별도 `synthetic-qa` 확정 → 감사자 ZIP 다운로드. 결과 `latest.json`.
- 데모 ZIP의 별도 매니페스트와 기준 해시 검사 **exit 0**. summary.md가 바뀐 ZIP 검사 **exit 1**, 파일별 변경 및 ZIP 기준 해시 불일치 확인.
- 백업을 다른 SQLite 파일로 복원해 **105개 테이블**의 행 해시·건수 일치, 문서 **12개**, 감사 이벤트 **34개**, 문서 개정본↔감사 연결 **true**, integrity_check **ok**, 외래키 오류 **0**을 확인했다. 기존 DB를 복원 대상으로 덮어쓰지 않았다.
- 기존 경고는 Starlette/anyio의 deprecated API 사용 경고이며 테스트 실패가 아니다.

## 산출물

이번 재현 가능한 합성 데모 경로: `reports/security/demo-574d5bda/`

- `audit.zip`: 동결 증빙 패키지.
- `trusted-manifest.json`, `trusted-archive.sha256`: 검증 기준 예시. 운영에서는 ZIP과 다른 신뢰 위치에 보관해야 한다.
- `zip-verification.json`, `tampered-verification.json`: 정상/변조 확인 결과.
- `review.json`: 별도 QA가 확정한 검토 보고서.
- `demo.json`: 실행 ID, 실제 결과와 백업 복원 inventory.
- `source.db`, `backup.db`, `restored.db`: 서로 다른 합성 DB. gitignore 대상.

원문 토큰 파일 `local-security.tokens.json`은 gitignore 대상이고 보고서·ZIP·로그에 토큰 원문을 넣지 않았다. 비공개 저장 파일도 gitignore 대상이다.

## 재실행

```powershell
python -m alembic upgrade head
python scripts/bootstrap_security.py --synthetic-local
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_security.py
python scripts/verify_audit_zip.py reports/security/demo-574d5bda/audit.zip --manifest reports/security/demo-574d5bda/trusted-manifest.json --sha256-file reports/security/demo-574d5bda/trusted-archive.sha256
python scripts/verify_security_restore.py SOURCE.db NEW-BACKUP.db NEW-RESTORED.db --output restore-result.json
```

기존 합성 계정이 있으면 부트스트랩은 덮어쓰지 않는다. Python 의존성은 기존 requirements를 사용하며 이 환경에서는 번들 Python과 `work/packages`의 PYTHONPATH를 사용했다.

## 미검증·제한 사항

1. 실제 인증 공급자가 없어 **MFA·재인증·SSO 연동은 미구현/미검증**이다. 로컬 합성 계정은 local/test 전용이며 production 환경에서는 503으로 거부한다. 운영 보안 완료를 뜻하지 않는다.
2. PostgreSQL 전용 통합 테스트 **4개는 건너뜀**. SQLite의 실제 동시 트랜잭션은 검사했지만 PostgreSQL 감사 트리거·잠금 및 pg_dump 복원은 이번 환경에서 실행하지 않았다.
3. 실제 ClamAV·파일 원본 백업·OS ACL·스토리지 암호화·TLS·외부 WORM 감사 보관은 검증하지 않았다. 첨부는 검사 서비스가 없을 때 안전하게 pending으로 남는다. 기존 합성 증빙 메타데이터가 실제 원문 파일이라는 보장은 하지 않는다.
4. 실제 HF 호출은 **0회**. 모의 응답/가짜 공급자만 사용했다. 의미적 근거 적합성이나 프롬프트 공격 완전 차단의 정확도를 측정한 결과가 아니다.
5. 요청 제한은 프로세스 메모리 기반이며 분산 Redis 제한이 아니다. 새 AI 작업함은 명시적인 로컬 worker 실행 방식이며 자동 RQ 디스패처는 구성하지 않았다. 기존 모델 평가용 RQ는 유지한다.
6. 프런트엔드는 타입 검사·빌드와 HTTP를 확인했으며 새 로그인 화면을 브라우저로 자동 조작하지 않았다.
7. 공통 의료기기 자료 통제의 대상은 `/ivd`와 새 `/security`이다. 기존 별도 쇼핑몰 모델 평가 데모(`/datasets`, `/runs` 등)는 이 제품·시장 보안 모델에 연결하지 않았다.
8. 문서·증빙의 시장 없는 공통 카탈로그는 제품 범위로 재사용한다. 시장별 기록은 연결된 시장까지 검사한다. 여러 시장이 섞인 기록의 부분 공개는 보수적으로 제한한다.

권한표·SEC-01~10 테스트 매핑·ERD·API와 3분 데모는 `docs/security.md` 및 README에 정리했다.

