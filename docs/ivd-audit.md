# IVD 감사 증빙 패키지 · 모의 감사

제품·시장(KR/EU)·로트·불만 접수 기간·원본 불만 ID로 감사 범위를 선택합니다. 기존 PMS, 변경관리, 회수, 시장별 보고, 품질 신호의 DB와 직렬화 함수를 재사용합니다. 최신 추적 화면과 검토자가 동결한 패키지를 구분하며, 미해결 항목이 있어도 그 상태를 포함해 동결할 수 있습니다. 완료나 적합성을 자동 선언하지 않습니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| AUD-001 | 불만·로트·문서·CAPA 추적, 세 시각 필드 분리 | `test_complaint_capa_and_distinct_timestamp_fields` |
| AUD-002 | 원본 변경 뒤 이전 동결 JSON·ZIP 불변, 같은 키 재사용·다른 본문 409 | `test_freeze_preserves_old_snapshot_and_idempotency` |
| AUD-003 | 제품·시장·로트 밖 증빙/패키지 연결 거부 | `test_out_of_scope_market_product_lot_and_citation_rejected` |
| AUD-004 | 파일별 누락·변경 및 저장된 매니페스트 대조 | `test_zip_missing_changed_and_saved_manifest_validation` |
| AUD-005 | 감사 질문→기존 보완 요청→답변·재검토·종결→새 동결본 | `test_supplement_history_resolved_in_new_package_only` |
| AUD-006 | 경로 탈출·잘못된 매니페스트 거부, ZIP 추출하지 않음 | `test_zip_rejects_unsafe_and_malformed_manifests` |
| AUD-007 | 0009 기록 보존하며 0010 업·다운그레이드 | `test_audit_migration_preserves_reporting_records` |

테스트는 `tests/test_ivd_audit.py`, 마이그레이션 검증은 `tests/test_migrations.py`에 있습니다. 실제 HTTP 데모는 `scripts/demo_ivd_audit.py`입니다.

## 추적과 자료 상태

타임라인은 원본 ID, 원본 개정본, 담당자, 사유, 증빙 ID를 포함합니다. `occurred_at`은 기존 기록에 있는 사건 접수/발생 기준일, `registered_at`은 시스템 등록 시각, `decided_at`은 검토 기록 시각입니다. 기존 원본에 정확한 발생·등록 시각이 없는 문서/증빙은 `null`로 남기고 UI에 미등록으로 표시합니다. 접수일을 실제 발생 시각이라고 추정하지 않습니다. 세 필드와 원본 검토 이벤트를 함께 제공합니다.

자료 상태는 연결됨·누락·확인 필요·해당 없음입니다. 검토자와 공백이 아닌 판단 사유를 모두 요구하고 변경 이력을 추가 저장합니다. 필요한 범주가 미연결이면 `gap:*` 항목을 생성합니다. 해당 없음 판단도 동결 JSON의 감사 검토 이력에 보존됩니다.

증빙 연결은 서버가 계산한 `kind:원본ID` 목록에서만 허용합니다. 다른 제품, 다른 시장의 독립 패키지, 선택 로트에 연결되지 않은 문서 패키지와 임의 증빙 ID를 인용할 수 없습니다. 제품 공통 증빙은 선택 범위 문서/업무 기록에 실제로 연결된 경우에만 사용할 수 있습니다. 동일 사건의 다른 시장 보고 검토는 명시한 시장에서만 표시합니다. 다른 시장 원본 사건을 참조하는 경우 사건 식별을 보여주되 그 시장의 로트·문서 증빙은 제외합니다. 선택 범위 밖의 전체 품질 신호 집계는 원본 API에서 확인하고 감사 기록에는 연결된 사건 ID와 탐지 요약을 남깁니다.

## 동결·사본·무결성

`AuditPackage.snapshot`에 범위, 사건 ID, 문서/증빙 개정본, 검토 결정, 질문·답변·보완 이력, 열린 항목을 저장합니다. 새 버전은 이전 동결본을 갱신하지 않으며 같은 감사 범위끼리 추가/제거/변경 기록과 미해결 전후를 비교합니다. 감사 건 행 잠금과 `(audit_id, version)`, `(audit_id, request_key)` 유일 제약으로 버전 중복을 방지합니다. 같은 키·본문은 기존 ID를 반환하며 다른 본문은 409입니다. 원본이 바뀌었어도 같은 키 재전송은 이전 확정을 재사용합니다. 최신 정정 반영은 새 키로 요청합니다.

