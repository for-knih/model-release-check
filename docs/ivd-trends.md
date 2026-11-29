# IVD 시판 후 불만 추세·품질 신호·기간 보고서

**가상 제품 · 검토용 예시.** 기존 불만·동일 사건 검토 이력·로트의 당시 문서·출고 정정본·CAPA·회수 기록을 재사용합니다. 자동 탐지는 내부 검토 대상을 제안하며 시장별 법정 보고 여부를 결정하지 않습니다. 근거 불만 상세의 기존 담당자 보고 검토에 연결합니다. 이 확장에는 AI를 사용하지 않으며 키 없이 집계·탐지·검토·보고서가 모두 동작합니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| TRD-001 | 제품·시장·선택 로트·문제 유형·기간별 접수/사건 분리, 검토 이력이 있는 동일 사건만 중복 제외 | `test_only_reviewed_duplicates_excluded_and_unknown_lot_separate` |
| TRD-002 | 같은 로트 집합의 분자/분모, 로트 미확인 별도 표시·비율 제외, 분모 누락/0 산출 불가 | 위 테스트, `test_denominator_missing_zero_and_minimum_sample_hold` |
| TRD-003 | 최소 출고/사건 기준 미달 보류, 범위가 다른 기간의 직접 비교 제한 | 위 분모 테스트, `test_product_market_lot_scope_and_comparison_restriction` |
| TRD-004 | 규칙 버전 불변, 같은 규칙/원본 개정본/집계의 신호 재사용 | `test_signal_dedup_rules_immutable_and_reviewer_decision_independent` |
| TRD-005 | 같은 유형의 다중 로트 반복, 제품·시장 다른 CAPA/회수 연결 거부 | `test_multi_lot_repeat_signal_and_wrong_market_action_rejected` |
| TRD-006 | 자동 탐지와 검토자 상태 분리, 조사 후 조치 연결/종결, 판단 근거 필수 | 신호 재사용/검토 테스트 |
| TRD-007 | 출고 정정·중복 재분류 후 최신 집계 변경, 확정 보고서 당시 수치·ID·개정본 재현 | `test_confirmed_report_replays_after_shipping_and_duplicate_changes` |
| DB-008 | 추세 스키마 마이그레이션 왕복과 기존 회수 모듈 보존 | `test_trend_migration_preserves_recall_data_and_roundtrips` |

단위/API 테스트: `tests/test_ivd_trends.py`. 마이그레이션 테스트: `tests/test_migrations.py`.

## 지표 계산식과 범위

`출고 1,000개당 불만 사건 수 = 로트가 확인된 관찰 기간 내 사건 수 / 선택한 출고 기간의 출고 수량 × 1,000`.

