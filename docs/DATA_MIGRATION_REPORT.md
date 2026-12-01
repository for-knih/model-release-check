# 데이터 마이그레이션 검증 완료 보고

합성 로컬 SQLite 검증. 운영 DB와 외부 배포는 사용하지 않았습니다.

## 변경 범위

`backend/migration_v0026.py`의 동결된 과거 근거 연결, `backend/migration_validation.py`의
읽기 전용 사전 점검·SQL 대사·실제 백업 복원·QA 승인, Alembic
`0026_deadline_provenance.py`를 추가했습니다. 보고 기한 자체를 변경하지 않고
`ivd_deadline_provenance`에 검증 가능한 과거 규칙·근거만 연결합니다.
근거가 없는 확정 건은 기존 기한을 보존하고 ‘과거 산정 근거 확인 필요’로 남깁니다.
기존 보고 API 신규 건에 대한 참조 생성, 제품·시장 권한, 감사 이력을 재사용했습니다.
프런트엔드 `MigrationValidationWorkspace.tsx`, 실행/검증 스크립트,
`tests/test_migration_validation.py`, README도 추가·갱신했습니다.

## 실행 결과

- `python -m pytest tests/test_migration_validation.py tests/test_qms_software.py -q`: **4 passed** (`reports/data-migration-targeted-final.txt`).
- 당시 전체 회귀: **208 passed, 4 skipped**, 279초 (`reports/data-migration-regression.txt`). PostgreSQL 미설정으로 4개 건너뜀.
- `python scripts/demo_data_migration.py`: 실제 0025 합성 DB 생성, 0026 적용, SQL 대사, 백업을 별도 DB로 복원, 새 보고 건 API 호출, QA 승인 완료.
- `python scripts/verify_data_migration.py reports/data-migration/demo-2342dd1a`: 독립 ATTACH/JOIN SQL·파일 검증 **18/18**. 당시 코드 해시는 동결된 과거 증빙이며 후속 리허설 개발 후 현재 코드 해시와는 다릅니다.

기존 4건 중 확정 3건·미확정 1건. 정상 DB는 기존 기록 불일치 **0건**, 근거 연결 3건,
확인 필요 1건, 근거 행 4개가 재실행 후에도 중복되지 않았습니다.
고의 장애 DB는 2개 원본 행에서 4개 불일치 필드(기한·증빙 관련)를 검출했고 승인이 차단됐습니다.
기존 미확인 확정 기한은 **2026-11-24 10:00 KST**, 신규 API 건은 **11-26 10:00 KST**입니다.
복원은 실제 별도 SQLite DB와 SQL 대사를 실행한 결과입니다.

## 증빙 위치

`reports/data-migration/demo-2342dd1a/summary.json`, `verification.json`,
`good-recovery.json`, `approved-transition.json` 및 Markdown 보고서.
전체 파일 목록은 해당 폴더를 참조하세요. 합성 DB는 `.gitignore` 대상
`reports/migration-sandboxes/`에 보관되며 원본·대상·복원 DB를 분리했습니다.

## 미검증

PostgreSQL 운영 마이그레이션, 운영 중 동시 쓰기, 전체 구버전 PMS 배포 롤백,
첨부 바이너리 복원, 브라우저 클릭 시연, 실제 전문 QA 리뷰는 수행하지 않았습니다.
다음 단계의 기준 보고 앱 API를 포함한 업무 복구 검증은 `TRANSITION_REHEARSAL_REPORT.md`에 별도로 기록합니다.
