# IVD 시장별 보고 검토·기한 관리

국내(KR)와 EU는 같은 불만·품질 신호·회수 원본을 참조해도 담당자, 판단, 근거, 기한, 보고서를 독립적으로 저장합니다. 자동 신호는 의뢰만 생성하며 보고 여부를 확정하지 않습니다. 모든 예시에는 **가상 제품 · 검토용 예시**를 표시합니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_reporting.py`) |
|---|---|---|
| REG-001 | 같은 사건의 시장별 판단·기한 독립 및 원본 연결 | `test_market_decisions_deadlines_independent_and_source_reference` |
| REG-002 | 기산 시각·규칙 누락 또는 시각 정정 시 기한 미확정 | `test_missing_clock_and_rule_and_stale_clock_are_unconfirmed` |
| REG-003 | 영업일은 주말·버전별 휴일 제외, 이전 달력 보존 | `test_business_day_weekend_holiday_and_calendar_version_preserved` |
| REG-004 | 동일 건·기한 개정본·임박 구간 알림 중복 금지 | `test_alert_job_is_idempotent_by_case_revision_and_window` |
| REG-005 | 내부 검토 및 접수번호 또는 제출 증빙 없이는 제출 기록 불가 | `test_submission_requires_proof_and_review_and_does_not_send` |
| REG-006 | 규칙 개정 후 제출본 불변, 후속 변경 비교·근거 ID 검증 | `test_rule_revision_preserves_submitted_report_and_followup_diff` |
| REG-007 | 미확인 실제 보고 근거·시간대 없는 시각 거부 | `test_unverified_official_basis_and_naive_datetime_rejected` |
| REG-008 | 품질 신호·회수 의뢰도 검토 필요에서 시작 | `test_signal_and_recall_referrals_start_without_automatic_decision` |

`tests/test_migrations.py`는 0008→0009→0008 전환에서 기존 데이터를 보존하는지도 검사합니다.

## 근거와 기한 계산

기존 `data/ivd_sources.json`의 식약처·EUR-Lex 출처 등록을 재사용합니다. 기존 확인 범위는 문서 식별과 일부 기술문서 근거이며, **이번 기능의 실제 보고 조항·적용 대상·법정 기간을 검증한 것은 아닙니다**. 실제 근거는 출처 확인과 보고 적용 범위 확인을 모두 요구하고, 판단자가 근거 문서 개정본·조항/페이지·적용 사유·검토일을 기록합니다.

샘플 근거와 국내·EU 기간은 모두 **가상 내부 규칙**입니다. 실제 규제 의사결정에 적용하지 않습니다. 국내 기본 규칙은 조직 인지 시각부터 2영업일, EU는 3달력일이며, 2026-11-23은 계산 경계 검증용 가상 휴일입니다. 공식 휴일 달력이라고 표시하지 않습니다.

기산 당일은 제외하고 해당 시간대의 동일 시각을 유지합니다. 영업일은 토·일요일과 승인된 달력 버전의 휴일을 제외합니다. 달력 적용 범위를 벗어나거나 DST 때문에 목표 시각이 중복·존재하지 않으면 미확정으로 남깁니다. 접수일을 선택하면 해당 시간대 자정, 조직 인지는 저장된 시각, 선택 기준은 검토자가 입력한 오프셋 포함 시각을 사용합니다. 규칙·기산 입력·선택 이유·근거·휴일 달력 전체를 기한 개정본에 보존합니다. 시각 정정은 이전 기록을 바꾸지 않으며 새 기한 승인이 필요합니다.

작업함은 미확정, 48시간 이내, 7일 이내, 초과, 후속 대기를 제공합니다. 알림은 내부 DB 기록이며 발송하지 않습니다. 미래 시각의 알림 작업은 `simulation=true`와 가상 제품만 허용합니다.

## ERD

```mermaid
erDiagram
  Product ||--o{ ReportingCase : product_id
  ReportingBasis ||--o{ ReportingRule : basis_id
  HolidayCalendar o|--o{ ReportingRule : calendar_id
  ReportingCase ||--o{ ReportingDecision : case_id
  ReportingBasis o|--o{ ReportingDecision : basis_id
  ReportingCase ||--o{ ReportingDeadline : case_id
  ReportingRule o|--o{ ReportingDeadline : rule_id
  ReportingCase ||--o{ InternalReport : case_id
  ReportingDecision o|--o{ InternalReport : decision_id
  ReportingDeadline o|--o{ InternalReport : deadline_id
  InternalReport o|--o{ InternalReport : previous_report_id
  InternalReport ||--o| ReportingSubmission : report_id_unique
  ReportingCase ||--o{ ReportingSubmission : case_id_request_key_unique
  ReportingCase ||--o{ ReportingAlert : signature_unique
  ReportingCase ||--o{ ReportingEvent : case_id
  ReportingCase {
    string id PK
    string product_id FK
    string source_kind "complaint, signal, recall"
    string source_id "서버 검증한 다형 참조"
    string market "원본+시장 UNIQUE"
    json source_snapshot
    datetime awareness_at
    integer epoch "변경 직렬화 잠금"
  }
  ReportingRule {
    string id PK
    string code "code+version UNIQUE"
    integer version
    json snapshot "근거·달력 개정본 포함"
  }
  InternalReport {
    string id PK
    integer version "case_id+version UNIQUE"
    json snapshot "당시 사실·판단·기한 고정"
    string state "draft, internally_reviewed, submitted, mock_submitted"
  }
```

근거·달력은 각각 코드+버전, 판단·기한·보고서는 사건+버전이 유일합니다. 원본 불만/신호/회수와 기존 증빙·문서는 서버에서 제품과 연결 관계를 검증하고 JSON 스냅샷에 ID·개정본을 보존합니다. 이 다형 연결은 SQL 외래 키가 아닙니다.

## 실행과 API

프로젝트 루트에서 기존 환경을 활성화한 뒤 실행합니다.

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널, API가 실행 중인 상태
python scripts/demo_ivd_reporting.py
python -m pytest tests/test_ivd_reporting.py tests/test_migrations.py -q
# 전체 회귀
python -m pytest tests -q
```

화면은 기존 프런트엔드 서버의 `http://localhost:8080/?reporting=1`입니다. 프런트 빌드는 `cd frontend`, `node node_modules/typescript/bin/tsc --noEmit`, `node build.mjs`를 순서대로 실행합니다. Compose 환경은 기존 README 명령을 사용하며 API 시작 전에 마이그레이션을 적용합니다. 데모는 `IVD_API_URL`과 `IVD_DEMO_REPORT_ROOT`를 지원합니다.

| API | 기능 |
|---|---|
| `POST /ivd/reporting-config/sample` | 가상 근거·달력·규칙 등록 |
| `GET /ivd/reporting-config?market=KR` | 승인 설정 버전 목록 |
| `POST /ivd/reporting-bases`, `/ivd/reporting-calendars`, `/ivd/reporting-rules` | 검토자·사유를 포함한 불변 버전 등록 |
| `POST /ivd/reporting-cases` | 원본 종류·ID·시장·담당자·접수일·인지 시각 등록 |
| `GET /ivd/reporting-cases/{id}` | 시장별 상세·판단·기한·제출·검토 이력 |
| `POST /ivd/reporting-cases/{id}/facts` | 시각·담당자 정정, 증빙 연결 |
| `POST /ivd/reporting-cases/{id}/decisions` | 근거를 확인한 보고 판단 새 버전 |
| `POST /ivd/reporting-cases/{id}/deadlines` | 초기/후속 기한 승인·미확정 기록 |
| `GET /ivd/reporting-inbox` | owner·market·band·as_of 필터 |
| `POST /ivd/reporting-alert-jobs` | 동일 구간 중복 없는 내부 알림 |
| `POST /ivd/reporting-cases/{id}/reports` | 초기·후속 초안 생성 |
| `GET /ivd/internal-reports/{id}` | 저장된 보고서·이전 제출본 비교 |
| `POST /ivd/internal-reports/{id}/review` | 최신 판단·기한으로 내부 검토 |
| `POST /ivd/internal-reports/{id}/submissions` | 실제/모의 제출 이력 수동 등록 |
| `GET /ivd/internal-reports/{id}/export?format=json` | JSON, `markdown`도 지원 |

```json
{
  "source_kind": "complaint",
  "source_id": "기존 불만 ID",
  "market": "KR",
  "owner": "국내 보고 담당자",
  "received_on": "2026-11-25",
  "awareness_at": "2026-11-20T10:00:00+09:00",
  "reviewer": "검토자"
}
```

제출 등록은 `Idempotency-Key` 헤더를 요구합니다. 같은 키·본문은 같은 이력, 다른 본문은 409입니다. 내부 검토 뒤 실제 제출일과 접수번호 또는 같은 제품의 증빙을 입력해야 합니다. 가상 제품은 `mock=true`만 허용하며 기관으로 전송하지 않습니다. 후속 보고서는 이전 제출본을 참조하고 추가 사실·변경 조치를 비교합니다. 문장별 `evidence_ids`는 현재 건에 연결된 ID만 허용합니다. 이번 구현은 외부 AI를 사용하지 않으며 등록 자료와 수동 입력으로 모든 기능이 동작합니다.

## 3분 데모

1. **0:00–0:40** API 실행 후 `python scripts/demo_ivd_reporting.py`. HIV 기존 불만으로 국내·EU 의뢰를 만들고 각각 다른 담당자·근거·기한을 확인합니다.
2. **0:40–1:20** HIV 국내 판단·규칙을 바꿉니다. 국내 기한은 **2026-11-30 10:00 +09:00**, EU는 **2026-11-23 02:00 +01:00**으로 그대로입니다. 두 기록의 원본 불만 ID가 같습니다.
3. **1:20–2:10** COVID-19의 규칙·인지 시각 누락을 확인합니다. 합성 증빙과 인지 시각을 등록하고 2영업일 규칙을 승인하면 초기 기한은 **2026-11-25 10:00 +09:00**입니다. 주말과 가상 월요일 휴일을 제외한 결과입니다. 초안→내부 검토→접수번호/증빙으로 모의 제출하고 같은 요청을 재전송합니다.
4. **2:10–3:00** 새 사실·조치와 후속 기한 규칙 v3으로 후속 초안을 만듭니다. 기존 제출본은 규칙 v1·달력 v1과 당시 조사 중 사실을 유지합니다. 작업함의 후속 대기, 알림 재실행 신규 0건을 확인하고 Markdown·JSON을 내려받습니다.

후속 기산은 실제 로컬 모의 제출 등록 시각을 사용하므로 기한의 시·분은 실행마다 다릅니다. 산출물은 `reports/ivd-reporting/`의 HIV 2시장 내부 초안, COVID 미확정 초안·초기 모의 제출본·후속 초안 각 JSON/Markdown, `demo.json`입니다. 검증 결과와 환경 제한은 같은 폴더의 `validation.md`를 확인합니다.