ZIP 내용:

- `summary.md`: 범위, 주요 기록, 열린 보완 건, 감사 답변·후속 담당자
- `trace.json`: 동결된 전체 추적표와 당시 검토 이력
- `copies/document-*.json`: 등록된 합성 문서 본문·ID·개정본·인용 출처 사본
- `copies/evidence-*.json`: 등록 증빙 메타데이터·요약·ID·개정본 사본
- `unavailable.json`: 원본 파일을 제공할 수 없는 증빙 ID와 이유
- `manifest.json`: 경로, 바이트 수, SHA-256, 패키지/버전, 사본 제한

기존 시스템에는 증빙 바이너리가 없으므로 시험 원문을 새로 만들지 않습니다. 메타데이터 사본은 원본 성능 자료라고 표시하지 않습니다. 사용자 입력의 경로나 URL에서 파일을 읽거나 내려받지 않습니다. ZIP 항목은 고정 생성 경로와 ID 해시를 사용하고 해제 없이 검사합니다. 20MiB 압축/해제 크기 제한, 경로 탈출·중복 경로·추가 파일·잘못된 스키마를 검사합니다.

SHA-256은 **패키지 파일 일치 여부**를 확인하며 전자서명·규제 적합성·원본 진위 확인이 아닙니다. manifest 자신은 해시 목록에서 제외합니다. ZIP 내부 manifest만 사용하면 manifest와 모든 파일을 함께 바꾼 공격까지 인증할 수 없으므로, 별도로 보관한 manifest 또는 서버 동결본과 대조합니다. 화면에서 선택한 ZIP은 선택한 동결본의 manifest와 서버에서 비교합니다.

## API

| 경로 | 동작 |
|---|---|
| `POST /ivd/audit-cases` | product_id, markets, lot_ids, incident_id, period_start/end, owner, reviewer로 범위 등록 |
| `GET /ivd/audit-cases` | 감사 범위 목록 |
| `GET /ivd/audit-cases/{id}` | 최신 타임라인·미해결·질문·답변·동결본 목록 |
| `POST /ivd/audit-cases/{id}/assessments` | target_key, state, reason, reviewer로 자료 상태 검토 |
| `POST /ivd/audit-cases/{id}/questions` | text, owner, due_date, reviewer |
| `POST /ivd/audit-cases/{id}/answers` | question_id, text, record_keys, reviewer. 범위 밖 ID 422 |
| `POST /ivd/audit-cases/{id}/supplements` | question_id, package_id, section, reason, owner, due_date, reviewer |
| `POST /ivd/audit-cases/{id}/freeze` | reason, reviewer와 `Idempotency-Key` 헤더로 동결 |
| `GET /ivd/audit-packages/{id}` | 저장된 snapshot 조회 |
| `GET /ivd/audit-packages/{id}/zip` | ZIP 다운로드 |
| `POST /ivd/audit-packages/{id}/check` | multipart `file`을 저장 manifest와 대조 |
| `GET /ivd/audit-packages/{id}/compare/{other_id}` | 같은 감사 범위의 동결 버전 비교 |

보완 대상은 원본 로트의 문서 패키지 또는 그 후속 버전이어야 합니다. 내부 검토 완료/후속 버전 생성된 패키지는 기존 API의 편집 보호를 그대로 적용합니다. 먼저 `/ivd/packages/{id}/versions`로 새 작업 버전을 만들고 보완 요청을 연결합니다. 답변·재검토·종결은 기존 `/ivd/requests/{id}/answer`, `/start-review`, `/close`를 사용합니다. 이번 기능은 외부 AI를 호출하지 않습니다. 모든 답변은 수동 입력·연결된 등록 자료로 구성하며 키가 필요하지 않습니다.

## Mermaid ERD

