# 승인 문서 배포 · 로트 적용 이력

기존 내부 검토 완료 문서 패키지와 문서 개정본을 배포 기준으로 사용합니다. 출고 기록이나 로트의 당시 패키지 스냅샷을 바꾸지 않으며, 불일치로 회수를 자동 생성하지 않습니다. 모든 예시는 **가상 제품 · 검토용 예시**입니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_distribution.py`) |
|---|---|---|
| DIST-001 | 필수 부서 확인 누락 시 확정 거부, 새 문서·계획 버전은 확인 새로 받기 | `test_required_departments_and_new_version_confirmations` |
| DIST-002 | 발효·종료일 포함, 기간 밖 미발효, 겹치는 계획 ID 반환 | `test_effective_boundaries_overlap_and_not_confirmed_distinct` |
| DIST-003 | 다른 제품 문서·증빙, 미승인 개정본 거부 | `test_other_product_and_unapproved_document_rejected` |
| DIST-004 | 적용 미확인/불일치 구분, CAPA 연결, 정정 이력·이전 감사 ZIP 보존 | `test_mismatch_capa_correction_and_frozen_audit_preservation` |
| DIST-005 | 같은 제품·로트 번호의 국내·EU 발효 기준과 적용 이력 분리 | `test_same_lot_number_market_independent` |
| DIST-006 | 기존 감사 데이터 보존하며 0011 업·다운그레이드 | `tests/test_migrations.py::test_distribution_migration_preserves_audit_packages` |

## 계획·확인·적용 기준

배포 계획의 제품·시장·문서 유형(ifu=사용설명서, labeling=표시사항), 정확한 문서 ID, 승인 패키지 ID/버전, 발효 예정일, 종료일, 대상 로트 ID 집합, 필수 부서, 검토자·사유를 불변 정의로 저장합니다. 기존 문서 모델의 `labeling` 섹션을 사용설명서·표시사항 배포에 재사용하고 계획의 `document_type`으로 구분합니다. 다른 제품 문서, 다른 시장 패키지, 검토 미완료 패키지, 해당 패키지에서 충족·적용으로 검토되지 않은 문서 개정본은 거부합니다.

변경 요청을 지정하면 그 제품·시장에서 **내부 검토 완료된 변경 요청의 최종 패키지**와 일치해야 합니다. 연결 변경이 없는 승인 문서 배포도 가능하며 `change_id=null`을 명시합니다. 불일치 검토에서 별도 변경 요청·CAPA를 연결할 수 있습니다.

상태는 `planned → pending → ready → ended`입니다. 필수 부서마다 담당자·오프셋 포함 실제 확인 시각·문서 ID를 저장해야 `ready`가 됩니다. 다른 개정본의 확인은 거부합니다. 배포 정의는 수정하지 않고 `/versions`로 새 계획 버전을 만듭니다. 새 버전에는 이전 확인을 복사하지 않습니다.

대상 로트 범위는 문자열 로트 번호의 사전식 구간이 아니라 **서버에서 검증한 등록 로트 ID의 명시적 집합**입니다. 동일 제품·시장·문서 유형의 두 계획이 공통 로트를 갖고 양쪽을 포함하는 날짜 구간이 겹치면 확정을 거부하고 충돌 계획 ID를 반환합니다. 초안·확인 대기는 대안으로 남길 수 있지만 이미 확정/종료한 계획의 역사적 기간과 충돌하는 새 확정은 막습니다. 종료는 기록 보존이며 과거 유효 기간을 지우지 않습니다. 후속 계획은 겹치지 않는 기간/로트를 사용합니다. 제품 행 잠금 아래 검사·전환·버전 생성을 수행합니다.

`ready`는 부서 확인을 마친 배포 준비 상태입니다. 발효일 전에는 로트 조회에서 ‘기준 미발효’를 표시하고 실제 적용 기록을 받아들이지 않습니다. 발효일과 종료일을 포함하며, 조회일이 구간 밖이면 과거 확인 이력이 있어도 현재 기준은 미발효/기간 밖입니다. 원래 작업 기록은 이력에 남습니다.

## 실제 적용·정정·불일치

실제 적용 확인은 확정 계획, 정확한 제품·시장·대상 로트, 기간 내 작업일, 실제 문서 ID, 같은 제품의 증빙 ID, 확인자, 사유를 요구합니다. 기록을 꾸미기 위해 실제 문서도 현재 예정 개정본과 같아야 한다고 강제하지 않습니다. 기존 등록 문서의 다른 개정본이면 ‘버전 불일치’로 저장합니다. 아직 실제 확인이 없으면 ‘적용 미확인’입니다. 미래 작업일은 실제 확인으로 등록할 수 없습니다.

최초 기록은 `previous_id=null`, 다음 기록은 로트·문서 유형의 최신 적용 ID와 정정 사유를 요구합니다. 이전 값은 UPDATE하지 않고 새 버전을 추가합니다. 예정 문서·실제 문서 내용/개정본, 계획 버전, 작업일·확인자·증빙을 당시 값으로 저장합니다. `Idempotency-Key`가 같은 같은 본문은 같은 기록을 반환하며 다른 본문은 409입니다. 뒤처진 `previous_id`도 최신 ID를 담은 409로 거부합니다. `(lot_id, document_type, version)`, 유일한 `previous_id`, 멱등 키와 제품 단위 잠금으로 중복·분기 정정을 제한합니다.

증빙 모델에는 시장 필드가 없으므로 제품 공통 증빙을 같은 제품의 작업 확인에 재사용합니다. 적용 기록 자체는 제품·시장·로트로 엄격히 구분합니다. 기존 로트 모델에서 동일 실물 로트 번호는 시장별 로트 행으로 등록하며, 국내·EU가 같은 로트 ID를 덮어쓰지 않습니다.

불일치 검토는 사유·검토자와 같은 제품·시장의 기존 CAPA/변경 요청 ID를 별도 이력으로 저장합니다. CAPA 종결 상태를 되돌리거나 출고 수량을 바꾸지 않습니다. 수동 확인·정정은 실제 포장 교체나 출고 변경을 자동 수행했다는 의미가 아닙니다.

## 화면·API·감사

화면 `http://localhost:8080/?distribution=1`에서 계획 등록·목록 필터·상태 전환·부서 확인·새 버전·실제 기록·정정·불일치 검토를 수행합니다. 기존 문서 매핑 상세와 불만 상세에 배포/로트 적용 링크를 추가했습니다. `?distribution=1&document=ID`, `&plan=ID`, `&lot=ID`, `&capa=ID`로 상세를 열 수 있습니다. 로트 화면에서 실제 개정본과 배포 계획, 변경 요청, 불일치 검토에 연결된 CAPA로 이동합니다.

