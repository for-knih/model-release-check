# AI 모델 변경 검증 플랫폼 · model-release-check

## IVD 시장별 보고 검토·기한 관리 (2026-11-25)

국내·EU별 독립 보고 판단, 근거·규칙·휴일 달력 버전, 기한 정정 이력, 담당자 작업함, 중복 없는 내부 알림, 초기·후속 보고서와 수동 모의 제출 이력을 추가했습니다. **가상 내부 규칙**으로 시연하며 기관 제출 기능은 없습니다. 화면: `http://localhost:8080/?reporting=1`.

[요구사항 정의표·Mermaid ERD·API·3분 데모](docs/ivd-market-reporting.md), [실제 검증 결과·환경 제한](reports/ivd-reporting/validation.md).

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_reporting.py
python scripts/verify_ivd_reporting.py
python -m pytest tests -q
```

0009 마이그레이션을 적용했습니다. SQLite 전체 회귀 **101개 통과 / PostgreSQL 전용 4개 제외**, TypeScript·Vite 빌드와 HTTP·한국어 화면 확인을 완료했습니다. 이번 0009 PostgreSQL 재검증은 기존 클러스터 복구 지연으로 미완료이며, 아래의 PostgreSQL 46개 결과는 이전 0008 기능 검증입니다. 외부 AI·기관 제출·원격 푸시는 하지 않았습니다.

한국어 쇼핑몰 문의를 **배송 / 환불 / 결제 / 기타**로 분류하는 두 모델을 같은 평가 세트에서 비교합니다. 전체 정확도 상승과 함께 환불 품질 회귀·실패 원문을 확인하고 검토자의 최종 결정을 기록합니다. PR 검증 CLI, 별도 실패 분석, 출처를 보존하는 다음 평가 세트 생성을 포함한 AI 백엔드 포트폴리오 프로젝트입니다.

## 실행 · Docker Compose

필수: Docker Desktop(Compose v2). 기본 경로에는 외부 AI 토큰이 필요 없습니다.

```bash
cp .env.example .env
docker compose up --build -d
docker compose logs -f api worker
```

화면 http://localhost:8080 / API 문서 http://localhost:8000/docs

PostgreSQL·Redis 준비 → Alembic `0001 → 0002 → 0003 → 0004 → 0005 → 0006 → 0007 → 0008` → API·RQ 워커 순서로 시작합니다. 호스트 API·화면은 loopback에 바인딩하며 DB/Redis 포트는 공개하지 않습니다. `.env`는 Git에 포함하지 않습니다. 기본 비밀번호는 로컬 데모용입니다. `docker compose down`은 DB 볼륨을 보존합니다. `down -v`는 DB를 삭제합니다.

### Docker 없는 개발 실행

Python 3.12, Node.js 22 이상. 다음은 Bash 예시입니다.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
alembic upgrade head
QUEUE_MODE=thread uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

다른 터미널에서:

```bash
cd frontend
npm ci
npm run build
cd ..
python -m http.server 8080 --bind 127.0.0.1 --directory frontend/dist
```

PowerShell은 `.venv\Scripts\Activate.ps1`, `$env:QUEUE_MODE='thread'` 설정 후 `uvicorn ...`을 실행합니다. DATABASE_URL 생략 시 SQLite `local.db`입니다. PostgreSQL은 `postgresql+psycopg://...`, Redis는 REDIS_URL로 지정합니다.

**thread는 개발용 대체 모드**로 프로세스 종료 시 작업을 잃을 수 있습니다. Compose와 CI는 PostgreSQL + Redis + RQ입니다. 프런트 빌드는 Vite/Rollup + TypeScript 컴파일러로 구성해 네이티브 esbuild 자식 프로세스가 차단된 환경에서도 빌드합니다.

## 2분 기본 / 3분 PR 확장 데모

1. **0:00–0:30** 화면의 `고정 예측 시나리오`에서 샘플 평가를 실행합니다. `queued → running → succeeded`를 확인합니다. 빠른 작업은 폴링 사이에 완료될 수 있습니다.
2. **0:30–1:00** 정확도 **60% → 85%**, 환불 재현율 **100% → 60%**. 환불 최소 80%, 허용 하락 10%p를 위반해 **보류 권고**가 나옵니다.
3. **1:00–1:30** `기준만 정답` 필터로 eval-008, eval-009 원문을 확인하고 보류 사유를 저장합니다.
4. **1:30–2:00** 아래 CLI를 `--mode scenario`로 실행합니다. 종료 코드 **1**, JSON·Markdown 보고서를 확인합니다. 원격 PR 없이 PR 품질 검증 실패를 재현합니다.
5. **2:00–2:30** `검토용 분석 실행`의 기본 로컬 집계에서 `환불 → 기타 2건`을 확인하고 근거 ID를 클릭해 원문·두 예측을 봅니다.
6. **2:30–3:00** 두 실패 사례를 선택해 `다음 평가 세트에 추가`. 새 버전과 출처를 확인합니다. 원본에 이미 있는 사례이므로 사례는 20건을 유지하고 출처 2건을 추가합니다. 새 버전 선택 버튼으로 실제 로컬 모델 재평가를 준비합니다.

**고정 시나리오는 실제 모델 계산이 아닙니다.** `실제 로컬 모델 평가`는 키워드와 TF-IDF 모델의 결과를 그대로 표시합니다. 이번 로컬 실측은 정확도 **70% → 75%**, 환불 재현율 **100% → 100%**, 종료 코드 **0**입니다. 소규모 합성 데이터 결과를 실서비스 일반화 성능으로 해석하지 않습니다.

## PR 검증 CLI

API가 실행 중인 저장소 루트에서:

```bash
python -m scripts.pr_check \
  --dataset-version sample --commit-sha "$(git rev-parse HEAD)" \
  --mode scenario \
  --baseline-config '{"adapter":"keyword","rules_version":"v1"}' \
  --candidate-config '{"adapter":"local","C":4,"ngram_min":2,"ngram_max":4}' \
  --baseline-version keyword-v1 --candidate-version candidate-v1 \
  --refund-min-recall 0.8 --refund-max-drop 0.1 \
  --timeout 120 --output-dir reports/scenario

python -m scripts.pr_check --dataset-version sample --commit-sha local-demo-pr-001 --mode local --output-dir reports/local
```

- `--dataset-version`: 등록된 SHA256 버전. `sample`은 샘플 세트 등록/재사용 편의 값입니다.
- JSON은 인라인 객체 또는 `--candidate-config @config.json` 파일로 전달합니다. PowerShell은 파일 방식을 권장합니다.
- 후보 C, ngram_min/max는 **실제 학습 설정**을 바꿉니다. 기준은 현재 keyword/rules_version=v1만 지원하며 알 수 없는 설정은 422입니다.
- `--api-url`로 API를 바꿀 수 있습니다. timeout은 평가 요청·폴링의 제한이며 초기 데이터셋 조회는 별도 HTTP 30초 제한입니다.
- `report.json`: 실행 ID·스냅샷·양쪽 지표·클래스별 실제 건수·보류 사유·대표 실패 사례.
- `report.md`: Job Summary용 보고서. 문의의 HTML·표 문자를 이스케이프합니다.
- 종료 코드 **0**: 설정한 환불 정책 통과. **1**: 품질 미달 또는 환불 0건으로 평가 불가. **2**: API/작업 실패, 잘못된 설정, 시간 초과. CLI는 검토자의 최종 결정을 자동 작성하지 않습니다.

### 재실행과 버전 이름

`POST /run-specs`가 유효 설정을 정규화해 SHA256 지문을 반환하고 CLI는 `pr-{fingerprint}`를 멱등 키로 사용합니다. 지문에는 **커밋 SHA, 데이터셋 ID·버전, 실제 모델 설정, 학습 CSV 해시, 모델·평가 구현 해시, 판정 정책**이 포함됩니다. 시나리오는 고정 예측 파일 해시를 사용합니다.

같은 커밋·유효 설정은 기존 실행 ID를 재사용합니다. `--baseline-version`, `--candidate-version`, `--prompt-version`은 표시용 메타데이터여서 **이름 변경만으로 후보 설정이 달라졌다고 처리하지 않습니다**. 최초 실행의 이름을 스냅샷에 보존합니다. 현재 분류기는 사용자 프롬프트를 사용하지 않으므로 prompt-version은 표시용이며 분석 프롬프트는 별도 버전·본문 해시를 저장합니다. 시나리오에서 사용하지 않는 로컬 하이퍼파라미터는 지문을 바꾸지 않습니다.

실제 C 등 설정, 정책, 커밋, 데이터·구현이 바뀌면 새 실행입니다. 워커 시작 시 모델·평가 구현과 학습 버전 일치를 검사합니다. HF 모델 ID는 기록하지만 제공자가 같은 ID 뒤의 가중치를 바꾸는 것까지 검사하지 못하므로 재현성이 필요하면 고정 revision을 지원하는 ID/엔드포인트를 사용해야 합니다.

## GitHub Actions 설정

`.github/workflows/pr-quality.yml`은 pull_request 또는 수동 실행에서 PR **head SHA**를 체크아웃하고 Compose로 DB·Redis·마이그레이션·API·RQ 워커를 실행합니다. 합성 세트와 **실제 로컬 모델**로 CLI를 실행하며 별도 외부 AI 토큰이 필요 없습니다. CLI 종료 코드가 Job 결과에 반영되고 성공/실패 모두 Summary와 Artifact가 남습니다.

완료된 평가 DB는 커밋별 Actions cache 체크포인트로 저장·복원해 같은 PR 재실행의 실행 ID를 재사용합니다. 캐시 만료·삭제·브랜치 격리로 캐시가 없으면 새 DB에서 새 ID가 생성됩니다. 장기 보존은 동일 API·DB가 유지되는 환경이 필요합니다. 진행 중/실행 오류 보고서는 체크포인트로 저장하지 않습니다.

GitHub에서 Actions를 허용하고 `Model release quality gate / evaluate`를 필수 검사로 지정하면 됩니다. 고정 실패를 CI에서 보여주려면 `--mode local`을 `--mode scenario`로 변경합니다. pull_request_target이나 쓰기 권한은 사용하지 않습니다. **이번 작업에서는 원격 푸시 및 Actions 실제 실행을 하지 않았습니다.**

## API

| API | 역할 |
|---|---|
| POST /datasets | multipart file CSV 검증·불변 버전 등록 |
| POST /datasets/sample | 샘플 등록/재사용 |
| GET /datasets?version=SHA256 | 버전으로 찾기 |
| GET /datasets/{id} | 사례·부모 버전·원본 출처 |
| POST /run-specs | 유효 설정·지문 조회, 평가 실행 없음 |
| POST /runs | Idempotency-Key 필수, 202 + run_id |
| GET /runs/{id} | 상태·스냅샷·지표·비교 원문 |
| POST /runs/{id}/reviews | 완료 실행의 승인/보류 기록 |
| GET /runs/{id}/reviews | 검토 이력 조회 |
| POST /runs/{id}/analyses | 별도 작업, 202 + analysis_id |
| GET /runs/{id}/analyses | 분석 상태·설정·결과·오류 |
| POST /runs/{id}/dataset-versions | 선택 회귀 사례로 새 버전 |

```bash
curl -X POST http://localhost:8000/datasets/sample
curl -X POST http://localhost:8000/runs \
  -H 'Content-Type: application/json' -H 'Idempotency-Key: demo-001' \
  -d '{"dataset_id":"DATASET_ID","mode":"scenario","commit_sha":"demo-sha","policy":{"refund_min_recall":0.8,"refund_max_drop":0.1}}'
curl http://localhost:8000/runs/RUN_ID
curl -X POST http://localhost:8000/runs/RUN_ID/reviews \
  -H 'Content-Type: application/json' \
  -d '{"reviewer":"검토자","decision":"hold","reason":"환불 재현율 하락 및 두 회귀 원문 확인"}'
curl -X POST http://localhost:8000/runs/RUN_ID/analyses \
  -H 'Content-Type: application/json' -d '{"provider":"local"}'
curl http://localhost:8000/runs/RUN_ID/analyses
curl -X POST http://localhost:8000/runs/RUN_ID/dataset-versions \
  -H 'Content-Type: application/json' \
  -d '{"base_dataset_id":"DATASET_ID","case_ids":["eval-008","eval-009"]}'
```

화면은 `http://localhost:8080/?run=RUN_ID`로 CLI의 실행 결과도 열 수 있습니다. CSV는 UTF-8(BOM 허용), 헤더 case_id,text,expected_label이며 필수 값 누락·중복 ID·허용되지 않은 라벨은 422 + 행 번호·원인을 반환합니다. 빈 세트 거부, 최대 2MB. `data/train.csv`와 `evaluation.csv`의 원문은 분리되어 있습니다.

동일 멱등 키·동일 유효 요청은 기존 실행, 다른 요청은 409입니다. 큐 실패는 503과 dispatched=false로 남겨 같은 키로 재요청할 수 있습니다. DB 커밋·Redis 전송 사이 장애로 중복 전달될 수 있으나 예측 유니크 제약과 실행 행 잠금이 중복 저장을 막습니다. 2×전체 사례 수가 채워져야 완료됩니다. RQ 평가 2회·분석 1회 추가 재시도, 재시도 시 failed → running 가능. 강제 종료된 워커의 RQ 상태를 DB로 동기화하는 별도 감시자는 포함하지 않았습니다.

## 검토용 실패 분석

대상은 **기준 정답·후보 오답 사례만**입니다. 기본 `provider=local`은 정답→후보 라벨과 건수를 집계하며 **AI 추론이 아닙니다**. 선택 `provider=huggingface`는 HF_TOKEN, HF_ANALYSIS_MODEL_ID(없으면 기존 HF_MODEL_ID)를 재사용합니다. 분류와 대화 모델이 지원하는 작업이 다를 수 있어 분석 전용 ID를 지정할 수 있습니다.

HF 분류는 `candidate_config={"adapter":"huggingface","model_id":"..."}` 또는 기존 candidate_adapter=huggingface로 선택합니다. 토큰은 서버 환경변수에서만 읽고 스냅샷에 저장하지 않습니다. **HF 분류·생성 실제 호출은 미검증**이며 모든 AI 테스트는 가짜 공급자로 실행했습니다.

분석은 RQ 별도 작업·별도 테이블이며 품질 판정/최종 결정을 수정하지 않습니다. 고정 system 지시와 JSON untrusted_inquiries 데이터를 분리하고 **도구를 제공하거나 출력의 지시를 실행하는 루프가 없습니다**. 문의는 React 텍스트로 렌더링합니다. 엄격 Pydantic 스키마·추가 필드 금지·길이 제한·근거 ID의 회귀 대상 포함·중복 여부를 검사합니다. 세트에 있어도 회귀 대상이 아닌 ID를 인용하면 failed입니다. 최대 회귀 100건, 입력 40,000자 제한을 넘으면 실패합니다.

AI 응답 계약 예시(실제 분석 결과가 아님):

```json
{"patterns":[{"pattern":"복합 배송 지연·환불 문의가 배송으로 치우친 가설","evidence_ids":["제공된 회귀 사례 ID"],"improvement_hypotheses":["복합 의도 예시를 학습에 추가하고 별도 세트로 재검증"]}]}
```

고정 샘플의 관측 회귀는 **환불→기타**이며 위 복합 의도를 관측했다고 주장하지 않습니다. 스키마와 ID 검증은 가설의 사실성을 보장하지 않으므로 화면에 검토용으로 표시합니다.

## 다음 평가 세트 보존

기준 세트를 복제하고 선택 회귀 사례를 포함해 parent_id가 있는 자식 버전을 만듭니다. 원본 사례·버전·실행 결과를 바꾸지 않습니다. `(양끝 공백 제거한 원문, 기대 라벨)`로 중복을 제거하고 이미 있는 원문도 새 버전의 case_sources에 원본 실행 ID·사례 ID를 기록합니다. 같은 ID의 다른 원문에는 새 ID를 부여합니다. 같은 부모·실행·선택 집합은 같은 자식 ID를 반환합니다.

등록 버전은 CSV 바이트 SHA256, 파생 버전은 부모 ID·원본 실행·정렬 선택 집합의 SHA256입니다. 고정 시나리오는 원래 샘플 CSV 버전만 지원하며 새 세트는 실제 로컬 평가에 사용합니다.

## ERD와 제약

```mermaid
erDiagram
    datasets ||--o{ datasets : parent_version
    datasets ||--|{ cases : contains
    datasets ||--o{ runs : evaluates
    runs ||--o{ predictions : produces
    cases ||--o{ predictions : predicted
    runs ||--o{ reviews : human_decision
    runs ||--o{ analyses : advisory_only
    datasets ||--o{ case_sources : tracks
    cases ||--o{ case_sources : copied_case
    runs ||--o{ case_sources : source_run
    datasets {
        string id PK
        string name "UNIQUE(name,version)"
        string version "immutable SHA256"
        string parent_id FK
    }
    cases {
        int id PK
        string dataset_id FK
        string case_id "UNIQUE(dataset_id,case_id)"
        string text
        string expected_label
    }
    runs {
        string id PK
        string dataset_id FK
        string idempotency_key UK
        string request_hash
        string status "CHECK queued/running/succeeded/failed"
        boolean dispatched
        json snapshot "SHA,versions,settings,policy,hashes"
        json result "system recommendation and metrics"
    }
    predictions {
        int id PK
        string run_id FK "UNIQUE(run_id,case_id,model_role)"
        int case_id FK
        string model_role
        string label
    }
    reviews {
        int id PK
        string run_id FK
        string reviewer
        string decision
        string reason "hold requires reason by API"
        string created_at
    }
    analyses {
        string id PK
        string run_id FK "UNIQUE(run_id,config_hash)"
        string config_hash
        json config "model and prompt version/hash"
        string status "CHECK queued/running/succeeded/failed"
        json result "validated advisory JSON"
        string error
    }
    case_sources {
        int id PK
        string dataset_id FK "UNIQUE(dataset_id,source_run_id,source_case_id)"
        int case_id FK
        string source_run_id FK
        string source_case_id "original external case ID"
    }
```

DB FK·유니크 제약은 관계와 재시도 중복을 보호합니다. 완료 후 검토·분석·세트 생성, 보류 사유 필수, 근거 대상 일치는 API/작업에서 검증합니다. Macro F1은 네 라벨을 항상 포함하고 표본 0 클래스 F1은 0입니다. 클래스 재현율은 표본 0이면 null/평가 불가. 환불 0건은 자동 통과하지 않습니다. 승인 권고는 설정한 환불 정책 통과를 뜻합니다.

## 테스트·검증·구조

```bash
pytest tests -q
python -m scripts.demo_extensions
```

demo_extensions는 먼저 CLI로 reports/scenario/report.json, reports/local/report.json을 만든 후 실행합니다. 실제 HTTP로 분석·검토·새 버전·중복 방지·원본 보존을 검증해 reports/demo-evidence.json에 저장합니다.

- 기존 테스트: CSV 오류, 멱등 재요청·키 충돌, 큐 실패 재요청, 워커 재시도·부분 결과 복구, 환불 기준·환불 없음, 완료 전 검토 거부, 학습/평가 분리.
- 추가 테스트: CLI 0/1/2·JSON/Markdown 저장, 동일 PR·표시 이름·실제 설정, AI 스키마/근거 ID 거부, 원문 지시를 데이터로 전달·도구 미제공, 분석 오류 시 판정·리뷰 유지, 분석 큐 재요청, 새 세트 중복 방지·출처·원본 보존, 마이그레이션 업/다운 데이터 보존.
- 결과 기록: reports/VALIDATION.md, reports/demo-evidence.json, reports/demo-ui.jpg 및 CLI 보고서.
- 이번 환경에는 Docker 실행 파일이 없어 **Compose·실제 PostgreSQL/Redis/RQ 통합 실행은 미검증**입니다. SQLite + thread 실제 HTTP, 워커 함수, 마이그레이션, 프런트 빌드를 검증했습니다. GitHub Actions·외부 HF 실제 호출도 미검증입니다.

| 경로 | 구현 / 기술 |
|---|---|
| backend/main.py | FastAPI·Pydantic API, 멱등성·리뷰·분석·세트 버전 |
| backend/db.py, migrations | SQLAlchemy·PostgreSQL·Alembic |
| backend/models.py, specs.py | 어댑터 Protocol, 키워드, 문자 n-gram TF-IDF + Logistic Regression, HF, 설정 지문 |
| backend/evaluation.py, analysis.py | Redis + RQ 작업, sklearn 지표·환불 판정·검토용 분석 |
| frontend | React + TypeScript + Vite 한국어 UI |
| scripts | PR CLI, 실제 HTTP 데모 검증 |
| .github/workflows/pr-quality.yml | PR head 검증, Summary·Artifact·DB 체크포인트 |
| tests | pytest·FastAPI TestClient·가짜 AI 공급자 |

외부 배포·원격 푸시·저장소 공개는 이번 추가 개발에서 수행하지 않았습니다.

