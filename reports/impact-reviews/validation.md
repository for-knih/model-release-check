# 의료기기 변경 영향평가·구조화 AI 검토 완료 보고서

2026-11-27 · **가상 제품 · 검토용 예시**. Python/FastAPI·SQLAlchemy API, 마이그레이션, 한국어 화면과 검증 세트를 실제 구현하고 로컬에서 실행했습니다. 외부 배포·원격 푸시·기관 제출은 하지 않았습니다.

프로젝트 경로: `C:/Users/정준하/Documents/Codex/2026-11-22/model-release-check-ai-ai-1/outputs/model-release-check`.

## 직접 변경한 API·DB

- 기존 `POST /ivd/changes`에 `document_replacements`를 추가했습니다. 제품 ID·시장별 기준 패키지·기준 제품 개정본을 대조하고 같은 제품/섹션의 상위 문서 개정본만 제안할 수 있습니다. 전후 ID는 기존 변경 요청의 `document_changes` JSON에 저장합니다.
- 기존 `ImpactRule`/`calculate_candidates()`를 재사용합니다. `ifu_document → labeling` 규칙 버전과 기준 패키지 매핑으로 문서를 찾고, 같은 제품·시장의 실제 배포 계획/로트 적용을 연결합니다. **계획과 실제 개정본이 불일치하는 적용 기록도 후보에 포함**합니다. 관계가 없으면 수동 확인 후보/누락 정보를 남깁니다.
- `/ivd/changes/{id}/impact-reviews`에서 시장별 검토 스냅샷을 생성합니다. `/ivd/impact-reviews/{id}`로 고정 후보·원문·현재 재검토 여부·이력을 조회합니다.
- `/drafts`는 manual/mock/huggingface 실행 방식, 프롬프트/모델 식별자, 원응답, 항목 오류를 별도 저장합니다. `/decisions`는 검토자의 개정 필요/유지/추가 확인·사유·시각·인용을 저장합니다.
- `/confirm`은 `Idempotency-Key`와 `expected_token`으로 중복 확정과 화면을 연 뒤의 기준 개정을 검사합니다. `/impact-review-finals/{id}` 및 기존 `/change-exports/{id}`가 당시 JSON/Markdown을 제공합니다.
- 0017에 검토·초안·불변 확정·직렬화 가드 테이블4개를 추가했습니다. `ImpactReview`는 변경/시장/버전 유일 제약, `ImpactReviewFinal`은 검토 ID 및 멱등 키 유일 제약을 가집니다. 기존 `ChangeEvent`, `ChangeExport`, 제품/문서/증빙 개정 모델을 재사용합니다.

## 구현한 검증 규칙

1. **구조**: Pydantic `DraftItem`의 document_revision_id, reason, evidence_ids, missing_information을 필수로 검증합니다. 빈 근거·숫자 사유·잘못된 루트 구조/추가 필드 등을 항목별 오류로 반환합니다. 전체 응답 스키마는 `/ivd/impact-draft-schema`로 조회합니다.
2. **참조 범위**: 문서가 현재 검토에 선택된 서버 후보인지, 근거가 선택 문서·같은 제품/시장 연결에서 만든 허용 ID 집합에 속하는지 검사합니다. 없는 ID·타 제품/시장·범위 밖 개정본은 거부됩니다. 잘못된 항목과 정상 항목이 섞여 있으면 정상 항목만 별도로 반환하며 원응답과 오류도 보존합니다.
3. **내용 판단 분리**: 인용 ID가 맞더라도 문장이 근거에 부합한다고 자동 판단하지 않습니다. `content_validated=false`, `content_accuracy=not_measured`로 표시하고 문서 원문·섹션·증빙 개정본을 검토자에게 보여줍니다.
4. **AI 실패 격리**: 공급자 시간 초과/JSON 오류/부분 검증 실패를 초안 시도에 기록합니다. 변경 요청과 서버 후보는 유지되고 수동 결정·내보내기는 키 없이 동작합니다. HF 호출에는 선택한 제품/시장/문서 자료만 전달하며 도구를 제공하지 않습니다.
5. **동시성·과거 보존**: 규칙 가드→제품 잠금 아래 현재 참조 해시를 다시 대조합니다. 문서/증빙 개정 작성도 제품 잠금을 사용합니다. 같은 확정 재전송은 기존 ID, 같은 키의 다른 본문은409입니다. 과거 확정/보고서는 원문·버전·결정 스냅샷을 보존합니다. 제품 기준 개정본 변경도409로 검증했습니다.