| API | 기능 |
|---|---|
| `POST /ivd/distribution-plans` | 불변 배포 계획 등록 |
| `POST /ivd/distribution-plans/{id}/versions` | 새 버전, 부서 확인 초기화 |
| `GET /ivd/distribution-plans` | product_id·market·document_id 필터 |
| `GET /ivd/distribution-plans/{id}` | 부서별 확인·블로커·충돌·이력 |
| `POST /ivd/distribution-plans/{id}/state` | state, reason, reviewer |
| `POST /ivd/distribution-plans/{id}/confirmations` | department, document_id, confirmed_at, reviewer |
| `POST /ivd/document-applications` | 실제/정정 기록과 `Idempotency-Key` 헤더 |
| `GET /ivd/document-applications/{id}` | 적용 개정본과 검토 이력 |
| `POST /ivd/document-applications/{id}/reviews` | reason, reviewer, 선택 capa_id/change_id |
| `GET /ivd/lots/{id}/document-applications?as_of=2026-11-25` | 예정·실제·미발효·이력 비교 |
| `GET /ivd/documents/{id}/distribution` | 문서별 배포 계획, 대상 로트, 관측된 적용 기록 |

감사 추적에 `distribution_plan`, `distribution_confirmation`, `document_application`, `distribution_review` 노드를 추가했습니다. 선택된 시장·로트에 연결된 계획만 가져오고 실제 적용 버전·증빙·불일치 검토 근거를 기존 동결 JSON에 저장합니다. 현재 유효 기준에서 적용 미확인/불일치가 있으면 미해결 목록에도 포함합니다. 기존 ZIP 생성기와 SHA-256 검사 CLI는 그대로 사용합니다. 원본 정정 후 새 감사 동결본을 만들고 전후 차이를 확인하며, 기존 ZIP은 저장된 스냅샷에서만 생성합니다.

## Mermaid ERD

