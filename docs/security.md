# 의료기기 PMS·RA / IVD 보안 통제

가상 제품 · 검토용 예시. 실제 환자·고객 자료를 사용하지 않는다. 이 구현은 **로컬 포트폴리오 검증용**이다. 실제 인증 공급자, MFA, 운영 환경 배포를 검증한 결과가 아니다. `APP_ENV=production`에서는 로컬 인증을 거부한다.

## 기존 구현 확인과 적용 지점

기존 저장소에는 환경변수 `IVD_QA_TOKENS`를 비교하는 처분·부분 해제 승인만 있었고 공통 사용자 인증, 제품·시장 할당, 파일 검사·비공개 파일 저장 기능은 없었다. 문서·증빙은 주로 합성 메타데이터이며 기존 감사 ZIP은 저장된 JSON을 사본으로 생성한다. 실제 원본 첨부가 있다는 가정을 하지 않았다.

기존 `ivd.get`, 변경 영향 검토의 token/guard/Product 잠금, 로트·시장 및 물리 재고 잠금, 부분 출고 잔량, 멱등 키, 동결된 `AuditPackage`, `audit_zip.bundle/verify`를 재사용한다. `/ivd`의 기존 모든 라우트를 공통 보안 경계로 감싸고 ORM 조회와 개별 원본 로딩에도 범위를 검사한다. 기존 도메인 테스트의 인증 없는 경로는 `APP_ENV=test + SECURITY_MODE=legacy`에 한정한다. 보안 통합 테스트는 `enforce`로 다시 실행한다.

## 권한표

|역할|허용 행위|허용하지 않는 행위|
|---|---|---|
|작성자 `author`|할당 범위 조회, 변경·보류 등 요청, 수동 검토 기록, AI 초안 요청, 첨부 등록|QA 확정·해제·출고 승인|
|QA 검토자 `qa`|할당 범위 검토, 변경 확정·격리 해제·출고 승인, 감사 패키지 동결|본인이 요청한 건 승인|
|감사 조회자 `auditor`|할당 범위 조회, 기존 보고서·ZIP 다운로드|업무 기록 변경·승인|
|관리자 `admin`|계정 역할·제품/시장 할당 변경, 할당 범위 자료·감사 이벤트 조회, 내부 규칙 관리|업무 승인 권한 자동 획득, 관리자 단독 일반 업무 작성|

역할은 기능을, `grants=[{product_id,market}]`는 자료 범위를 결정한다. `admin`에도 동일한 자료 범위를 적용한다. 두 역할을 명시적으로 부여할 수 있지만, 자기 승인은 계속 거부한다. 신규 요청자의 식별자는 서버 계정에서 채우고 클라이언트의 reviewer/requester를 신뢰하지 않는다. 기존 인증 없는 기록은 요청자를 추측해 소유권을 부여하지 않으며, 소유권이 확인되지 않은 승인 요청은 409로 제한한다.

문서·증빙 모델에 시장 필드가 없는 공통 자료는 제품 공통 카탈로그다. 시장별 패키지·검토·배포·적용·내보내기는 연결된 시장까지 검사한다. 시장이 섞인 하나의 기록은 일부를 추측해서 공개하기보다 전체 접근을 제한할 수 있다. 권한 없는 제품·시장 자료는 404, 목록에서는 제외한다. 제품·시장 할당은 와일드카드가 아닌 명시적인 쌍이다.

## 데이터 구조

```mermaid
erDiagram
  SECURITY_ACCOUNTS ||--o{ SECURITY_AI_JOBS : requests
  IVD_IMPACT_REVIEWS ||--o{ SECURITY_AI_JOBS : scoped_source
  IVD_CHANGES ||--o{ IVD_IMPACT_REVIEWS : existing
  IVD_IMPACT_REVIEWS ||--o| IVD_IMPACT_REVIEW_FINALS : freezes
  IVD_PRODUCTS ||--o{ SECURITY_ATTACHMENTS : private_files
  SECURITY_ACCOUNTS ||--o{ SECURITY_OWNERSHIP : creates
  SECURITY_ACCOUNTS ||--o{ SECURITY_EVENTS : actor_id_snapshot
  IVD_AUDIT_CASES ||--o{ IVD_AUDIT_PACKAGES : frozen_versions
  IVD_LOTS ||--o{ IVD_SHIPPING_REQUESTS : existing
  IVD_SHIPPING_REQUESTS ||--o{ IVD_SHIPMENTS : partial_shipping
```