## 실제 테스트 결과

| 검사 | 결과 | 파일 |
|---|---|---|
| 기존 기능 포함 전체 pytest | **173 passed, 4 skipped**, 186.70초 | `tests.txt` |
| 최종 불일치 연결·제품 기준 충돌·멱등 키 충돌·마이그레이션 검사 | **25 passed**, 30.64초 | `final-targeted-tests.txt` |
| 기존 변경관리 집중 회귀 | **11 passed**, 38.70초 | 실행 도구 출력 |
| TypeScript/Vite | 성공, **43 modules**, 2.89초 | `frontend-build.txt` |
| 실제 로컬 DB | **0017 (head)** | `migration.txt` |
| 로컬 HTTP 데모 | 후보/연결·모의 오류·수동 결정·중복/개정 충돌·과거 보존 통과 | `demo.json`, `api-examples.json` |
| 오프라인 보고서/기준 지표 검사 | 통과 | `verification.json` |
| 브라우저 실제 저장 | 새 검토 v2 생성 → 모의 인용 오류 → 추가 확인 사유 저장 → 확정 ID 및 다운로드 확인 | `ui-demo.json`, `browser-review.json/.md` |
| 최종 API 재조회 | 브라우저 확정 및 EU/KR 과거 보고서 바이트 일치 | `live-check.json` |

전체 실행 후 배포/실제 버전 불일치 연결을 보완하고 해당 분기와 제품 개정·멱등 키 충돌을 포함한 최종25건을 다시 통과했습니다. 동시성 테스트는 SQLite 파일 DB의 별도 연결과 실제 병렬 요청으로 같은 확정 ID 재사용/행1개, 근거 개정 선행 시409 또는 확정 선행 시 당시 개정본 보존을 검사했습니다. 건너뛴4건은 PostgreSQL 전용 통합 테스트입니다. 경고는 기존 TestClient/anyio deprecated API 경고입니다.

## 시연에서 확인한 기록

- 변경 요청 `4a079972-ede1-4836-a363-98c1da677e63`은 기존 HIV 가상 제품과 EU/KR 기준 패키지를 재사용했습니다.
- EU 문서 후보는 설명서 `1aa5c0de-2477-471f-b420-46d51a140744` **Rev.03** 한 개입니다. 최종 시연에서는 과거 적용 이력을 포함한 연결 기록 **17개**를 찾았습니다. 내부 규칙 `5cb7a10e-8348-4107-b7d1-1cfbf8118c18`은 **버전2**입니다.
- 새 시연의 배포 계획 `0858bc93-40a9-44bd-94cc-7185b94fccbc`, 로트 적용 `afc84d7e-6991-4575-b6c3-9a0e4edf7f8e`가 실제 후보 연결에 포함됐습니다.
- 모의 응답은 형식상 `schema_pass=true`지만 `MOCK-NOT-IN-SCOPE` 근거를 인용해 **항목0 evidence_out_of_scope**, 잘못된 근거1건으로 거부됐습니다. 서버 후보는 그대로입니다.
- EU 검토 `af2ec9eb-3b2d-4024-96ef-085c095e8107`에 원문 대조 후 ‘개정 필요’, KR 검토 `04e30fda-1612-4699-b342-317cec9389ae`에는 별도 ‘추가 확인’ 판단을 저장했습니다.
- EU 근거 **Rev.1→Rev.2** 개정 후 현재 EU 검토는 `needs_review=true`, 이전 화면의 저장은 **409**가 됐습니다. KR 검토는 독립적으로 유지됐고 EU/KR 확정 JSON의 바이트는 변하지 않았습니다. 같은 확정 키 재전송은 기존 확정 ID를 반환했습니다.
- 추가 브라우저 시연에서 EU 검토 v2 `cc0055fe-dee5-43d3-80a3-1df364b038da`를 생성하고, ‘추가 확인’ 사유 저장·확정 `221fb7ac-9377-4ae3-9b1b-b04a15d27443`까지 실제 클릭했습니다. 원문과 오류 장면은 `draft-error-screen.jpg`, `quote-review-screen.jpg`에 보존했습니다.

## 정확도라는 표현을 구분할 부분