```mermaid
erDiagram
  Product ||--o{ DistributionPlan : product_id
  Document ||--o{ DistributionPlan : document_id
  Package ||--o{ DistributionPlan : package_id
  ChangeRequest o|--o{ DistributionPlan : change_id
  DistributionPlan ||--o{ DistributionConfirmation : plan_id
  DistributionPlan ||--o{ LotDocumentApplication : plan_id
  Lot ||--o{ LotDocumentApplication : lot_id
  LotDocumentApplication o|--o| LotDocumentApplication : previous_id_unique
  DistributionPlan ||--o{ DocumentDistributionEvent : plan_id
  LotDocumentApplication o|--o{ DocumentDistributionEvent : application_id
  AuditCase ||--o{ AuditPackage : frozen_snapshot
  DistributionPlan {
    string id PK
    string family_id "family_id+version UNIQUE"
    int version
    string document_type
    json definition "로트 집합·기간·문서/승인 패키지 스냅샷"
    string state
  }
  DistributionConfirmation {
    string id PK
    string plan_id FK
    string department "plan_id+department UNIQUE"
    json snapshot "확인자·확인 시각·정확한 문서 ID"
  }
  LotDocumentApplication {
    string id PK
    string lot_id FK
    string plan_id FK
    string previous_id FK
    int version "lot_id+document_type+version UNIQUE"
    string request_key UK
    json snapshot "예정·실제 개정본·증빙 ID·정정 사유"
  }
  DocumentDistributionEvent {
    string id PK
    string plan_id FK
    string application_id FK
    string kind
    json snapshot "상태·확인·불일치 검토·CAPA/변경 ID"
  }
```

정의 안의 로트 집합, 적용 스냅샷의 문서/증빙 ID, 검토 이벤트의 CAPA/변경 ID는 서버 검증 JSON 참조입니다. 해당 JSON 연결을 SQL 외래 키로 표현하지 않습니다. 감사 패키지는 이러한 기록을 스냅샷으로 포함하며 원본 행과 가상 SQL FK를 만들지 않습니다.

## 실행·마이그레이션·검증 명령

기존 Python 의존성 환경에서 프로젝트 루트를 기준으로 실행합니다.

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널: HTTP API 실행 상태
python scripts/demo_ivd_distribution.py
python scripts/verify_ivd_distribution.py
python scripts/verify_audit_zip.py reports/ivd-distribution/hiv-mismatch.zip --manifest reports/ivd-distribution/hiv-mismatch-manifest.json
python -m pytest tests -q -p no:cacheprovider
# 프런트
cd frontend
node node_modules/typescript/bin/tsc --noEmit
node build.mjs
```

0011 마이그레이션은 배포 계획·부서 확인·실제 적용·검토 이벤트 4개 테이블을 추가합니다. 의존성은 기존 `requirements.txt`이며 AI 키가 필요하지 않습니다. 데모는 `IVD_API_URL`과 `IVD_DEMO_REPORT_ROOT`를 지원합니다. 원격 푸시·기관 제출·자동 회수 생성은 없습니다.

## 두 가상 제품 · 3분 데모

1. **0:00–0:45 HIV**: 기존 PMS 불만·당시 로트·CAPA·승인 변경 요청을 읽습니다. 변경 요청의 EU 최종 패키지에서 새 설명서 r3을 배포하고 생산·품질 확인 뒤 적용 가능으로 전환합니다.
2. **0:45–1:30 HIV**: 합성 작업 자료의 실제 구개정 r2를 등록하면 예정 r3/실제 r2가 불일치로 저장됩니다. 기존 CAPA와 변경 요청을 연결하고 `hiv-mismatch.zip`을 동결합니다. 증빙 재검토에 따른 수동 정정은 새 적용 버전으로 저장하고 `hiv-corrected.zip`을 만듭니다. 이전 불일치 ZIP이 변하지 않는지 확인합니다. 실제 포장 조치나 출고 변경을 자동 수행하지 않습니다.
3. **1:30–2:15 COVID-19**: 같은 로트 번호에 KR/EU 각각 로트 ID와 승인된 표시사항 개정본을 등록합니다. 국내 발효일은 실행일-2일, EU는 실행일+2일입니다. 2026-11-25 데모에서 국내 11/23·EU 11/27이며 현재 국내는 적용 미확인, EU는 미발효입니다. EU 기준일을 11/27로 조회하면 적용 미확인으로 바뀌고 국내 기록은 바뀌지 않습니다.
4. **2:15–3:00**: 문서 상세·로트 상세와 감사 ZIP에서 계획 버전, 부서별 확인, 적용 개정본, 불일치 검토 사유·CAPA ID를 확인합니다. ZIP 검증 CLI는 저장 매니페스트와 각 파일의 일치를 검사합니다.

반복 데모에서는 기존 HIV 계획을 재사용하고 확인 정정 버전이 증가할 수 있습니다. COVID는 고유 로트 번호를 새로 만들므로 이전 시연의 범위를 덮어쓰지 않습니다. 실제 실행값·ZIP 목록·환경 제한은 `reports/ivd-distribution/validation.md`에 기록했습니다.
