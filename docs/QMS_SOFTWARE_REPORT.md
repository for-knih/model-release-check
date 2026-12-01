# QMS 소프트웨어 변경 검증 패키지 구현 보고

가상 제품 · 내부 검증 예시. 실제 현업 리뷰 미실시. 로컬 합성 데이터만 사용했습니다.

## 직접 구현한 API·DB

`backend/qms_software.py`에 변경 등록/새 후보, 실제 자동 검증 실행, 수동 검토, 별도 QA 결정,
규칙 적용 및 Markdown/JSON 내보내기를 구현했습니다. 기한 계산은 기존
`backend/ivd_reporting.py`의 계산 함수를 재사용합니다. 등록된 적용 이력은 신규 보고 건에
선택되며 기존 확정 초기 기한은 재계산하지 않습니다.

새 테이블: `ivd_sw_requirements`, `ivd_sw_changes`, `ivd_sw_validation_runs`,
`ivd_sw_manual_reviews`, `ivd_sw_decisions`, `ivd_sw_settings`, `ivd_sw_applications`.
요구사항·규칙/달력·실행 결과는 개정본/스냅샷으로 기록하고 승인과 적용은 별도 FK로 연결합니다.
`SWSetting`은 제품·시장 유일, 적용은 변경별 유일, 요청 키는 승인/적용별 유일 제약입니다.

변경 파일: 위 두 백엔드, `backend/main.py`, `migrations/env.py`,
`migrations/versions/0025_qms_software.py`, `frontend/src/SoftwareValidationWorkspace.tsx`,
`frontend/src/main.tsx`, `MarketReportingWorkspace.tsx`, `EffectivenessWorkspace.tsx`,
`tests/test_qms_software.py`, 테스트 fixture/마이그레이션 head 검사,
`scripts/demo_qms_software.py`, `scripts/verify_qms_software.py`, README.

## 실행·테스트

```bash
python -m alembic upgrade head
python -m pytest tests/test_qms_software.py tests/test_ivd_reporting.py -q -p no:cacheprovider
python -m pytest tests -q -p no:cacheprovider
python scripts/demo_qms_software.py
python scripts/verify_qms_software.py reports/qms-software/demo-61558c38
```

구현 당시 전체 회귀: **206 passed / 4 skipped** (`reports/qms-regression.txt`).
최종 QMS·기한 계산: **10 passed** (`reports/qms-targeted-final.txt`).
처음 생성한 고정 패키지는 당시 코드 해시와 결과를 보존합니다. 이후 데이터 전환 기능을 연결하며
코드가 바뀌었으므로 이전 해시를 현재 실행 증빙으로 재사용하지 않습니다. 새 실행은 현재 코드로
다시 검증해야 합니다. 최신 전체 테스트는 데이터 전환 보고서에 별도로 기록합니다.

## 실제 시연

- 첫 후보의 `CUTOVER-ON`: 기대 2026-11-26 10:00 KST, 실제 2026-11-25 10:00 KST → 승인 제한.
- 새 후보 개정본: 실제 자동 사례 **6/6 통과**. 이전 후보 실행 재사용·필수 사례 미실행·
  자기 승인·다른 변경의 승인 ID 적용을 거부했습니다.
- 금요일 11/27 → 주말·가상 월요일 휴일 11/30 → 2영업일 기한 12/02 10:00 KST 확인.
- 새 보고 건: 11/24 인지, 새 2영업일 규칙으로 11/26 10:00 KST.
- 기존 확정 건: 11/23 인지, 기존 1영업일 기한 11/24 10:00 KST와 ID·산정 근거 보존.
- 승인·적용 재전송 후 결정 1건, 적용 1건 확인.

산출물: `reports/qms-software/demo-61558c38/validation-package.md`, `validation-package.json`,
`failed.json`, `passed.json`, `decision.json`, `application.json`, `summary.json`, `verification.json`.
변경 ID `36d0617f-1c4e-4ece-bea7-720ae1ddab02`, 승인 `c65336dd-4545-4c2d-bfe5-1a525cab4a30`,
적용 `3ca5fbef-1a26-43e8-a8dc-2a8c895f33cb`, 통과 실행 `e630d508-4fd1-46ad-a139-7982fb58305f`.

## 제한

PostgreSQL 전용 4개 테스트는 환경 설정이 없어 건너뛰었습니다. 실제 규제 기한·운영 인증 공급자,
외부 배포·기관 제출 및 브라우저 클릭 자동화는 검증하지 않았습니다. 내부 날짜 프로파일과
로컬 합성 계정/SQLite를 사용했습니다. 새 Git 커밋/원격 푸시는 하지 않았으며 기존 HEAD와
실행 당시 미커밋 소스 SHA-256을 함께 기록했습니다.