`security_accounts`에는 토큰 원문 대신 SHA-256, 역할, 할당 범위, 활성 상태를 저장한다. `security_ownership.target`은 기존 모델의 여러 종류 ID를 가리키는 논리 참조다. `security_events`에는 사용자·UTC 시각·행위·대상·개정본·결과·요청 추적 ID만 기록하며 원문·토큰은 넣지 않는다. 도메인 쓰기와 해당 감사 이벤트는 SQLAlchemy `before_flush`를 통해 같은 트랜잭션에서 저장한다. 일반 API에 이벤트 수정·삭제 기능이 없고, ORM 수정/삭제 거부와 마이그레이션의 SQLite/PostgreSQL 트리거로 보호한다. 데이터가 있는 보안 테이블의 파괴적 다운그레이드도 거부한다. DB 소유자에 대한 변조 방지나 외부 WORM 보관을 의미하지 않는다.

## 보안 요구사항과 근거 테스트

|ID|서버 통제|근거 테스트 (`tests/test_security.py`)|
|---|---|---|
|SEC-01|인증 없으면 401, 목록/상세/검색/보고서의 범위 검사|`test_default_auth_and_product_market_lists`, `test_scope_pair_and_foreign_reference_blocked`|
|SEC-02|QA 역할·소유권 검사, 요청자 자기 승인 거부, 관리자 단독 승인 거부|`test_manual_qa_separation_admin_not_approver_and_frozen_export`|
|SEC-03|AI 작업 실행 전 계정과 범위 재조회, 저장 직전 재확인, 철회 결과 차단|`test_pending_attachment_revoked_job_and_scope`, `test_revoked_during_ai_call_saves_no_result`|
|SEC-04|Pydantic 스키마와 현재 검토의 문서/근거 허용 목록 검사|기존 `test_ivd_impact_reviews.py`의 부분 검증·외부 근거 테스트 + SEC-01|
|SEC-05|형식·5MB 크기 제한, 검사 불명/실패 첨부 다운로드 거부|`test_pending_attachment_revoked_job_and_scope`|
|SEC-06|ZIP 다운로드 시 다시 인증·범위 확인, 기존 매니페스트와 별도 기준 해시 검증|`test_zip_download_scope_and_integrity`, 기존 `test_ivd_audit.py`|
|SEC-07|감사 이벤트 수정/삭제 금지, 권한 변경 기록|`test_audit_append_only`, `test_security_migration_guards_audit_rows_and_preserves_data`, `test_admin_permissions_change_audited_and_no_body_actor_trust`|
|SEC-08|별도 DB 복원 후 문서 개정·감사 참조·테이블 내용 일치|`test_backup_restore_preserves_document_revision_and_audit`|
|SEC-09|동시 확정 멱등성·근거 개정 충돌·이전 확정 보존|`test_enforced_concurrent_confirm_and_revision`, 기존 동시 개정 테스트|
|SEC-10|운영 인증 공급자 미설정이면 fail closed|`test_production_fails_closed_without_identity_provider`|

## API와 AI 보호

기존 `/ivd/...` API는 `Authorization: Bearer <local token>`을 요구한다. UI 로그인은 토큰을 브라우저 메모리에만 보관하고, API 및 다운로드에 같은 헤더를 사용한다. 새로고침하면 다시 접속한다. 로그인 실패와 자료 열람·다운로드, AI 작업, 승인 시도·결과, 업무 변경을 기록한다. 정상 응답의 `X-Request-ID`로 이벤트를 연결할 수 있다.

- `GET /security/me`: 로컬 계정·역할·제품/시장 할당 확인.
- `PUT /security/accounts/{id}`: 관리자만 `roles`, `grants`, `active` 변경. 감사 이벤트와 함께 커밋.
- `GET /security/events`: 관리자용 감사 조회. 관련 원본의 자료 범위도 검사.
- `POST /security/attachments?product_id=...&market=EU`: PDF/UTF-8 텍스트, 최대 5MB. 파일명은 저장·노출하지 않고 UUID 경로에 저장.
- `GET /security/attachments/{id}`: 인증·범위·clean 상태·SHA-256 일치가 모두 필요.
- `POST /security/impact-jobs` `{ "review_id": "..." }`: 검토에 연결된 로컬 대기 작업 생성.
- `GET /security/impact-jobs/{id}`: 요청자와 현재 범위 재검사. 권한 철회 후 결과 조회 불가.
- `python -m backend.security_worker JOB_ID`: 로컬 작업 실행. 서버 DB에서 요청자와 검토를 다시 읽으며 클라이언트가 사용자/자료를 워커에 전달하지 않는다. 같은 작업은 queued→running 상태 변경을 한 번만 수행한다. 이 작업함의 자동 Redis 디스패처는 이번에 구성하지 않았다. 기존 평가용 RQ 흐름은 유지한다.