`data/impact_review_validation.json`의 **의도적으로 오류를 넣은 모의 응답9사례**를 같은 기대 문서/근거 집합과 대조한 첫 기준입니다.

| 지표 | 값 |
|---|---|
| 스키마 통과율 | **7/9 = 77.8%** |
| 예상 영향 문서 대비 누락 | **2건** |
| 무관 문서 과잉 | **2건** |
| 유효하지 않은 근거 | **3건** |
| 근거 개정으로 재검토가 필요한 합성 맥락 | **1사례** |
| 실제 외부 모델 호출 | **0회** |
| 초안 문장 내용의 근거 부합도 | **미측정** |

누락/과잉은 검증에서 제거하기 전 모의 응답 문서 집합을 비교합니다. 이 수치는 서버 알고리즘이 실제 문서2개를 놓쳤다는 뜻이나 실제 AI 모델의 정확도가 아닙니다. 빈 items는 스키마상 통과해도 누락으로 집계하고, 빈 evidence는 스키마 오류이며 존재하지 않는 ID로 꾸며 세지 않습니다. 상세 사례와 실제 DB ID 매핑은 `evaluation.json`, `id-map.json`에 있습니다.

기존 일반 변경 요약 프롬프트를 수정하지 않고, 새 구조화 검토 프롬프트 **impact-draft-v1**의 첫 기준을 기록했습니다. 같은 합성 사례/검증 함수는 이후 출력 비교에 재사용할 수 있지만 이번 작업에서 실제 모델 전후 A/B를 수행했다고 주장하지 않습니다.

## 변경 파일

- 신규: `backend/ivd_impact_review_models.py`, `backend/ivd_impact_reviews.py`, `backend/impact_validation.py`.
- 신규: `migrations/versions/0017_ivd_impact_reviews.py`, `frontend/src/ImpactReviewWorkspace.tsx`, `tests/test_ivd_impact_reviews.py`.
- 신규: `data/impact_review_validation.json`, `scripts/demo_impact_reviews.py`, `scripts/evaluate_impact_drafts.py`, `scripts/verify_impact_reviews.py`, `docs/medical-change-impact.md`.
- 수정: `backend/ivd_models.py`, `backend/ivd_changes.py`, `backend/ivd.py`, `backend/main.py`, `migrations/env.py`.
- 수정: `tests/test_platform.py`, `tests/test_migrations.py`, `tests/test_postgres_integration.py`, `frontend/src/main.tsx`, `frontend/src/IVDChangesWorkspace.tsx`, `README.md`.
- 프런트는 AI 응답을 조회하는 동안 입력한 수동 사유를 보존하고, 검토 버전별 새 확정 키를 사용하도록 구성했습니다.

## 실행·보고서 경로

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

이번 환경은 `C:/Users/정준하/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe`와 `$env:PYTHONPATH=(Resolve-Path ../../work/packages).Path`의 기존 의존성으로 실행했습니다. 프런트는 `node node_modules/typescript/bin/tsc --noEmit`, `node build.mjs` 후 로컬8080 정적 서버에서 검증했습니다.

- 시장별 보고서: `reports/impact-reviews/eu.json`, `eu.md`, `kr.json`, `kr.md`.
- 브라우저에서 추가 확정한 보고서: `reports/impact-reviews/browser-review.json`, `browser-review.md`.
- API 실례: `reports/impact-reviews/api-examples.json`.
- API/DB 면접 설명·요구사항 표·Mermaid ERD·3분 순서: `docs/medical-change-impact.md`와 한국어 README.

## 남은 미검증 항목

- 실제 Hugging Face 모델 호출·응답 품질, 프롬프트 변경 전후 실제 모델 A/B, 문장 근거 부합도 자동 평가는 미검증입니다. 테스트는 가짜 공급자, 시연은 mock/manual입니다. 선택 외부 경로는 기존 HF 모델/토큰 설정을 재사용합니다.
- PostgreSQL 테스트 URL과 Docker 실행 환경을 사용할 수 없어 PostgreSQL 동시성/Compose 기동은 검증하지 못했습니다. PostgreSQL 전용4건을 건너뛴 사실을 결과에 포함했습니다.
- 실제 규제 제출·제품 분류·변경 승인 적합성을 판단하지 않았으며 원문은 합성 문서/메타데이터입니다. 이 기능은 검토자의 근거 대조와 결정 기록을 지원합니다.