- 한 집계는 하나의 제품·시장·문제 유형을 사용합니다. `lot_ids`로 제품·시장이 같은 등록 로트 집합을 명시하며, 빈 목록이면 그 제품·시장의 모든 등록 로트입니다. 분자와 분모에 동일한 집합을 적용합니다. 다른 제품·시장 로트는 422입니다.
- 출고 기간과 불만 관찰 기간은 별도이며 출고 종료는 관찰 종료일까지입니다. 두 기간을 화면과 보고서에 모두 표시합니다. 관찰 종료일은 오늘까지입니다. 기간·로트 집합 선택에 따라 의미가 달라지는 단순 내부 비율이며 임상 성능이나 통계적 인과관계를 뜻하지 않습니다.
- `raw_receipts`는 선택한 확인 로트의 접수와 해당 제품·시장·유형·기간의 로트 미확인 접수를 포함합니다. `all_incident_count`는 전체 사건, 비율 분자 `incident_count`는 **로트 확인 사건**입니다. 미확인은 별도 수량·ID·제외 사유로 표시합니다. 미확인 접수는 특정 선택 로트에 귀속시킬 수 없으므로 제품·시장·유형·기간 범위에서 별도 표시합니다.
- `duplicate_of` 표시만으로는 중복 제외하지 않습니다. 기존 `duplicate_confirmed` 검토 이력이 있는 접수만 대표 사건과 중복으로 처리합니다. 기간별 사건은 대표 원본의 접수일로 귀속하며, 관찰 기간 밖 원본의 중복 재접수를 새 사건으로 세지 않습니다. `duplicate-reset`은 검토자·사유를 기록한 뒤 별도 사건으로 재분류할 수 있습니다.
- 선택 로트 중 하나라도 해당 출고 기간의 자료가 없으면 전체 범위의 분모가 불완전하므로 비율은 `산출 불가`입니다. 합계가 0인 경우도 동일합니다. 일부 알려진 수량으로 비율을 임의 계산하지 않습니다. 로트별 표에서는 각각의 분모·비율을 확인할 수 있습니다.
- 최소 출고 수량·최소 사건 수는 집계 설정과 규칙 설정을 모두 충족해야 합니다. 비율 계산 자체는 가능해도 표본 기준 미달이면 `판정 보류`입니다. 보류 사유에 기준과 관측값을 남깁니다.
- 기간 비교는 사건 수·출고 수량·비율을 함께 반환합니다. 제품·시장·로트 집합·유형·표본 기준이 다르거나 한 기간이라도 보류면 직접 비율 차이를 제공하지 않습니다. 비교 이전 기간에 출고가 없으면 보류가 정상입니다.

## 버전 규칙·신호·검토

`POST /ivd/trend-rules/sample`은 첫 버전 두 가지를 등록합니다.

| ID·버전 | 내부 규칙 | 예시 기준 |
|---|---|---|
| TREND-RATE-001 v1 | 불만 비율 ≥ 설정값 | 5건/1,000개 이상 |
| TREND-LOTS-001 v1 | 동일 유형 사건이 있는 로트 수 ≥ 설정값 | 2개 로트 이상 |

둘 다 최소 출고 100개·사건 2건, 적용 기간 2000-01-01~2100-12-31의 **가상 내부 검토 기준**입니다. 법적 보고 기준이 아닙니다. 임계값·최소 표본·적용 기간·제목·규칙 유형은 버전으로 고정하며 수정하려면 새 버전을 등록합니다. 사용자가 적용할 규칙 ID/버전을 명시합니다. 규칙의 적용 기간 밖이거나 표본/분모가 부족하면 보류하고 자동 신호를 생성하지 않습니다.

신호에는 규칙 ID·버전·정의, 실제 적용 관찰/출고 기간, 관측값·비교 기준, 근거 사건 ID, 당시 집계를 고정합니다. 같은 규칙과 같은 집계 스냅샷(포함 기록 ID·개정본·중복 판정 포함)을 재탐지하면 같은 신호 ID입니다. 조치 검토 메모를 바꿔도 새 자동 신호를 만들지 않습니다. 출고 정정/분류 개정으로 원본 집계가 바뀌면 다른 근거의 신호가 될 수 있습니다.

검토자는 `검토 대기 → 조사 중 → 조치 연결 또는 종결`로 판단을 기록합니다. 단계마다 근거·검토자가 필수이며 자동 탐지 스냅샷과 별도 저장합니다. 조치 연결에는 근거 불만 조사, 같은 제품·시장의 CAPA 또는 해당 시장을 포함한 회수가 필요합니다. 기존 CAPA에 연결해도 CAPA 효과성 판정이나 회수 종결을 자동 변경하지 않습니다. 조사·시장 보고 검토·로트·출고 개정본으로 역추적할 수 있습니다.

## 확정 보고서

확정 시점에 집계값, 제외 사유, 포함 불만의 당시 중복 상태와 관련 검토 이벤트 ID/내용, 로트·문서 패키지 ID, 출고 전표/행·원본 ID·정정 개정 ID/버전/내용, 규칙, 자동 신호, 당시 검토 메모와 조치 ID를 JSON·Markdown에 저장합니다. 보고서 생성 후 다운로드는 재계산하지 않습니다. 같은 제품·시장·기간·로트 범위의 다음 확정은 새 보고서 버전이며 기존 버전을 보존합니다. 보고서의 당시 판단과 현재 신호 상세의 검토 상태가 다를 수 있습니다.