참고: [RQ 재시도](https://python-rq.org/docs/exceptions/), [HF 추론 클라이언트](https://huggingface.co/docs/huggingface_hub/package_reference/inference_client), [GitHub Actions 변수](https://docs.github.com/en/actions/reference/workflows-and-actions/variables).

## 3차 개발: 요구사항 추적·재검증·릴리스 증빙

요구사항·정책은 **불변 버전**으로 저장합니다. ID와 버전이 같은데 필드가 달라지면 409입니다. 개정은 새 버전 등록으로만 가능합니다. 요구사항 필드는 ID, 버전, 제목, 검증 조건, 담당자, 상태(draft/active/retired), 필수 여부, 정책 ID·버전입니다. 수치 기준의 권위 있는 값은 연결된 정책의 config이며 검증 조건은 사람을 위한 설명입니다.

`REQ-REFUND-001 v1`은 후보 환불 재현율 **85% 이상**, 기준 대비 하락 **5%p 이하**를 `POL-REFUND-001 v1`에 연결합니다. `POST /requirements/sample` 또는 화면의 예시 등록으로 등록합니다. 요구사항을 평가에 전달하면 연결된 정책을 사용합니다. 여러 요구사항은 최소 재현율의 최댓값·허용 하락의 최솟값으로 통합해 기존 `compare()`를 실행하며 각 요구사항도 같은 로직으로 별도 판정합니다. 이 경우 일반 policy 인자보다 요구사항 정책이 우선합니다.

실행 스냅샷과 run_requirements에 요구사항 정의·정책 버전을 복사하고, 워커가 관측값·판정·위반 사례 ID를 **완료 시점에 저장**합니다. 조회 시 최신 정책으로 재계산하지 않습니다. 예전 실행에 요구사항을 사후 소급해 붙이지 않습니다. 연결된 완료 평가가 없으면 **미검증**, 환불 표본 0건이면 **평가 불가**입니다.

### 요구사항 정의·근거 테스트

| ID | 버전 / 검증 조건 | 근거 테스트 |
|---|---|---|
| REQ-REFUND-001 | v1: 환불 재현율 ≥85%, 하락 ≤5%p | test_requirement_policy_snapshots_survive_revision, test_required_nonpass_blocks_release_approval |
| REQ-TRACE-001 | 실행 시점 요구사항·정책·판정 보존 | test_requirement_policy_snapshots_survive_revision |
| REQ-REGRESSION-001 | 원본 실행·사례·대상 세트 버전 연결, 중복 없음 | test_regression_links_deduplicate_without_changing_dataset |
| REQ-COMPARE-001 | 같은 세트·정책에서만 직접 지표 증감 제공 | test_dataset_or_policy_version_change_disables_direct_comparison |
| REQ-REVIEW-001 | 필수 실패/미검증/평가 불가이면 릴리스 일반 승인 제한 | test_required_nonpass_blocks_release_approval, test_run_only_review_cannot_override_release_gate |
| REQ-EVIDENCE-001 | 보고서 ID·버전·지표가 저장된 실행과 일치, 내보낸 증빙 불변 | test_same_conditions_correction_comparison_review_and_frozen_report |
| REQ-HOLDOUT-001 | 재현 사례와 수정 미사용·독립 평가 성능 분리 | test_holdout_with_used_cases_is_not_independent, test_separate_unused_holdout_is_reported_independently |

위 표에서 REQ-REFUND-001은 API에 등록하는 모델 품질 요구사항입니다. 나머지 ID는 구현 기능의 추적성 정의이며 임의의 수치 정책에 매핑해 DB에 등록하지 않습니다.

### 실행 명령과 3분 데모

기존 DB에서도 먼저 증분 마이그레이션을 적용합니다. 기존 평가·리뷰는 보존됩니다.

```bash
alembic upgrade head
QUEUE_MODE=thread uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 다른 터미널: 실제 HTTP 전체 흐름과 파일 생성
python -m scripts.demo_traceability
pytest tests -q
```

Compose는 기존 `docker compose up --build -d`를 그대로 사용합니다. 화면 빌드도 `cd frontend && npm ci && npm run build`와 동일합니다. 스크립트는 `reports/traceability/demo.json`, `original-pr.json/md`, `repaired-pr.json/md`, `release.json/md`를 생성합니다. 결과 화면 주소는 demo.json의 url에 저장됩니다.

1. **0:00–0:30** 화면 상단 `예시 요구사항 등록` → REQ-REFUND-001 v1 선택. 적용 기준 85%·5%p와 미검증 표시를 확인합니다.
2. **0:30–1:00** `1. 환불 기준 위반 평가`. **시나리오 데모** 정확도 기준 60%·후보 85%, 후보 환불 60% → 요구사항 실패. 근거 실행 버튼과 eval-008/009 원문을 확인합니다.
3. **1:00–1:30** 두 사례를 선택하고 `2. 선택 사례 회귀 연결`. 기존 세트에 있는 원문이므로 **사례 추가 0건·출처 연결 2건**, 버전 유지입니다.
4. **1:30–2:00** `3. 동일 조건 수정 후보 평가` → `4. 릴리스 검토 생성`. 같은 데이터셋·정책에서 후보 정확도 **85% → 95%**, 환불 **60% → 100%**, 재현 사례 2건 통과를 확인합니다.
5. **2:00–2:30** 시스템 통과와 검토자 결정을 구분해 사유와 일반 승인을 저장합니다. 실패 실행으로 릴리스를 만들면 일반 승인은 제한됩니다(API 409). 보류 사유를 기록할 수 있습니다.
6. **2:30–3:00** `6. 릴리스 검토 보고서 내보내기` → JSON·Markdown 다운로드. 요구사항/정책 버전, 두 실행 ID·커밋·세트·모델 설정, 위반 기준, 재현 사례, 검토 결정·사유를 확인합니다.

`data/scenario_repaired.json`은 두 환불 회귀만 수정한 **별도 고정 예측**입니다. 실제 모델 개선으로 해석하지 않습니다. 수정에 사용하지 않은 18건은 정확도 94.4%, 환불 100%(3건)로 표시하지만 **독립 세트는 아닙니다**. 별도 독립 평가 실행이 없으면 미검증입니다. 수정한 사례의 통과를 일반화 성능으로 표시하지 않습니다.

### 추가 API / CLI

| API | 역할 |
|---|---|
| POST /policies | 정책 ID·버전·수치 config 불변 등록 |
| POST /requirements, POST /requirements/sample | 정의 버전 등록, 예시 생성 |
| GET /requirements | 전체 요구사항 버전 목록 |
| GET /requirements/{identifier}/versions/{version} | 실행 시점 기준·관측값·판정·위반 원문·출처 |
| POST /runs/{id}/regression-links | 기존 대상 세트 사례에 출처만 연결 |
| POST /releases, GET /releases, GET /releases/{id} | 최초/수정/독립 실행과 요구사항 범위·비교·추적표 |
| POST /releases/{id}/reviews | 기존 reviews 테이블을 재사용해 릴리스 결정 및 근거 저장 |
| POST /releases/{id}/exports | JSON·Markdown 증빙 스냅샷 생성 |
| GET /release-exports/{id}?format=json 또는 markdown | 저장된 증빙 다운로드 |

평가·PR CLI에 요구사항을 연결하는 예시:

```bash
curl -X POST http://localhost:8000/requirements/sample
python -m scripts.pr_check --dataset-version sample --commit-sha scenario-original-demo \
  --mode scenario --scenario-variant original --requirement REQ-REFUND-001@1 \
  --output-dir reports/trace-original
python -m scripts.pr_check --dataset-version sample --commit-sha scenario-repaired-demo \
  --mode scenario --scenario-variant repaired --requirement REQ-REFUND-001@1 \
  --output-dir reports/trace-repaired
```

기존 POST /runs의 추가 필드:

```json
{"dataset_id":"DATASET_ID","mode":"scenario","scenario_variant":"repaired","commit_sha":"scenario-repaired-demo","requirements":[{"identifier":"REQ-REFUND-001","version":1}]}
```

릴리스 생성 예시:

```json
{"name":"환불 수정 검토","initial_run_id":"INITIAL_RUN_ID","candidate_run_id":"CANDIDATE_RUN_ID","requirements":[{"identifier":"REQ-REFUND-001","version":1}],"reproduction_sources":[{"source_run_id":"INITIAL_RUN_ID","source_case_id":"eval-008"}]}
```

reproduction_sources는 먼저 대상 세트에 CaseSource로 연결되어야 합니다. 없는 원문을 기존 세트에 삽입하지 않으며 기존 dataset-versions API로 새 버전을 만든 뒤 사용할 수 있습니다. 버전이 달라지면 전체 정확도·환불 증감 비교는 제한하고 원문 재현 결과만 별도 제공합니다.

직접 비교 조건은 두 실행 완료, **같은 테스트 세트 버전·같은 정책 수치와 버전·같은 평가 모드·같은 기준 모델 설정**입니다. 다르면 `comparison.allowed=false`, deltas=null과 제한 사유를 반환합니다. 양쪽 원래 지표와 설정은 조회할 수 있습니다.

`holdout_run_id`는 별도 독립 평가 근거를 연결하는 선택 필드입니다. 수정 사용 원문 중복 없음, 별도 세트 버전, 같은 후보 설정·커밋·정책인지 검사합니다. 불일치는 평가 불가입니다. 이 검사는 제공된 재현 출처 범위에 한하며, 사람의 미기록 학습 사용이나 의미가 비슷한 문장의 누출까지 증명하지 않습니다.

일반 승인은 **해당 릴리스에 포함된 필수 요구사항의 정확한 버전**이 모두 통과하고 수정 후보가 완료된 경우에만 가능합니다. draft/retired는 통과로 계산하지 않습니다. 제한 시 API 409에 restrictions를 포함하고 UI에서 사유·승인 비활성화를 표시합니다. 별도 독립 평가까지 반드시 통과해야 한다는 추가 정책은 현재 요구하지 않으며, 독립 미검증 상태를 분명히 표시합니다.

기존 `/runs/{id}/reviews`의 실행 단독 기록은 릴리스 승인을 대체하지 않습니다. 릴리스 검토에는 같은 reviews 테이블의 release_id, run_id와 evidence JSON(최초/후보/독립 실행 ID, 요구사항 판정)을 저장합니다. 내보낸 release_exports는 생성 시점의 요구사항·실행·결정 전체를 저장하여 이후 정책 개정·추가 결정에 따라 변하지 않습니다. 새로운 검토를 반영하려면 새 보고서를 생성합니다.

### 확장 ERD

```mermaid
erDiagram
    policy_versions ||--o{ requirement_versions : binds_policy_version
    requirement_versions ||--o{ run_requirements : snapshotted
    runs ||--o{ run_requirements : evaluates
    datasets ||--o{ runs : evaluates_version
    runs ||--o{ case_sources : original_regression
    datasets ||--o{ case_sources : target_version
    cases ||--o{ case_sources : existing_or_copied_case
    runs ||--o{ releases : initial_candidate_holdout
    releases ||--o{ reviews : scoped_decision
    runs ||--o{ reviews : evidence_run
    releases ||--o{ release_exports : frozen_export
    policy_versions {
        int id PK
        string identifier "UNIQUE(identifier,version)"
        int version
        json config "immutable thresholds"
    }
    requirement_versions {
        int id PK
        string identifier "UNIQUE(identifier,version)"
        int version
        string title
        string verification_condition
        string owner
        string status
        boolean mandatory
        int policy_id FK
    }
    run_requirements {
        string run_id PK,FK
        int requirement_id PK,FK
        json snapshot "requirement and policy version"
        json result "stored numeric verdict and observations"
    }
    releases {
        string id PK
        string initial_run_id FK
        string candidate_run_id FK
        string holdout_run_id FK
        json requirements "immutable definition snapshots"
        json reproduction_sources "validated source references"
    }
    reviews {
        int id PK
        string run_id FK
        string release_id FK "nullable for legacy run-only review"
        json evidence "saved basis IDs and verdicts"
        string decision
        string reason
    }
    release_exports {
        string id PK
        string release_id FK
        json snapshot "immutable export-time evidence"
        string markdown
        string created_at
    }
```

release.requirements와 reproduction_sources는 관계 FK 대신 API로 검증한 **JSON 스냅샷**입니다. 실행별 요구사항 연결은 복합 PK로 중복을 막습니다. CaseSource의 기존 `(dataset_id, source_run_id, source_case_id)` 유니크 제약을 그대로 사용합니다. DB를 직접 변경하는 관리 작업까지 막는 불변 트리거는 없으며 불변성은 공개 API의 생성 전용 인터페이스와 저장된 스냅샷으로 보장합니다.

이번 검증은 SQLite + thread 실제 HTTP·화면·CLI, Alembic 0003, pytest, 프런트 빌드에서 수행했습니다. Docker/PostgreSQL/Redis/RQ 실제 통합, GitHub Actions, HF 외부 호출은 이전과 마찬가지로 미검증이며 원격 푸시·외부 배포를 하지 않았습니다. 자세한 변경 파일과 실측은 `reports/traceability/VALIDATION.md`를 참조하세요.

## IVD 확장: 시장별 문서 패키지·증빙·보완 대응

사용자가 지정한 현재 저장소에는 기존 IVD 모델과 HIV/COVID 가상 데이터가 없었습니다. 따라서 기존 FastAPI·SQLAlchemy Base/Session·Alembic·React·Markdown/JSON 내보내기 구성을 활용하되, 평가 실행에 강제 연결하지 않는 최소 `ivd_*` 도메인 테이블과 가상 메타데이터를 추가했습니다. 기존 제품 데이터를 재사용했다고 주장하지 않습니다. 기존 AI 모델 평가와 요구사항·릴리스 기능은 유지합니다.

화면: **http://localhost:8080/?ivd=1**. 가상 HIV 항원·항체 검사 제품과 COVID-19 항원 검사 제품만 제공하며 실제 제품 성능·시험 결과·등급을 생성하지 않습니다.

### 공식 근거 확인 범위 (2026-11-24)

| 시장 | 근거·버전 | 확인 결과 / 남은 항목 |
|---|---|---|
| EU | Regulation (EU) 2017/746, CELEX 32017R0746 / 통합문 02017R0746-20250110 | EUR-Lex 원문에서 번호·문서 제목 대조. Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Annex II 6 및 Annex XIII 성능평가 참조 확인. 제품별 분류·적용·경로는 미확정 |
| 국내 | 체외진단의료기기 허가ㆍ신고ㆍ심사 등에 관한 규정 / 식약처고시 제2026-58호, 시행 2026-08-10 | 국가법령정보센터에서 제목·버전, 식약처 공고에서 개정 설명 확인. 첨부 전문의 조항별 원문·별표 대조는 미확인 |
| 국내 로컬 데모 | VIRTUAL-KR-001 / demo-v1 | **별도 가상 검토 기준**. 위 고시의 적용성을 확정한 데이터가 아님 |

- [EUR-Lex 원 제정문](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746)
- [EUR-Lex 확인한 통합문](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110)
- [국가법령정보센터 고시](https://www.law.go.kr/admRulLsInfoP.do?admRulSeq=2100000283814)
- [식약처 개정 공고](https://www.mfds.go.kr/law/board/boardDetail.do?brdId=data0008&menuKey=28&seq=15186)

`data/ivd_sources.json`에 공식 URL·제목·법령 번호·문서 버전·확인일·확인 범위·미확인 목록을 기록했습니다. 원문을 확인했다는 것은 특정 제품에 적용된다는 뜻이 아닙니다. 이는 전체 인허가 요구사항을 망라하는 템플릿이 아니라 **5개 섹션을 묶는 검토 시작점**입니다. 분류·경로·면제·개별 적용 여부는 검토자가 제품 정보와 최신 공식 근거를 대조해야 합니다.

### 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| IVD-SOURCE-001 | 미확인 근거의 등급·경로·적용 자동 확정 금지 | test_unverified_source_never_auto_confirmed |
| IVD-MAP-001 | 요구사항→문서 개정본→증빙 개정본→상태, 제품 ID 검증 | test_cross_product_documents_evidence_rejected |
| IVD-NA-001 | 해당 없음에 검토자 판단 근거 필수 | test_not_applicable_requires_reason |
| IVD-SUP-001 | 요청→답변 등록/재검토 대기→재검토→종결 순서, 열린 건 완료 제한 | test_full_supplement_cycle_and_open_request_blocks_completion |
| IVD-VERSION-001 | 증빙·문서 교체는 새 패키지 버전, 영향 요구사항 재검토 필요, 이전 참조 보존 | test_revision_preserves_previous_package_and_market_independence |
| IVD-EXPORT-001 | 키 없이 초안/완료 JSON·Markdown, 상태·미해결·가상 워터마크 포함 | test_draft_export_frozen_and_without_key |
| IVD-AI-001 | AI 문장별 문서·증빙 ID를 해당 패키지 범위에서 검증, 수정 저장 시 재검증 | test_ai_sentence_citations_package_scope, test_edited_ai_reply_revalidated_on_save |
| IVD-MIGRATION-001 | 기존 평가·리뷰를 보존하는 0004 업/다운 | test_ivd_migration_preserves_existing_data_and_enforces_evidence_links |

패키지에는 시장별 `EU-OVERVIEW-001`, `EU-INTENDED_USE-001`, `EU-PERFORMANCE-001`, `EU-LABELING-001`, `EU-EVIDENCE_INDEX-001` 또는 KR 접두어 요구사항이 생성됩니다. 각 항목에 근거 스냅샷·조항·필수 여부·적용 여부·검토자·판단 사유를 저장합니다. 상태는 **검토 필요 / 자료 누락 / 검토 중 / 충족 / 해당 없음**이며 증빙·문서 교체의 재검토 플래그는 화면에서 **재검토 필요**로 표시합니다.

### 마이그레이션과 실행

```bash
alembic upgrade head
# 0001 → 0002 → 0003 → 0004
QUEUE_MODE=thread uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 다른 터미널
python -m scripts.demo_ivd
pytest tests -q
cd frontend
npm ci
npm run build
cd ..
python -m http.server 8080 --bind 127.0.0.1 --directory frontend/dist
```

PowerShell은 `$env:QUEUE_MODE='thread'`로 설정합니다. Compose 실행은 기존 `docker compose up --build -d`와 동일합니다. IVD 작업은 내부 메타데이터·사람 검토 API이며 모델 평가 RQ 작업과 별개입니다. 선택 AI 초안만 HF 호출을 사용합니다.

### 두 제품의 로컬 데모

`python -m scripts.demo_ivd`는 실제 HTTP로 아래 흐름을 수행합니다. API 키는 필요 없습니다.

1. 가상 HIV·COVID 데이터 등록. HIV EU 패키지와 HIV 국내·COVID 국내 패키지를 각각 생성합니다. 국내는 별도 **가상 검토 기준**을 명시합니다.
2. HIV EU의 성능평가 자료 누락 확인 → 특정 요구사항에 보완 요청(사유·담당자·기한) → 초안 v1 내보내기.
3. 성능 자료는 가상 파일 메타데이터만 등록하고 문서 새 개정본을 작성합니다. 새 패키지 v2로 연결하면 해당 요구사항이 재검토 필요가 됩니다.
4. 검토자가 가상 제품 내부 검토 판단과 5개 자료의 적용·개정본을 확인합니다. 보완이 열려 있는 동안 완료 요청이 **409**인지 확인합니다.
5. 키 없는 변경 목록을 확인하고 수동 답변을 저장합니다. **재검토 대기→재검토→검토자 종결**을 거쳐 내부 검토 완료 후 v2 JSON·Markdown을 내보냅니다.
6. HIV 국내와 COVID 국내 패키지의 문서·증빙·상태가 바뀌지 않았는지 비교합니다. 이전 EU v1은 원래 문서·증빙 참조와 보완 상태를 보존합니다.

화면에서는 제품·시장 선택 후 저장된 패키지를 열고, 출처·버전·적용·상태 추적표를 확인할 수 있습니다. 매핑과 검토자 판단, 증빙 등록, 새 버전 생성, 보완 답변/재검토/종결, 초안·완료본 내보내기 버튼을 제공합니다. 문서 새 개정본 등록은 API로 제공됩니다. 가상 제품의 분류 검토 입력은 **실제 규제 등급 확정과 구분**하며 화면에도 이를 명시합니다.

내보내기 파일:

- `reports/ivd/hiv-eu-v1-draft.md` / `.json`
- `reports/ivd/hiv-eu-v2-reviewed.md` / `.json`
- `reports/ivd/covid-kr-v1-draft.md` / `.json`
- `reports/ivd/hiv-kr-v1-draft.md` / `.json`
- `reports/ivd/source-verification.json`, `demo.json`, `ui-package.jpg`

완료는 가상 메타데이터에 대한 **내부 검토 완료**입니다. 가상 검토 모드에서는 실제 규제 상태를 계속 **규제 검토 필요**로 표시합니다. 임상 성능 검증이나 규제기관 허가·인증을 의미하지 않습니다.

### IVD API

모두 `/ivd` 접두어입니다. 세부 계약은 FastAPI `/docs`를 참조하세요.

| API | 용도 |
|---|---|
| POST /sample, GET /products, GET /sources | 가상 메타데이터·제품·공식 출처 확인 목록 |
| GET /products/{id}/materials | 제품별 문서·증빙의 모든 개정본 |
| POST /products/{id}/documents | 섹션 문서 새 개정본(내용·등록 인용 범위) |
| POST /products/{id}/evidence | 증빙 등록/개정. 기존 키는 최신 previous_id 필수 |
| POST /packages, GET /packages, GET /packages/{id} | 제품·시장별 패키지 생성/필터/조회 |
| POST /packages/{id}/regulatory-review | 검토자의 등급·경로·근거 판단. 미확인 공식 출처는 실제 확정 거부 |
| PATCH /packages/{id}/requirements/{key} | 문서 ID·증빙 개정본 ID·적용·검토 상태·사유 |
| POST /packages/{id}/versions | 문서/증빙 교체로 자식 버전 생성, 영향 항목 재검토 |
| GET /packages/{id}/compare/{other_id} | 같은 제품·시장·패키지 계열의 변경 섹션·증빙·상태·열린 보완 |
| POST /packages/{id}/requests | 요구사항/섹션 보완 요청 |
| POST /requests/{id}/answer | 답변·증빙 저장, 재검토 대기 |
| POST /requests/{id}/start-review, POST /requests/{id}/close | 재검토 시작, 확인·판단 근거로 종결 |
| POST /requests/{id}/draft | 기본 manual=변경 목록만, 선택 huggingface=검토용 AI 초안 |
| POST /packages/{id}/complete | 필수 누락·미확정·미검토·열린 보완 시 409 + unresolved |
| POST /packages/{id}/exports, GET /exports/{id}?format=json 또는 markdown | 초안/완료본의 고정된 증빙 내보내기 |

같은 제품의 증빙 ID는 KR/EU에서 재사용할 수 있지만 적용 판단과 검토 상태는 각 패키지에 저장합니다. 다른 제품의 문서·증빙, 다른 시장 요구사항 키, 다른 제품/시장 계열의 비교는 서버에서 거부합니다. 완료했거나 자식 버전이 생긴 부모는 수정할 수 없습니다.

증빙만 등록하면 영향 참조 목록을 반환하고 기존 패키지는 바꾸지 않습니다. `/versions`에서 실제로 교체 연결한 요구사항을 재검토 필요로 전환합니다. 새 문서 중 제품 개요·사용 목적이 바뀌면 분류·경로 검토도 초기화합니다. 보완은 origin_id를 유지해 버전별 복제하고 이전 버전의 답변·상태를 바꾸지 않습니다. 교체 대상의 오래된 증빙을 인용하는 열린 답변은 새 버전에서 재답변하도록 초기화합니다. 종결된 답변의 과거 인용은 원래 참조 그대로 보존합니다. 내보내기에는 부모부터 현재까지의 검토 이벤트를 포함합니다.

### 선택 AI 초안과 제한

기존 HF_TOKEN과 HF_ANALYSIS_MODEL_ID(없으면 HF_MODEL_ID)를 재사용합니다. 도구를 제공하지 않으며 요청 사유·문서 내용은 지시가 아닌 데이터로 전달합니다. 출력은 `sentences[].text`와 `citations[].{kind,id}` 스키마로 검증합니다. ID는 해당 패키지의 문서·증빙 개정본만 허용합니다. 검토자가 수정한 draft를 answer API에 전달하면 문장별 인용을 다시 검사하고 저장 답변과 문장 내용이 같은지도 확인합니다. 원문 내용의 진실성·규제 충분성을 ID 검증만으로 보장할 수는 없습니다.

기본 manual 경로는 AI 문장을 생성하지 않고 확인된 변경 목록을 반환합니다. 키 없이 수동 답변·전체 내보내기가 동작합니다. AI 오류는 매핑·검토·보완 상태를 바꾸지 않습니다. AI 실제 외부 호출은 미검증이고 가짜 공급자로 성공·잘못된 근거 ID·수정 후 저장을 테스트했습니다.

### IVD 확장 ERD

```mermaid
erDiagram
    ivd_products ||--o{ ivd_documents : immutable_revisions
    ivd_products ||--o{ ivd_evidence : immutable_revisions
    ivd_products ||--o{ ivd_packages : market_packages
    ivd_packages ||--o{ ivd_packages : parent_version
    ivd_packages ||--|{ ivd_mappings : requirement_trace
    ivd_documents ||--o{ ivd_mappings : exact_revision
    ivd_mappings ||--o{ ivd_mapping_evidence : links
    ivd_evidence ||--o{ ivd_mapping_evidence : exact_revision
    ivd_packages ||--o{ ivd_requests : supplement_history
    ivd_packages ||--o{ ivd_events : reviewer_audit
    ivd_packages ||--o{ ivd_exports : frozen_exports
    ivd_evidence ||--o{ ivd_evidence : previous_revision
    ivd_products {
        string id PK
        string name
        json metadata_json
        boolean fictional
    }
    ivd_documents {
        string id PK
        string product_id FK "UNIQUE product_id section revision"
        string section
        int revision
        string content
        string citation
    }
    ivd_evidence {
        string id PK
        string product_id FK "UNIQUE product_id evidence_key revision"
        string evidence_key
        int revision
        string previous_id FK
        string summary
        string citation
    }
    ivd_packages {
        string id PK
        string family_id "UNIQUE family_id version"
        string product_id FK
        string market
        int version
        string parent_id FK
        string status
        json regulatory_review
    }
    ivd_mappings {
        int id PK
        string package_id FK "UNIQUE package_id requirement_key"
        string requirement_key
        string section
        string document_id FK
        json source "title URL version checked_on verification"
        string clause
        string applicability
        string state
        boolean re_review
        string reviewer
        string rationale
    }
    ivd_mapping_evidence {
        int mapping_id PK,FK
        string evidence_id PK,FK
    }
    ivd_requests {
        string id PK
        string package_id FK
        string origin_id
        string requirement_key
        string section
        string reason
        string owner
        string due_date
        string status
        string answer
        json evidence_ids "server-validated revision IDs"
        string reviewer
        string closure_reason
    }
    ivd_events {
        int id PK
        string package_id FK
        string actor
        string action
        json payload
        string created_at
    }
    ivd_exports {
        string id PK
        string package_id FK
        json snapshot
        string markdown
        string created_at
    }
```

요구사항의 공식 출처는 외부 조회 시점의 JSON 스냅샷이며 새 패키지 생성 후 원본 출처 파일을 고쳐도 과거 패키지와 내보낸 증빙은 바뀌지 않습니다. DB 직접 관리자 수정까지 막는 트리거·전자서명·사용자 인증/권한 체계·실제 임상 자료 처리는 이번 로컬 포트폴리오 범위에 포함하지 않았습니다. 상세 실측과 미검증 항목은 `reports/ivd/VALIDATION.md`에 기록했습니다. 외부 배포·원격 푸시는 이번 IVD 개발에서 하지 않았습니다.


# IVD 변경 영향평가 · 시판 후 불만 · CAPA

모든 예시는 **가상 제품 · 검토용 예시**입니다. 합성 문서와 메타데이터만 사용합니다. 등록한 문서·증빙·제품 개정본을 연결하고 검토자의 판단을 보존하며, 실제 제품의 규제 적합성이나 보고 기한을 자동 결정하지 않습니다. 외부 기관 전송 기능은 없습니다.

## 실행과 마이그레이션

저장소 루트에서 기존 실행 환경을 사용합니다. Docker Compose는 시작 시 `alembic upgrade head`를 실행합니다.

```bash
pip install -r requirements.txt
python -m alembic upgrade head
python -m alembic current
QUEUE_MODE=thread python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

별도 터미널:

```bash
cd frontend
npm ci
npm run build
cd ..
python -m http.server 8080 --bind 127.0.0.1 --directory frontend/dist
```

PowerShell은 먼저 `$env:QUEUE_MODE='thread'`를 설정합니다. 기본 DB는 SQLite `local.db`이며 PostgreSQL은 `DATABASE_URL`로 선택합니다. 시각 기록은 UTC, 업무 날짜는 Asia/Seoul입니다. Windows용 시간대 데이터 `tzdata`를 의존성에 포함합니다.

`0005`는 제품 개정본·변경 요청·시장별 영향평가를 추가하고 기존 제품·패키지를 개정본 1에 연결합니다. `0006`은 로트·불만·CAPA·평가 계획·유통 자료·효과성 결과·이력·내보내기를 추가합니다. 다운그레이드는 새 테이블의 업무 데이터를 제거하므로 실제 자료가 있으면 먼저 백업해야 합니다. 테스트에서는 빈 신규 모듈을 내린 뒤 이전 모듈 데이터 보존을 확인합니다.

화면:

- 문서 패키지: `http://localhost:8080/?ivd=1`
- 제품 변경: `http://localhost:8080/?ivd_changes=1`
- 불만·CAPA: `http://localhost:8080/?pms=1`

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| CHG-001 | 요청 시 기준 제품 개정본·시장별 완료 패키지 고정, 승인 전 기존 자료 유지 | `test_name_impacts_markets_and_product_history`, `test_change_report_frozen_and_matches_revisions` |
| CHG-002 | 필드 규칙과 정확한 증빙 참조만 후보 생성, 미연결은 수동 확인 | `test_evidence_reference_impact_is_exact_and_idempotent`, 수동 확인 테스트 |
| CHG-003 | 시장별 판단 독립, 미확정·보완·수정 요청은 완료 제한 | `tests/test_ivd_changes.py`의 시장·보완·수정 요청 테스트 |
| CHG-004 | 기준 개정본/패키지 충돌 409, 확정 재전송 중복 방지, 원자적 시장 생성 | `test_actual_concurrent_confirmation_has_one_winner`, `test_package_baseline_conflict_without_product_revision_increment`, `test_multi_market_failure_rolls_back_product_and_packages` |
| PMS-001 | 미확인 로트 접수 후 제품·시장 검증하여 당시 개정본·문서 고정 연결 | `test_unknown_lot_confirmation_and_frozen_documents` |
| PMS-002 | 같은 제품·시장·확인 로트·유형의 대표 사건, 원본과 사건 수 분리 | `test_duplicate_receipts_and_root_cause_proof` |
| PMS-003 | 사실/가설/원인 분리, 원인 근거·검토자 필수, 보고 여부·기한 미확정 시작 | 위 원인 테스트, `test_reporting_source_and_deadline_not_automatic` |
| PMS-004 | 계획 사전 등록, 조치 실행 증빙과 효과성 결과 증빙 분리, 진행 변경은 종결 제한 | `test_plan_before_action_waiting_quantity_period_and_change_gate` |
| PMS-005 | 같은 기간·제품·시장·유형·로트 코호트의 사건/유통량으로 1,000개당 건수 산출 | `test_distribution_cohort_and_market_scope_are_validated` |
| PMS-006 | 수량 누락·관찰 미종료·로트 미확인·필수 조치/변경 미완료·결과 근거 누락은 평가 대기 | 계획/대기 테스트 |
| PMS-007 | 실패 시 재조치, 사전 계획 v2와 재평가 이력 보존, 같은 키 재전송 동일 결과 | `test_failed_effectiveness_rework_versioned_reassessment_and_idempotency` |
| PMS-008 | 토큰 없이 내보내기, 연결되지 않은 AI 인용 거부, 판정 변경 금지 | 위 재평가/내보내기 테스트, `test_ai_summary_rejects_unconnected_ids_without_workflow_change` |
| DB-006 | 새 모듈 마이그레이션과 이전 IVD 데이터 보존 | `test_pms_migration_preserves_ivd_revision_and_roundtrips` |

## 업무 규칙

변경 요청은 `초안 → 영향평가 → 재검토 → 내부 검토 완료`입니다. 재검토 중 수정 요청·답변 이력을 남길 수 있습니다. `기존 자료 유지`와 `해당 없음`은 판단 사유가 필요합니다. `개정 필요`에는 같은 제품·섹션의 더 높은 문서 개정본 또는 참조된 증빙의 후속 개정본이 필요합니다. 보완은 기준 패키지를 수정하지 않는 별도 작업 패키지에서 기존 보완 API를 재사용합니다. 확정은 제품 개정 번호의 조건부 갱신과 후속 패키지 생성을 한 트랜잭션으로 처리합니다. PostgreSQL의 행 잠금과 CAS를 사용하며, SQLite에서도 실제 동시 두 요청 중 하나만 성공하는 테스트를 실행합니다.

불만은 `확인 필요 / 조사 중`, CAPA는 `진행 중 / 종결`, 평가는 `평가 대기 / 기준 미달 / 통과`입니다. CAPA 종결 후 불만 접수 원본은 조사 기록으로 보존되고 CAPA의 종결 상태가 별도로 표시됩니다. 대표 사건은 같은 시장까지 확인하고 최초 접수일이 더 이른 원본을 지정합니다. 중복 접수는 삭제하지 않으며 사유·검토자를 이력에 저장합니다. 기간별 사건 분자는 대표 원본의 접수일을 기준으로 하여 다음 기간의 중복 접수를 새 사건으로 세지 않습니다. 미확인 로트가 해당 코호트에 포함될 가능성이 있으면 자동 통과하지 않습니다.

효과성 계획은 **필수 조치 또는 재조치 완료 전**에 등록합니다. 지표·전후 기간·로트 코호트·출처·허용 조치 후 발생률을 버전으로 저장하며, 조치 실행 기록이 사용한 계획 ID를 남깁니다. 관찰 시작일은 계획 등록일 이후여야 합니다. 유통 자료와 평가 결과는 기존 값을 덮어쓰지 않습니다. 수량 0은 계산 불가로 취급합니다. 분모는 같은 기간과 정확히 같은 로트 집합의 등록 유통 자료만 허용합니다. 결과에는 기준·분자 사건 ID·원본 건수·분모·증빙·검토자·시점을 고정합니다. 기준 미달은 재조치 항목을 자동 생성하고 새 계획을 완료 전에 등록하게 합니다. 최신 계획의 최신 평가가 통과해야 CAPA를 종결할 수 있습니다.

효과성 요청에는 `Idempotency-Key`가 필요합니다. `(CAPA ID, 키)`가 같고 본문이 같으면 기존 평가 ID·스냅샷을 반환합니다. 같은 키의 다른 본문은 409입니다. 데이터가 추가된 후 다시 평가하려면 새 키를 사용합니다. 과거 평가를 다시 계산하여 덮어쓰지 않습니다. 계획 개정 뒤에도 과거 키의 동일 요청은 원래 결과를 반환합니다.

가상 제품에서만 `synthetic:true`로 미래 접수·관찰 종료를 시연할 수 있으며 화면·보고서에 합성임을 표시합니다. 실제 경로는 미래 평가일을 거부합니다. 이 데모는 관찰 기간이 실제로 경과했거나 실제 유통·효과성을 검증했다는 뜻이 아닙니다.

## 주요 API

모든 경로는 `/ivd` 접두사이며 Swagger `/docs`에서 요청 스키마를 확인할 수 있습니다. 변경/조사/검토 작업에는 `reviewer`가 필수입니다. 최초 변경 요청은 `requester`를 받습니다.

| 메서드·경로 | 용도 |
|---|---|
| POST `/change-rules`, POST `/change-rules/sample` | 불변 버전의 필드-문서 연결 규칙 |
| GET `/products/{id}/revisions` | 확정 제품 개정본 |
| POST `/changes`, GET `/changes/{id}` | 기준 개정본·패키지를 고정한 변경 요청 |
| POST `/changes/{id}/assess`, `/start-review` | 연결 관계로 영향 후보 계산·재검토 시작 |
| POST `/changes/{id}/items/{item}/decision` | 개정/유지/해당 없음 판단 |
| POST `/changes/{id}/markets/{market}/decision` | 공식 근거·사유·검토자 시장 판단 |
| POST `/changes/{id}/markets/{market}/requests` | 별도 작업 패키지의 보완 요청 |
| POST `/changes/{id}/corrections`, `/corrections/{correction}/resolve` | 수정 요청·답변 |
| POST `/changes/{id}/approve`, `/exports` | 원자적 확정·고정 JSON/Markdown |
| POST/GET `/lots` | 제품·시장·번호별 유일 로트, 당시 문서 스냅샷 |
| POST/GET `/complaints` | 접수·목록 필터 `product_id,lot,market,status,owner` |
| GET `/complaints/{id}`, POST `/confirm-lot`, `/investigation`, `/duplicate`, `/reporting-review` | 상세·사후 로트·조사·사건 중복·보고 검토 (POST는 상세 경로 뒤에 추가) |
| POST `/complaints/{id}/capas`, `/capa-links` | 신규/기존 CAPA 연결 |
| GET `/capas/{id}`, POST `/capas/{id}/change-links` | CAPA와 기존 변경 요청 연결 |
| POST `/capas/{id}/actions`, `/actions/{action}/complete` | 조치·실행 증빙 |
| POST `/capas/{id}/plans`, `/distributions`, `/evaluations` | 사전 기준·유통 자료·효과성 평가 |
| POST `/capas/{id}/close` | 미완료 ID·사유를 포함한 409 또는 종결 기록 |
| POST `/complaints/{id}/summary` | 기본 `manual` 또는 선택 `huggingface` 내부 검토 요약 |
| POST `/complaints/{id}/exports`, GET `/pms-exports/{id}?format=json|markdown` | 로트 당시/최종 문서와 전체 이력 내보내기 |

평가 예:

```bash
curl -X POST http://localhost:8000/ivd/capas/CAPA_ID/evaluations \
  -H 'Content-Type: application/json' -H 'Idempotency-Key: capa-observation-01' \
  -d '{"reviewer":"내부 검토자","plan_id":"PLAN_ID","before_distribution_id":"BEFORE_ID","after_distribution_id":"AFTER_ID","result_evidence_ids":["EVIDENCE_ID"],"as_of":"2026-11-24","synthetic":false}'
```

선택 HF 요약은 기존 `HF_ANALYSIS_MODEL_ID`(없으면 `HF_MODEL_ID`)와 `HF_TOKEN`을 재사용합니다. 등록된 사실·명시적 가설/확인 원인·조치 기록을 입력 데이터로만 전달하고 도구를 제공하지 않습니다. 문장별 연결 근거 ID를 검증합니다. AI 결과는 상태/판정/기한을 저장하거나 변경하지 않습니다. 테스트는 가짜 공급자를 사용했으며 **실제 외부 AI 호출은 검증하지 않았습니다.** 기본 업무·요약 원문 조회·내보내기는 키가 필요 없습니다.

## 갱신 ERD

```mermaid
erDiagram
    IVD_PRODUCT ||--o{ PRODUCT_REVISION : immutable
    IVD_PRODUCT ||--o{ DOCUMENT : revisions
    IVD_PRODUCT ||--o{ EVIDENCE : revisions
    PRODUCT_REVISION ||--o{ PACKAGE : frozen_product
    PACKAGE ||--o{ MAPPING : market_requirements
    DOCUMENT ||--o{ MAPPING : section_revision
    MAPPING ||--o{ EVIDENCE_LINK : cites
    EVIDENCE ||--o{ EVIDENCE_LINK : revision
    PACKAGE ||--o{ SUPPLEMENT : review_history
    PRODUCT_REVISION ||--o{ CHANGE_REQUEST : baseline
    CHANGE_REQUEST ||--o{ CHANGE_MARKET : unique_change_market
    CHANGE_MARKET }o--|| PACKAGE : frozen_baseline_and_successor
    CHANGE_MARKET ||--o{ IMPACT_ITEM : unique_candidate
    IMPACT_RULE ||--o{ IMPACT_ITEM : snapshotted_rule
    CHANGE_REQUEST ||--o{ CHANGE_CORRECTION : reason_response
    CHANGE_REQUEST ||--o{ CHANGE_EVENT : history
    CHANGE_REQUEST ||--o{ CHANGE_EXPORT : frozen_report
    PACKAGE ||--o{ LOT : immutable_as_supplied_snapshot
    PRODUCT_REVISION ||--o{ LOT : registered_revision
    LOT ||--o{ COMPLAINT : nullable_until_confirmed
    COMPLAINT |o--o{ COMPLAINT : representative_event
    COMPLAINT ||--o{ COMPLAINT_EVENT : investigation_history
    COMPLAINT ||--o{ COMPLAINT_CAPA : links
    CAPA ||--o{ COMPLAINT_CAPA : same_product_market_type
    CAPA ||--o{ CAPA_ACTION : execution_evidence
    CAPA ||--o{ EFFECTIVENESS_PLAN : unique_capa_version
    CAPA ||--o{ DISTRIBUTION : scoped_period_lots_quantity
    EFFECTIVENESS_PLAN ||--o{ EFFECTIVENESS_RESULT : frozen_criteria_counts
    CAPA ||--o{ EFFECTIVENESS_RESULT : unique_capa_idempotency_key
    CAPA ||--o{ CAPA_CHANGE : links
    CHANGE_REQUEST ||--o{ CAPA_CHANGE : final_document_chain
    CAPA ||--o{ CAPA_EVENT : review_history
    COMPLAINT ||--o{ PMS_EXPORT : frozen_json_markdown
```

로트의 유일 제약은 `(product_id, market, number)`, 제품 개정본은 `(product_id, revision)`, 영향 후보는 `(market_id, candidate_key)`, 계획은 `(capa_id, version)`, 평가는 `(capa_id, idempotency_key)`입니다. 서버는 제품·시장·개정본·연결 근거를 교차 검증합니다. 보완/검토 이력은 패키지와 변경 요청/CAPA별로 분리합니다.

## 두 변경관리 데모 · 약 3분

```bash
python scripts/demo_ivd_changes.py
```

1. HIV EU: 완료 패키지의 성능 증빙을 후속 개정본으로 제안합니다. 그 증빙을 실제 참조한 성능 섹션 **1개만** 영향 후보입니다. 완료 제한 409를 확인합니다.
2. 작업용 보완 요청 → 답변 → 재검토 → 종결, 증빙 개정 판단과 EU 시장 판단을 기록합니다. 승인 재전송의 결과 ID가 같고 과거 패키지 내용이 그대로임을 확인합니다.
3. COVID-19 제품명 변경: KR·EU의 제품 개요/표시사항 **총 4개** 후보입니다. KR 판단을 저장해도 EU가 미확정으로 남습니다. 개정 문서를 연결하고 각각 판단한 뒤 제품 개정본·시장별 후속 패키지를 생성합니다.
4. `reports/ivd-changes/demo.json`, `hiv-eu-change.{json,md}`, `covid-name-change.{json,md}`를 확인합니다. 각 실행은 기존 현재 개정본을 조회해 새 합성 개정본을 생성합니다.

## 두 불만·CAPA 데모 · 약 3분

```bash
python scripts/demo_ivd_pms.py
python -m pytest tests -q -p no:cacheprovider
```

1. **0:00–0:45 HIV EU**: 이전 설명서 동봉 불만을 로트 미확인으로 접수합니다. 로트 원장을 확인하면 당시 제품·설명서 개정본이 연결되고 확인 이력이 남습니다. 관찰 사실/가설/근거 있는 확인 원인을 구분합니다.
2. **0:45–1:30 HIV**: CAPA 조치와 사전 효과성 계획 → 설명서 변경 요청 연결 → 진행 변경으로 종결 제한 409 → 수량 누락·관찰 미종료로 평가 대기. 표시사항 새 문서 버전과 변경 재검토를 확정한 뒤 합성 유통/평가 증빙을 등록합니다. 사건 발생률 **1 → 0건/1,000개**, 기준 **0.5 이하**로 통과하고 CAPA를 종결합니다. 옛 로트에서는 이전 설명서 ID가 유지됩니다.
3. **1:30–2:15 COVID-19 KR**: 외부 상자 로트 표기 누락의 같은 사건을 2회 접수합니다. 검토자가 대표 건에 연결하면 **원본 2건 / 사건 1건**입니다. 조치 후 새 사건 1건/유통 1,000개로 **1건/1,000개 > 0.5**, 첫 평가 기준 미달입니다.
4. **2:15–3:00 COVID-19**: 자동 생성된 재조치에 대해 실행 전 계획 v2 → 실행 증빙 → 새 관찰 구간 **0건/1,000개**로 통과합니다. 기준 미달과 통과, 계획 v1/v2를 모두 조회합니다. 동일 재평가 요청 키를 재전송해 같은 평가 ID임을 확인합니다. CAPA 종결 후 Markdown·JSON을 내보냅니다.

결과: `reports/ivd-pms/demo.json`, `hiv-outdated-ifu.{json,md}`, `covid-missing-label.{json,md}`. 스크립트는 테스트 클라이언트가 아닌 실행 중인 HTTP API를 사용합니다. 실행마다 고유 로트·증빙을 만들어 이전 기록을 보존합니다. 미래 관찰 기간을 명시적인 합성 모드로 시연하며 실제 관찰 종료로 주장하지 않습니다.

## 검증 범위

SQLite API·마이그레이션·동시 제품 확정 CAS·pytest·TypeScript·Vite 빌드 및 HTTP 데모를 로컬에서 검증합니다. Docker가 없는 환경에서는 Compose/PostgreSQL 행 잠금/Redis/RQ의 실제 통합은 미검증입니다. 실제 HIV/COVID 임상 성능, 실제 유통 자료, 실제품 보고 필요 여부·법정 기한을 검증하지 않았습니다. 공식 근거 등록 내역은 기존 `data/ivd_sources.json`과 `reports/ivd/source-verification.json`을 재사용하며 이번 PMS 데모에서 보고 조항·기한을 새로 공식 확인하거나 자동 확정하지 않습니다. 가상 시장 판단은 계속 ‘규제 검토 필요’입니다. 외부 배포·원격 푸시·기관 제출은 하지 않습니다.

최종 로컬 검증(2026-11-24): **75 tests passed**, Alembic **0006 head**, TypeScript·Vite 빌드 성공. 두 제품의 HTTP 데모와 저장 기록/보고서 대조를 완료했습니다. 상세 변경 파일·실측값·환경 제한은 [검증 기록](reports/ivd-pms/validation.md), 실제 테스트 로그는 [test-results.txt](reports/ivd-pms/test-results.txt)에 있습니다.


# IVD 로트 출고 추적·회수 관리

기존 `Lot`의 제품 개정본·당시 패키지 스냅샷, 불만·CAPA 연결, 증빙과 검토자 기록을 재사용합니다. 두 예시와 보고서는 **가상 제품 · 검토용 예시**이며 합성 거래처·출고·회수 자료입니다. 실제 회수의 법적 절차나 기관 보고 여부를 자동 판단하지 않습니다. 통보 초안 다운로드와 담당자의 실제 통보 이력 기록만 제공하며 이메일 발송·기관 제출은 없습니다. AI 키는 필요 없습니다.

## 실행·마이그레이션

기존 환경에서 저장소 루트 기준:

```bash
pip install -r requirements.txt
python -m alembic upgrade head
python -m alembic current
QUEUE_MODE=thread python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
```

PowerShell에서는 `$env:QUEUE_MODE='thread'`를 별도로 설정한 뒤 `python -m uvicorn ...`을 실행합니다. 기본 DB는 SQLite `local.db`, PostgreSQL은 `DATABASE_URL`로 선택합니다. Compose를 사용할 수 있는 환경은 `docker compose up --build -d`로 실행하며 시작 마이그레이션의 최신 버전은 `0007`입니다. `0007`은 출고 원본/정정본, 회수 검토/대상 개정본/거래처/수량 계정/입고 정정 원장/예외 결정/감사 이력/보고서 테이블을 추가합니다. 기존 로트·불만·CAPA·문서를 변경하지 않습니다.

```bash
cd frontend
npm ci
npm run build
cd ..
python -m http.server 8080 --bind 127.0.0.1 --directory frontend/dist
```

화면 `http://localhost:8080/?recall=1`, API 문서 `http://localhost:8000/docs`. 불만·CAPA 화면의 ‘이 불만·CAPA에서 회수 검토 생성’ 링크를 사용할 수도 있습니다.

## 요구사항 정의표

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_recall.py`) |
|---|---|---|
| REC-001 | CSV 필수 값·수량·날짜·제품/시장/로트와 중복 전표/행 검증, 등록 전 오류 표시 | `test_csv_preview_errors_duplicate_file_and_original_after_correction` |
| REC-002 | 같은 파일 재등록은 0행 추가, 출고 정정 후 원본 파일 재등록도 원래 수량으로 덮어쓰지 않음 | 위 CSV 테스트 |
| REC-003 | 타 제품 로트와 잘못된 시장 선택 거부, 통보 초안 다운로드로 통보일이 확정되지 않음 | `test_other_product_lot_rejected_and_notice_does_not_notify` |
| REC-004 | 부분 회수 누적·원본 연결 정정·키 재전송, DB에서 수량 상한 강제 | `test_partial_receipts_corrections_and_replay` |
| REC-005 | 출고 정정 차이 표시, 새 대상 v2에서도 v1과 처리 누적 보존, 기존 통보·회신은 구 개정본으로 식별 | `test_target_revision_preserved_after_shipping_change_and_old_notice_stale` |
| REC-006 | 미회신·미해결·증빙 누락은 종결 제한, 잔량 예외의 수량/근거/검토자/시점 저장, CAPA 판정 독립 | `test_closure_blockers_exception_and_separate_capa_effectiveness`, `test_missing_processing_evidence_blocks_closure` |
| REC-007 | 서로 다른 동시 입고는 초과 요청 거부, 같은 키 동시 요청은 동일 ID | `test_real_concurrent_receipts_cannot_exceed_target` (두 매개변수) |
| REC-008 | 오래된 미리보기와 기처리 수량 미만으로의 대상 축소 거부 | `test_stale_preview_and_reduction_below_processed_are_rejected` |
| DB-007 | 마이그레이션 왕복과 기존 PMS 보존, 회수 수량 CHECK 존재 | `tests/test_migrations.py::test_recall_migration_preserves_pms_and_quantity_constraint` |

## CSV와 정정

CSV 헤더 순서:

```csv
product_id,lot_number,customer,market,shipped_on,quantity,slip_no,line_no
IVD-HIV-DEMO,등록된-로트번호,가상 거래처 A,EU,2026-11-24,100,DEMO-SLIP-001,1
IVD-HIV-DEMO,등록된-로트번호,가상 거래처 B,EU,2026-11-24,80,DEMO-SLIP-001,2
```

기존 로트 원장에서 번호·시장·제품을 확인한 값으로 바꿉니다. 출고일은 실제 기록일 기준 오늘까지, 신규 출고 수량은 양의 정수입니다. 같은 전표에 여러 행을 등록할 수 있으므로 **전표 번호 + 행 번호**가 전역 유일 식별자입니다. 파일 내 같은 식별자 반복은 오류로 반환하고 전체 등록을 막습니다. DB에 있는 원본과 같은 식별자·내용은 중복으로 표시해 건너뜁니다. 같은 식별자의 다른 내용은 충돌로 처리하여 정정 API 사용을 요구합니다.

미리보기는 행 번호별 오류·중복과 파일 해시를 반환합니다. 등록은 같은 파일·해시로 재검증한 뒤 한 트랜잭션으로 저장합니다. 동시 등록도 DB 유일 제약이 중복 집계를 막습니다. 원본은 불변이며 출고 수량 정정은 `expected_version`과 사유·검토자를 받아 새 개정본을 만듭니다. 최초 CSV를 다시 올려도 정정 후 수량을 원래 값으로 되돌리지 않습니다. 수량 0 정정은 출고 취소를 나타낼 수 있습니다.

## 대상·수량·검토 규칙

- `준비 중 → 대상 확정 → 회수 진행 → 종결 검토 → 내부 종결`. 완료 전 자료를 추가하면 다시 회수 진행 상태에서 종결 검토를 요청합니다.
- 대상은 선택한 제품의 등록 로트와 해당 시장으로 정해집니다. `markets`를 명시하면 선택 로트의 시장 집합과 일치해야 하며 생략하면 로트에서 확정합니다. 거래처·시장·로트별 출고 전표/행/정정 개정 ID와 대상 수량, 당시 확정 제품명·문서 패키지를 스냅샷으로 보존합니다.
- 확정은 미리보기 지문과 현재 출고 기록을 비교합니다. 같은 지문 재전송은 같은 개정본이며, 출고가 바뀌었으면 409입니다. 이후 출고 정정/추가가 있으면 차이를 표시하고 검토자가 새 대상 개정본을 확정해야 합니다. v1/v2의 거래처별 전후 수량과 차이를 별도로 조회합니다.
- 새 대상은 기존 처리 누적을 이어받고 과거 대상 참조는 보존합니다. 이미 처리된 수량보다 작은 대상으로 축소하는 요청은 거부합니다. 잘못된 처리 원장이면 원본에 연결한 정정을 먼저 검토합니다. 새 대상 개정본에는 통보·회신을 새로 확인해야 하며 이전 개정본의 회신을 자동 승계해 완료로 계산하지 않습니다.
- **실물 회수 + 현장 처리 ≤ 대상**을 SQL 조건부 갱신과 `ck_recall_quantity_limit` DB CHECK로 강제합니다. 회수 건의 직렬화 갱신을 첫 쓰기로 수행해 SQLite/PostgreSQL에서 같은 건의 입고·개정·종결을 순서대로 처리합니다. 출고 정정도 해당 제품의 회수 잠금을 사용합니다.
- 입고는 부분 수량을 여러 번 추가할 수 있습니다. `(recall_id, Idempotency-Key)`가 같고 본문이 같으면 기존 입고 ID를 반환하고, 본문이 다르면 409입니다. 화면은 실패 시 같은 키를 유지하고 성공 후 다음 부분 회수를 위한 새 키를 만듭니다.
- 입고 정정은 마지막 정정본 `previous_id`와 **정정 후 해당 입고 건의 절대 수량**을 받습니다. 이전 수량과의 차이만 누적에 반영합니다. 원본과 모든 정정본을 보존하고 같은 원본을 둘로 정정하는 것은 DB 유일 제약으로 거부합니다.
- 통보일은 초안 생성일이 아닙니다. 담당자가 실제 통보일·회신 기한·담당자·근거를 기록할 때만 확정됩니다. 거래처 회신에는 내용·담당자·증빙을 기록하고, 미해결 수량은 사용 완료/소재 미확인 등의 사유와 근거를 계정별로 연결합니다. 사유 기록은 수량을 회수로 바꾸지 않습니다.
- 종결은 현재 대상의 미통보·미회신, 출고 변경, 처리 원장/누적 불일치, 처리 증빙 누락, 미해결 수량의 예외 미검토를 ID와 사유로 반환합니다. 예외에는 현재 잔량과 같은 수량·판단 사유·근거·검토자·결정 시점이 필요합니다. 잔량은 예외 후에도 ‘미해결’로 남으며 실물 회수율에 포함하지 않습니다.
- 실물 회수율은 `실물 회수 / 대상 수량`입니다. 현장 처리와 미회수 예외를 더해 실물 회수율을 높이지 않습니다. 내부 종결은 CAPA 효과성의 통과나 종결을 자동으로 바꾸지 않습니다. 양쪽 상세와 보고서에 근거 링크·ID가 있습니다.
- 내부 종결한 기록은 변경하지 않습니다. 사후 출고 정정은 기존 종결 결정의 기준을 바꾸지 않고 변경 경고로 표시합니다. 추가 범위가 필요하면 원본 불만/CAPA에서 후속 회수 검토를 생성합니다.

## API

| 메서드·경로 (`/ivd` 접두사) | 기능 |
|---|---|
| POST `/shipments/preview` | multipart `file`, 행 오류·중복·파일 해시 |
| POST `/shipments/import` | multipart `file, expected_hash, reviewer`, 전부 검증 후 등록 |
| GET `/shipments?product_id=&lot_id=` | 출고 현재값·원본부터의 개정 이력 |
| POST `/shipments/{id}/corrections` | 검토자·수량·사유·기준 버전으로 정정 |
| POST/GET `/recalls` | 불만/CAPA에서 생성, `product_id,capa_id,complaint_id` 필터 |
| GET `/recalls/{id}` | 출고 차이·시장별/거래처별 대사·모든 대상 개정본·종결 제한 |
| GET `/recalls/{id}/target-preview` | 현재 출고 후보·수량 차이·확정 지문 |
| POST `/recalls/{id}/confirm-targets` | `expected_fingerprint,reason,reviewer`로 새 대상 확정 |
| GET `/recalls/{id}/partners/{partner}/notice` | 확정 제품명/로트/사유/연락처 통보 초안 Markdown |
| POST `/recalls/{id}/partners/{partner}/notification` | 실제 통보일·회신 기한·담당·증빙 |
| POST `/recalls/{id}/partners/{partner}/response` | 현재 개정본 회신·미해결 사유/수량/증빙 |
| POST `/recalls/{id}/receipts` | `Idempotency-Key`, 부분 회수/현장 처리/원본 연결 정정 |
| POST `/recalls/{id}/accounts/{account}/exception` | 미회수 잔량의 검토 결정 |
| POST `/recalls/{id}/start-closure-review`, `/close` | 제한 원인 조회 후 명시적 내부 종결 |
| POST `/recalls/{id}/exports` | 초안 또는 종결 시점의 고정 보고서 생성 |
| GET `/recall-exports/{id}?format=json|markdown` | 상태·미해결·기준 버전·결정 포함 다운로드 |

입고 예:

```bash
curl -X POST http://localhost:8000/ivd/recalls/RECALL_ID/receipts \
  -H 'Content-Type: application/json' -H 'Idempotency-Key: partial-return-01' \
  -d '{"reviewer":"가상 검토자","account_id":"CURRENT_ACCOUNT_ID","physical":20,"onsite":0,"previous_id":null,"evidence_ids":["EVIDENCE_ID"],"reason":"첫 부분 회수 원장 확인"}'
```

## ERD

```mermaid
erDiagram
    PRODUCT ||--o{ LOT : registered_product_revision
    LOT ||--o{ SHIPMENT : market_lot
    SHIPMENT ||--|{ SHIPMENT_REVISION : immutable_original_and_corrections
    COMPLAINT |o--o{ RECALL : origin
    CAPA |o--o{ RECALL : separate_effectiveness
    RECALL ||--o{ RECALL_REVISION : unique_recall_version
    RECALL_REVISION ||--o{ RECALL_ACCOUNT : unique_revision_scope
    LOT ||--o{ RECALL_ACCOUNT : frozen_package_reference
    RECALL ||--o{ RECALL_PARTNER : unique_market_customer
    RECALL ||--o{ RECALL_RECEIPT : unique_recall_idempotency_key
    RECALL_ACCOUNT ||--o{ RECALL_RECEIPT : quantity_ledger
    RECALL_RECEIPT |o--o| RECALL_RECEIPT : unique_previous_correction
    RECALL_ACCOUNT ||--o| RECALL_EXCEPTION : unresolved_review
    RECALL ||--o{ RECALL_EVENT : actor_action_time
    RECALL ||--o{ RECALL_EXPORT : frozen_json_markdown
```

`SHIPMENT`는 `(slip_no,line_no)` 유일, `SHIPMENT_REVISION`은 `(shipment_id,version)` 유일입니다. `RECALL_ACCOUNT`는 시장·거래처·로트의 스코프와 개정본 조합으로 유일하며 물리/현장 처리 수량의 비음수·합계 상한을 DB가 검사합니다. 거래처 통보/회신은 현재값과 모든 변경 전후 감사 이력을 함께 보존합니다. 대상 개정본 스냅샷은 변경하지 않습니다.

## 3분 데모

```bash
python scripts/demo_ivd_recall.py
python -m pytest tests -q -p no:cacheprovider
```

스크립트는 실행 중인 HTTP API를 호출합니다. 로컬 DB에 기존 PMS 예시가 없으면 `scripts/demo_ivd_pms.py`를 먼저 실행해 HIV/COVID의 불만·CAPA·당시 로트를 만든 뒤 재사용합니다.

1. **0:00–0:40 HIV EU** — 이전 설명서 동봉 불만/CAPA의 기존 로트를 선택합니다. 여러 거래처의 CSV를 미리보기·등록하고 재등록 시 신규 0행임을 확인합니다. 거래처별 합계 **200개**로 대상을 확정합니다.
2. **0:40–1:40 HIV** — 초안 다운로드 시 통보일은 미기재입니다. 담당자가 실제 통보·회신을 기록합니다. 부분 회수 40개와 35개 중 후자를 30개로 원본 연결 정정합니다. 다른 거래처 처리를 포함하여 **실물 150 / 현장 40 / 미해결 10**, 실물 회수율 **75%**입니다. 미해결 10개는 사용 완료라는 합성 회신·근거로 별도 예외 검토하고 내부 종결합니다. CAPA 효과성 결과가 바뀌지 않았음을 확인합니다.
3. **1:40–2:30 COVID-19 KR** — 로트 표기 누락의 기존 불만/CAPA에서 대상 **100개 v1**을 확정합니다. 전표 정정 +20개 등록 → 기존 대상과 차이 확인 → **120개 v2** 확정. v1 원본 출고·수량은 유지됩니다.
4. **2:30–3:00 COVID-19** — 한 거래처만 통보·회신을 기록합니다. 종결 검토 화면에 나머지 거래처의 미통보/미회신과 미해결 수량이 표시되고 종결 API는 **409**입니다. 미완료 상태도 보고서로 내보내며 사유가 함께 포함됩니다.

최초 데모의 파일: `reports/ivd-recall/hiv-shipments.csv`, `covid-shipments.csv`, `hiv-notice-draft.md`, `hiv-recall.{json,md}`, `covid-recall.{json,md}`, `demo.json`. 같은 DB에서 여러 번 실행하면 기존 로트의 추가 합성 출고도 대상에 포함되므로 이후 총수량은 누적될 수 있습니다. 각 전표는 고유 식별자를 쓰며 같은 파일 재등록은 중복 집계하지 않습니다.

## 로컬 검증과 한계

CSV 중복·잘못된 제품/시장·부분 회수·입고 정정·대상 개정본 보존·실제 SQLite 별도 연결의 동시 요청·DB CHECK·종결 제한·마이그레이션 왕복을 테스트합니다. 초안과 종결 보고서 모두 AI 없이 생성합니다. Docker가 없는 환경에서 Compose/PostgreSQL/Redis/RQ 실제 통합은 미검증입니다. PostgreSQL용 스키마와 SQL 조건부 갱신은 포함하지만 해당 서버에서의 동시성 실행은 별도 확인이 필요합니다. 실제 고객 연락·실물 회수·기관 제출·규제 절차는 수행하지 않았습니다. 원격 푸시·외부 배포는 하지 않습니다.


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

최신 로컬 검증(2026-11-25): 전체 **92개 테스트 통과**, Alembic **0008 head**, TypeScript·Vite 빌드 성공. 후속 보고서 목록 연결 후 추세 테스트 6개도 통과했습니다. [추세 검증 기록](reports/ivd-trends/validation.md), [회수 검증 기록](reports/ivd-recall/validation.md)에 변경 파일·실측 수량/비율·환경 제한을 정리했습니다.


## 추가 통합 검증 (2026-11-25)

브라우저 실제 CSV 파일 선택·미리보기·재등록에서 **신규 0행 / 중복 제외 3행**을 확인했습니다. 실제 PostgreSQL 16.16의 **UTF8** 애플리케이션 DB에서 0008 마이그레이션, PG 전용 테스트 4개, PG 대상 IVD 묶음 **46개 통과**와 HTTP 데모를 완료했습니다. 기본 SQLite 회귀는 **92개 통과 / PG 전용 4개 제외**입니다. 데모는 `IVD_API_URL`과 `IVD_DEMO_REPORT_ROOT`로 별도 API·출력 폴더를 지정할 수 있습니다.

공식 Docker Compose 실행 파일의 구성 검증은 통과했으나 **Docker 엔진 미설치로 컨테이너 전체 실행과 Redis/RQ 통합은 미완료**입니다. 이전 문서에서 미검증으로 기록한 PostgreSQL·브라우저 CSV는 이 후속 검증으로 확인했습니다. 명령·실측값·환경 한계는 [추가 통합 검증 기록](reports/integration/validation.md), PG HTTP 보고서는 `reports/integration/postgres/`에 있습니다. 원격 푸시는 하지 않았습니다.

## IVD 감사 증빙 패키지·모의 감사 (2026-11-25)

사건별 최신 타임라인과 동결본, 시장·제품·로트 범위 검증, 질문·검토 답변·기존 보완 이력, 버전 비교, SHA-256 매니페스트 ZIP을 추가했습니다. **가상 제품 · 검토용 예시**이며 원본 파일이 없는 증빙은 메타데이터 사본과 미제공 이유를 포함합니다.

[요구사항 정의표·Mermaid ERD·API·마이그레이션·3분 데모](docs/ivd-audit.md), [실제 실행 결과와 ZIP 경로](reports/ivd-audit/validation.md).

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_audit.py
python scripts/verify_ivd_audit.py
python scripts/verify_audit_zip.py reports/ivd-audit/covid-after.zip --manifest reports/ivd-audit/covid-after-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

화면: `http://localhost:8080/?audit=1`. 0010은 감사 범위·추가 이력·불변 패키지 3개 테이블을 추가하며 기존 업무 데이터는 유지합니다. ZIP 파일 일치 여부는 적합성이나 원본 진위 인증이 아닙니다. AI 키 없이 실행되며 기관 제출·원격 푸시는 수행하지 않습니다.

## IVD 승인 문서 배포·로트 적용 이력 (2026-11-25)

내부 검토 완료 문서의 배포 계획, 부서별 정확한 개정본 확인, 시장별 로트 적용, 불일치 CAPA/변경 연결과 정정 이력을 추가했습니다. 기존 감사 ZIP에 계획·확인·적용 개정본·검토 근거를 포함합니다. 출고 기록 수정과 회수 자동 생성은 수행하지 않습니다.

| 요구사항 ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| DIST-001 | 필수 부서 확인·새 개정본 재확인 | `test_required_departments_and_new_version_confirmations` |
| DIST-002 | 발효 경계·기간/로트 충돌 제한 | `test_effective_boundaries_overlap_and_not_confirmed_distinct` |
| DIST-003 | 타 제품·미승인 개정본 거부 | `test_other_product_and_unapproved_document_rejected` |
| DIST-004 | 미확인/불일치 구분·CAPA·정정·과거 감사 보존 | `test_mismatch_capa_correction_and_frozen_audit_preservation` |
| DIST-005 | 동일 로트 번호의 KR/EU 분리 | `test_same_lot_number_market_independent` |
| DIST-006 | 0011 업·다운그레이드 감사 데이터 보존 | `test_distribution_migration_preserves_audit_packages` |

```mermaid
erDiagram
  Product ||--o{ DistributionPlan : product_id
  Document ||--o{ DistributionPlan : approved_revision
  Package ||--o{ DistributionPlan : approved_package
  ChangeRequest o|--o{ DistributionPlan : change_id
  DistributionPlan ||--o{ DistributionConfirmation : department_unique
  DistributionPlan ||--o{ LotDocumentApplication : plan_id
  Lot ||--o{ LotDocumentApplication : lot_and_type_version_unique
  LotDocumentApplication o|--o| LotDocumentApplication : previous_id_unique
  DistributionPlan ||--o{ DocumentDistributionEvent : review_history
  LotDocumentApplication o|--o{ DocumentDistributionEvent : application_id
  AuditCase ||--o{ AuditPackage : frozen_distribution_snapshot
```

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_distribution.py
python scripts/verify_ivd_distribution.py
python scripts/verify_audit_zip.py reports/ivd-distribution/hiv-mismatch.zip --manifest reports/ivd-distribution/hiv-mismatch-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

화면: `http://localhost:8080/?distribution=1`. [상세 정의·API·ERD·두 제품 3분 데모](docs/ivd-document-distribution.md), [실제 테스트·버전 차이·ZIP 경로·미검증 범위](reports/ivd-distribution/validation.md). 0011은 4개 신규 테이블만 추가합니다. 전체 회귀 114개 통과/PG 전용 4개 제외, TypeScript·Vite 빌드 성공. 모든 자료는 **가상 제품 · 검토용 예시**이며 AI 키 없이 실행합니다.

## IVD 로트 출고 전 문서 적용 검증 (2026-11-25)

출고 예정일의 제품·시장·로트별 필수 문서와 실제 적용·확인 증빙을 서버에서 비교합니다. 보류→재검증→승인 대기→명시적 내부 승인→승인 연결 출고를 구현했고, 승인·출고 트랜잭션에서 근거 변경을 다시 검사합니다. 과거 CSV 이력은 승인 없이 보존하고 라벨로 구분합니다.

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| SHIP-001 | 계획 없음·충돌·필수 부서 누락 보류 | `test_no_plan_missing_departments_and_conflicting_plan_blockers` |
| SHIP-002 | 확인 증빙 누락 보류 | `test_missing_proof_is_not_a_pass` |
| SHIP-003 | 명시 승인 전 출고 거부·멱등·과거 이력 유지 | `test_explicit_approval_then_record_idempotency_and_legacy_history` |
| SHIP-004 | 승인 시점 적용 기록 변경 재검토 | `test_changed_ground_at_approval_requires_another_review` |
| SHIP-005 | 승인 후 증빙 개정·ZIP 보존 | `test_approval_stale_after_proof_revision_blocks_shipping_and_preserves_zip` |
| SHIP-006 | 시장 분리·발효일을 넘긴 예정일 변경 | `test_market_and_scheduled_date_boundaries_are_independent` |
| SHIP-007 | 필수 문서 정책 개정 후 출고 제한 | `test_policy_revision_invalidates_prior_approval` |
| SHIP-008 | 승인 중 동시 증빙 개정 직렬화 | `test_approval_transaction_serializes_concurrent_evidence_revision` |
| SHIP-009 | 기존 출고 행·수량 유지 마이그레이션 | `test_shipping_migration_preserves_legacy_shipment_rows` |

```mermaid
erDiagram
  Product ||--o{ ShippingPolicy : versioned_market_settings
  Lot ||--o{ ShippingRequest : lot_id
  ShippingRequest ||--o{ ShippingVerification : immutable_decisions
  ShippingRequest ||--o{ ShippingApproval : explicit_review
  ShippingVerification ||--o| ShippingApproval : unique_verification_id
  Shipment ||--o| ShipmentAuthorization : unique_shipment_id
  ShippingRequest ||--o| ShipmentAuthorization : unique_request_id
  ShippingApproval ||--o| ShipmentAuthorization : unique_approval_id
  ShippingRequest ||--o{ ShippingEvent : history
  AuditCase ||--o{ AuditPackage : frozen_shipping_snapshot
```

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_shipping.py
python scripts/verify_ivd_shipping.py
python scripts/verify_audit_zip.py reports/ivd-shipping/hiv-shipped.zip --manifest reports/ivd-shipping/hiv-shipped-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

화면: `http://localhost:8080/?shipping=1`. [전체 정의·API·ERD·3분 데모](docs/ivd-shipping-gate.md), [변경 파일·실제 테스트·버전/판정·감사 ZIP·미검증 범위](reports/ivd-shipping/validation.md). 0012는 기존 출고 행을 수정하지 않고 6개 신규 테이블을 추가합니다. **가상 제품 · 검토용 예시**, AI 키 없이 실행하며 실제 물류 전송·기관 제출·원격 푸시는 수행하지 않습니다.

## IVD 부분 출고·회수 수량 대사 (2026-11-26)

기존 출고 요청/승인을 재사용해 하나의 승인에 여러 전표를 연결합니다. **출고 가능 수량 = 승인 수량 − 누적 유효 출고 수량 − 취소한 미출고 수량**이며, 실제 반품은 잔량에 더하지 않습니다. 출고·취소·정정은 같은 제품 잠금 아래 검증하고 실제 출고일의 문서 기준이 달라지면 잔량을 재검토합니다.

| ID | 조건 | 근거 테스트 |
|---|---|---|
| PART-001 | A40/B35/취소25, 초과·중복·키 충돌 | `test_partial_100_40_35_cancel_25_and_idempotency` |
| PART-002 | 정정/반품 구분, 과거 회수·감사 보존 | `test_correction_recall_versions_and_return_are_separate` |
| PART-003 | 발효일 이후 잔량 재검토·첫 전표 근거 보존 | `test_actual_day_change_rechecks_remaining_and_preserves_first_basis` |
| PART-004 | 시장별 잔량 분리 | `test_partial_quantities_are_market_separated` |
| PART-005~007 | 동시 출고·출고/취소·동일 키 경합 | `test_real_concurrent_quantity_boundary` 세 매개변수 |
| PART-008 | 0013 데이터 보존·1:N 전환 | `test_partial_shipping_migration_preserves_old_authorization_and_relaxes_cardinality` |

```mermaid
erDiagram
  ShippingRequest ||--o{ ShipmentAuthorization : multiple_slips
  ShippingApproval ||--o{ ShipmentAuthorization : original_basis_per_slip
  Shipment ||--o| ShipmentAuthorization : unique_shipment_id
  ShippingRequest ||--o{ ShippingCancellation : unshipped_cancellations
  ShippingRequest ||--o{ ShipmentAdjustment : corrections
  Shipment ||--o{ ShipmentAdjustment : before_after_history
  ShippingRequest ||--o{ ShipmentReturn : separate_returns
  RecallReceipt ||--o{ ShipmentReturn : original_physical_receipt
  Recall ||--o{ RecallRevision : preserved_target_versions
  AuditCase ||--o{ AuditPackage : frozen_reconciliation
```

```powershell
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_ivd_partial_shipping.py
python scripts/verify_ivd_partial_shipping.py
python scripts/verify_audit_zip.py reports/ivd-partial-shipping/hiv-75-target.zip --manifest reports/ivd-partial-shipping/hiv-75-target-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

0013은 기존 전표·승인을 보존하고 요청/승인당 유일 제약을 1:N으로 완화하며 취소·입력 정정·실제 반품 원장을 추가합니다. [전체 정의·API·ERD·3분 데모](docs/ivd-partial-shipping.md), [변경 파일·실제 결과·감사 ZIP·미검증 항목](reports/ivd-partial-shipping/validation.md). 모든 자료는 **가상 제품 · 검토용 예시**이며 AI 키가 필요하지 않습니다.

## IVD 로트 품질 보류·창고 격리 (0014)

불만·신호·CAPA에서 시장별 로트 보류를 만들고 적용하면 기존 승인 잔량의 출고도 차단합니다. 장부·실물·격리 수량과 미출고 취소를 분리하며, 같은 재고에 여러 보류가 있어도 한 번만 합산합니다. 해제 후에도 문서·증빙 재검증과 승인이 필요합니다. HIV 입고100 → 기출고75 → 격리25/회수 검토75, COVID 국내 이중 보류와 EU 독립 출고를 로컬에서 검증했습니다.

| ID | 검증 조건 | 근거 테스트 |
|---|---|---|
| HOLD-001~003 | 격리25/회수75, 재고 누락, 이중 보류·해제 | `tests/test_ivd_holds.py`의 HIV/누락/이중 보류 테스트 |
| HOLD-004~006 | 시장 분리, 격리 정정·이전 ZIP, 동시 출고/보류 | 같은 파일의 시장/정정/직렬화 테스트 |
| HOLD-007~009 | CSV 우회 거부, CAPA·신호 원본, 0014 보존 | 같은 파일 및 `tests/test_migrations.py` |

수량 대사: **장부 = 개시 + 입고 − 유효 출고 ± 근거 정정**, 미출고 취소·실제 반품은 자동 가산하지 않습니다. 이전 미추적 로트는 재고를 추정하지 않으며, 입고/보류 적용 후에는 재고 확인도 출고의 필수 조건입니다.

```mermaid
erDiagram
  Lot ||--o| LotSafety : shared_lock_and_generation
  Lot ||--o{ QualityHold : market_scoped_holds
  QualityHold ||--o{ HoldEvent : release_decisions
  QualityHold }o--o| Recall : shipped_before_hold
  Lot ||--o{ StockPosition : warehouse_location
  StockPosition ||--o{ StockMovement : ledger
  StockPosition ||--o{ QuarantineCount : preserved_revisions
  AuditCase ||--o{ AuditPackage : frozen_holds_and_stock
```

```powershell
python -m alembic upgrade head
python scripts/demo_ivd_holds.py
python scripts/verify_ivd_holds.py
```

화면 `http://localhost:8080/?holds=1`. 3분 데모는 HIV 격리·회수 → COVID 두 보류 중 하나 해제 → 전체 해제 후 재검증·감사 순서입니다. [전체 요구사항·API·명령·데모](docs/ivd-lot-holds.md).

## IVD 격리 재고 처분 승인·수량 대사 (0015)

폐기·공급사 반송·문서 정정 요청을 등록하고, 서버에서 QA 자격을 확인해 수량을 예약합니다. 부분 실행 시 예약을 소진하며 폐기/반송만 원장에서 차감합니다. 문서 정정은 승인 문서와 새 실제 적용 확인에 연결하고 보류 해제 전까지 격리를 유지합니다. 취소·정정·해제도 기존 로트 잠금 안에서 검증합니다.

**추가 처분 가능 수량 = 현재 격리 수량 − 유효 미실행 예약 수량**입니다. 실행 입력 정정은 원본을 남기고 차이만 원장에 반영합니다. 문서 정정 후 해제 검토 중인 위치의 새 처분 승인 제한은 수량 산식과 별도로 표시합니다. 창고 처분량과 거래처 회수량은 각각 조회합니다.

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_dispositions.py`) |
|---|---|---|
| DISP-001~002 | 서버 QA 권한·부분 실행·동일 요청/키 충돌 | `test_qa_required_partial_execution_reservation_and_idempotency` |
| DISP-003 | 예약 취소·해제 제한 | `test_cancel_unexecuted_reservation_and_release_blocked_until_cancel` |
| DISP-004~005 | 실행 정정·과거 ZIP·문서 교체·다른 활성 보류 | `test_execution_correction_preserves_original_and_frozen_zip`, `test_document_rework_keeps_stock_and_other_hold_blocks_shipping` |
| DISP-006~008 | 예약 우회·동시 승인·실행/취소·승인/해제 경합 | `test_reserved_quantity_cannot_be_removed_by_manual_count`, `test_actual_concurrent_disposition_approvals_do_not_overreserve`, `test_disposition_and_release_share_the_same_transaction_lock` |
| DISP-009~010 | 반송·정정 QA/증빙 필수·0015 기존 원장 보존 | `test_supplier_return_and_correction_require_qa_and_proof`, `tests/test_migrations.py::test_disposition_migration_preserves_inventory_and_guards_downgrade` |

```mermaid
erDiagram
  StockPosition ||--o{ Disposition : reserved_quantity
  QualityHold ||--o{ Disposition : scope
  Capa o|--o{ Disposition : optional_action
  Disposition ||--o{ DispositionExecution : partial_execution
  DispositionExecution ||--o| DispositionExecution : unique_previous_id
  Disposition ||--o{ DispositionEvent : qa_approval_and_cancellation
  StockPosition ||--o{ StockMovement : confirmed_destroy_or_return
  LotDocumentApplication ||--o{ DispositionExecution : frozen_rework_evidence
  AuditCase ||--o{ AuditPackage : frozen_dispositions
```

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
$env:IVD_QA_TOKENS='{"local-disposition-qa":"가상 QA 검토자"}'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
$env:IVD_QA_DEMO_TOKEN='local-disposition-qa'
python scripts/demo_ivd_dispositions.py
python scripts/verify_ivd_dispositions.py
python scripts/verify_audit_zip.py reports/ivd-dispositions/hiv-destroy10-rework15.zip --manifest reports/ivd-dispositions/hiv-destroy10-rework15-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

3분 데모: **HIV 격리25 → 폐기10 승인/실행4+6 → 잔량15 설명서 Rev.03 재검토·출고 차단 → COVID 동시 예약 200/409·취소 후 가용5→15 → 감사 ZIP 검증**. 보류 상세의 위치별 처분 링크에서 화면으로 이동합니다. QA 자격 설정이 없으면 승인은 거부되며 AI 키는 필요하지 않습니다. 0015는 기존 재고/출고를 보존하고 새 테이블 3개를 추가합니다. [전체 요구사항·API·수량·실행·3분 데모](docs/ivd-dispositions.md), [변경 파일·실제 검증·ZIP·미검증 범위](reports/ivd-dispositions/validation.md). 모든 예시는 **가상 제품 · 검토용 예시**입니다.

## IVD 부분 격리 해제·재출고 추적 (0016)

실물로 구분한 보관 단위의 정정 확인분만 QA가 부분 해제합니다. 원본 로트 보류는 남은 재고에 유지하며, 다른 활성 보류나 문서·증빙 근거 변경이 있으면 미출고분을 재격리하고 재검토합니다. 기존 출고 검증·명시 승인·부분 출고를 재사용하고 전표마다 해제 승인과 당시 문서/증빙을 보존합니다.

**현재 단위 잔고 = 격리 + 가용**, **해제 승인 잔량 = 승인 수량 − 유효 출고량**, **출고 가능량 = min(단위 가용량, 해제 승인 잔량, 출고 승인 잔량)**입니다. 정정 확인 수량은 작업 이력이며 현재 재고에 가산하지 않습니다. HIV는 **25 − 폐기10 − 출고8 = 장부7 = 가용4 + 격리3**으로 대사합니다.

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_partial_releases.py`) |
|---|---|---|
| PREL-001 | 확인12/해제12/출고8/가용4/격리3·이전 ZIP | `test_hiv_partial12_ship8_available4_quarantine3_and_old_zip` |
| PREL-002~004 | 혼재·수량 초과·다른 활성 보류·신규 보류 후 재격리 | 혼재/추가 보류/신규 보류 테스트 |
| PREL-005 | 발효일 변경·근거 차이·전표 보존 | `test_document_change_moves_remaining_to_review_and_preserves_slip` |
| PREL-006~007 | 동시 이중 해제·신규 보류/출고 선행 순서 | `test_concurrent_partial_release_and_new_hold_shipping_boundary` 3개 매개변수 |
| PREL-008~009 | 전표 정정 대사·새 확인/QA/출고 재승인 | 전표 정정 및 `test_new_application_requires_unit_reconfirmation_qa_and_new_shipping_approval` |
| PREL-010 | 0015 재고15 보존·0016 이력 보호 | `tests/test_migrations.py::test_partial_release_migration_preserves_existing_stock_and_history` |

```mermaid
erDiagram
  StockPosition ||--o{ StorageUnit : unique_position_code
  StorageUnit ||--o{ UnitCorrection : confirmed_scope_versions
  DispositionExecution ||--o{ UnitCorrection : source_work
  UnitCorrection ||--o{ PartialRelease : qa_approved_scope
  PartialRelease ||--o{ ReleasedShipment : preserved_release_basis
  Shipment ||--o| ReleasedShipment : unique_shipment_id
  StorageUnit ||--o{ UnitEvent : movements_and_rechecks
  StockPosition ||--o{ StockMovement : same_lot_lock
  AuditCase ||--o{ AuditPackage : frozen_partial_release_trace
```

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
$env:IVD_QA_TOKENS='{"local-disposition-qa":"가상 QA 검토자"}'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
$env:IVD_QA_DEMO_TOKEN='local-disposition-qa'
python scripts/demo_ivd_partial_releases.py
python scripts/verify_ivd_partial_releases.py
python scripts/verify_audit_zip.py reports/ivd-partial-releases/hiv-released12-shipped8.zip --manifest reports/ivd-partial-releases/hiv-released12-shipped8-manifest.json
python -m pytest tests -q -p no:cacheprovider
```

3분 데모는 **HIV 잔량15의 단위12/미확인3 구분 → QA 해제12·출고8·가용4/격리3 → COVID 국내 예정일을 새 표시 발효일로 변경하여 재검토 → EU 승인/전표 보존 → ZIP4개 검증** 순서입니다. COVID의 미래 발효는 예정일 변경으로 검증하며 미래 실제 출고를 등록하지 않습니다.

화면 `http://localhost:8080/?partial_releases=1&lot=시장별로트ID` 또는 보류/처분 상세의 부분 해제 링크를 사용합니다. 0016은 기존 출고·재고·승인·처분을 보존하고 5개 테이블을 추가합니다. [요구사항·API·잠금/수량 기준·마이그레이션·3분 데모](docs/ivd-partial-releases.md), [변경 파일·실제 결과·수량·ZIP·미검증 범위](reports/ivd-partial-releases/validation.md). AI 키 없이 실행하는 **가상 제품 · 검토용 예시**입니다.

## 의료기기 변경 영향평가·구조화 AI 초안 (0017)

기존 변경 요청에 시장별 문서 개정 전후 ID를 기록합니다. 버전 있는 내부 규칙으로 영향 문서를 선정하고 실제 배포 계획·로트 적용 기록을 연결합니다. AI는 선택한 제품·시장·문서의 검토 사유와 누락 정보 초안만 작성합니다. **스키마/인용 ID 검증과 문장 내용의 근거 부합도는 별개**이며 원문 대조와 항목 결정은 검토자가 수행합니다.

| ID | 검증 조건 | 근거 테스트 (`tests/test_ivd_impact_reviews.py`) |
|---|---|---|
| IMP-001 | 서버 후보·배포/로트·잘못된 모의 인용·키 없는 수동 실행 | `test_candidates_links_and_mock_invalid_ids_manual_review_without_ai_key` |
| IMP-002~004 | 부분 스키마/ID 검증·선택 입력 범위·공급자 실패/비 JSON 보존 | 부분 검증, 공급자 입력, 부분 응답/시간 초과/형식 오류 테스트 |
| IMP-005 | 근거 개정 후409·중복 확정 재사용·과거 보고서 보존 | `test_evidence_revision_conflict_idempotent_confirmation_and_past_preservation` |
| IMP-006 | 형식 통과율·문서 누락/과잉·잘못된 근거 분리 | `test_baseline_evaluation_separates_schema_coverage_and_reference_validity` |
| IMP-007~008 | 국내/EU 결정 분리·수동 확인·실제 병렬 확정/개정 | 시장 분리 및 `test_real_concurrent_confirmation_and_revision` 2개 매개변수 |
| IMP-009 | 0016 변경 보존·0017 기본값·이력 보호 | `tests/test_migrations.py::test_structured_impact_migration_preserves_old_change_requests` |

```mermaid
erDiagram
  ChangeRequest ||--o{ ChangeMarket : baseline_by_market
  ChangeMarket ||--o{ ImpactReview : versioned_scope_snapshot
  ImpactRule ||--o{ ImpactReview : frozen_rule_versions
  Document ||--o{ DistributionPlan : referenced_revision
  DistributionPlan ||--o{ LotDocumentApplication : actual_history
  ImpactReview ||--o{ ImpactDraft : independent_attempts_and_item_errors
  ImpactReview ||--o| ImpactReviewFinal : unique_review_id
  ImpactReviewFinal ||--|| ChangeExport : frozen_markdown_json
  ChangeRequest ||--o{ ChangeEvent : decisions_and_reasons
```

신규 API는 `/ivd/changes/{id}/impact-reviews`, `/ivd/impact-reviews/{id}`와 그 하위 `/drafts`, `/decisions`, `/confirm`, `/validation-baseline`입니다. 확정에는 `Idempotency-Key`와 화면에서 받은 `expected_token`을 사용합니다. 근거/기준이 바뀌면409이며, 이미 확정한 같은 요청의 재전송은 기존 ID를 반환합니다. 보고서는 기존 `/ivd/change-exports/{id}?format=json/markdown`으로 내려받습니다. AI 응답 JSON Schema는 `/ivd/impact-draft-schema`, API 문서는 `/docs`에서 조회합니다.

실제 모의 요청 예시:

```http
POST /ivd/impact-reviews/af2ec9eb-3b2d-4024-96ef-085c095e8107/drafts
Content-Type: application/json

{"reviewer":"가상 RA 검토자","provider":"mock","mock_invalid_evidence":true}
```

응답은 `status=invalid`, `schema_pass=true`, `errors[0]={item_index:0, field:evidence_ids, code:evidence_out_of_scope, id:MOCK-NOT-IN-SCOPE}`입니다. 형식이 맞아도 잘못된 근거를 통과시키지 않습니다. [전체 실제 요청/응답](reports/impact-reviews/api-examples.json)과 [API·Pydantic 필드·검증 규칙](docs/medical-change-impact.md)을 제공합니다.

```powershell
$env:DATABASE_URL='sqlite:///./local.db'
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널
python scripts/demo_impact_reviews.py
python scripts/evaluate_impact_drafts.py
python scripts/verify_impact_reviews.py
python -m pytest tests -q -p no:cacheprovider
```

3분 데모: **가상 HIV 설명서 개정 요청 → 영향 문서와 배포/로트 연결 → 모의 AI의 잘못된 인용 오류 → 원문 대조·수동 결정 → 동일 확정 재전송 → EU 근거 개정 후 재검토/409·과거 보고서/KR 결정 보존**. 화면 `http://localhost:8080/?impact_reviews=1` 또는 `demo.json`의 review ID를 `&review=ID`로 엽니다.

합성9개 응답의 첫 기준은 **스키마 7/9(77.8%), 문서 누락2·과잉2, 잘못된 근거3**입니다. 이 값은 오류를 넣은 고정 모의 응답의 검증 결과이며 실제 모델 정확도나 문장 내용 정확도가 아닙니다. 프롬프트 `impact-draft-v1`의 첫 구현 기준으로 기록했습니다. 실제 외부 AI 호출은0회이며 HF 모델 응답 품질은 미검증입니다. 선택 기능은 기존 HF 환경변수를 재사용하고 키 없이 전체 수동 흐름을 실행할 수 있습니다.

0017은 기존 변경에 `document_changes=[]` 기본값을 추가하고 검토·초안·불변 확정·가드 4개 테이블을 만듭니다. 기존 이력과 새 확정 보고서를 보존합니다. [면접용 API/DB 설명·요구사항·ERD·실행·3분 데모](docs/medical-change-impact.md), [변경 파일·실제 테스트·미검증 항목](reports/impact-reviews/validation.md). 모든 시연 자료는 **가상 제품 · 검토용 예시**입니다.

## 의료기기 PMS·RA / IVD 보안 강화

공통 인증, 제품·시장 범위 검사, 별도 QA 권한과 자기 승인 방지, AI 실행 전/저장 전 권한 재검사, 검사 전 첨부 격리, 변경과 같은 트랜잭션의 감사 이벤트, 동결 ZIP 권한 검사와 별도 DB 복원을 추가했습니다.

|역할|주요 권한|
|---|---|
|작성자|할당 범위 요청·초안·수동 기록|
|QA 검토자|할당 범위의 다른 요청자 건 확정·해제·출고 승인|
|감사 조회자|할당 범위 조회·감사 ZIP 다운로드|
|관리자|계정·역할·할당·내부 규칙 관리, 업무 승인 권한 자동 부여 없음|

제품·시장 할당은 역할과 별도로 검사합니다. 로컬 합성 인증만 제공하며 **실제 IdP/MFA 미연동, production 모드 접근 거부**입니다. 첨부 검사 서비스가 없으면 pending으로 두고 다운로드·AI 입력을 허용하지 않습니다.

```powershell
python -m alembic upgrade head
python scripts/bootstrap_security.py --synthetic-local
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_security.py
python scripts/verify_audit_zip.py PATH/audit.zip --manifest PATH/trusted-manifest.json
python scripts/verify_audit_zip.py PATH/audit.zip --sha256-file SEPARATE-TRUSTED-PATH/audit.sha256
```

```mermaid
erDiagram
  SECURITY_ACCOUNTS ||--o{ SECURITY_AI_JOBS : requests
  IVD_IMPACT_REVIEWS ||--o{ SECURITY_AI_JOBS : scoped_source
  IVD_PRODUCTS ||--o{ SECURITY_ATTACHMENTS : private
  SECURITY_ACCOUNTS ||--o{ SECURITY_EVENTS : actor_snapshot
  SECURITY_ACCOUNTS ||--o{ SECURITY_OWNERSHIP : creates
  IVD_AUDIT_CASES ||--o{ IVD_AUDIT_PACKAGES : frozen
```

보안 요구사항 SEC-01~10과 근거 테스트, API, 마이그레이션, 3분 데모, 기준 해시 보관·복구 절차 및 검증 범위는 [보안 설명](docs/security.md)을 참고하세요. 데모 결과는 `reports/security/latest.json`, 테스트 결과는 `reports/security-regression.txt`, 최종 보고는 `reports/security/validation.md`에 기록합니다. 원격 푸시와 외부 제출은 하지 않았습니다.

## RA·QA 피드백과 AI 회귀 평가

변경 영향평가 아래 QA 피드백 패널과 `?qa_feedback=1&review=REVIEW_ID` 화면을 추가했습니다. 원본 초안·수정 문장·당시 인용·QA·모델/프롬프트를 연결하고, 채택한 피드백을 버전이 있는 확정 데이터셋으로 고정합니다. 평가에서는 서버 규칙의 고정 결과와 AI 구조 검증을 나누고, 설명의 의미 적합성은 사람의 판정으로 표시합니다.

|요구사항|검증 조건|근거 테스트|
|---|---|---|
|QA-FB-001~003|피드백 추적·중복 방지·제품/시장 접근 검사|`tests/test_qa_feedback.py`|
|QA-FB-004~007|채택 사례·확정 세트 보존·동일 조건 비교·모의 응답 오류|`tests/test_qa_feedback.py`, `scripts/demo_qa_feedback.py`|
|QA-FB-008~011|SQL 수정률·분모 0·일반 집계 원문 제외·마이그레이션·현재 QA 권한|`tests/test_qa_feedback.py`|

```mermaid
erDiagram
  IVD_IMPACT_DRAFTS ||--o{ IVD_QA_FEEDBACK : unique_item
  IVD_QA_FEEDBACK ||--o{ IVD_QA_FEEDBACK_ERRORS : error_types
  IVD_QA_FEEDBACK ||--o| IVD_QA_REGRESSION_CASES : adopted
  IVD_QA_REGRESSION_CASES ||--o{ IVD_QA_DATASET_ENTRIES : reused
  IVD_QA_REGRESSION_DATASETS ||--o{ IVD_QA_DATASET_ENTRIES : versioned_expectations
  IVD_QA_REGRESSION_DATASETS ||--o{ IVD_QA_REGRESSION_RUNS : frozen_input
```

```powershell
python -m alembic upgrade head
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_qa_feedback.py
```

API 예시: `POST /ivd/impact-drafts/{id}/feedback`, `POST /ivd/review-feedback/{id}/adopt`, `POST /ivd/review-feedback/{id}/regression-case`, `POST /ivd/qa-regression-datasets/{id}/freeze`, `POST /ivd/qa-regression-datasets/{id}/runs`, `GET /ivd/qa-feedback-summary`.

수정률은 **SQL로 중복 제거한 수정 항목 수 / 검토를 마친 항목 수**입니다. 여러 오류 유형은 유형별 건수에 각각 반영하되 전체 수정률에서는 항목을 한 번만 셉니다. 분모 0은 ‘집계 데이터 없음’이며 일반 집계 내보내기에는 문서 원문·개인식별정보가 없습니다.

상세 요구사항 표, ERD, 요청 JSON, 집계 SQL, 3분 데모는 [QA 피드백 설명](docs/qa-feedback.md)에 있습니다. **현업 리뷰 미실시**이며 합성 QA 계정과 모의 AI만 사용했습니다. 현업 리뷰용 질문은 ‘판단에 필요한 근거가 보이는가’, ‘수정하기 어려운 단계가 있는가’, ‘다음 평가에 꼭 넣어야 할 사례가 무엇인가’입니다. 실제 테스트·데모 값은 `reports/qa-feedback/validation.md`에 기록합니다.

## PMS·RA AI 후보 승인·롤백과 섀도 품질 모니터링

기존 회귀 평가·QA 권한·감사 기록에 후보 등록 → 평가 근거 → 별도 QA 승인/보류 → 제품·시장별 활성화 → 이전 승인 버전 복귀를 연결했습니다. 이어 업무 초안과 별도 후보 프로세스의 표본 실행·구조 비교·QA 판단·SQL 품질 신호·보고서 동결을 추가했습니다. 모든 데모는 **합성 데이터 · 모의 평가**이며 현업 리뷰 미실시입니다.

|요구사항|통제|테스트|
|---|---|---|
|SH-001~003|고정 표본·입력·두 설정과 업무 분리|`tests/test_shadow.py`|
|SH-004~006|재시도/한도/timeout·쓰기 범위·권한 철회|`tests/test_shadow.py`, 기존 보안 테스트|
|SH-007~010|SQL 분모·최소 표본·보류 연결·과거 보존·기존 큐 마이그레이션|`tests/test_shadow.py`, `scripts/demo_shadow.py`|
|AI-V-001~002|필수 사례/근거 판단·자기 승인·설정/활성 충돌·전환 멱등성|`tests/test_ai_versions.py`|

```mermaid
erDiagram
  IVD_AI_VERSIONS ||--o{ IVD_AI_VERSION_EVALUATIONS : regression
  IVD_AI_VERSION_EVALUATIONS ||--o{ IVD_AI_RELEASE_DECISIONS : QA
  IVD_AI_ACTIVE_SETTINGS ||--o{ IVD_AI_VERSION_TRANSITIONS : CAS
  IVD_SHADOW_POLICIES ||--o{ IVD_SHADOW_REQUESTS : deterministic_sample
  SECURITY_AI_JOBS ||--o| IVD_SHADOW_REQUESTS : pinned_office
  IVD_SHADOW_REQUESTS ||--o{ IVD_SHADOW_PAIRS : candidate
  IVD_SHADOW_PAIRS ||--o{ IVD_SHADOW_ATTEMPTS : retries
  IVD_SHADOW_PAIRS ||--o{ IVD_SHADOW_REVIEWS : QA_history
  IVD_SHADOW_POLICIES ||--o{ IVD_SHADOW_SIGNALS : review_only
  IVD_SHADOW_POLICIES ||--o{ IVD_SHADOW_REPORTS : frozen
```

```powershell
python -m alembic upgrade head
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_shadow.py
python scripts/verify_shadow.py
```

주요 API: `POST /ivd/ai-versions`, `/ai-versions/{id}/evaluations`, `/decisions`, `/activate`; `POST /ivd/ai-active-settings/{id}/rollback`; `POST /ivd/shadow-policies`, `/impact-reviews/{id}/shadow-jobs`, `/shadow-pairs/{id}/reviews`; `GET /ivd/shadow-policies/{id}/summary`; `POST /shadow-policies/{id}/reports`.

SQL 집계는 정책·제품·시장·기간을 인가 후 필터링하고 기준 버전별로 분리합니다. 비교 지표 분모는 양쪽 성공 건수, 후보 실패율 분모는 실제 실행 건수입니다. 대기·한도 미실행·권한 취소는 별도 표시하고 실패를 누락 지표로 숨기지 않습니다. 최소 표본 미달은 판정 보류입니다.

화면 `?shadow=1`, `?ai_versions=1` 및 실제 API JSON·SQL 예시, 상세 요구사항 표·ERD·3분 데모는 [섀도 평가 문서](docs/shadow.md)를 참고하세요. 테스트·분자/분모·전환 이력·미검증 범위는 `reports/shadow/validation.md`에 기록합니다. 실제 외부 모델 호출은 없으며 관리형 버전은 mock provider로 제한했습니다.

## AI 품질 사고 추적과 재발 방지 (0022·0023)

합성 데이터 · 모의 평가. 실제 현업 리뷰는 **리뷰 미실시**이며 실제 모델 호출은 하지 않습니다.
제한 적용 배정은 요청 키와 계획 개정본으로 고정합니다. QA 필수 로트 항목 누락 확인 시
동일 DB 잠금 경계에서 계획을 중단하고 대기 후보 작업을 취소합니다. 실행 중 결과는 업무
초안에 넣지 않고 비교 기록으로 보존합니다. 중단 후 신규 요청은 기준 버전을 사용합니다.

사고 영향 범위는 파일명·시각 추정 대신 배정 ID → 초안 ID → 항목 결정의 `draft_id` →
확정본 ID·내보내기 ID를 따라갑니다. 같은 초안의 여러 이력은 표시하되 대상 수는 한 번
계산합니다. 연결이 없는 결과는 `영향 범위 확인 필요`입니다. 범위 확정은 새 개정본을
저장하며 이후 작업 완료·확정본 연결은 `new_discoveries`로 표시합니다. 검토자가 반영하기
전에는 확정 범위를 바꾸지 않습니다.

| 요구사항 | 구현 API / 검증 테스트 |
|---|---|
| 사고 등록·제품/시장 접근 분리 | `POST /ivd/ai-incidents`, `test_incident_scope_late_result_idempotency_close_and_permissions` |
| 영향 대상 중복 방지·늦은 결과 | `POST /ai-incidents/{id}/scope`, 동일 테스트 |
| 필수 누락 중단·기준 재배정·재생성 | `POST /rollout-assignments/{id}/reviews`, `test_stop_reassign_regenerate_and_regression_gate` |
| 확정본·내보내기 원본 보존·정정 승인 | `test_exported_result_correction_preserves_original_and_late_links` |
| 미완료 조치·신규 발견 종결 제한 | `POST /ai-incidents/{id}/close`, 첫 테스트 |
| 사고 필수 회귀·수정 후보 평가 | `POST /ai-incident-targets/{id}/regression`, 두 번째 테스트 |
| 근거 범위 검증·멱등 검토 | `POST /ai-incident-targets/{id}/reviews`, 첫 테스트 |

```mermaid
erDiagram
  AIVersion ||--o{ Assignment : version
  RolloutPlan ||--o{ PlanRevision : immutable
  PlanRevision ||--o{ Assignment : pinned
  Assignment ||--o| ImpactDraft : business_result
  Assignment ||--o{ Regeneration : source_target_ids
  ImpactDraft ||--o{ Target : unique_incident_draft
  Incident ||--o{ ScopeRevision : frozen_targets_and_revisions
  Incident ||--o{ Target : affected
  Incident ||--o{ IncidentEvent : append_history
  Target ||--o| Prevention : mandatory
  Prevention }o--|| RegressionCase : expected_scope
  Prevention }o--|| RegressionDataset : new_frozen_version
  ImpactReview ||--o| ImpactReviewFinal : explicit_approval
  ImpactReviewFinal ||--|| ChangeExport : preserved_snapshot
```

### API 예시

아래 경로는 `/ivd` 접두어를 사용합니다. 인증은 기존 로컬 합성 계정의 Bearer 토큰을
사용합니다. QA 권한과 제품·시장 할당을 서버에서 검사하며 일반 작성자·관리자는 QA
권한을 자동으로 받지 않습니다. 사고 등록자 자신의 종결 승인은 기존 통제로 거부됩니다.

```http
POST /ivd/ai-incidents
Authorization: Bearer <local-qa-token>
Idempotency-Key: incident-hiv-001
Content-Type: application/json

{"product_id":"IVD-HIV-DEMO","market":"EU","version_id":"<candidate-id>","plan_revision_id":"<revision-id>","first_draft_id":"<draft-id>","error_type":"missing_impact","owner":"합성 조사 담당","due_date":"2026-12-10","reason":"필수 로트 적용 검토 누락","reviewer":"server-account"}
```

```http
POST /ivd/ai-incidents/<incident-id>/scope
Idempotency-Key: scope-001

{"draft_ids":["<draft-id>"],"reason":"조사 범위 확정","reviewer":"server-account"}

POST /ivd/ai-incident-targets/<target-id>/reviews
Idempotency-Key: review-001

{"state":"correction_needed","reason":"필수 영향 항목 누락","evidence_ids":["<allowed-revision-id>"],"reviewer":"server-account"}
```

- `GET /ai-incidents/{id}`: 확정 범위, 신규 발견, 원본·정정 이력, 회귀 링크, 수정 후보 평가 ID.
- `POST /ai-incidents/{id}/investigation`: `observed_facts`, `cause_hypotheses`, `confirmed_cause`, `evidence_ids`, `capa_ids`. 원인 확정에는 근거 필수. 기존 CAPA API로 생성한 동일 제품·시장 CAPA를 연결합니다.
- `POST /rollout-assignments/{id}/regenerate`: `request_id`로 기준 버전 작업을 멱등 생성. 원래 검토가 확정돼 있으면 원본 참조를 남긴 새 검토 개정본을 생성합니다.
- `POST /ai-incident-targets/{id}/reviews`: `pending / correction_needed / no_impact / completed`; 이유·허용 근거 필수. 완료는 재생성 초안 또는 원본 참조가 있는 새 정정 확정본을 요구합니다.
- `POST /ai-incident-targets/{id}/regression`: `feedback_id`, `parent_dataset_id`, `impact_item_ids`, `evidence_ids`, `reason`. QA 채택 피드백에서 기존 사례를 복사한 새 데이터셋 개정본을 동결합니다. 같은 대상의 중복 등록은 재사용합니다.
- 기존 `/ai-release-policies`, `/ai-versions/{id}/evaluations` 사용. 사고 필수 사례 누락·실패·입력/근거 변경 시 후보 승인 게이트가 차단됩니다. 평가와 후보 활성화, 사고 종결은 별도 QA 행위입니다.
- `POST /ai-incidents/{id}/close`: 미확정 신규 대상·미완료 재검토·미종결 CAPA·대기/실행 중 문제 버전 작업을 ID·사유로 반환합니다.
- `GET /ai-incidents/{id}/export?format=json|markdown`: 합성 표시, 원본 연결, 범위 개정본, 정정/회귀/평가 이력.

### 로컬 실행 및 3분 데모

```bash
python -m alembic upgrade head
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
# 별도 터미널 (기존 환경의 Python 의존성 설치 필요)
python scripts/demo_ai_incidents.py
python -m pytest tests/test_ai_incidents.py -q
python -m pytest tests -q
cd frontend
npm run build
```

데모 스크립트는 `reports/incidents/demo-*/demo.db`에 별도 합성 DB를 만들고 실제 FastAPI
라우트를 TestClient로 실행합니다. 기존 DB는 변경하지 않습니다. 큐 저장 작업은 기존
`security.run_job` 워커 함수로 로컬 실행하며 외부 AI 키가 필요 없습니다.

1. 0:00~0:45: 합성 HIV EU 설명서 요청, 사전 승인·섀도 기준을 통과한 조건부 모의 후보로
   초안 두 개를 생성하고 한 결과를 QA 확정·내보냅니다. `[LIMITED-LOT]` 새 사례에서만
   로트 항목을 누락하는 모의 오류입니다. 평가 뒤 후보 설정을 변경하지 않습니다.
2. 0:45~1:30: QA 누락 확인으로 제한 적용 중단. 사고 범위에 미확정·확정 결과를 추가하고
   다음 요청이 기준 버전으로 배정되는지 확인합니다. 화면 `?incidents=1`에서 신규 발견과
   확정 범위, 당시 근거 원문·QA 결정을 확인합니다.
3. 1:30~2:15: 기준 버전으로 재생성. 내보낸 결과는 새 개정본으로 QA 승인하고 원본 파일의
   SHA-256 및 바이트가 보존되는지 검사합니다.
4. 2:15~3:00: QA 채택 실패 사례를 새 데이터셋의 필수 사례로 등록하고 실패 후보 차단,
   수정 후보 통과를 확인합니다. 별도 QA가 사고를 종결하고 Markdown·JSON을 내보냅니다.

실행 결과는 `summary.json`, `incident-report.json`, `incident-report.md`,
`original-export.json`, `corrected-final.json`, `corrective-evaluation.json`입니다.
이 데모의 평가는 구조·ID 범위의 모의 회귀 평가입니다. 설명의 의미 적합성은 자동 정확도로
계산하지 않으며 QA의 합성 판단을 별도로 표시합니다.

제한 적용 및 사고 상태 전이:

```mermaid
stateDiagram-v2
  [*] --> draft
  draft --> active: 별도 QA 시작 승인·필수 회귀·섀도 통과
  active --> active: 최소 표본·품질 확인 후 새 계획 개정본 확대
  active --> stopped: QA 필수 영향 항목 누락 확정 또는 수동 중단
  stopped --> investigating: 품질 사고 등록
  investigating --> investigating: 범위 새 개정본·신규 발견·정정·회귀 평가
  investigating --> closed: 별도 QA 종결·미완료 및 신규 대상 없음
```

처음부터 존재하던 모든 제한 적용 기능을 완료한 것으로 가정하지 않습니다. 이번 최소 연결은
`impact_draft` 업무 범위, 모의 추론 설정, 하나의 활성 계획 슬롯을 사용합니다. 중단 후 슬롯을
예약한 채 영향 대상 재검토를 진행합니다. 중단 계획의 자동 종료·슬롯 재개방은 이번 범위에
포함하지 않습니다. 운영 인증/MFA, 실제 외부 모델, Redis 워커 배포, PostgreSQL 동시 잠금은
별도 환경 검증이 필요합니다.

데모를 화면에서 조회하려면 생성된 경로를 선택해 API를 실행합니다(기존 8000 프로세스가
있으면 먼저 종료). 로컬 합성 QA 토큰은 `synthetic-release-qa`, 별도 종결 QA 역할이 있는
작성자 토큰은 `synthetic-release-author`입니다. 실제 인증용 토큰으로 사용하지 않습니다.

```bash
# POSIX 예시; PowerShell에서는 $env:DATABASE_URL = 'sqlite:///reports/incidents/demo-<id>/demo.db'
DATABASE_URL=sqlite:///reports/incidents/demo-<id>/demo.db SECURITY_MODE=enforce APP_ENV=local python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
python scripts/verify_ai_incidents.py reports/incidents/demo-<id>
```

프런트엔드 `?incidents=1`에서 사고 등록, 영향 대상 확정, 조사·CAPA 연결, QA 재검토,
기준 버전 재생성 작업 등록, 필수 회귀 등록, 보고서 내보내기를 제공합니다. 작업 등록 후
실행은 기존 워커 함수를 사용합니다. 스크립트 데모는 워커 실행까지 자동으로 수행합니다.

종결한 사고에 추가 연결이 발견되면 `POST /ai-incidents/{id}/reopen`에 검토 사유와 멱등 키를
보내 명시적으로 재개한 뒤 새 범위 개정본을 확정합니다. 기존 범위와 종결 이벤트는 보존됩니다.
이번 구현의 상세 변경 파일·검증 규칙·데모 ID·미검증 항목은 `docs/AI_INCIDENT_REPORT.md`,
최종 전체 테스트 결과는 `reports/incident-regression-final.txt`에 있습니다.

## AI 품질 사고 CAPA 효과성 평가 · 재발 감시 (0024)

**합성 데이터 · 내부 검토 기준 예시**. 이 기능의 평가 대상은 AI가 생성한 변경 영향평가
초안의 품질입니다. 기존 제품 불만/유통 수량을 분모로 쓰는 효과성 평가와 별도로 저장하며,
기존 CAPA 조치·실행 증빙·변경 연결·권한·감사 이력을 재사용합니다. 회귀 테스트를 통과해도
관찰 평가가 대기 또는 미달이면 CAPA를 종결할 수 없습니다.

### 집계 단위와 판정 규칙

- 평가 단위는 **`변경 요청 ID + 시장`**입니다. 같은 요청에서 생성한 여러 초안·작업 재시도와
  재생성 개정본은 한 단위로 집계합니다. 버전이 고정된 `Assignment`와 완료된 업무 초안의
  참조를 사용합니다. 비교 전용 섀도 결과와 업무 초안이 없는 작업은 포함하지 않습니다.
- 제품·시장·수정 버전 ID가 모두 같고 초안 작업 등록 시각이 관찰 구간 **`[시작, 종료)`**에
  들어가는 자료만 선택합니다. 모든 비교는 시간대가 있는 UTC 시각으로 정규화합니다.
- 단위 안의 가장 최근 QA 판정을 대표값으로 선택합니다. 정렬은 **QA 결정 시각 → QA 개정 번호
  → QA ID**의 내림차순입니다. QA ID는 같은 시각의 동률을 일관되게 해소할 뿐 관계 추정에
  사용하지 않습니다. 최신 판정이 `hold`이면 미검토로 계산합니다.
- 관찰 종료 뒤 늦게 완료/정정된 QA 판정도 해당 관찰 구간의 초안에 대한 새 평가에는 반영합니다.
  이미 확정한 평가에는 당시 대상 요청·배정·초안·대표 QA ID/개정본·근거를 그대로 보존합니다.
- 새 관리형 일반 작업, 직접 초안 생성과 섀도 업무용 초안에도 배정 참조를 기록해 제한 적용
  작업 외의 수정 버전 초안도 추적합니다. 과거 참조 없는 데이터를 추정해서 만들어 넣지 않습니다.

```text
대상 요청 수 = 관찰 구간에 포함된 서로 다른 (변경 요청 ID, 시장)의 수
QA 완료 수 = 대표 QA 판정이 pass 또는 error인 단위 수
미검토 수 = 대상 요청 수 - QA 완료 수
동일 오류 확인 수 = 대표 QA가 error이며 대상 오류 유형을 확인한 단위 수
재발률 = 동일 오류 확인 수 / QA 완료 수
```

분모가 0이면 `null / 산출 불가`입니다. 종료 전 또는 최소 QA 건수 미달이면 `평가 대기`입니다.
종료 시각에 도달하고 표본이 충족되면 기준과 비교합니다. 기준 예시는 최소 QA 5건,
재발률 0%이며 법정·제품 성능 기준이 아닙니다.

QA의 필수 영향 항목 누락 재발은 관찰 중에도 `(계획 계열, 업무 단위, 오류 유형)`의 유일한
재검토 항목을 생성해 사고에 연결합니다. 해당 배정에 활성 제한 적용 후보 계획이 있으면
기존 중단 절차에도 연결합니다. 평가/QA 재시도로 같은 재검토 항목을 중복 생성하지 않습니다.

### API·DB와 승인

| 요구사항 | API / 근거 테스트 |
|---|---|
| 사고에 연결된 CAPA 생성 | `POST /ai-incidents/{id}/capas`, 기존 Capa 모델 재사용 |
| 계획 등록·개정·관찰 전 QA 확정 | `POST /capas/{id}/ai-effectiveness-plans`, `POST /ai-effectiveness-plans/{id}/confirm`; `test_plan_boundaries_scope_and_missing_values` |
| 분모 0·시간 경계·범위 제외 | `GET /ai-effectiveness-plans/{id}`; 위 테스트 및 전체 시나리오 테스트 |
| 재시도/재생성 중복 제외 | `test_effectiveness_wait_failure_rework_pass_frozen_qa_and_close_retry` |
| 필수 누락의 재발 재검토·중복 방지 | 기존 `/rollout-assignments/{id}/reviews`에 연결; 같은 테스트 |
| 원본 평가 보존·QA 정정·오래된 근거 거부 | 같은 테스트의 실패 결과 보존 및 통과 결과 QA 개정 이후 종결 거부 |
| 재조치·새 기간·멱등 종결 | `POST /capas/{id}/actions`, 실행 확인 API 재사용, `POST /capas/{id}/ai-effectiveness-close`; 같은 테스트 |
| 제품·시장별 조회/내보내기 제한 | 두 테스트의 다른 시장 404 확인 |

새 테이블은 `ivd_ai_effectiveness_plans`, `ivd_ai_effectiveness_results`,
`ivd_ai_effectiveness_recurrences`, `ivd_ai_effectiveness_closures`입니다. 일반 CAPA의
제품·시장 및 조치 이력을 재사용합니다. 계획은 CAPA별 증가하는 개정 번호를 갖고 부모 계획과
변경 사유를 남깁니다. 확정한 기준을 덮어쓰는 수정 API는 제공하지 않습니다.

```mermaid
erDiagram
    Incident ||--o{ Capa : stored_capa_ids
    Capa ||--o{ CapaAction : execution_evidence
    Capa ||--o{ AIPlan : versioned_observation
    AIVersion ||--o{ AIPlan : fixed_version
    VersionEvaluation ||--o{ AIPlan : mandatory_regression
    AIPlan ||--o{ AIResult : frozen_units_and_qa_revisions
    AIPlan ||--o{ Recurrence : incident_and_stop_links
    Assignment ||--o{ RolloutReview : append_qa_revisions
    ImpactReview ||--o{ Assignment : business_request
    AIResult ||--o| Closure : explicit_qa_decision
    Capa ||--o| Closure : unique_capa
```

등록·확정·평가·종결은 서버의 QA 권한과 제품·시장 할당을 검사합니다. 기존 권한 통제에 따라
계획 작성자는 자신의 확정을 승인할 수 없고, CAPA 작성자의 자기 종결도 거부합니다. 조치 작성과
별도 QA 실행 확인도 분리합니다. 계획 확정은 서버 시각 기준 관찰 시작 전이어야 하며 클라이언트가
`as_of`를 지정해 종료 시점을 앞당길 수 없습니다. 종결 트랜잭션에서 최신 계획·필수 조치·회귀 근거·
현재 대표 QA와 선택한 확정 결과를 재확인합니다. QA 변경, 신규 계획 및 종결은 기존 잠금과
트랜잭션 경계를 사용합니다. 종결 요청의 같은 멱등 키는 기존 결정을 반환하고 다른 본문은 409입니다.

```http
POST /ivd/capas/<capa-id>/ai-effectiveness-plans
Authorization: Bearer <local-author-with-qa-role>
Content-Type: application/json

{"incident_id":"<incident-id>","version_id":"<fixed-version-id>","evaluation_id":"<regression-evaluation-id>","parent_id":null,"error_type":"missing_impact","observation_start":"2026-12-02T00:00:00+00:00","observation_end":"2026-12-09T00:00:00+00:00","minimum_reviews":5,"maximum_recurrence_rate":0,"owner":"합성 QA 담당","reason":"필수 로트 적용 누락 재발 감시","reviewer":"server-account"}

POST /ivd/ai-effectiveness-plans/<plan-id>/confirm
Idempotency-Key: confirm-plan-001
Authorization: Bearer <separate-local-qa>

{"reason":"관찰 시작 전 필수 회귀·기준 확인","reviewer":"server-account"}

POST /ivd/ai-effectiveness-plans/<plan-id>/evaluate
Authorization: Bearer <local-qa>

{"reason":"대상 요청과 대표 QA를 확인해 결과 확정","reviewer":"server-account"}
```

평가 응답의 `snapshot.metrics` 예시:

```json
{"target_request_count":5,"qa_completed_count":5,"unreviewed_count":0,"recurrence_count":1,"recurrence_denominator":5,"recurrence_rate":0.2,"status":"failed","status_label":"기준 미달"}
```

```http
POST /ivd/capas/<capa-id>/ai-effectiveness-close
Idempotency-Key: close-capa-001
Authorization: Bearer <separate-local-qa>

{"result_id":"<latest-passed-result-id>","reason":"필수 조치·필수 회귀·관찰 근거 확인","reviewer":"server-account"}
```

기존 `/capas/{id}/close`는 AI 관찰이 연결된 열린 CAPA의 효과성 검사를 우회할 수 없습니다.
필수 조치 미완료, 연계 변경 진행, 관찰 대기/미달, 최신 QA·회귀 근거가 반영되지 않은 경우
차단 ID와 이유를 응답합니다. `GET /capas/{id}/ai-effectiveness/export?format=json|markdown`
및 기존 사고 내보내기에 사고 → CAPA → 수정 버전 → 효과성 평가 → 종결 결정이 포함됩니다.

### 실행·마이그레이션·3분 데모

```bash
python -m alembic upgrade head
python -m pytest tests/test_ai_effectiveness.py -q -p no:cacheprovider
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_ai_effectiveness.py
python scripts/verify_ai_effectiveness.py reports/ai-effectiveness/demo-<id>
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
cd frontend
npm run build
```

생성 경로는 `reports/ai-effectiveness/demo-*/`입니다. 데모는 별도 합성 DB에 실제 API와 기존
워커 함수를 실행합니다. 장기간 관찰을 기다리지 않도록 테스트 프로세스에서 서버 시계를 주입해
과거의 합성 관찰 기간을 진행합니다. 일반 API에는 시계 변경 또는 종료일 우회 기능이 없습니다.
감사 등록 시각은 실제 실행 시각이며 합성 업무 시각과 구분합니다. 실제 외부 모델 호출은 없습니다.

1. **0:00~0:45**: 가상 HIV 설명서 변경의 필수 로트 누락 사고 → CAPA와 필수 조치 → 필수 회귀를
   통과한 수정 버전 → 관찰 계획 QA 사전 확정 → 별도 QA의 실행 증빙 확인.
2. **0:45~1:20**: 관찰 중 QA 완료 **3건, 재발 0건**에서 평가 대기 및 종결 제한 확인.
   같은 변경 요청의 재시도 초안을 추가해도 분모가 늘지 않는지 확인.
3. **1:20~2:00**: 기간 종료 시 QA **5건, 재발 1건 = 20%**로 기준 미달.
   중복 없는 재발 재검토 항목과 원래 사고를 조회. QA 정정은 새 판정 개정본으로 저장하며
   실패한 확정 결과가 그대로 남는지 확인.
4. **2:00~3:00**: 재조치와 새 관찰 계획 개정본 확정 → 새 기간 QA **5건, 재발 0건 = 0%** →
   QA가 최신 근거로 CAPA 종결. 같은 종결 요청 재전송 시 결정 ID가 하나인지 확인.

`?ai_effectiveness=1` 화면에서 계획별 분자·분모·미검토, 조치 실행 증빙, 회귀 결과와 관찰 결과,
대표 QA 개정본, 재발 항목 및 초기/재평가를 비교합니다. 합성 QA 토큰은 기존 데모와 같이
`synthetic-release-qa`이며 계획 제안/조치 등록은 `synthetic-release-author`를 사용합니다.
선택한 데모 DB를 `DATABASE_URL=sqlite:///reports/ai-effectiveness/demo-<id>/demo.db`로 API에
연결하세요. 실제 현업 리뷰는 **리뷰 미실시**입니다.

## QMS 소프트웨어 변경 검증 패키지 (0025)

**가상 제품 · 내부 검증 예시**. 첫 적용 범위는 초기 보고 검토 건의 보고 기한 산정 규칙입니다.
기존 `ivd_reporting.calculate_deadline`과 규칙·휴일 달력·기한 개정본, 제품·시장 권한,
QA 역할, 감사 이벤트를 재사용합니다. 기존 환불 모델의 요구사항은 환불 정책과 결합돼 있어,
소프트웨어 검증용 요구사항은 제품·시장별 안정적인 ID/버전으로 별도 저장했습니다.

이번 자동 검증 프로파일은 가상 **1영업일 → 2영업일**, 적용 시작일 **2026-11-24**,
휴일 **2026-11-30(월)**, 시간대 **Asia/Seoul**입니다. 일반 법정 보고 기한을 제시하는 기능이
아닙니다. 다른 변경은 해당 변경에 맞는 자동 사례/기대값 프로파일을 추가해 검증해야 합니다.

| 요구사항 ID · 버전 | 필수 검증 조건 | 자동 사례 | 근거 pytest |
|---|---|---|---|
| REQ-SW-DUE-001 v1 | 시작일 직전에는 기준, 당일부터 신규 건에는 후보 사용 | CUTOVER-BEFORE, CUTOVER-ON, WEEKEND-HOLIDAY | `test_qms_failed_cutover_new_revision_qa_apply_and_preserved_deadline` |
| REQ-SW-DUE-002 v1 | 기존 확정 기한 ID·개정본·산정 근거 보존 | PRESERVE-CONFIRMED | 같은 테스트의 기존 API·새 API/DB 보존 검사 |
| REQ-SW-DUE-003 v1 | 규칙 또는 기산 일시 누락 시 미확정, 기한 null | MISSING-RULE, MISSING-ANCHOR | 같은 테스트 및 기존 `test_ivd_reporting.py` |
| 승인 증빙 일치 | 미실행·실패·이전 후보 증빙·변경된 규칙 차단 | 부분 실행, 이전 run_id, 후보 변조 | 위 테스트 및 `test_qms_candidate_drift_and_run_idempotency` |
| 별도 QA·멱등 | 자기 승인 거부, 같은 승인/적용 재전송은 기존 ID | QA 역할/작성자 비교·유일 전환 | 첫 테스트 |

### 실제 실행 증빙과 승인

`POST /software-changes/{id}/runs`는 클라이언트가 올린 pass 값을 저장하는 API가 아닙니다.
서버가 실제 규칙 선택과 기존 기한 계산 함수를 호출하고, 고정 날짜·가상 달력·등록한 기존
확정 기한으로 기대값/실제값을 비교합니다. 각 실행에는 실행 ID, 사례 ID, 요구사항 ID,
코드 HEAD 커밋 SHA, 실제 실행 소스 SHA-256, 후보/기준/달력 개정본, 실행자와 시각을 저장합니다.
실행 방식은 `server-contract-tests-v1`이며 별도 pytest 통합 테스트도 실행합니다.

현재 작업에는 미커밋 변경이 있으므로 HEAD만으로 실행 소스를 주장하지 않습니다.
`working_tree_note`와 두 실행 파일(`qms_software.py`, `ivd_reporting.py`)의 바이트 해시를 함께
저장하고, 실행 이후 코드나 후보 규칙이 바뀌면 재검증을 요구합니다. 실제 pytest 결과는
`reports/qms-targeted-final.txt`, 전체 결과는 `reports/qms-regression.txt`에 남깁니다.

- 새 후보는 기존 변경을 덮어쓰지 않고 새 변경 개정본으로 등록합니다.
- 필수 사례가 미실행/실패이면 API와 화면에 요구사항 ID·사례 ID·사유를 반환합니다.
- 이전 후보 실행을 다른 후보 승인 근거로 사용할 수 없습니다. 확정 시 규칙/달력과 실행 코드
  해시를 재확인하며 검토 중 후보·증빙이 바뀌면 409입니다.
- 작성자와 다른 QA가 승인/보류합니다. 관리자는 QA 권한을 자동으로 받지 않습니다.
  수동 검토에는 기록자·시각·사례 ID·기준/후보 근거 ID·사유를 남기며 자동 실패를 덮어쓰지 않습니다.
- QA 승인과 규칙 적용은 각각 기록합니다. 적용 시 현재 범위 epoch·최신 QA 결정·승인 근거를
  재확인하고, 같은 멱등 키의 승인/적용은 이력을 중복 생성하지 않습니다.
- 적용 이력에는 승인 당시 규칙/달력을 동결합니다. 새 건은 시스템 등록 시각을 규칙의 시간대로
  변환한 **현지 등록 날짜**로 적용 시작일을 판단합니다. 기산 일시는 별도로 기존 계산기에 전달합니다.
- 기존 확정 초기 기한은 자동 재계산하지 않습니다. 기존 수동 기한 API도 활성 소프트웨어 검증
  정책을 우회해 확정 기한을 바꿀 수 없습니다. 후속 보고 기한은 기존 별도 검토 흐름을 유지합니다.
- 승인 당시 패키지는 `/software-decisions/{id}/export`에서 고정 스냅샷으로 받습니다.
  현재 진행 상태인 `/software-changes/{id}/export`와 구분합니다.

```mermaid
erDiagram
    SWRequirement ||--o{ SWChange : requirement_id_version_snapshots
    ReportingRule ||--o{ SWChange : baseline_candidate
    SWChange ||--o{ SWRun : actual_contract_execution
    SWChange ||--o{ SWManual : reviewer_evidence
    SWRun ||--o{ SWDecision : frozen_test_evidence
    SWDecision ||--o| SWApplication : separate_qa_application
    SWSetting ||--o{ SWApplication : scope_epoch_history
    ReportingCase ||--o{ ReportingDeadline : immutable_revisions
    SWApplication ||--o{ ReportingDeadline : applied_rule_snapshot
```

### API 예시

모든 아래 경로는 `/ivd` 접두어입니다. 기존 Bearer 인증과 제품·시장 할당을 적용합니다.

```http
POST /ivd/software-changes
Authorization: Bearer <local-author>
Content-Type: application/json

{"product_id":"IVD-HIV-DEMO","market":"KR","baseline_rule_id":"<rule-v1-id>","candidate_rule_id":"<rule-v2-id>","effective_from":"2026-11-24","feature":"reporting_initial_deadline","reason":"1영업일에서 2영업일로 변경 검증","preservation_case_ids":["<confirmed-case-id>"],"reviewer":"server-account"}

POST /ivd/software-changes/<change-id>/runs
Idempotency-Key: validation-run-001

{"case_ids":["CUTOVER-BEFORE","CUTOVER-ON","WEEKEND-HOLIDAY","PRESERVE-CONFIRMED","MISSING-RULE","MISSING-ANCHOR"],"reviewer":"server-account"}
```

`GET /software-changes/{id}`의 `gate`에 승인 가능 여부, 요구사항별 차단 사유,
최신 검토 토큰과 범위 epoch가 있습니다.

```http
POST /ivd/software-changes/<change-id>/decisions
Authorization: Bearer <separate-local-qa>
Idempotency-Key: qa-decision-001

{"run_id":"<run-id>","expected_token":"<gate-review-token>","choice":"approve","reason":"필수 요구사항과 실행 증빙 확인","reviewer":"server-account"}

POST /ivd/software-changes/<change-id>/apply
Authorization: Bearer <separate-local-qa>
Idempotency-Key: rule-apply-001

{"decision_id":"<approved-decision-id>","expected_epoch":0,"reason":"승인한 개정본 적용","reviewer":"server-account"}
```

- `POST /software-changes/{id}/versions`: `candidate_rule_id`, `reason`으로 새 후보 검증 개정본.
- `POST /software-changes/{id}/manual-reviews`: `case_ids`, `evidence_rule_ids`, `reason`.
- 신규 `/reporting-cases`는 검증된 적용 이력이 있으면 초기 기한을 자동 산정합니다.
- `POST /reporting-cases/{id}/validated-deadline`: 기존 확정 기한 보존 또는 승인된 규칙 산정.
- `GET /software-decisions/{id}/export?format=json|markdown`: 승인 당시 고정 패키지.
- `GET /software-changes/{id}/export?format=json|markdown`: 현재 요구사항·실행·결정·적용 추적표.

### 마이그레이션·실행과 3분 데모

```bash
python -m alembic upgrade head
python -m pytest tests/test_qms_software.py tests/test_ivd_reporting.py -q -p no:cacheprovider
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_qms_software.py
python scripts/verify_qms_software.py reports/qms-software/demo-<id>
# 생성한 DB를 선택한 뒤 기존 API를 실행
# PowerShell: $env:DATABASE_URL='sqlite:///reports/qms-software/demo-<id>/demo.db'
python -m uvicorn backend.main:app --host 127.0.0.1 --port 8000
cd frontend
npm run build
```

별도 합성 DB에 실제 API/마이그레이션/자동 테스트를 실행합니다. AI 키나 외부 전송은 필요 없습니다.
화면 `?software_validation=1`에서 `synthetic-qms-author`(변경 작성자), `synthetic-qms-qa`(별도 QA)
합성 계정을 사용합니다. 실제 인증용으로 사용하지 않습니다.

1. **0:00~0:45**: 기준 v1=1영업일, 후보 v2=2영업일. 변경 적용 시작일은 11/24지만 후보가
   11/25부터 적용되게 등록된 오류를 확인합니다. 자동 `CUTOVER-ON`은 실제 기한 **11/25**, 기대
   **11/26**으로 실패하며 REQ-SW-DUE-001로 QA 승인 제한을 표시합니다.
2. **0:45~1:30**: 후보 규칙 v3의 시작일을 11/24로 수정하고 새 변경 개정본을 생성합니다.
   이전 실행 증빙 재사용과 일부 테스트만 실행한 승인이 거부되는지 확인합니다.
3. **1:30~2:15**: 실제 자동 사례 **6/6 통과**. 주말·가상 월요일 휴일을 건넌 금요일 11/27의
   2영업일 기한은 **12/02 10:00 KST**입니다. 규칙/기산 일시 누락은 기한 미확정입니다.
   작성자의 자기 승인은 거부하고 별도 QA가 승인·적용합니다.
4. **2:15~3:00**: 새 건의 기한 **11/26 10:00 KST**와 기존 확정 건 **11/24 10:00 KST**를
   비교합니다. 기존 기한 ID/개정본/산정 근거가 보존되고 동일 승인/적용 재전송 시 이력이
   하나인지 확인한 뒤 승인 당시 Markdown·JSON 패키지를 내려받습니다.

산출물: `validation-package.md`, `validation-package.json`, `failed.json`, `missing.json`,
`passed.json`, `decision.json`, `application.json`, `old_deadline.json`, `new_case.json`,
`summary.json`, `verification.json`. 실제 현업 검토는 **리뷰 미실시 · 합성 QA 계정 시연**입니다.

## 데이터 마이그레이션 사전 검증과 전환 후 대사 (0026)

**가상 제품 · 데이터 전환 검증 예시**. 실제 업무/운영 DB에 접속하는 기능이 아닙니다.
서버가 등록한 `reports/migration-sandboxes/<UUID>/` 아래 별도 합성 SQLite DB만 처리합니다.
웹 API는 DB URL이나 파일 경로를 입력받지 않습니다.

현재 스키마에는 이미 `ReportingDeadline.rule_id`와 산정 스냅샷이 있으므로 이를 덮어쓰지
않습니다. 0026은 기한 개정본별 검증된 과거 근거를 1:1 자식 테이블
`ivd_deadline_provenance`에 추가합니다. `rule_revision_id`, `basis_revision_id`,
`evidence_revisions`, 검토 상태·사유를 기록합니다. 기존 FK/아카이브 규칙/근거 개정본을
대조할 수 있는 경우만 연결합니다. 자료가 없으면 ‘과거 산정 근거 확인 필요’이며 기존 확정
기한·상태·원문 JSON·원래 rule_id는 그대로 둡니다. 최신 규칙을 추측 연결하거나 재계산하지 않습니다.

### 요구사항·테스트 추적

| 요구사항 | 검증 | 근거 테스트 |
|---|---|---|
| REQ-MIG-001 원본 읽기 전용 | SQLite mode=ro + query_only, 사전/사후 파일 SHA-256 일치 | `test_migration_preflight_row_mismatch_unknown_rule_restore_and_retry` |
| REQ-MIG-002 확정 기한·상태·승인/증빙 보존 | ID 기반 행 비교, 기존 열 전체/참조 카탈로그 SQL 대조 | 같은 테스트와 독립 `verify_data_migration.py` |
| REQ-MIG-003 불명확 과거 근거 | 규칙 미확인 확정 건의 기한 유지, 새 참조 null/확인 필요 | 같은 테스트 |
| REQ-MIG-004 불일치/참조 유실 시 제한 | 변경 기한·깨진 증빙·승인 참조·삭제 행 검출 | 위 테스트 및 `test_broken_approval_reference_and_record_loss_block_transition` |
| REQ-MIG-005 재실행 안전 | Alembic head 재적용, 기한별 유일 메타데이터, 동일 대사/복구/승인 재사용 | 첫 테스트 |
| REQ-MIG-006 실제 복원 | target DB → backup DB → 별도 restored DB, 재대사와 파일 해시 | 첫 테스트 및 독립 SQL 검증 |
| REQ-MIG-007 신규 건 규칙 | 별도 복사 DB/프로세스에서 실제 FastAPI 신규 건 등록 | 대사 결과 `new_case_api`와 두 테스트 |
| REQ-MIG-008 권한·별도 QA | 제품/시장 검사, 작성자 자기 승인 거부, 미확인 ID 명시적 검토 | 첫 테스트 |

기준 합성 DB는 **0025**로 실제 생성합니다. 확정 기한 3건(규칙 확인 2건 + 미확인 1건),
기한 미확정 1건, 합계 4건을 만듭니다. 규칙/산정 증빙/보고 판단 ID와 과거 QMS 검증·승인·
적용 이력도 저장합니다. 원본의 QA 이력은 ‘합성 이전 이력’이며, 전환 QA 결정은 실제 API로
작성자와 별도 합성 QA 계정이 실행합니다. 현업 리뷰는 미실시입니다.

### 전환·대사·복구 구조

```mermaid
erDiagram
    ReportingDeadline ||--o| DeadlineProvenance : unique_deadline_id
    ReportingRule ||--o{ DeadlineProvenance : verified_historical_revision
    ReportingBasis ||--o{ DeadlineProvenance : archived_basis_revision
    SWChange ||--o{ Sandbox : existing_validation_package
    Sandbox ||--o{ Inspection : readonly_before_manifest
    Inspection ||--o{ Reconciliation : row_and_reference_comparison
    Reconciliation ||--o{ Recovery : actual_backup_restore
    Reconciliation ||--o{ TransitionDecision : qa_review
    Recovery ||--o{ TransitionDecision : restoration_evidence
```

대사 상태는 **보존 / 예상된 변경 / 확인 필요 / 불일치**입니다. ‘예상된 변경’은 기한 변경이
아니라 검증된 참조 자식 행의 추가를 의미합니다. 원래 기한·상태·근거 JSON은 별도로 동일성을
검사합니다. 복원 대사에서는 같은 메타데이터도 보존 상태로 확인합니다.

사전 목록과 전환 결과에는 시장별 건수, 원본 건/기한 ID·개정본, 확정/미확정 상태,
원래 rule_id, 규칙·증빙 카탈로그, 보고 판단/보고서/제출 참조와 QMS 실행→승인→적용 참조를
기록합니다. 불일치는 원본 ID·필드·기대값·실제값을 보존합니다.

새 필드는 자식 테이블에 추가해 기존 부모 테이블의 역사적 마이그레이션 정의를 바꾸지 않습니다.
`migration_v0026.py`는 0026의 고정된 참조 대조 함수이며 기한 계산기를 호출하지 않습니다.
새 업무 기한에는 ORM flush 후 같은 메타데이터를 생성합니다. 복원·대사는 실제 DB 파일을
사용하고, 데이터가 있는 0026 증빙 테이블의 다운그레이드는 기록 보존을 위해 제한합니다.

### 대사용 SQL 예시 (SQLite)

```sql
ATTACH DATABASE 'source.db' AS before_db;
-- 실제 검증기는 같은 ID의 모든 기존 열을 비교합니다. 아래는 핵심 기한 표시 예시입니다.
SELECT b.id AS deadline_id,
       json_extract(b.snapshot, '$.due_at') AS expected_due,
       json_extract(a.snapshot, '$.due_at') AS actual_due
FROM before_db.ivd_reporting_deadlines b
LEFT JOIN main.ivd_reporting_deadlines a ON a.id = b.id
WHERE a.id IS NULL
   OR a.case_id IS NOT b.case_id
   OR a.version IS NOT b.version
   OR a.rule_id IS NOT b.rule_id
   OR a.snapshot IS NOT b.snapshot;

-- 깨진 증빙 ID 확인
SELECT c.id AS case_id, proof.value AS broken_evidence_id
FROM ivd_reporting_cases c, json_each(c.evidence_ids) proof
LEFT JOIN ivd_evidence e ON e.id = proof.value
WHERE e.id IS NULL OR e.product_id IS NOT c.product_id;

-- 산정 승인 원본 참조 확인
SELECT d.id AS deadline_id,
       json_extract(d.snapshot, '$.calculation_decision_id') AS decision_id
FROM ivd_reporting_deadlines d
LEFT JOIN ivd_reporting_decisions r
 ON r.id = json_extract(d.snapshot, '$.calculation_decision_id')
WHERE json_extract(d.snapshot, '$.calculation_decision_id') IS NOT NULL
  AND (r.id IS NULL OR r.case_id IS NOT d.case_id);
```

`verify_data_migration.py`는 서비스 대사 함수를 재호출하는 대신 `ATTACH`와 `LEFT JOIN` SQL로
12개 원본 테이블을 독립 비교하고, 복원 DB와 새 근거 테이블도 직접 비교합니다.

### API·실행·복구 명령

```bash
python -m alembic upgrade head
python -m pytest tests/test_migration_validation.py tests/test_qms_software.py -q -p no:cacheprovider
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_data_migration.py
python scripts/verify_data_migration.py reports/data-migration/demo-<id>
```

데모가 출력한 `summary.json`의 `control_database`를 `DATABASE_URL`로 지정해 기존 API를
실행합니다. 화면은 `?migration_validation=1`입니다. source/target/backup/restored DB 파일은
합성 테스트 저장소에 두며 Git에서 제외합니다. 공개 다운로드 경로에 저장하지 않습니다.

아래 API는 `/ivd` 접두어, 기존 Bearer 인증, 작성자/QA 역할 및 제품·시장 할당을 적용합니다.

```http
POST /ivd/migration-sandboxes/<sandbox-id>/preflight
Authorization: Bearer synthetic-qms-author
Content-Type: application/json

{"reviewer":"server-account","reason":"원본을 수정하지 않는 사전 점검"}

POST /ivd/migration-sandboxes/<sandbox-id>/migrate
Authorization: Bearer synthetic-qms-author

{"reviewer":"server-account","reason":"별도 테스트 DB에 Alembic 0026 적용"}

POST /ivd/migration-sandboxes/<sandbox-id>/reconcile
Authorization: Bearer synthetic-qms-qa

{"reviewer":"server-account","reason":"ID별 기한·상태·규칙·승인·증빙 대조"}
```

복구 실행 명령 예시:

```bash
curl -X POST http://127.0.0.1:8000/ivd/migration-sandboxes/<sandbox-id>/recover \
  -H 'Authorization: Bearer synthetic-qms-qa' -H 'Content-Type: application/json' \
  -d '{"reviewer":"server-account","reason":"실제 백업을 별도 DB에 복원하고 재대사"}'
```

복구 API는 등록된 target DB의 현재 상태가 최신 대사와 같은지 확인한 뒤, 고유 파일명으로
백업과 복원 DB를 각각 생성합니다. 같은 근거의 재요청은 기존 실제 실행 결과를 반환합니다.
성공 표시는 파일 복사 예정 상태가 아니라 실제 복원·행 대사·파일 SHA-256 결과입니다.

```http
POST /ivd/migration-sandboxes/<sandbox-id>/approve
Authorization: Bearer synthetic-qms-qa
Idempotency-Key: data-transition-qa-001

{"reviewer":"server-account","reason":"기한 보존과 실제 복구를 확인하고 과거 근거 미확인 건을 별도 추적","reconciliation_id":"<run-id>","recovery_id":"<recovery-id>","acknowledged_ids":["<historical-unknown-deadline-id>"]}
```

확정 기한 변경, 기록 유실, 끊어진 참조, 신규 API 검증 실패, 최신 복구 미실행,
대사 이후 DB/백업 변경, 현재 코드의 기존 QMS 자동 검증 미충족은 전환 승인을 차단합니다.
확인 필요 건은 QA가 ID와 사유를 명시적으로 기록해야 하며, 승인 후에도 그 근거를 추정
연결하거나 확인 완료로 바꾸지 않습니다. 코드 승인과 테스트 DB의 데이터 전환 승인은 별도입니다.

`GET /migration-sandboxes/{id}/export?format=json|markdown`은 현재 대사,
`GET /migration-decisions/{id}/export?format=json|markdown`은 승인 당시 고정 패키지입니다.
기존 QMS 변경 상세에도 전환 패키지와 차단 사유가 연결됩니다. 검증 코드에는 HEAD 커밋과
미커밋 소스 해시를 함께 남기며, 스키마/비교/신규 API 검증 코드가 바뀌면 새 대사가 필요합니다.

### 3분 데모

1. **0:00~0:40**: 이전 스키마 0025의 4건을 읽기 전용 점검. 확정 3건/미확정 1건과
   과거 규칙 미확인 1건, 원본 파일 해시·ID·승인·증빙 참조 확인.
2. **0:40~1:20**: 첫 테스트 DB를 실제 전환하고 기한/증빙을 고의 변경. 대상 2건의
   불일치 필드 4개와 QA 전환 승인 제한 확인.
3. **1:20~2:10**: 새 테스트 DB에서 정상 0026 적용. 기존 4건 보존, 참조 연결 3건,
   확인 필요 1건을 확인하고 재실행해도 새 근거 행이 4건인지 점검.
4. **2:10~3:00**: 실제 백업→별도 DB 복원→SQL 재대사. 별도 복사 DB/프로세스에서 신규
   보고 건 API가 새 규칙으로 11/26 10:00 KST를 산정하는지 확인. 기존 근거 미확인 확정 건은
   11/24 10:00 KST 그대로 남깁니다. 별도 QA가 확인 필요 ID와 사유를 기록하고 고정 보고서 내보내기.

백업/대사는 합성 로컬 SQLite에 한해 실행했습니다. PostgreSQL 전환·운영 중 동시 쓰기·
구버전 애플리케이션 배포 롤백·실제 규제 제출은 검증하지 않았습니다. 외부 배포/원격 푸시는 하지 않습니다.

## 로컬 전환 리허설과 업무 복구 (0027)

합성 데이터 · 로컬 전환 리허설 측정값. 관리 DB는 Alembic `0027`이며,
격리된 업무 DB의 전환 대상은 **0025 → 0026**입니다. 기존 데이터 마이그레이션의
읽기 전용 SQL 매니페스트, 실제 SQLite backup/restore, 보고 API, 권한·감사·QA 흐름을 재사용합니다.
운영 DB 경로나 임의 DB URL을 API로 받지 않고 등록된 합성 sandbox 하위 파일만 사용합니다.

| 요구사항 | 구현·근거 테스트 |
|---|---|
| REQ-REH-001 버전·단계·시각 기록, 필수 단계 실패 후 진행 차단 | `test_failed_transition_recovery_retry_history_and_new_candidate_approval` |
| REQ-REH-002 전환 직전 백업을 별도 DB로 복원, 원인 DB 보존 | 위 테스트, 독립 SQL/파일 검사 `verify_transition_rehearsal.py` |
| REQ-REH-003 복원 SQL과 기존 조회·증빙·신규 등록 API가 모두 통과해야 업무 복구 완료 | `test_restore_pass_but_evidence_api_failure_is_business_recovery_failure` |
| REQ-REH-004 복구 성공으로 실패 전환을 승인하지 않음 | 두 테스트의 승인 409 검사 |
| REQ-REH-005 동일 요청 재사용, 새 시도와 새 후보의 이전 이력 보존 | 첫 테스트의 재전송·부모 ID·별도 QA·다른 시장 404 검사 |

```mermaid
flowchart TD
 A[기준 버전과 기존 업무 API 확인] --> B[전환 직전 백업]
 B --> C[별도 후보 DB에 0026 적용]
 C --> D[SQL 행·참조 대사]
 D -->|통과| E[후보 신규 업무 API]
 E -->|통과| F[별도 QA 검토]
 D -->|실패| G[후속 단계 차단 · 후보 DB 보존]
 E -->|실패| G
 G --> H[백업을 별도 DB로 복원]
 H --> I[복원 SQL + 0025 기준 앱 API]
 I -->|모두 통과| J[전환 실패 · 복구 완료]
 I -->|하나라도 실패| K[전환 실패 · 업무 복구 실패]
 J --> L[새 후보 버전 · 새 실행으로 재검증]
 K --> L
```

```mermaid
erDiagram
 IVD_SW_CHANGES ||--o{ IVD_REHEARSALS : change_id
 IVD_MIGRATION_SANDBOXES ||--o{ IVD_REHEARSALS : sandbox_id
 IVD_REHEARSALS ||--o{ IVD_REHEARSAL_ATTEMPTS : rehearsal_id
 IVD_REHEARSAL_ATTEMPTS ||--o{ IVD_REHEARSAL_STEPS : attempt_id
 IVD_REHEARSAL_ATTEMPTS ||--o| IVD_REHEARSAL_REVIEWS : attempt_id_unique
 IVD_REHEARSALS {
  string id PK
  string parent_id FK
  string product_id FK
  string market
  string request_key UK
  json snapshot "앱·스키마·마이그레이션 버전·코드 SHA"
 }
 IVD_REHEARSAL_ATTEMPTS {
  string id PK
  string parent_id FK
  int version "UNIQUE rehearsal_id/version"
  string request_key UK
  string transition_status
  string recovery_status
  json snapshot "실패 감지·업무 복구 완료 시각과 실측 초"
 }
 IVD_REHEARSAL_STEPS {
  string id PK
  string name "UNIQUE attempt_id/name"
  string status
  string started_at
  string ended_at
  json snapshot "SQL·API 결과·실패 사유"
 }
 IVD_REHEARSAL_REVIEWS {
  string id PK
  string request_key UK
  json snapshot "검토자·사유·결정·당시 전체 증빙"
 }
```

새 시도는 실패 파일을 덮어쓰지 않고 새 폴더에 기준 확인·백업부터 다시 실행합니다.
`retry_from`에 직전 실패 지점을 표시합니다. 같은 실행·시도·QA 멱등 키의 동일 요청은
기존 ID를 돌려주고 다른 본문은 409입니다. 전환 상태와 복구 상태는 별도 필드입니다.
QA 승인은 필수 단계, 후보 DB와 코드 해시, 작성자와 다른 QA 역할 및 시장 권한,
과거 근거 미확인 기록의 명시적 확인을 다시 검사합니다. 원래 확정 기한은 재계산하지 않습니다.

기준 앱 `backend/baseline_reporting_v0025.py`는 **0025 보고·증빙 호환 컴포넌트**입니다.
당시 보고 계산 로직과 구 스키마 SQL을 고정했고 현재 `main`을 로드하지 않습니다.
전체 과거 PMS 배포 바이너리를 복구한 검증은 아닙니다. 후보 v1/v2 명칭은 합성 장애
프로파일 식별자이며 실제 코드 SHA도 함께 기록합니다. 실제 다른 배포 이미지로 오인하지 마세요.
증빙 확인은 등록된 메타데이터와 개정본 조회이며 첨부 바이너리 복원 검증은 별도입니다.

### 실행과 CLI

기존 Python 의존성과 `PYTHONPATH` 설정을 사용합니다. 별도 합성 테스트 환경을 만드는 데모는
로컬 API 프로세스를 잠시 띄우고 실제 CLI로 HTTP 호출한 뒤 해당 프로세스를 종료합니다.

```powershell
python -m alembic upgrade head
python -m pytest tests/test_rehearsals.py -q
python scripts/demo_transition_rehearsal.py
python scripts/verify_transition_rehearsal.py reports/rehearsals/demo-a88695bd
# 전체 회귀
python -m pytest tests -q
```

이미 등록된 로컬 sandbox에서 수동 실행하는 예입니다. 토큰은 합성 로컬 계정만 사용합니다.
QA 토큰과 결정을 명시하지 않으면 자동 승인이 되지 않습니다.

```powershell
$env:REHEARSAL_AUTHOR_TOKEN='synthetic-qms-author'
$env:REHEARSAL_QA_TOKEN='synthetic-qms-qa'
python scripts/run_transition_rehearsal.py --sandbox-id SANDBOX_ID --candidate-version candidate-0026-v1-fault-profile --run-key interview-v1 --attempt-key interview-v1-first --fault missing_evidence --qa-choice hold --output-dir reports/rehearsals/interview-v1
# 동일 인자 재실행: 기존 실행·시도·결정 재사용. 새 attempt-key: 실패 이력 보존 후 새 시도.
python scripts/run_transition_rehearsal.py --run-id RUN_ID --attempt-key interview-v1-retry --qa-choice hold --output-dir reports/rehearsals/interview-retry
python scripts/run_transition_rehearsal.py --sandbox-id SANDBOX_ID --candidate-version candidate-0026-v2-clean-profile --parent-run-id FAILED_RUN_ID --run-key interview-v2 --attempt-key interview-v2-first --qa-choice approve --acknowledge-historical-unknowns --output-dir reports/rehearsals/interview-v2
```

CLI 종료 코드: **0 QA 승인 완료 / 1 전환 실패(복구 성공 포함) / 2 오류 또는 QA 대기**.
과거 근거 확인 옵션은 데모의 미확인 ID를 검토한 뒤 선택하는 명시적 확인입니다.
완전 자동 운영 승인 용도로 사용하지 않습니다.

API (`/ivd`, 인증 필요, OpenAPI 실제 스키마 제공):

- `POST /rehearsals`: `{"sandbox_id":"...","candidate_app_version":"candidate-0026-v2-clean-profile","fault":"none","parent_id":null,"reviewer":"server-account","reason":"새 후보 전환 검증"}` + `Idempotency-Key`.
- `POST /rehearsals/{id}/attempts`, `POST /rehearsal-attempts/{id}/execute`: `{"reviewer":"server-account","reason":"격리 환경 검증"}`. 시도 등록에는 멱등 키 필요.
- `GET /rehearsals`, `GET /rehearsal-attempts/{id}`: 단계별 SQL, API, 버전과 복구 측정값 조회.
- `POST /rehearsal-attempts/{id}/decisions`: `{"reviewer":"server-account","choice":"hold","reason":"증빙 연결 대사 실패","acknowledged_ids":[]}` + 멱등 키. 실제 검토자는 인증 계정에서 결정.
- `GET /rehearsal-attempts/{id}/export?format=markdown` 및 `format=json`: 현재 실행 증빙.
- `GET /rehearsal-reviews/{id}/export`: QA 당시 고정 증빙. 이후 실행과 구분.

### 3분 데모

1. **0:00~0:45** `?rehearsal=1`에서 실패 v1을 선택합니다. 4건 중 증빙 연결 1건을
   의도적으로 누락시켜 SQL 불일치가 발생하고 후보 API/QA 단계가 차단된 것을 봅니다.
2. **0:45~1:30** 전환 직전 0025 백업 → 별도 복원 DB → 기준 앱의 기존 확정 기한,
   증빙 개정본 조회와 합성 신규 등록을 봅니다. 약 2.72초는 **로컬 측정값**이며,
   ‘전환 실패 · 복구 완료’ 상태와 QA 보류가 유지됩니다. 복원 증빙 API 503 사례는
   SQL 복원 성공에도 ‘업무 복구 실패’입니다.
3. **1:30~2:15** 새 후보 v2의 별도 실행에서 기존 4건 대사 불일치 0건,
   기존 11/24 10:00 KST 기한 보존, 신규 건의 11/26 10:00 KST를 실제 API 결과로 확인합니다.
4. **2:15~3:00** 작성자와 다른 합성 QA 계정으로 승인된 이력과 Markdown/JSON을 확인합니다.
   이전 실패·재시도·새 후보 부모 ID는 유지됩니다. 실제 전문 QA 리뷰는 미실시입니다.

검증 결과와 한계: `docs/TRANSITION_REHEARSAL_REPORT.md`.
