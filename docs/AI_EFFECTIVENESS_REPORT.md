# AI CAPA 효과성 평가 완료 보고

합성 데이터 · 내부 검토 기준 예시. 실제 현업 리뷰는 미실시입니다.

## 구현·변경 파일

- `backend/ai_effectiveness.py`: 관찰 계획 개정본, QA 사전 확정, 업무 요청 단위 집계,
  불변 평가 결과, 재발 재검토 항목, 별도 QA의 CAPA 종결과 Markdown/JSON 내보내기.
- `backend/ivd_pms.py`: 기존 필수 조치·증빙·연결 변경 종결 검사 재사용. AI 계획의 조치 실행
  확인과 종결 경로를 연결하고 생성된 조치 ID를 응답해 ID 정렬에 의존하지 않게 수정.
- `backend/rollout.py`, `shadow.py`, `ivd_impact_reviews.py`: 일반 관리형 초안도 배정 ID로 추적.
  기존 QA 판정 개정본에 오류 유형을 기록하고 재발 시 사고/적용 중단에 연결.
- `backend/ai_incidents.py`: 기존 사고 내보내기에 연결 CAPA 효과성 이력 추가.
- 마이그레이션 `0024_ai_effectiveness.py`: 계획·결과·재발·종결 4개 테이블.
- `frontend/src/EffectivenessWorkspace.tsx`, `main.tsx`, `IncidentWorkspace.tsx`,
  `PMSWorkspace.tsx`, `style.css`: 계획·집계·QA 정정·초기/재평가 비교·내보내기 화면.
- 테스트/시연: `tests/test_ai_effectiveness.py`, `scripts/demo_ai_effectiveness.py`,
  `scripts/verify_ai_effectiveness.py`, 테스트 fixture와 README.

## 실제 검증

- 전체 회귀 **204 passed / 4 skipped**, 527.32초 (`reports/effectiveness-regression.txt`).
- 최종 추가 테스트 **2 passed** (`reports/effectiveness-targeted-final.txt`). 관찰 시작/종료 경계,
  분모 0, 미검토·hold 처리, 재시도 중복, 범위/버전 제외, QA 정정 후 불변 결과,
  정정 전 통과 결과의 종결 거부, 멱등 종결을 확인.
- 저장된 DB와 파일의 독립 검사 **20/20**, 실제 Uvicorn HTTP 검사 **6/6**.
- 0023 → 0024 기존 DB 업그레이드 **5/5**: 기존 제품·문서·증빙·사고·감사 331개 이벤트 보존,
  문서 내용 해시 보존, 데이터가 있는 새 테이블의 다운그레이드 거부.
- 프런트엔드 타입 검사·프로덕션 빌드 통과.

## 시연 값과 결정

| 구간 | 분자(동일 오류) | 분모(QA 완료) | 재발률 | 판정 |
|---|---:|---:|---:|---|
| 관찰 중 | 0 | 3 | 0% | 평가 대기·종결 제한 |
| 최초 기간 종료 | 1 | 5 | 20% | 기준 미달·종결 제한 |
| 재조치 후 새 기간 종료 | 0 | 5 | 0% | 통과·QA 종결 |

분모 0은 null/산출 불가로 표시합니다. 첫 기간 초안 작업 6개는 변경 요청 5건으로 집계됐습니다.
재발 항목은 한 건만 기록됐고 같은 종결 요청의 재전송으로 종결 결정이 늘지 않았습니다.
QA 판정 정정 전의 실패 평가를 그대로 보존하고 새 결과에만 정정을 반영했습니다.

- 사고 `11a37e52-cf4d-4d1e-9228-7713db7d3156`
- CAPA `de4ff475-ae62-4647-8a15-062b5713dba2`
- 수정 버전 `3ee99281-d418-437f-8ecd-b50081770b3c`
- 필수 회귀 평가 `68d82ea7-0e71-4555-91de-2acbce0d8946`
- 계획 개정 1 `6ca5c108-2918-45e8-a9b6-eb8a81d3c8c7`
- 계획 개정 2 `4ac6ced2-a0d5-4299-b1d7-b20b279dc148`
- 최종 통과 평가 `81fc198d-e463-4e8f-a709-ab973db07fa9`
- QA 종결 `a01f4552-321a-4881-b080-973a34fb4252`

## 실행과 산출물

```bash
python -m alembic upgrade head
python -m pytest tests/test_ai_effectiveness.py -q -p no:cacheprovider
python scripts/demo_ai_effectiveness.py
python scripts/verify_ai_effectiveness.py reports/ai-effectiveness/demo-9c9b7404
```

`reports/ai-effectiveness/demo-9c9b7404/effectiveness-report.md`, `effectiveness-report.json`,
`pending.json`, `failed.json`, `passed.json`, `closed.json`, `summary.json`, `verification.json`,
`migration-verification.json`, `http-verification.json`을 생성했습니다.
테스트 시계를 사용해 합성 관찰 기간을 진행했으며 일반 API에는 관찰 시간을 조작하는 입력이 없습니다.

## 미검증

PostgreSQL 전용 4개 테스트는 환경 설정이 없어 건너뛰었습니다. 실제 외부 AI·외부 큐 서비스·
운영 인증 공급자 및 실제 현업 리뷰는 미실시입니다. 화면 타입·빌드는 검증했으나 브라우저 클릭은
별도로 자동 검증하지 않았습니다. 기존 워커 함수와 로컬 SQLite/합성 계정을 사용했습니다.
외부 배포와 원격 푸시는 하지 않았습니다.