## 실행·API

```bash
pip install -r requirements.txt
python -m alembic upgrade head
python -m alembic current
QUEUE_MODE=thread python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

PowerShell은 `$env:QUEUE_MODE='thread'`를 설정합니다. 기본 DB는 SQLite `local.db`입니다. `0008`은 규칙·신호·신호 검토 이력·기간 보고서 테이블을 추가하고 기존 회수/출고/PMS를 보존합니다. Compose 환경에서는 시작 마이그레이션이 `0008`까지 적용됩니다.

```bash
cd frontend
npm ci
npm run build
cd ..
python -m http.server 8080 --bind 127.0.0.1 --directory frontend/dist
```

화면 `http://localhost:8080/?trends=1`. 기본 화면은 제품·시장의 모든 등록 로트를 조회하므로 출고가 없는 로트도 보류 사유로 보입니다. 데모에 사용한 정확한 `lot_ids`는 `reports/ivd-trends/demo.json`에서 확인합니다. 화면 설정 폼에 입력하거나 `?trends=1&product=IVD-HIV-DEMO&market=EU&lots=ID1,ID2&problem=outdated_ifu&start=YYYY-MM-DD&end=YYYY-MM-DD&min_incidents=1`로 열 수 있습니다.

| 메서드·경로 (`/ivd` 접두사) | 기능 |
|---|---|
| POST `/trends/aggregate` | 최신 원본 기준 집계·원본 ID/개정본·제외 사유 |
| POST `/trends/compare` | `first`, `second` 기간의 분자/분모/비율·직접 비교 제한 |
| POST/GET `/trend-rules`, POST `/trend-rules/sample` | 불변 내부 규칙 버전·예시 등록 |
| POST `/trends/detect` | `query,rule_ids`로 탐지·동일 신호 재사용 |
| GET `/quality-signals?product_id=&market=` | 신호·당시 집계·현재 검토 상태 |
| GET `/quality-signals/{id}`, POST `/reviews` | 근거·판단 이력, POST는 상세 경로 뒤에 `/reviews` 추가 |
| POST `/complaints/{id}/duplicate-reset` | 검토자·사유 있는 동일 사건 판정 해제 |
| GET `/trend-reports?product_id=&market=` | 확정 보고서 목록·과거 버전 다운로드 링크 |
| POST `/trend-reports` | `query,rule_ids,reviewer,reason`으로 기간 보고서 확정 |
| GET `/trend-reports/{id}?format=json|markdown` | 당시 값으로 고정 다운로드 |

집계 요청 예시 (등록된 로트 ID로 교체):

```json
{
  "product_id":"IVD-HIV-DEMO","market":"EU",
  "lot_ids":["REGISTERED_LOT_ID"],"problem_type":"outdated_ifu",
  "complaint_start":"2026-11-25","complaint_end":"2026-11-25",
  "shipment_start":"2026-11-25","shipment_end":"2026-11-25",
  "min_shipments":100,"min_incidents":2
}
```

## Mermaid ERD

```mermaid
erDiagram
    PRODUCT ||--o{ LOT : frozen_package_revision
    LOT ||--o{ COMPLAINT : confirmed_or_unknown
    COMPLAINT ||--o{ COMPLAINT_EVENT : reviewed_duplicate_revision
    LOT ||--o{ SHIPMENT : same_market_cohort
    SHIPMENT ||--|{ SHIPMENT_REVISION : original_and_correction
    TREND_RULE ||--o{ QUALITY_SIGNAL : immutable_rule_version
    PRODUCT ||--o{ QUALITY_SIGNAL : market_scope
    QUALITY_SIGNAL ||--o{ SIGNAL_REVIEW : actor_reason_action_ids
    QUALITY_SIGNAL }o--o{ COMPLAINT : frozen_evidence_ids
    SIGNAL_REVIEW }o--o| CAPA : validated_action_reference
    SIGNAL_REVIEW }o--o| RECALL : validated_market_reference
    TREND_REPORT }o--o{ QUALITY_SIGNAL : frozen_detection_and_review
    TREND_REPORT }o--o{ SHIPMENT_REVISION : frozen_source_ids_versions
    TREND_REPORT }o--o{ COMPLAINT_EVENT : frozen_classification_history
```