```mermaid
erDiagram
  Product ||--o{ AuditCase : product_id
  AuditCase ||--o{ AuditEntry : audit_id
  AuditCase ||--o{ AuditPackage : audit_id
  Complaint ||--o{ ComplaintCapa : complaint_id
  Capa ||--o{ ComplaintCapa : capa_id
  Lot ||--o{ Complaint : lot_id
  Package ||--o{ Lot : package_id
  Package ||--o{ Mapping : package_id
  Document ||--o{ Mapping : document_id
  Mapping ||--o{ EvidenceLink : mapping_id
  Evidence ||--o{ EvidenceLink : evidence_id
  Capa ||--o{ Effectiveness : capa_id
  Capa ||--o{ CapaChange : capa_id
  ChangeRequest ||--o{ CapaChange : change_id
  ChangeRequest ||--o{ ChangeMarket : change_id
  Package o|--o{ ChangeMarket : final_package_id
  Complaint o|--o{ Recall : complaint_id
  ReportingCase ||--o{ InternalReport : case_id
  InternalReport ||--o| ReportingSubmission : report_id
  Package ||--o{ Supplement : package_id
  AuditCase {
    string id PK
    string product_id FK
    json scope "서버 검증: 시장·로트·기간·사건"
    integer epoch "변경 직렬화"
  }
  AuditEntry {
    string id PK
    string audit_id FK
    string kind "question answer assessment supplement_link"
    json data "원본 키·질문·보완 ID: 서버 검증 다형 연결"
    string created_at
  }
  AuditPackage {
    string id PK
    string audit_id FK
    integer version "audit_id+version UNIQUE"
    string request_key "audit_id+request_key UNIQUE"
    string request_hash
    json snapshot "당시 전체 값 고정"
    string created_at
  }
```

감사 범위의 원본 사건/로트, 감사 답변의 인용, 질문↔기존 보완 요청은 JSON 다형 참조로 서버에서 검증하며 별도 SQL 외래 키라고 표시하지 않습니다. 기존 모델의 외래 키는 그대로 유지합니다.

## 실행·마이그레이션·ZIP 검사

프로젝트 루트에서 기존 Python 환경과 `requirements.txt`를 사용합니다.

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널: 실행 중인 API 사용
python scripts/demo_ivd_audit.py
python scripts/verify_ivd_audit.py
python scripts/verify_audit_zip.py reports/ivd-audit/hiv-eu-audit.zip --manifest reports/ivd-audit/hiv-eu-audit-manifest.json
python scripts/verify_audit_zip.py reports/ivd-audit/covid-after.zip --manifest reports/ivd-audit/covid-after-manifest.json --json-output reports/ivd-audit/zip-verification.json
python -m pytest tests -q -p no:cacheprovider
```

CLI 종료 코드는 일치 0, 파일 누락·내용 변경·ZIP 형식 불일치 1, 파일 I/O 오류 2입니다. `--manifest`는 별도로 신뢰하고 보관한 파일을 사용합니다. 프런트는 `cd frontend`, `node node_modules/typescript/bin/tsc --noEmit`, `node build.mjs` 후 기존 서버로 제공합니다. 감사 화면은 `http://localhost:8080/?audit=1`, 불만 상세에서 감사 화면으로 이동할 수 있습니다. 데모는 `IVD_API_URL`과 `IVD_DEMO_REPORT_ROOT`를 지원하고 기존 PMS 예시가 없으면 기존 데모를 먼저 실행합니다. 모든 자료는 합성 데이터입니다.

## 3분 데모

1. **0:00–0:45** `python scripts/demo_ivd_audit.py`. HIV 기존 불만 ID로 EU 감사 범위를 열고 로트에 고정된 당시 문서 패키지, CAPA, 효과성 평가, 변경 요청과 최종 문서 패키지 ID를 역추적합니다.
2. **0:45–1:30** COVID의 국내·EU 판단을 각각 조회합니다. 같은 원본 사건의 국내는 가상 보고 필요, EU는 가상 보고 불필요로 독립 저장됩니다. `covid-kr.zip`, `covid-eu.zip`의 추적표에서도 해당 시장만 확인합니다.
3. **1:30–2:20** 감사 질문과 보완 요청을 생성한 `covid-before.zip`에서 열린 보완 1건+미답변 질문 1건을 확인합니다. 새 증빙 개정본을 후속 작업 패키지에 연결하고 기존 보완 API로 답변→재검토→종결한 뒤 근거를 인용해 감사 답변을 저장합니다. `covid-after.zip`에서는 두 항목이 해결되고 기존 before ZIP은 바뀌지 않습니다.
4. **2:20–3:00** 두 버전 비교와 SHA-256 검사를 실행합니다. `verify_audit_zip.py`로 일치 여부를 확인하고 테스트의 파일 누락·변경 사례가 불일치로 탐지되는지 확인합니다. 화면 ZIP 선택 검사는 파일별 결과를 표시하도록 구현했습니다.

실제 실행 수치·파일 경로·미검증 범위는 `reports/ivd-audit/validation.md`에 기록합니다. 외부 기관 제출·배포·원격 푸시는 하지 않습니다.