AI에는 현재 검토의 선택 문서와 허용 근거만 전달한다. 구조화 초안의 외부 호출은 `EXTERNAL_AI_APPROVED=true`와 기존 HF 모델·토큰이 함께 있어야 동작한다. 내용·요약 발췌는 800자 이내로 제한한다. 다른 기존 IVD 외부 AI 경로에도 서버의 명시적 활성화 검사를 넣었다. 첨부는 AI 입력 경로에 자동으로 포함하지 않는다. 시스템 프롬프트는 원문을 신뢰하지 않는 자료로 규정하고 도구를 제공하지 않는다. AI는 승인·범위·문서 후보를 변경하지 못한다. 오류 응답에서는 검증을 통과한 초안만 저장하고 원래 잘못된 초안 본문은 보관하지 않는다. 인용 ID가 유효해도 문장의 의미 정확성은 별도 검토 대상이다.

검사 서비스가 없으면 첨부는 `pending`이다. 선택적으로 `CLAMD_HOST`, `CLAMD_PORT`의 ClamAV INSTREAM을 사용할 수 있고 OK 응답만 clean으로 취급한다. 감염은 rejected, 연결 실패·불명 응답은 pending이다. 실제 ClamAV 연동은 검증하지 않았다. 저장 경로는 웹 정적 디렉터리와 분리해야 하며 OS ACL·암호화는 별도 운영 설정이다.

요청 제한은 로컬 단일 프로세스 기준: 일반 IVD 요청 사용자별 120회/분, 내보내기 10회/분, 첨부 10회/분, 로그인 10회/분이다. 분산 레이트 리미터·TLS·WAF를 검증한 결과가 아니다.

## 실행과 마이그레이션

저장소 루트에서 기존 Python 의존성을 설치한 후 실행한다.

```powershell
$env:APP_ENV='local'
$env:SECURITY_MODE='enforce'
$env:EXTERNAL_AI_APPROVED='false'
python -m alembic upgrade head
python scripts/bootstrap_security.py --synthetic-local
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널: frontend에서 npm run dev (기존 실행 방식)
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_security.py
```

부트스트랩은 `local-security.tokens.json`에 무작위 합성 토큰을 한 번 저장한다. 이 파일과 DB·비공개 스토리지는 gitignore 대상이다. 토큰을 명령행 인자·로그·스크린샷에 넣지 않는다. 실제 인증 공급자가 없으므로 로컬 인증은 local/test에만 허용하며 production에서는 503이다. MFA·재인증 완료 여부를 클라이언트 헤더로 가장하는 기능은 만들지 않았다.

## ZIP 기준 해시와 복구

```powershell
python scripts/verify_audit_zip.py reports/security/demo-XXXX/audit.zip --manifest reports/security/demo-XXXX/trusted-manifest.json
# ZIP을 확정할 때 별도 신뢰 위치에 보관한 해시 파일 사용
python scripts/verify_audit_zip.py reports/security/demo-XXXX/audit.zip --sha256-file D:/trusted/audit.sha256
python scripts/verify_security_restore.py SOURCE.db BACKUP.db RESTORED.db --output restore-result.json
```

매니페스트 또는 ZIP 기준 해시는 ZIP과 함께 덮어쓸 수 없는 별도 위치에 보관한다. ZIP 내부의 해시만으로 생성자 진위를 인증할 수 없다. 복구 스크립트는 서로 다른 경로만 허용하고 기존 대상 DB 덮어쓰기를 거부한다. SQLite backup API로 복사·복원하고 integrity_check, foreign_key_check, 전체 테이블의 정렬된 행 해시·건수, 문서 개정본과 감사 이벤트의 연결을 검사한다. 운영 PostgreSQL 백업 복원이나 암호화 키 복원은 별도 검증 대상이다.

## 3분 데모

1. `python scripts/demo_security.py`로 고유한 별도 SQLite DB를 생성·마이그레이션한다. 합성 자료 준비에만 테스트 경로를 쓰고, 업무 흐름에서는 enforce로 전환한다.
2. 작성자의 사용설명서 변경 요청과 영향 검토를 생성한다. 서버가 연결된 배포·로트 적용을 찾고, 모의 AI의 잘못된 근거 1건을 거부한다.
3. 작성자가 원문을 확인해 항목 결정을 저장한다. 별도 `synthetic-qa` 계정으로 확정하고 확정된 보고서의 reviewer가 서버 계정과 일치하는지 검사한다.
4. 별도 감사자가 동결 ZIP을 다운로드하고 매니페스트를 검사한다. 보안 통합 테스트에서 다른 시장·익명 다운로드 및 자기 승인을 거부한 결과를 확인한다.
5. 별도 DB에 백업을 복원하고 `reports/security/latest.json`의 matches=true, 문서 감사 링크 true, 외래키 오류 없음과 생성한 ZIP을 확인한다.

기존의 격리·해제·출고 API는 공통 역할 검사와 원본 접근 검사를 거친 뒤 기존 재고·문서 검증을 수행한다. 출고 재고 또는 회수 수량을 보안 모듈이 새로 계산하거나 과거 이력을 수정하지 않는다. UI 빌드와 로컬 HTTP 인증은 검증했지만 새 로그인 UI의 브라우저 자동 조작은 수행하지 않았다.