`TREND_RULE(code,version)`과 `QUALITY_SIGNAL.signature`는 DB 유일 제약입니다. `TREND_REPORT(family_key,version)`도 유일합니다. 신호·보고서의 원본 ID/개정본/조치 참조는 불변 JSON 스냅샷에 저장하고 서버에서 제품·시장·존재 여부를 검증합니다. ERD의 스냅샷 참조선은 별도 조인 테이블/FK가 아닌 JSON 참조 관계입니다.

## 3분 데모

```bash
python scripts/demo_ivd_trends.py
python -m pytest tests -q -p no:cacheprovider
```

1. **0:00–0:45 HIV EU** — 기존 가상 제품과 문서 패키지로 두 개의 새 합성 로트를 만듭니다. 같은 유형의 접수 7건 중 1건을 검토 중복으로 확인합니다. **사건 6건 / 출고 1,000개 = 6건/1,000개**, 반복 **2개 로트**입니다.
2. **0:45–1:30 HIV** — 두 첫 버전 규칙에서 비율·다중 로트 신호를 확인합니다. 재탐지에서 동일 ID를 확인하고, 반복 신호를 조사 중으로 바꾼 뒤 기존 설명서 변경 CAPA에 연결합니다. 확정 보고서에서 사건 ID·로트·패키지·출고 개정본·CAPA ID를 역추적합니다.
3. **1:30–2:15 COVID-19 KR** — 로트 표기 누락 접수 2건을 같은 사건으로 확인하고 로트 미확인 접수도 별도 생성합니다. 선택 로트 출고 자료가 없어 비율은 **산출 불가·판정 보류**입니다. 이 상태의 보고서 v1을 확정합니다.
4. **2:15–3:00 COVID-19** — 합성 출고 500개를 등록한 뒤 1,000개로 정정합니다. 최신은 **사건 1 / 출고 1,000 = 1건/1,000개**이며 v2 보고서로 확정합니다. 중복을 별도 사건으로 재분류하면 최신은 **2건/1,000개**, 기존 v2는 **1건/1,000개**, v1은 **분모 누락**으로 그대로 내려받습니다. 데모의 별도 내부 비율 규칙은 최소 사건 1건·최소 출고 100개·임계값 0.5이며 기본 v1 규칙을 수정하지 않습니다.

산출물: `reports/ivd-trends/hiv-trend.{json,md}`, `covid-before.{json,md}`, `covid-after.{json,md}`, `demo.json`. 스크립트는 실행 중인 HTTP API를 사용합니다. 이전 PMS 예시가 없으면 해당 로컬 데모로 제품·불만·CAPA를 먼저 생성합니다. 반복 실행은 새 고유 로트/전표를 만들며, 미확인 로트 수는 같은 제품·시장·유형·기간의 이전 접수도 포함될 수 있습니다.

## 검증 한계

합성 자료·SQLite API·마이그레이션·pytest·TypeScript/Vite·로컬 HTTP 시연을 검증합니다. Docker 미설치 환경에서는 Compose/PostgreSQL/Redis/RQ 실제 통합은 미검증입니다. 외부 AI는 호출하지 않았습니다. 실제 품질 신호의 임상적 의미·통계적 유의성·시장 보고 적합성·법정 기한을 검증하지 않습니다. 외부 배포·기관 제출·원격 푸시는 하지 않습니다.
