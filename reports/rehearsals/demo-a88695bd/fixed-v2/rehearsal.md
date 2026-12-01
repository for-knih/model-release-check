# 전환 리허설·업무 복구 · 합성 데이터 · 로컬 전환 리허설 측정값

가상 제품 · 검토용 예시

```json
{
  "id": "625872a5-cf09-4a52-8d13-567e4f32372b",
  "rehearsal_id": "dc19ecae-8dde-4deb-914e-730311167b23",
  "version": 1,
  "parent_id": null,
  "state": "approved",
  "transition_status": "passed",
  "recovery_status": "not_needed",
  "request_key": "demo-fixed",
  "request_hash": "87814c9ef7a90272cd8f07ce884e9b419c8bc706a44a7552db72e66d936680b2",
  "snapshot": {
    "reason": "합성 로컬 전환 리허설과 업무 복구 검증",
    "retry_from": null,
    "retry_strategy": "새 격리 DB에서 기준 확인·백업을 다시 수행한 뒤 실패 단계 재실행",
    "watermark": "합성 데이터 · 로컬 전환 리허설 측정값",
    "started_at": "2026-12-01T00:33:12.431056+00:00",
    "finished_at": "2026-12-01T00:33:21.073575+00:00",
    "candidate_database": "failed-or-candidate.db"
  },
  "created_at": "2026-12-01T00:33:11.613254+00:00",
  "display_status": "QA 승인 완료",
  "rehearsal": {
    "id": "dc19ecae-8dde-4deb-914e-730311167b23",
    "product_id": "IVD-HIV-DEMO",
    "market": "KR",
    "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
    "sandbox_id": "7c35420d-7a8b-4909-8ae6-57efc8c52537",
    "parent_id": "9e26050e-7a85-4a66-9254-d08b2d3dc56c",
    "creator": "qms-author",
    "request_key": "demo-fixed-run",
    "request_hash": "375374e627cf929a1511f8913c80822584ae6d04fa166db23a4acecb45854fc0",
    "snapshot": {
      "reviewer": "qms-author",
      "sandbox_id": "7c35420d-7a8b-4909-8ae6-57efc8c52537",
      "baseline_app_version": "reporting-baseline-0025.1",
      "candidate_app_version": "candidate-0026-v2-clean-profile",
      "previous_schema": "0025",
      "candidate_schema": "0026",
      "migration_revision": "0026",
      "fault": "none",
      "parent_id": "9e26050e-7a85-4a66-9254-d08b2d3dc56c",
      "reason": "합성 로컬 전환 리허설과 업무 복구 검증",
      "creator": "qms-author",
      "baseline_code_sha256": "e0123d12d74547423a135175aebadaf5e415ac0427f5e344018710abb542250c",
      "candidate_code_sha256": "d9bbea6f0c759fa2ec899c2794f9c04dd73055a66661986f41e097ce78bf1484",
      "orchestrator_sha256": "8d9ca6c6ec45db40f3a1363c150b63b17d778d27eeeee8417f367f4e1a667061",
      "source_sha256": "a75d8e75888059d03a079d954788b6cf84d83749c8ebb4032c586383b48025a6",
      "code_commit": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
      "baseline_scope": "0025 호환 보고·증빙 기준 앱; 전체 과거 PMS 빌드 아님",
      "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
    },
    "created_at": "2026-12-01T00:33:11.098625+00:00"
  },
  "steps": [
    {
      "id": "91d95eee-f16b-44d7-abd4-dd85825d8f6d",
      "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
      "name": "baseline_version",
      "status": "passed",
      "started_at": "2026-12-01T00:33:12.611559+00:00",
      "ended_at": "2026-12-01T00:33:13.951018+00:00",
      "snapshot": {
        "passed": true,
        "app_version": "reporting-baseline-0025.1",
        "schema_version": "0025",
        "business_api": {
          "passed": true,
          "checks": {
            "schema_compatible": true,
            "existing_case_read": true,
            "confirmed_deadline_preserved": true,
            "evidence_link_preserved": true,
            "evidence_revision_read": true,
            "new_source_registered": true,
            "new_case_registered": true
          },
          "details": {
            "health": {
              "app_version": "reporting-baseline-0025.1",
              "schema_version": "0025",
              "mode": "frozen reporting/evidence compatibility build",
              "synthetic_only": true
            },
            "existing_deadline": {
              "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
              "version": 1,
              "snapshot": {
                "status": "confirmed",
                "label": "검토 승인 기준으로 산정",
                "missing": [],
                "basis_at": "2026-11-23T10:00:00+09:00",
                "basis_source": "awareness",
                "basis_overridden": false,
                "due_at": "2026-11-24T10:00:00+09:00",
                "due_at_utc": "2026-11-24T01:00:00+00:00",
                "time_inputs": {
                  "received_on": "2026-11-23",
                  "awareness_at": "2026-11-23T10:00:00+09:00"
                },
                "rule": {
                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 1,
                    "market": "KR",
                    "effective_from": "2020-01-01",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 1,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                },
                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                "calculation_evidence_refs": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "reviewer": "legacy-qa",
                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                "change_reason": "합성 기존 산정 근거 보존"
              }
            },
            "evidence_status": 200,
            "new_case": {
              "id": "f8794705-ab82-4f84-a330-b690eec87121",
              "deadline_id": "37c0d050-bf59-4e2a-803f-4b0390553fdd",
              "status": "confirmed",
              "label": "검토 승인 기준으로 산정",
              "missing": [],
              "basis_at": "2026-11-24T10:00:00+09:00",
              "basis_source": "awareness",
              "basis_overridden": false,
              "due_at": "2026-11-26T10:00:00+09:00",
              "due_at_utc": "2026-11-26T01:00:00+00:00",
              "time_inputs": {
                "received_on": "2026-11-24",
                "awareness_at": "2026-11-24T10:00:00+09:00"
              },
              "rule": {
                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "definition": {
                  "code": "MIGRATION-RULE",
                  "version": 2,
                  "market": "KR",
                  "effective_from": "2026-11-24",
                  "effective_until": "2035-12-31",
                  "anchor": "awareness",
                  "period_days": 2,
                  "day_kind": "business",
                  "timezone": "Asia/Seoul",
                  "fictional": true,
                  "reviewer": "legacy-qa",
                  "approval_reason": "가상 내부 규칙"
                },
                "basis": {
                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "definition": {
                    "code": "MIGRATION-BASIS",
                    "version": 1,
                    "market": "KR",
                    "fictional": true,
                    "source_id": "KR-MFDS",
                    "clause_or_page": "가상 내부 검증 §1",
                    "application_reason": "가상 제품 · 내부 검증 예시",
                    "reviewer": "legacy-qa"
                  },
                  "label": "가상 내부 근거"
                },
                "calendar": {
                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                  "definition": {
                    "code": "MIGRATION-HOLIDAY",
                    "version": 1,
                    "market": "KR",
                    "timezone": "Asia/Seoul",
                    "coverage_from": "2020-01-01",
                    "coverage_until": "2035-12-31",
                    "holidays": [
                      "2026-11-30"
                    ],
                    "fictional": true,
                    "reason": "가상 월요일 휴일"
                  }
                },
                "label": "가상 내부 규칙"
              },
              "app_version": "reporting-baseline-0025.1"
            }
          },
          "app_version": "reporting-baseline-0025.1",
          "method": "actual ASGI TestClient in separate baseline-app process",
          "synthetic_evidence_api_outage": false,
          "process_exit_code": 0,
          "database_file": "baseline-check.db",
          "database_sha256": "04d077a4e355da0fe17d7f06824b9974ad1f9d2c28e76b838bcdd698c1f55645"
        },
        "baseline_source_sha256": "e0123d12d74547423a135175aebadaf5e415ac0427f5e344018710abb542250c",
        "elapsed_seconds": 1.1296058000298217,
        "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
      }
    },
    {
      "id": "a0b8f969-1476-4f85-aa79-ff54029d3371",
      "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
      "name": "candidate_api",
      "status": "passed",
      "started_at": "2026-12-01T00:33:15.778055+00:00",
      "ended_at": "2026-12-01T00:33:20.805448+00:00",
      "snapshot": {
        "passed": true,
        "business_api": {
          "passed": true,
          "actual": {
            "status": "confirmed",
            "due_at": "2026-11-26T10:00:00+09:00",
            "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8"
          },
          "expected": {
            "status": "confirmed",
            "due_at": "2026-11-26T10:00:00+09:00",
            "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8"
          },
          "case_id": "a38bbf88-28dd-4bb0-a7c0-9696540ac2d5",
          "deadline_id": "fa323229-7ead-4544-93e7-0e220f864c94",
          "request_path": "POST /ivd/reporting-cases",
          "method": "actual FastAPI TestClient in isolated process",
          "watermark": "가상 제품 · 데이터 전환 검증 예시",
          "process_exit_code": 0,
          "database_file": "probe-625872a5-cf09-4a52-8d13-567e4f32372b.db",
          "database_sha256": "a92b80aa6ecf40c02955960f5ebbbb9be9cd45421c9837cdb6bdc33b882b4ee9"
        },
        "elapsed_seconds": 4.867515800055116,
        "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
      }
    },
    {
      "id": "dc3116f7-d8b2-4a16-9ddf-5e371b71562a",
      "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
      "name": "candidate_schema",
      "status": "passed",
      "started_at": "2026-12-01T00:33:14.648608+00:00",
      "ended_at": "2026-12-01T00:33:15.121067+00:00",
      "snapshot": {
        "passed": true,
        "candidate_file": "failed-or-candidate.db",
        "schema_version": "0026",
        "candidate_app_version": "candidate-0026-v2-clean-profile",
        "synthetic_fault": "none",
        "elapsed_seconds": 0.28598270006477833,
        "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
      }
    },
    {
      "id": "d4f72421-fe20-43a9-85d8-879afd37721a",
      "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
      "name": "pre_transition_backup",
      "status": "passed",
      "started_at": "2026-12-01T00:33:14.087473+00:00",
      "ended_at": "2026-12-01T00:33:14.479989+00:00",
      "snapshot": {
        "passed": true,
        "backup_file": "pre-transition-backup.db",
        "backup_sha256": "a75d8e75888059d03a079d954788b6cf84d83749c8ebb4032c586383b48025a6",
        "manifest": {
          "software_links": {
            "settings": [
              {
                "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "active_change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "epoch": 1
              }
            ],
            "changes": [
              {
                "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "revision": 1,
                "parent_id": null,
                "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "effective_from": "2026-11-24",
                "creator": "qms-author",
                "snapshot": {
                  "request": {
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "effective_from": "2026-11-24",
                    "feature": "reporting_initial_deadline",
                    "reason": "가상 기존 소프트웨어 검증 기록",
                    "requirement_ids": [
                      "REQ-SW-DUE-001",
                      "REQ-SW-DUE-002",
                      "REQ-SW-DUE-003"
                    ],
                    "preservation_case_ids": [
                      "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                    ],
                    "reviewer": "qms-author"
                  },
                  "requirements": [
                    {
                      "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "preservation_cases": [
                    {
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "deadline_version": 1,
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    }
                  ],
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              }
            ],
            "applications": [
              {
                "id": "7bb01ad2-bb91-405f-999e-8b5a0481d142",
                "setting_id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "decision_id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                "request_key": "historical-applied",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "reviewer": "qms-qa",
                  "applied_at": "2026-12-01T00:32:45.125860+00:00",
                  "decision": {
                    "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                    "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                    "request_key": "historical-qa",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "choice": "approve",
                      "reviewer": "qms-qa",
                      "decided_at": "2026-12-01T00:32:45.125860+00:00",
                      "reason": "합성 이전 스키마의 QA 기록",
                      "gate": {
                        "can_approve": true,
                        "blockers": [],
                        "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                        "setting": {
                          "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "active_change_id": null,
                          "epoch": 0
                        }
                      },
                      "change": {
                        "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "revision": 1,
                        "parent_id": null,
                        "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "effective_from": "2026-11-24",
                        "creator": "qms-author",
                        "snapshot": {
                          "request": {
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "effective_from": "2026-11-24",
                            "feature": "reporting_initial_deadline",
                            "reason": "가상 기존 소프트웨어 검증 기록",
                            "requirement_ids": [
                              "REQ-SW-DUE-001",
                              "REQ-SW-DUE-002",
                              "REQ-SW-DUE-003"
                            ],
                            "preservation_case_ids": [
                              "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                            ],
                            "reviewer": "qms-author"
                          },
                          "requirements": [
                            {
                              "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "preservation_cases": [
                            {
                              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "deadline_version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            }
                          ],
                          "configuration": {
                            "baseline": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "candidate": {
                              "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 2,
                                  "market": "KR",
                                  "effective_from": "2026-11-24",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 2,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "effective_from": "2026-11-24"
                          },
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-12-01T00:32:45.125860+00:00"
                      },
                      "run": {
                        "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                        "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "request_key": "historical-source-run",
                        "request_hash": "synthetic-fixture",
                        "snapshot": {
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "configuration": {
                            "baseline": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "candidate": {
                              "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 2,
                                  "market": "KR",
                                  "effective_from": "2026-11-24",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 2,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "effective_from": "2026-11-24"
                          },
                          "requirements": [
                            {
                              "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "results": [
                            {
                              "case_id": "CUTOVER-BEFORE",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-23T00:00:00+09:00",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "expected": {
                                "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "CUTOVER-ON",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-24T00:00:00+09:00",
                                "awareness_at": "2026-11-24T10:00:00+09:00"
                              },
                              "expected": {
                                "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "WEEKEND-HOLIDAY",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-27T00:00:00+09:00",
                                "awareness_at": "2026-11-27T10:00:00+09:00",
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                }
                              },
                              "expected": {
                                "due_at": "2026-12-02T10:00:00+09:00",
                                "status": "confirmed"
                              },
                              "actual": {
                                "due_at": "2026-12-02T10:00:00+09:00",
                                "status": "confirmed"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "PRESERVE-CONFIRMED",
                              "requirement_id": "REQ-SW-DUE-002",
                              "input": {
                                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                              },
                              "expected": {
                                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "actual": {
                                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "MISSING-RULE",
                              "requirement_id": "REQ-SW-DUE-003",
                              "input": {
                                "rule": null
                              },
                              "expected": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "actual": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "MISSING-ANCHOR",
                              "requirement_id": "REQ-SW-DUE-003",
                              "input": {
                                "awareness_at": null
                              },
                              "expected": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "actual": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "passed": true,
                              "failure_reason": null
                            }
                          ],
                          "provenance": {
                            "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                            "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                            "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                            "executor": "server-contract-tests-v1",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "executed_at": "2026-12-01T00:32:45.125860+00:00",
                          "executor_account": "qms-author",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-12-01T00:32:45.125860+00:00"
                      },
                      "unresolved": [],
                      "watermark": "가상 제품 · 내부 검증 예시"
                    }
                  },
                  "reason": "합성 이전 적용 이력",
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "decisions": [
              {
                "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                "request_key": "historical-qa",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "choice": "approve",
                  "reviewer": "qms-qa",
                  "decided_at": "2026-12-01T00:32:45.125860+00:00",
                  "reason": "합성 이전 스키마의 QA 기록",
                  "gate": {
                    "can_approve": true,
                    "blockers": [],
                    "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                    "setting": {
                      "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": null,
                      "epoch": 0
                    }
                  },
                  "change": {
                    "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "revision": 1,
                    "parent_id": null,
                    "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "effective_from": "2026-11-24",
                    "creator": "qms-author",
                    "snapshot": {
                      "request": {
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "effective_from": "2026-11-24",
                        "feature": "reporting_initial_deadline",
                        "reason": "가상 기존 소프트웨어 검증 기록",
                        "requirement_ids": [
                          "REQ-SW-DUE-001",
                          "REQ-SW-DUE-002",
                          "REQ-SW-DUE-003"
                        ],
                        "preservation_case_ids": [
                          "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                        ],
                        "reviewer": "qms-author"
                      },
                      "requirements": [
                        {
                          "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "preservation_cases": [
                        {
                          "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                          "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                          "deadline_version": 1,
                          "snapshot": {
                            "status": "confirmed",
                            "label": "검토 승인 기준으로 산정",
                            "missing": [],
                            "basis_at": "2026-11-23T10:00:00+09:00",
                            "basis_source": "awareness",
                            "basis_overridden": false,
                            "due_at": "2026-11-24T10:00:00+09:00",
                            "due_at_utc": "2026-11-24T01:00:00+00:00",
                            "time_inputs": {
                              "received_on": "2026-11-23",
                              "awareness_at": "2026-11-23T10:00:00+09:00"
                            },
                            "rule": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            },
                            "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                            "calculation_evidence_refs": [
                              {
                                "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                "revision": 1
                              }
                            ],
                            "reviewer": "legacy-qa",
                            "approved_at": "2026-12-01T00:32:45.125860+00:00",
                            "change_reason": "합성 기존 산정 근거 보존"
                          }
                        }
                      ],
                      "configuration": {
                        "baseline": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "candidate": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "effective_from": "2026-11-24",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 2,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "effective_from": "2026-11-24"
                      },
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-12-01T00:32:45.125860+00:00"
                  },
                  "run": {
                    "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                    "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "request_key": "historical-source-run",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "configuration": {
                        "baseline": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "candidate": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "effective_from": "2026-11-24",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 2,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "effective_from": "2026-11-24"
                      },
                      "requirements": [
                        {
                          "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "results": [
                        {
                          "case_id": "CUTOVER-BEFORE",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-23T00:00:00+09:00",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "expected": {
                            "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "CUTOVER-ON",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-24T00:00:00+09:00",
                            "awareness_at": "2026-11-24T10:00:00+09:00"
                          },
                          "expected": {
                            "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "WEEKEND-HOLIDAY",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-27T00:00:00+09:00",
                            "awareness_at": "2026-11-27T10:00:00+09:00",
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            }
                          },
                          "expected": {
                            "due_at": "2026-12-02T10:00:00+09:00",
                            "status": "confirmed"
                          },
                          "actual": {
                            "due_at": "2026-12-02T10:00:00+09:00",
                            "status": "confirmed"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "PRESERVE-CONFIRMED",
                          "requirement_id": "REQ-SW-DUE-002",
                          "input": {
                            "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                            "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                          },
                          "expected": {
                            "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "actual": {
                            "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "MISSING-RULE",
                          "requirement_id": "REQ-SW-DUE-003",
                          "input": {
                            "rule": null
                          },
                          "expected": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "actual": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "MISSING-ANCHOR",
                          "requirement_id": "REQ-SW-DUE-003",
                          "input": {
                            "awareness_at": null
                          },
                          "expected": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "actual": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "passed": true,
                          "failure_reason": null
                        }
                      ],
                      "provenance": {
                        "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                        "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                        "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                        "executor": "server-contract-tests-v1",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "executed_at": "2026-12-01T00:32:45.125860+00:00",
                      "executor_account": "qms-author",
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-12-01T00:32:45.125860+00:00"
                  },
                  "unresolved": [],
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "runs": [
              {
                "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "request_key": "historical-source-run",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "requirements": [
                    {
                      "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "results": [
                    {
                      "case_id": "CUTOVER-BEFORE",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-23T00:00:00+09:00",
                        "awareness_at": "2026-11-23T10:00:00+09:00"
                      },
                      "expected": {
                        "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "CUTOVER-ON",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-24T00:00:00+09:00",
                        "awareness_at": "2026-11-24T10:00:00+09:00"
                      },
                      "expected": {
                        "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "WEEKEND-HOLIDAY",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-27T00:00:00+09:00",
                        "awareness_at": "2026-11-27T10:00:00+09:00",
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        }
                      },
                      "expected": {
                        "due_at": "2026-12-02T10:00:00+09:00",
                        "status": "confirmed"
                      },
                      "actual": {
                        "due_at": "2026-12-02T10:00:00+09:00",
                        "status": "confirmed"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "PRESERVE-CONFIRMED",
                      "requirement_id": "REQ-SW-DUE-002",
                      "input": {
                        "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                        "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                      },
                      "expected": {
                        "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                        "version": 1,
                        "snapshot": {
                          "status": "confirmed",
                          "label": "검토 승인 기준으로 산정",
                          "missing": [],
                          "basis_at": "2026-11-23T10:00:00+09:00",
                          "basis_source": "awareness",
                          "basis_overridden": false,
                          "due_at": "2026-11-24T10:00:00+09:00",
                          "due_at_utc": "2026-11-24T01:00:00+00:00",
                          "time_inputs": {
                            "received_on": "2026-11-23",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "rule": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          },
                          "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                          "calculation_evidence_refs": [
                            {
                              "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-12-01T00:32:45.125860+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "actual": {
                        "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                        "version": 1,
                        "snapshot": {
                          "status": "confirmed",
                          "label": "검토 승인 기준으로 산정",
                          "missing": [],
                          "basis_at": "2026-11-23T10:00:00+09:00",
                          "basis_source": "awareness",
                          "basis_overridden": false,
                          "due_at": "2026-11-24T10:00:00+09:00",
                          "due_at_utc": "2026-11-24T01:00:00+00:00",
                          "time_inputs": {
                            "received_on": "2026-11-23",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "rule": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          },
                          "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                          "calculation_evidence_refs": [
                            {
                              "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-12-01T00:32:45.125860+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "MISSING-RULE",
                      "requirement_id": "REQ-SW-DUE-003",
                      "input": {
                        "rule": null
                      },
                      "expected": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "actual": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "MISSING-ANCHOR",
                      "requirement_id": "REQ-SW-DUE-003",
                      "input": {
                        "awareness_at": null
                      },
                      "expected": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "actual": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "passed": true,
                      "failure_reason": null
                    }
                  ],
                  "provenance": {
                    "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                    "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                    "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                    "executor": "server-contract-tests-v1",
                    "watermark": "가상 제품 · 내부 검증 예시"
                  },
                  "executed_at": "2026-12-01T00:32:45.125860+00:00",
                  "executor_account": "qms-author",
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              }
            ]
          },
          "schema_version": "0025",
          "rows": [
            {
              "evidence_catalog": [],
              "rule_catalog": {
                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "code": "MIGRATION-RULE",
                "version": 2,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 2,
                    "market": "KR",
                    "effective_from": "2026-11-24",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 2,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
              "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
              "market": "KR",
              "deadline": {
                "id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "version": 1,
                "phase": "initial",
                "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "snapshot": {
                  "status": "confirmed",
                  "label": "검토 승인 기준으로 산정",
                  "missing": [],
                  "basis_at": "2026-11-24T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-26T10:00:00+09:00",
                  "due_at_utc": "2026-11-26T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-24",
                    "awareness_at": "2026-11-24T10:00:00+09:00"
                  },
                  "rule": {
                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "effective_from": "2026-11-24",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 2,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                "source_snapshot": {
                  "id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-24",
                "awareness_at": "2026-11-24T10:00:00+09:00",
                "decision": "required",
                "evidence_ids": [],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                  "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": null
            },
            {
              "evidence_catalog": [
                {
                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                  "product_id": "IVD-HIV-DEMO",
                  "evidence_key": "legacy-calc-proof",
                  "revision": 1,
                  "title": "가상 산정 증빙",
                  "summary": "가상 제품 · 내부 검증 예시",
                  "citation": "synthetic://calculation",
                  "previous_id": null
                }
              ],
              "rule_catalog": {
                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 1,
                    "market": "KR",
                    "effective_from": "2020-01-01",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 1,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
              "market": "KR",
              "deadline": {
                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "version": 1,
                "phase": "initial",
                "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "snapshot": {
                  "status": "confirmed",
                  "label": "검토 승인 기준으로 산정",
                  "missing": [],
                  "basis_at": "2026-11-23T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-24T10:00:00+09:00",
                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": "2026-11-23T10:00:00+09:00"
                  },
                  "rule": {
                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "effective_from": "2020-01-01",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 1,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                  "calculation_evidence_refs": [
                    {
                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                "source_snapshot": {
                  "id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T10:00:00+09:00",
                "decision": "required",
                "evidence_ids": [
                  "29ad61cf-48dc-44ea-9155-01da5411226a"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                  "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": null
            },
            {
              "evidence_catalog": [
                {
                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                  "product_id": "IVD-HIV-DEMO",
                  "evidence_key": "legacy-calc-proof",
                  "revision": 1,
                  "title": "가상 산정 증빙",
                  "summary": "가상 제품 · 내부 검증 예시",
                  "citation": "synthetic://calculation",
                  "previous_id": null
                }
              ],
              "rule_catalog": {
                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 1,
                    "market": "KR",
                    "effective_from": "2020-01-01",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 1,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
              "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
              "market": "KR",
              "deadline": {
                "id": "b730202c-0091-4383-b9a4-506c0602117a",
                "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "version": 1,
                "phase": "initial",
                "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "snapshot": {
                  "status": "unconfirmed",
                  "label": "기한 미확정",
                  "missing": [
                    "조직 인지 일시 누락"
                  ],
                  "basis_at": null,
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": null,
                  "due_at_utc": null,
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": null
                  },
                  "rule": {
                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "effective_from": "2020-01-01",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 1,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                  "calculation_evidence_refs": [
                    {
                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                "source_snapshot": {
                  "id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": null,
                "decision": "required",
                "evidence_ids": [
                  "29ad61cf-48dc-44ea-9155-01da5411226a"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                  "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": null
            },
            {
              "evidence_catalog": [],
              "rule_catalog": null,
              "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
              "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
              "market": "KR",
              "deadline": {
                "id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "version": 1,
                "phase": "initial",
                "rule_id": null,
                "snapshot": {
                  "status": "confirmed",
                  "label": "기존 확정 값 · 규칙 자료 미확인",
                  "missing": [],
                  "basis_at": "2026-11-23T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-24T10:00:00+09:00",
                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": "2026-11-23T10:00:00+09:00"
                  },
                  "rule": null,
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                "source_snapshot": {
                  "id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T10:00:00+09:00",
                "decision": "needs_review",
                "evidence_ids": [],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": null,
                "basis_revision_id": null,
                "evidence_revisions": [],
                "review_status": "review_needed",
                "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                "source_revision": "0026"
              },
              "provenance": null
            }
          ],
          "market_counts": {
            "KR": 4
          },
          "case_ids": [
            "1c577408-cd26-44c6-a5e2-0b9354a12019",
            "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
            "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
            "5b489cac-379b-47fa-962b-a603d983e1f5"
          ],
          "case_count": 4,
          "deadline_count": 4,
          "confirmed_count": 3,
          "broken_references": [],
          "watermark": "가상 제품 · 데이터 전환 검증 예시"
        },
        "sql": {
          "classifications": [
            {
              "target_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
              "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
              "category": "보존",
              "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
            },
            {
              "target_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
              "category": "보존",
              "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
            },
            {
              "target_id": "b730202c-0091-4383-b9a4-506c0602117a",
              "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
              "category": "보존",
              "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
            },
            {
              "target_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
              "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
              "category": "보존",
              "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음"
            }
          ],
          "mismatches": [],
          "counts": {
            "보존": 4,
            "예상된 변경": 0,
            "확인 필요": 0,
            "불일치": 0
          },
          "mismatch_count": 0
        },
        "schema_version": "0025",
        "elapsed_seconds": 0.2166619999334216,
        "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
      }
    },
    {
      "id": "1abf4ea9-3174-4113-be00-3119f715442d",
      "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
      "name": "qa_review",
      "status": "passed",
      "started_at": "2026-12-01T00:33:22.628097+00:00",
      "ended_at": "2026-12-01T00:33:22.628097+00:00",
      "snapshot": {
        "review_id": "07394224-c280-4e54-95bd-b716731379e3",
        "reviewer": "qms-qa",
        "reason": "합성 로컬 전환 리허설과 업무 복구 검증"
      }
    },
    {
      "id": "74dd213d-3233-4d65-bf5d-f387d4187b6d",
      "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
      "name": "sql_reconciliation",
      "status": "passed",
      "started_at": "2026-12-01T00:33:15.259709+00:00",
      "ended_at": "2026-12-01T00:33:15.585219+00:00",
      "snapshot": {
        "passed": true,
        "before": {
          "software_links": {
            "settings": [
              {
                "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "active_change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "epoch": 1
              }
            ],
            "changes": [
              {
                "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "revision": 1,
                "parent_id": null,
                "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "effective_from": "2026-11-24",
                "creator": "qms-author",
                "snapshot": {
                  "request": {
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "effective_from": "2026-11-24",
                    "feature": "reporting_initial_deadline",
                    "reason": "가상 기존 소프트웨어 검증 기록",
                    "requirement_ids": [
                      "REQ-SW-DUE-001",
                      "REQ-SW-DUE-002",
                      "REQ-SW-DUE-003"
                    ],
                    "preservation_case_ids": [
                      "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                    ],
                    "reviewer": "qms-author"
                  },
                  "requirements": [
                    {
                      "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "preservation_cases": [
                    {
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "deadline_version": 1,
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    }
                  ],
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              }
            ],
            "applications": [
              {
                "id": "7bb01ad2-bb91-405f-999e-8b5a0481d142",
                "setting_id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "decision_id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                "request_key": "historical-applied",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "reviewer": "qms-qa",
                  "applied_at": "2026-12-01T00:32:45.125860+00:00",
                  "decision": {
                    "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                    "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                    "request_key": "historical-qa",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "choice": "approve",
                      "reviewer": "qms-qa",
                      "decided_at": "2026-12-01T00:32:45.125860+00:00",
                      "reason": "합성 이전 스키마의 QA 기록",
                      "gate": {
                        "can_approve": true,
                        "blockers": [],
                        "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                        "setting": {
                          "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "active_change_id": null,
                          "epoch": 0
                        }
                      },
                      "change": {
                        "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "revision": 1,
                        "parent_id": null,
                        "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "effective_from": "2026-11-24",
                        "creator": "qms-author",
                        "snapshot": {
                          "request": {
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "effective_from": "2026-11-24",
                            "feature": "reporting_initial_deadline",
                            "reason": "가상 기존 소프트웨어 검증 기록",
                            "requirement_ids": [
                              "REQ-SW-DUE-001",
                              "REQ-SW-DUE-002",
                              "REQ-SW-DUE-003"
                            ],
                            "preservation_case_ids": [
                              "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                            ],
                            "reviewer": "qms-author"
                          },
                          "requirements": [
                            {
                              "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "preservation_cases": [
                            {
                              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "deadline_version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            }
                          ],
                          "configuration": {
                            "baseline": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "candidate": {
                              "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 2,
                                  "market": "KR",
                                  "effective_from": "2026-11-24",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 2,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "effective_from": "2026-11-24"
                          },
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-12-01T00:32:45.125860+00:00"
                      },
                      "run": {
                        "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                        "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "request_key": "historical-source-run",
                        "request_hash": "synthetic-fixture",
                        "snapshot": {
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "configuration": {
                            "baseline": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "candidate": {
                              "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 2,
                                  "market": "KR",
                                  "effective_from": "2026-11-24",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 2,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "effective_from": "2026-11-24"
                          },
                          "requirements": [
                            {
                              "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "results": [
                            {
                              "case_id": "CUTOVER-BEFORE",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-23T00:00:00+09:00",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "expected": {
                                "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "CUTOVER-ON",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-24T00:00:00+09:00",
                                "awareness_at": "2026-11-24T10:00:00+09:00"
                              },
                              "expected": {
                                "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "WEEKEND-HOLIDAY",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-27T00:00:00+09:00",
                                "awareness_at": "2026-11-27T10:00:00+09:00",
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                }
                              },
                              "expected": {
                                "due_at": "2026-12-02T10:00:00+09:00",
                                "status": "confirmed"
                              },
                              "actual": {
                                "due_at": "2026-12-02T10:00:00+09:00",
                                "status": "confirmed"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "PRESERVE-CONFIRMED",
                              "requirement_id": "REQ-SW-DUE-002",
                              "input": {
                                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                              },
                              "expected": {
                                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "actual": {
                                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "MISSING-RULE",
                              "requirement_id": "REQ-SW-DUE-003",
                              "input": {
                                "rule": null
                              },
                              "expected": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "actual": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "MISSING-ANCHOR",
                              "requirement_id": "REQ-SW-DUE-003",
                              "input": {
                                "awareness_at": null
                              },
                              "expected": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "actual": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "passed": true,
                              "failure_reason": null
                            }
                          ],
                          "provenance": {
                            "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                            "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                            "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                            "executor": "server-contract-tests-v1",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "executed_at": "2026-12-01T00:32:45.125860+00:00",
                          "executor_account": "qms-author",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-12-01T00:32:45.125860+00:00"
                      },
                      "unresolved": [],
                      "watermark": "가상 제품 · 내부 검증 예시"
                    }
                  },
                  "reason": "합성 이전 적용 이력",
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "decisions": [
              {
                "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                "request_key": "historical-qa",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "choice": "approve",
                  "reviewer": "qms-qa",
                  "decided_at": "2026-12-01T00:32:45.125860+00:00",
                  "reason": "합성 이전 스키마의 QA 기록",
                  "gate": {
                    "can_approve": true,
                    "blockers": [],
                    "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                    "setting": {
                      "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": null,
                      "epoch": 0
                    }
                  },
                  "change": {
                    "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "revision": 1,
                    "parent_id": null,
                    "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "effective_from": "2026-11-24",
                    "creator": "qms-author",
                    "snapshot": {
                      "request": {
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "effective_from": "2026-11-24",
                        "feature": "reporting_initial_deadline",
                        "reason": "가상 기존 소프트웨어 검증 기록",
                        "requirement_ids": [
                          "REQ-SW-DUE-001",
                          "REQ-SW-DUE-002",
                          "REQ-SW-DUE-003"
                        ],
                        "preservation_case_ids": [
                          "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                        ],
                        "reviewer": "qms-author"
                      },
                      "requirements": [
                        {
                          "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "preservation_cases": [
                        {
                          "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                          "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                          "deadline_version": 1,
                          "snapshot": {
                            "status": "confirmed",
                            "label": "검토 승인 기준으로 산정",
                            "missing": [],
                            "basis_at": "2026-11-23T10:00:00+09:00",
                            "basis_source": "awareness",
                            "basis_overridden": false,
                            "due_at": "2026-11-24T10:00:00+09:00",
                            "due_at_utc": "2026-11-24T01:00:00+00:00",
                            "time_inputs": {
                              "received_on": "2026-11-23",
                              "awareness_at": "2026-11-23T10:00:00+09:00"
                            },
                            "rule": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            },
                            "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                            "calculation_evidence_refs": [
                              {
                                "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                "revision": 1
                              }
                            ],
                            "reviewer": "legacy-qa",
                            "approved_at": "2026-12-01T00:32:45.125860+00:00",
                            "change_reason": "합성 기존 산정 근거 보존"
                          }
                        }
                      ],
                      "configuration": {
                        "baseline": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "candidate": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "effective_from": "2026-11-24",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 2,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "effective_from": "2026-11-24"
                      },
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-12-01T00:32:45.125860+00:00"
                  },
                  "run": {
                    "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                    "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "request_key": "historical-source-run",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "configuration": {
                        "baseline": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "candidate": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "effective_from": "2026-11-24",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 2,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "effective_from": "2026-11-24"
                      },
                      "requirements": [
                        {
                          "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "results": [
                        {
                          "case_id": "CUTOVER-BEFORE",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-23T00:00:00+09:00",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "expected": {
                            "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "CUTOVER-ON",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-24T00:00:00+09:00",
                            "awareness_at": "2026-11-24T10:00:00+09:00"
                          },
                          "expected": {
                            "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "WEEKEND-HOLIDAY",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-27T00:00:00+09:00",
                            "awareness_at": "2026-11-27T10:00:00+09:00",
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            }
                          },
                          "expected": {
                            "due_at": "2026-12-02T10:00:00+09:00",
                            "status": "confirmed"
                          },
                          "actual": {
                            "due_at": "2026-12-02T10:00:00+09:00",
                            "status": "confirmed"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "PRESERVE-CONFIRMED",
                          "requirement_id": "REQ-SW-DUE-002",
                          "input": {
                            "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                            "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                          },
                          "expected": {
                            "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "actual": {
                            "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "MISSING-RULE",
                          "requirement_id": "REQ-SW-DUE-003",
                          "input": {
                            "rule": null
                          },
                          "expected": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "actual": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "MISSING-ANCHOR",
                          "requirement_id": "REQ-SW-DUE-003",
                          "input": {
                            "awareness_at": null
                          },
                          "expected": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "actual": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "passed": true,
                          "failure_reason": null
                        }
                      ],
                      "provenance": {
                        "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                        "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                        "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                        "executor": "server-contract-tests-v1",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "executed_at": "2026-12-01T00:32:45.125860+00:00",
                      "executor_account": "qms-author",
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-12-01T00:32:45.125860+00:00"
                  },
                  "unresolved": [],
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "runs": [
              {
                "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "request_key": "historical-source-run",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "requirements": [
                    {
                      "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "results": [
                    {
                      "case_id": "CUTOVER-BEFORE",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-23T00:00:00+09:00",
                        "awareness_at": "2026-11-23T10:00:00+09:00"
                      },
                      "expected": {
                        "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "CUTOVER-ON",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-24T00:00:00+09:00",
                        "awareness_at": "2026-11-24T10:00:00+09:00"
                      },
                      "expected": {
                        "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "WEEKEND-HOLIDAY",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-27T00:00:00+09:00",
                        "awareness_at": "2026-11-27T10:00:00+09:00",
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        }
                      },
                      "expected": {
                        "due_at": "2026-12-02T10:00:00+09:00",
                        "status": "confirmed"
                      },
                      "actual": {
                        "due_at": "2026-12-02T10:00:00+09:00",
                        "status": "confirmed"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "PRESERVE-CONFIRMED",
                      "requirement_id": "REQ-SW-DUE-002",
                      "input": {
                        "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                        "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                      },
                      "expected": {
                        "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                        "version": 1,
                        "snapshot": {
                          "status": "confirmed",
                          "label": "검토 승인 기준으로 산정",
                          "missing": [],
                          "basis_at": "2026-11-23T10:00:00+09:00",
                          "basis_source": "awareness",
                          "basis_overridden": false,
                          "due_at": "2026-11-24T10:00:00+09:00",
                          "due_at_utc": "2026-11-24T01:00:00+00:00",
                          "time_inputs": {
                            "received_on": "2026-11-23",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "rule": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          },
                          "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                          "calculation_evidence_refs": [
                            {
                              "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-12-01T00:32:45.125860+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "actual": {
                        "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                        "version": 1,
                        "snapshot": {
                          "status": "confirmed",
                          "label": "검토 승인 기준으로 산정",
                          "missing": [],
                          "basis_at": "2026-11-23T10:00:00+09:00",
                          "basis_source": "awareness",
                          "basis_overridden": false,
                          "due_at": "2026-11-24T10:00:00+09:00",
                          "due_at_utc": "2026-11-24T01:00:00+00:00",
                          "time_inputs": {
                            "received_on": "2026-11-23",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "rule": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          },
                          "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                          "calculation_evidence_refs": [
                            {
                              "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-12-01T00:32:45.125860+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "MISSING-RULE",
                      "requirement_id": "REQ-SW-DUE-003",
                      "input": {
                        "rule": null
                      },
                      "expected": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "actual": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "MISSING-ANCHOR",
                      "requirement_id": "REQ-SW-DUE-003",
                      "input": {
                        "awareness_at": null
                      },
                      "expected": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "actual": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "passed": true,
                      "failure_reason": null
                    }
                  ],
                  "provenance": {
                    "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                    "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                    "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                    "executor": "server-contract-tests-v1",
                    "watermark": "가상 제품 · 내부 검증 예시"
                  },
                  "executed_at": "2026-12-01T00:32:45.125860+00:00",
                  "executor_account": "qms-author",
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              }
            ]
          },
          "schema_version": "0025",
          "rows": [
            {
              "evidence_catalog": [],
              "rule_catalog": {
                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "code": "MIGRATION-RULE",
                "version": 2,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 2,
                    "market": "KR",
                    "effective_from": "2026-11-24",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 2,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
              "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
              "market": "KR",
              "deadline": {
                "id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "version": 1,
                "phase": "initial",
                "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "snapshot": {
                  "status": "confirmed",
                  "label": "검토 승인 기준으로 산정",
                  "missing": [],
                  "basis_at": "2026-11-24T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-26T10:00:00+09:00",
                  "due_at_utc": "2026-11-26T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-24",
                    "awareness_at": "2026-11-24T10:00:00+09:00"
                  },
                  "rule": {
                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "effective_from": "2026-11-24",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 2,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                "source_snapshot": {
                  "id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-24",
                "awareness_at": "2026-11-24T10:00:00+09:00",
                "decision": "required",
                "evidence_ids": [],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                  "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": null
            },
            {
              "evidence_catalog": [
                {
                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                  "product_id": "IVD-HIV-DEMO",
                  "evidence_key": "legacy-calc-proof",
                  "revision": 1,
                  "title": "가상 산정 증빙",
                  "summary": "가상 제품 · 내부 검증 예시",
                  "citation": "synthetic://calculation",
                  "previous_id": null
                }
              ],
              "rule_catalog": {
                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 1,
                    "market": "KR",
                    "effective_from": "2020-01-01",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 1,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
              "market": "KR",
              "deadline": {
                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "version": 1,
                "phase": "initial",
                "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "snapshot": {
                  "status": "confirmed",
                  "label": "검토 승인 기준으로 산정",
                  "missing": [],
                  "basis_at": "2026-11-23T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-24T10:00:00+09:00",
                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": "2026-11-23T10:00:00+09:00"
                  },
                  "rule": {
                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "effective_from": "2020-01-01",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 1,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                  "calculation_evidence_refs": [
                    {
                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                "source_snapshot": {
                  "id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T10:00:00+09:00",
                "decision": "required",
                "evidence_ids": [
                  "29ad61cf-48dc-44ea-9155-01da5411226a"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                  "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": null
            },
            {
              "evidence_catalog": [
                {
                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                  "product_id": "IVD-HIV-DEMO",
                  "evidence_key": "legacy-calc-proof",
                  "revision": 1,
                  "title": "가상 산정 증빙",
                  "summary": "가상 제품 · 내부 검증 예시",
                  "citation": "synthetic://calculation",
                  "previous_id": null
                }
              ],
              "rule_catalog": {
                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 1,
                    "market": "KR",
                    "effective_from": "2020-01-01",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 1,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
              "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
              "market": "KR",
              "deadline": {
                "id": "b730202c-0091-4383-b9a4-506c0602117a",
                "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "version": 1,
                "phase": "initial",
                "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "snapshot": {
                  "status": "unconfirmed",
                  "label": "기한 미확정",
                  "missing": [
                    "조직 인지 일시 누락"
                  ],
                  "basis_at": null,
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": null,
                  "due_at_utc": null,
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": null
                  },
                  "rule": {
                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "effective_from": "2020-01-01",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 1,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                  "calculation_evidence_refs": [
                    {
                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                "source_snapshot": {
                  "id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": null,
                "decision": "required",
                "evidence_ids": [
                  "29ad61cf-48dc-44ea-9155-01da5411226a"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                  "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": null
            },
            {
              "evidence_catalog": [],
              "rule_catalog": null,
              "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
              "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
              "market": "KR",
              "deadline": {
                "id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "version": 1,
                "phase": "initial",
                "rule_id": null,
                "snapshot": {
                  "status": "confirmed",
                  "label": "기존 확정 값 · 규칙 자료 미확인",
                  "missing": [],
                  "basis_at": "2026-11-23T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-24T10:00:00+09:00",
                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": "2026-11-23T10:00:00+09:00"
                  },
                  "rule": null,
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                "source_snapshot": {
                  "id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T10:00:00+09:00",
                "decision": "needs_review",
                "evidence_ids": [],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": null,
                "basis_revision_id": null,
                "evidence_revisions": [],
                "review_status": "review_needed",
                "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                "source_revision": "0026"
              },
              "provenance": null
            }
          ],
          "market_counts": {
            "KR": 4
          },
          "case_ids": [
            "1c577408-cd26-44c6-a5e2-0b9354a12019",
            "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
            "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
            "5b489cac-379b-47fa-962b-a603d983e1f5"
          ],
          "case_count": 4,
          "deadline_count": 4,
          "confirmed_count": 3,
          "broken_references": [],
          "watermark": "가상 제품 · 데이터 전환 검증 예시"
        },
        "after": {
          "software_links": {
            "settings": [
              {
                "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "active_change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "epoch": 1
              }
            ],
            "changes": [
              {
                "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "revision": 1,
                "parent_id": null,
                "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "effective_from": "2026-11-24",
                "creator": "qms-author",
                "snapshot": {
                  "request": {
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "effective_from": "2026-11-24",
                    "feature": "reporting_initial_deadline",
                    "reason": "가상 기존 소프트웨어 검증 기록",
                    "requirement_ids": [
                      "REQ-SW-DUE-001",
                      "REQ-SW-DUE-002",
                      "REQ-SW-DUE-003"
                    ],
                    "preservation_case_ids": [
                      "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                    ],
                    "reviewer": "qms-author"
                  },
                  "requirements": [
                    {
                      "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "preservation_cases": [
                    {
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "deadline_version": 1,
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    }
                  ],
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              }
            ],
            "applications": [
              {
                "id": "7bb01ad2-bb91-405f-999e-8b5a0481d142",
                "setting_id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "decision_id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                "request_key": "historical-applied",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "reviewer": "qms-qa",
                  "applied_at": "2026-12-01T00:32:45.125860+00:00",
                  "decision": {
                    "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                    "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                    "request_key": "historical-qa",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "choice": "approve",
                      "reviewer": "qms-qa",
                      "decided_at": "2026-12-01T00:32:45.125860+00:00",
                      "reason": "합성 이전 스키마의 QA 기록",
                      "gate": {
                        "can_approve": true,
                        "blockers": [],
                        "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                        "setting": {
                          "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "active_change_id": null,
                          "epoch": 0
                        }
                      },
                      "change": {
                        "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "revision": 1,
                        "parent_id": null,
                        "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "effective_from": "2026-11-24",
                        "creator": "qms-author",
                        "snapshot": {
                          "request": {
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "effective_from": "2026-11-24",
                            "feature": "reporting_initial_deadline",
                            "reason": "가상 기존 소프트웨어 검증 기록",
                            "requirement_ids": [
                              "REQ-SW-DUE-001",
                              "REQ-SW-DUE-002",
                              "REQ-SW-DUE-003"
                            ],
                            "preservation_case_ids": [
                              "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                            ],
                            "reviewer": "qms-author"
                          },
                          "requirements": [
                            {
                              "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "preservation_cases": [
                            {
                              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "deadline_version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            }
                          ],
                          "configuration": {
                            "baseline": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "candidate": {
                              "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 2,
                                  "market": "KR",
                                  "effective_from": "2026-11-24",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 2,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "effective_from": "2026-11-24"
                          },
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-12-01T00:32:45.125860+00:00"
                      },
                      "run": {
                        "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                        "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "request_key": "historical-source-run",
                        "request_hash": "synthetic-fixture",
                        "snapshot": {
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "configuration": {
                            "baseline": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "candidate": {
                              "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "snapshot": {
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 2,
                                  "market": "KR",
                                  "effective_from": "2026-11-24",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 2,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              }
                            },
                            "effective_from": "2026-11-24"
                          },
                          "requirements": [
                            {
                              "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "results": [
                            {
                              "case_id": "CUTOVER-BEFORE",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-23T00:00:00+09:00",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "expected": {
                                "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "CUTOVER-ON",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-24T00:00:00+09:00",
                                "awareness_at": "2026-11-24T10:00:00+09:00"
                              },
                              "expected": {
                                "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "WEEKEND-HOLIDAY",
                              "requirement_id": "REQ-SW-DUE-001",
                              "input": {
                                "created_at": "2026-11-27T00:00:00+09:00",
                                "awareness_at": "2026-11-27T10:00:00+09:00",
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                }
                              },
                              "expected": {
                                "due_at": "2026-12-02T10:00:00+09:00",
                                "status": "confirmed"
                              },
                              "actual": {
                                "due_at": "2026-12-02T10:00:00+09:00",
                                "status": "confirmed"
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "PRESERVE-CONFIRMED",
                              "requirement_id": "REQ-SW-DUE-002",
                              "input": {
                                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                              },
                              "expected": {
                                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "actual": {
                                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "MISSING-RULE",
                              "requirement_id": "REQ-SW-DUE-003",
                              "input": {
                                "rule": null
                              },
                              "expected": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "actual": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "passed": true,
                              "failure_reason": null
                            },
                            {
                              "case_id": "MISSING-ANCHOR",
                              "requirement_id": "REQ-SW-DUE-003",
                              "input": {
                                "awareness_at": null
                              },
                              "expected": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "actual": {
                                "status": "unconfirmed",
                                "due_at": null
                              },
                              "passed": true,
                              "failure_reason": null
                            }
                          ],
                          "provenance": {
                            "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                            "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                            "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                            "executor": "server-contract-tests-v1",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "executed_at": "2026-12-01T00:32:45.125860+00:00",
                          "executor_account": "qms-author",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-12-01T00:32:45.125860+00:00"
                      },
                      "unresolved": [],
                      "watermark": "가상 제품 · 내부 검증 예시"
                    }
                  },
                  "reason": "합성 이전 적용 이력",
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "decisions": [
              {
                "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                "request_key": "historical-qa",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "choice": "approve",
                  "reviewer": "qms-qa",
                  "decided_at": "2026-12-01T00:32:45.125860+00:00",
                  "reason": "합성 이전 스키마의 QA 기록",
                  "gate": {
                    "can_approve": true,
                    "blockers": [],
                    "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                    "setting": {
                      "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": null,
                      "epoch": 0
                    }
                  },
                  "change": {
                    "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "revision": 1,
                    "parent_id": null,
                    "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "effective_from": "2026-11-24",
                    "creator": "qms-author",
                    "snapshot": {
                      "request": {
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "effective_from": "2026-11-24",
                        "feature": "reporting_initial_deadline",
                        "reason": "가상 기존 소프트웨어 검증 기록",
                        "requirement_ids": [
                          "REQ-SW-DUE-001",
                          "REQ-SW-DUE-002",
                          "REQ-SW-DUE-003"
                        ],
                        "preservation_case_ids": [
                          "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                        ],
                        "reviewer": "qms-author"
                      },
                      "requirements": [
                        {
                          "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "preservation_cases": [
                        {
                          "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                          "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                          "deadline_version": 1,
                          "snapshot": {
                            "status": "confirmed",
                            "label": "검토 승인 기준으로 산정",
                            "missing": [],
                            "basis_at": "2026-11-23T10:00:00+09:00",
                            "basis_source": "awareness",
                            "basis_overridden": false,
                            "due_at": "2026-11-24T10:00:00+09:00",
                            "due_at_utc": "2026-11-24T01:00:00+00:00",
                            "time_inputs": {
                              "received_on": "2026-11-23",
                              "awareness_at": "2026-11-23T10:00:00+09:00"
                            },
                            "rule": {
                              "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            },
                            "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                            "calculation_evidence_refs": [
                              {
                                "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                "revision": 1
                              }
                            ],
                            "reviewer": "legacy-qa",
                            "approved_at": "2026-12-01T00:32:45.125860+00:00",
                            "change_reason": "합성 기존 산정 근거 보존"
                          }
                        }
                      ],
                      "configuration": {
                        "baseline": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "candidate": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "effective_from": "2026-11-24",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 2,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "effective_from": "2026-11-24"
                      },
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-12-01T00:32:45.125860+00:00"
                  },
                  "run": {
                    "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                    "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                    "request_key": "historical-source-run",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "configuration": {
                        "baseline": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "candidate": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "snapshot": {
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 2,
                              "market": "KR",
                              "effective_from": "2026-11-24",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 2,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          }
                        },
                        "effective_from": "2026-11-24"
                      },
                      "requirements": [
                        {
                          "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "results": [
                        {
                          "case_id": "CUTOVER-BEFORE",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-23T00:00:00+09:00",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "expected": {
                            "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "CUTOVER-ON",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-24T00:00:00+09:00",
                            "awareness_at": "2026-11-24T10:00:00+09:00"
                          },
                          "expected": {
                            "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "WEEKEND-HOLIDAY",
                          "requirement_id": "REQ-SW-DUE-001",
                          "input": {
                            "created_at": "2026-11-27T00:00:00+09:00",
                            "awareness_at": "2026-11-27T10:00:00+09:00",
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            }
                          },
                          "expected": {
                            "due_at": "2026-12-02T10:00:00+09:00",
                            "status": "confirmed"
                          },
                          "actual": {
                            "due_at": "2026-12-02T10:00:00+09:00",
                            "status": "confirmed"
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "PRESERVE-CONFIRMED",
                          "requirement_id": "REQ-SW-DUE-002",
                          "input": {
                            "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                            "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                          },
                          "expected": {
                            "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "actual": {
                            "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "MISSING-RULE",
                          "requirement_id": "REQ-SW-DUE-003",
                          "input": {
                            "rule": null
                          },
                          "expected": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "actual": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "passed": true,
                          "failure_reason": null
                        },
                        {
                          "case_id": "MISSING-ANCHOR",
                          "requirement_id": "REQ-SW-DUE-003",
                          "input": {
                            "awareness_at": null
                          },
                          "expected": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "actual": {
                            "status": "unconfirmed",
                            "due_at": null
                          },
                          "passed": true,
                          "failure_reason": null
                        }
                      ],
                      "provenance": {
                        "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                        "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                        "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                        "executor": "server-contract-tests-v1",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "executed_at": "2026-12-01T00:32:45.125860+00:00",
                      "executor_account": "qms-author",
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-12-01T00:32:45.125860+00:00"
                  },
                  "unresolved": [],
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "runs": [
              {
                "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                "request_key": "historical-source-run",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                  "configuration": {
                    "baseline": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "candidate": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "effective_from": "2026-11-24"
                  },
                  "requirements": [
                    {
                      "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "results": [
                    {
                      "case_id": "CUTOVER-BEFORE",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-23T00:00:00+09:00",
                        "awareness_at": "2026-11-23T10:00:00+09:00"
                      },
                      "expected": {
                        "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "CUTOVER-ON",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-24T00:00:00+09:00",
                        "awareness_at": "2026-11-24T10:00:00+09:00"
                      },
                      "expected": {
                        "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "WEEKEND-HOLIDAY",
                      "requirement_id": "REQ-SW-DUE-001",
                      "input": {
                        "created_at": "2026-11-27T00:00:00+09:00",
                        "awareness_at": "2026-11-27T10:00:00+09:00",
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        }
                      },
                      "expected": {
                        "due_at": "2026-12-02T10:00:00+09:00",
                        "status": "confirmed"
                      },
                      "actual": {
                        "due_at": "2026-12-02T10:00:00+09:00",
                        "status": "confirmed"
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "PRESERVE-CONFIRMED",
                      "requirement_id": "REQ-SW-DUE-002",
                      "input": {
                        "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                        "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                      },
                      "expected": {
                        "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                        "version": 1,
                        "snapshot": {
                          "status": "confirmed",
                          "label": "검토 승인 기준으로 산정",
                          "missing": [],
                          "basis_at": "2026-11-23T10:00:00+09:00",
                          "basis_source": "awareness",
                          "basis_overridden": false,
                          "due_at": "2026-11-24T10:00:00+09:00",
                          "due_at_utc": "2026-11-24T01:00:00+00:00",
                          "time_inputs": {
                            "received_on": "2026-11-23",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "rule": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          },
                          "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                          "calculation_evidence_refs": [
                            {
                              "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-12-01T00:32:45.125860+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "actual": {
                        "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                        "version": 1,
                        "snapshot": {
                          "status": "confirmed",
                          "label": "검토 승인 기준으로 산정",
                          "missing": [],
                          "basis_at": "2026-11-23T10:00:00+09:00",
                          "basis_source": "awareness",
                          "basis_overridden": false,
                          "due_at": "2026-11-24T10:00:00+09:00",
                          "due_at_utc": "2026-11-24T01:00:00+00:00",
                          "time_inputs": {
                            "received_on": "2026-11-23",
                            "awareness_at": "2026-11-23T10:00:00+09:00"
                          },
                          "rule": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "definition": {
                              "code": "MIGRATION-RULE",
                              "version": 1,
                              "market": "KR",
                              "effective_from": "2020-01-01",
                              "effective_until": "2035-12-31",
                              "anchor": "awareness",
                              "period_days": 1,
                              "day_kind": "business",
                              "timezone": "Asia/Seoul",
                              "fictional": true,
                              "reviewer": "legacy-qa",
                              "approval_reason": "가상 내부 규칙"
                            },
                            "basis": {
                              "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                              "definition": {
                                "code": "MIGRATION-BASIS",
                                "version": 1,
                                "market": "KR",
                                "fictional": true,
                                "source_id": "KR-MFDS",
                                "clause_or_page": "가상 내부 검증 §1",
                                "application_reason": "가상 제품 · 내부 검증 예시",
                                "reviewer": "legacy-qa"
                              },
                              "label": "가상 내부 근거"
                            },
                            "calendar": {
                              "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                              "definition": {
                                "code": "MIGRATION-HOLIDAY",
                                "version": 1,
                                "market": "KR",
                                "timezone": "Asia/Seoul",
                                "coverage_from": "2020-01-01",
                                "coverage_until": "2035-12-31",
                                "holidays": [
                                  "2026-11-30"
                                ],
                                "fictional": true,
                                "reason": "가상 월요일 휴일"
                              }
                            },
                            "label": "가상 내부 규칙"
                          },
                          "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                          "calculation_evidence_refs": [
                            {
                              "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-12-01T00:32:45.125860+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "MISSING-RULE",
                      "requirement_id": "REQ-SW-DUE-003",
                      "input": {
                        "rule": null
                      },
                      "expected": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "actual": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "passed": true,
                      "failure_reason": null
                    },
                    {
                      "case_id": "MISSING-ANCHOR",
                      "requirement_id": "REQ-SW-DUE-003",
                      "input": {
                        "awareness_at": null
                      },
                      "expected": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "actual": {
                        "status": "unconfirmed",
                        "due_at": null
                      },
                      "passed": true,
                      "failure_reason": null
                    }
                  ],
                  "provenance": {
                    "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                    "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                    "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                    "executor": "server-contract-tests-v1",
                    "watermark": "가상 제품 · 내부 검증 예시"
                  },
                  "executed_at": "2026-12-01T00:32:45.125860+00:00",
                  "executor_account": "qms-author",
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              }
            ]
          },
          "schema_version": "0026",
          "rows": [
            {
              "evidence_catalog": [],
              "rule_catalog": {
                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "code": "MIGRATION-RULE",
                "version": 2,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 2,
                    "market": "KR",
                    "effective_from": "2026-11-24",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 2,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
              "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
              "market": "KR",
              "deadline": {
                "id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "version": 1,
                "phase": "initial",
                "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "snapshot": {
                  "status": "confirmed",
                  "label": "검토 승인 기준으로 산정",
                  "missing": [],
                  "basis_at": "2026-11-24T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-26T10:00:00+09:00",
                  "due_at_utc": "2026-11-26T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-24",
                    "awareness_at": "2026-11-24T10:00:00+09:00"
                  },
                  "rule": {
                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "effective_from": "2026-11-24",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 2,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                "source_snapshot": {
                  "id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-24",
                "awareness_at": "2026-11-24T10:00:00+09:00",
                "decision": "required",
                "evidence_ids": [],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                  "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": {
                "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              }
            },
            {
              "evidence_catalog": [
                {
                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                  "product_id": "IVD-HIV-DEMO",
                  "evidence_key": "legacy-calc-proof",
                  "revision": 1,
                  "title": "가상 산정 증빙",
                  "summary": "가상 제품 · 내부 검증 예시",
                  "citation": "synthetic://calculation",
                  "previous_id": null
                }
              ],
              "rule_catalog": {
                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 1,
                    "market": "KR",
                    "effective_from": "2020-01-01",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 1,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
              "market": "KR",
              "deadline": {
                "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "version": 1,
                "phase": "initial",
                "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "snapshot": {
                  "status": "confirmed",
                  "label": "검토 승인 기준으로 산정",
                  "missing": [],
                  "basis_at": "2026-11-23T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-24T10:00:00+09:00",
                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": "2026-11-23T10:00:00+09:00"
                  },
                  "rule": {
                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "effective_from": "2020-01-01",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 1,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                  "calculation_evidence_refs": [
                    {
                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                "source_snapshot": {
                  "id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T10:00:00+09:00",
                "decision": "required",
                "evidence_ids": [
                  "29ad61cf-48dc-44ea-9155-01da5411226a"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                  "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": {
                "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              }
            },
            {
              "evidence_catalog": [
                {
                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                  "product_id": "IVD-HIV-DEMO",
                  "evidence_key": "legacy-calc-proof",
                  "revision": 1,
                  "title": "가상 산정 증빙",
                  "summary": "가상 제품 · 내부 검증 예시",
                  "citation": "synthetic://calculation",
                  "previous_id": null
                }
              ],
              "rule_catalog": {
                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                "snapshot": {
                  "definition": {
                    "code": "MIGRATION-RULE",
                    "version": 1,
                    "market": "KR",
                    "effective_from": "2020-01-01",
                    "effective_until": "2035-12-31",
                    "anchor": "awareness",
                    "period_days": 1,
                    "day_kind": "business",
                    "timezone": "Asia/Seoul",
                    "fictional": true,
                    "reviewer": "legacy-qa",
                    "approval_reason": "가상 내부 규칙"
                  },
                  "basis": {
                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                    "definition": {
                      "code": "MIGRATION-BASIS",
                      "version": 1,
                      "market": "KR",
                      "fictional": true,
                      "source_id": "KR-MFDS",
                      "clause_or_page": "가상 내부 검증 §1",
                      "application_reason": "가상 제품 · 내부 검증 예시",
                      "reviewer": "legacy-qa"
                    },
                    "label": "가상 내부 근거"
                  },
                  "calendar": {
                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                    "definition": {
                      "code": "MIGRATION-HOLIDAY",
                      "version": 1,
                      "market": "KR",
                      "timezone": "Asia/Seoul",
                      "coverage_from": "2020-01-01",
                      "coverage_until": "2035-12-31",
                      "holidays": [
                        "2026-11-30"
                      ],
                      "fictional": true,
                      "reason": "가상 월요일 휴일"
                    }
                  },
                  "label": "가상 내부 규칙"
                }
              },
              "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
              "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
              "market": "KR",
              "deadline": {
                "id": "b730202c-0091-4383-b9a4-506c0602117a",
                "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "version": 1,
                "phase": "initial",
                "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "snapshot": {
                  "status": "unconfirmed",
                  "label": "기한 미확정",
                  "missing": [
                    "조직 인지 일시 누락"
                  ],
                  "basis_at": null,
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": null,
                  "due_at_utc": null,
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": null
                  },
                  "rule": {
                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                    "definition": {
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "effective_from": "2020-01-01",
                      "effective_until": "2035-12-31",
                      "anchor": "awareness",
                      "period_days": 1,
                      "day_kind": "business",
                      "timezone": "Asia/Seoul",
                      "fictional": true,
                      "reviewer": "legacy-qa",
                      "approval_reason": "가상 내부 규칙"
                    },
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "calendar": {
                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "definition": {
                        "code": "MIGRATION-HOLIDAY",
                        "version": 1,
                        "market": "KR",
                        "timezone": "Asia/Seoul",
                        "coverage_from": "2020-01-01",
                        "coverage_until": "2035-12-31",
                        "holidays": [
                          "2026-11-30"
                        ],
                        "fictional": true,
                        "reason": "가상 월요일 휴일"
                      }
                    },
                    "label": "가상 내부 규칙"
                  },
                  "calculation_decision_id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                  "calculation_evidence_refs": [
                    {
                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                "source_snapshot": {
                  "id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": null,
                "decision": "required",
                "evidence_ids": [
                  "29ad61cf-48dc-44ea-9155-01da5411226a"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [
                {
                  "id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                  "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                  "version": 1,
                  "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "definition": {
                        "code": "MIGRATION-BASIS",
                        "version": 1,
                        "market": "KR",
                        "fictional": true,
                        "source_id": "KR-MFDS",
                        "clause_or_page": "가상 내부 검증 §1",
                        "application_reason": "가상 제품 · 내부 검증 예시",
                        "reviewer": "legacy-qa"
                      },
                      "label": "가상 내부 근거"
                    },
                    "evidence_ids": [
                      "29ad61cf-48dc-44ea-9155-01da5411226a"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": {
                "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                "evidence_revisions": [
                  {
                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              }
            },
            {
              "evidence_catalog": [],
              "rule_catalog": null,
              "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
              "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
              "market": "KR",
              "deadline": {
                "id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "version": 1,
                "phase": "initial",
                "rule_id": null,
                "snapshot": {
                  "status": "confirmed",
                  "label": "기존 확정 값 · 규칙 자료 미확인",
                  "missing": [],
                  "basis_at": "2026-11-23T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2026-11-24T10:00:00+09:00",
                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": "2026-11-23T10:00:00+09:00"
                  },
                  "rule": null,
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                "source_snapshot": {
                  "id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "KR",
                  "synthetic": true
                },
                "market": "KR",
                "owner": "legacy-owner",
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T10:00:00+09:00",
                "decision": "needs_review",
                "evidence_ids": [],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-12-01T00:32:45.125860+00:00"
              },
              "decisions": [],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": null,
                "basis_revision_id": null,
                "evidence_revisions": [],
                "review_status": "review_needed",
                "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                "source_revision": "0026"
              },
              "provenance": {
                "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": null,
                "basis_revision_id": null,
                "evidence_revisions": [],
                "review_status": "review_needed",
                "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                "source_revision": "0026"
              }
            }
          ],
          "market_counts": {
            "KR": 4
          },
          "case_ids": [
            "1c577408-cd26-44c6-a5e2-0b9354a12019",
            "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
            "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
            "5b489cac-379b-47fa-962b-a603d983e1f5"
          ],
          "case_count": 4,
          "deadline_count": 4,
          "confirmed_count": 3,
          "broken_references": [],
          "watermark": "가상 제품 · 데이터 전환 검증 예시"
        },
        "comparison": {
          "classifications": [
            {
              "target_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
              "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
              "category": "예상된 변경",
              "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
            },
            {
              "target_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
              "category": "예상된 변경",
              "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
            },
            {
              "target_id": "b730202c-0091-4383-b9a4-506c0602117a",
              "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
              "category": "예상된 변경",
              "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
            },
            {
              "target_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
              "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
              "category": "확인 필요",
              "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음"
            }
          ],
          "mismatches": [],
          "counts": {
            "보존": 0,
            "예상된 변경": 3,
            "확인 필요": 1,
            "불일치": 0
          },
          "mismatch_count": 0
        },
        "reason": null,
        "elapsed_seconds": 0.15845710004214197,
        "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
      }
    }
  ],
  "qa_review": {
    "id": "07394224-c280-4e54-95bd-b716731379e3",
    "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
    "request_key": "demo-fixed-qa",
    "request_hash": "bb50d33022166710d3782ad264574048c3976f2ab7be517f01b5e0307d982cf3",
    "snapshot": {
      "reviewer": "qms-qa",
      "choice": "approve",
      "reason": "합성 로컬 전환 리허설과 업무 복구 검증",
      "acknowledged_ids": [
        "d71e0d72-456e-42e4-8677-7105b0db8951"
      ],
      "decided_at": "2026-12-01T00:33:22.339639+00:00",
      "attempt": {
        "id": "625872a5-cf09-4a52-8d13-567e4f32372b",
        "rehearsal_id": "dc19ecae-8dde-4deb-914e-730311167b23",
        "version": 1,
        "parent_id": null,
        "state": "awaiting_qa",
        "transition_status": "passed",
        "recovery_status": "not_needed",
        "request_key": "demo-fixed",
        "request_hash": "87814c9ef7a90272cd8f07ce884e9b419c8bc706a44a7552db72e66d936680b2",
        "snapshot": {
          "reason": "합성 로컬 전환 리허설과 업무 복구 검증",
          "retry_from": null,
          "retry_strategy": "새 격리 DB에서 기준 확인·백업을 다시 수행한 뒤 실패 단계 재실행",
          "watermark": "합성 데이터 · 로컬 전환 리허설 측정값",
          "started_at": "2026-12-01T00:33:12.431056+00:00",
          "finished_at": "2026-12-01T00:33:21.073575+00:00",
          "candidate_database": "failed-or-candidate.db"
        },
        "created_at": "2026-12-01T00:33:11.613254+00:00",
        "display_status": "필수 검증 통과 · QA 검토 대기",
        "rehearsal": {
          "id": "dc19ecae-8dde-4deb-914e-730311167b23",
          "product_id": "IVD-HIV-DEMO",
          "market": "KR",
          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
          "sandbox_id": "7c35420d-7a8b-4909-8ae6-57efc8c52537",
          "parent_id": "9e26050e-7a85-4a66-9254-d08b2d3dc56c",
          "creator": "qms-author",
          "request_key": "demo-fixed-run",
          "request_hash": "375374e627cf929a1511f8913c80822584ae6d04fa166db23a4acecb45854fc0",
          "snapshot": {
            "reviewer": "qms-author",
            "sandbox_id": "7c35420d-7a8b-4909-8ae6-57efc8c52537",
            "baseline_app_version": "reporting-baseline-0025.1",
            "candidate_app_version": "candidate-0026-v2-clean-profile",
            "previous_schema": "0025",
            "candidate_schema": "0026",
            "migration_revision": "0026",
            "fault": "none",
            "parent_id": "9e26050e-7a85-4a66-9254-d08b2d3dc56c",
            "reason": "합성 로컬 전환 리허설과 업무 복구 검증",
            "creator": "qms-author",
            "baseline_code_sha256": "e0123d12d74547423a135175aebadaf5e415ac0427f5e344018710abb542250c",
            "candidate_code_sha256": "d9bbea6f0c759fa2ec899c2794f9c04dd73055a66661986f41e097ce78bf1484",
            "orchestrator_sha256": "8d9ca6c6ec45db40f3a1363c150b63b17d778d27eeeee8417f367f4e1a667061",
            "source_sha256": "a75d8e75888059d03a079d954788b6cf84d83749c8ebb4032c586383b48025a6",
            "code_commit": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
            "baseline_scope": "0025 호환 보고·증빙 기준 앱; 전체 과거 PMS 빌드 아님",
            "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
          },
          "created_at": "2026-12-01T00:33:11.098625+00:00"
        },
        "steps": [
          {
            "id": "91d95eee-f16b-44d7-abd4-dd85825d8f6d",
            "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
            "name": "baseline_version",
            "status": "passed",
            "started_at": "2026-12-01T00:33:12.611559+00:00",
            "ended_at": "2026-12-01T00:33:13.951018+00:00",
            "snapshot": {
              "passed": true,
              "app_version": "reporting-baseline-0025.1",
              "schema_version": "0025",
              "business_api": {
                "passed": true,
                "checks": {
                  "schema_compatible": true,
                  "existing_case_read": true,
                  "confirmed_deadline_preserved": true,
                  "evidence_link_preserved": true,
                  "evidence_revision_read": true,
                  "new_source_registered": true,
                  "new_case_registered": true
                },
                "details": {
                  "health": {
                    "app_version": "reporting-baseline-0025.1",
                    "schema_version": "0025",
                    "mode": "frozen reporting/evidence compatibility build",
                    "synthetic_only": true
                  },
                  "existing_deadline": {
                    "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                    "version": 1,
                    "snapshot": {
                      "status": "confirmed",
                      "label": "검토 승인 기준으로 산정",
                      "missing": [],
                      "basis_at": "2026-11-23T10:00:00+09:00",
                      "basis_source": "awareness",
                      "basis_overridden": false,
                      "due_at": "2026-11-24T10:00:00+09:00",
                      "due_at_utc": "2026-11-24T01:00:00+00:00",
                      "time_inputs": {
                        "received_on": "2026-11-23",
                        "awareness_at": "2026-11-23T10:00:00+09:00"
                      },
                      "rule": {
                        "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      },
                      "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                      "calculation_evidence_refs": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "reviewer": "legacy-qa",
                      "approved_at": "2026-12-01T00:32:45.125860+00:00",
                      "change_reason": "합성 기존 산정 근거 보존"
                    }
                  },
                  "evidence_status": 200,
                  "new_case": {
                    "id": "f8794705-ab82-4f84-a330-b690eec87121",
                    "deadline_id": "37c0d050-bf59-4e2a-803f-4b0390553fdd",
                    "status": "confirmed",
                    "label": "검토 승인 기준으로 산정",
                    "missing": [],
                    "basis_at": "2026-11-24T10:00:00+09:00",
                    "basis_source": "awareness",
                    "basis_overridden": false,
                    "due_at": "2026-11-26T10:00:00+09:00",
                    "due_at_utc": "2026-11-26T01:00:00+00:00",
                    "time_inputs": {
                      "received_on": "2026-11-24",
                      "awareness_at": "2026-11-24T10:00:00+09:00"
                    },
                    "rule": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "definition": {
                        "code": "MIGRATION-RULE",
                        "version": 2,
                        "market": "KR",
                        "effective_from": "2026-11-24",
                        "effective_until": "2035-12-31",
                        "anchor": "awareness",
                        "period_days": 2,
                        "day_kind": "business",
                        "timezone": "Asia/Seoul",
                        "fictional": true,
                        "reviewer": "legacy-qa",
                        "approval_reason": "가상 내부 규칙"
                      },
                      "basis": {
                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "definition": {
                          "code": "MIGRATION-BASIS",
                          "version": 1,
                          "market": "KR",
                          "fictional": true,
                          "source_id": "KR-MFDS",
                          "clause_or_page": "가상 내부 검증 §1",
                          "application_reason": "가상 제품 · 내부 검증 예시",
                          "reviewer": "legacy-qa"
                        },
                        "label": "가상 내부 근거"
                      },
                      "calendar": {
                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                        "definition": {
                          "code": "MIGRATION-HOLIDAY",
                          "version": 1,
                          "market": "KR",
                          "timezone": "Asia/Seoul",
                          "coverage_from": "2020-01-01",
                          "coverage_until": "2035-12-31",
                          "holidays": [
                            "2026-11-30"
                          ],
                          "fictional": true,
                          "reason": "가상 월요일 휴일"
                        }
                      },
                      "label": "가상 내부 규칙"
                    },
                    "app_version": "reporting-baseline-0025.1"
                  }
                },
                "app_version": "reporting-baseline-0025.1",
                "method": "actual ASGI TestClient in separate baseline-app process",
                "synthetic_evidence_api_outage": false,
                "process_exit_code": 0,
                "database_file": "baseline-check.db",
                "database_sha256": "04d077a4e355da0fe17d7f06824b9974ad1f9d2c28e76b838bcdd698c1f55645"
              },
              "baseline_source_sha256": "e0123d12d74547423a135175aebadaf5e415ac0427f5e344018710abb542250c",
              "elapsed_seconds": 1.1296058000298217,
              "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
            }
          },
          {
            "id": "a0b8f969-1476-4f85-aa79-ff54029d3371",
            "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
            "name": "candidate_api",
            "status": "passed",
            "started_at": "2026-12-01T00:33:15.778055+00:00",
            "ended_at": "2026-12-01T00:33:20.805448+00:00",
            "snapshot": {
              "passed": true,
              "business_api": {
                "passed": true,
                "actual": {
                  "status": "confirmed",
                  "due_at": "2026-11-26T10:00:00+09:00",
                  "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8"
                },
                "expected": {
                  "status": "confirmed",
                  "due_at": "2026-11-26T10:00:00+09:00",
                  "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8"
                },
                "case_id": "a38bbf88-28dd-4bb0-a7c0-9696540ac2d5",
                "deadline_id": "fa323229-7ead-4544-93e7-0e220f864c94",
                "request_path": "POST /ivd/reporting-cases",
                "method": "actual FastAPI TestClient in isolated process",
                "watermark": "가상 제품 · 데이터 전환 검증 예시",
                "process_exit_code": 0,
                "database_file": "probe-625872a5-cf09-4a52-8d13-567e4f32372b.db",
                "database_sha256": "a92b80aa6ecf40c02955960f5ebbbb9be9cd45421c9837cdb6bdc33b882b4ee9"
              },
              "elapsed_seconds": 4.867515800055116,
              "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
            }
          },
          {
            "id": "dc3116f7-d8b2-4a16-9ddf-5e371b71562a",
            "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
            "name": "candidate_schema",
            "status": "passed",
            "started_at": "2026-12-01T00:33:14.648608+00:00",
            "ended_at": "2026-12-01T00:33:15.121067+00:00",
            "snapshot": {
              "passed": true,
              "candidate_file": "failed-or-candidate.db",
              "schema_version": "0026",
              "candidate_app_version": "candidate-0026-v2-clean-profile",
              "synthetic_fault": "none",
              "elapsed_seconds": 0.28598270006477833,
              "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
            }
          },
          {
            "id": "d4f72421-fe20-43a9-85d8-879afd37721a",
            "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
            "name": "pre_transition_backup",
            "status": "passed",
            "started_at": "2026-12-01T00:33:14.087473+00:00",
            "ended_at": "2026-12-01T00:33:14.479989+00:00",
            "snapshot": {
              "passed": true,
              "backup_file": "pre-transition-backup.db",
              "backup_sha256": "a75d8e75888059d03a079d954788b6cf84d83749c8ebb4032c586383b48025a6",
              "manifest": {
                "software_links": {
                  "settings": [
                    {
                      "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "epoch": 1
                    }
                  ],
                  "changes": [
                    {
                      "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "revision": 1,
                      "parent_id": null,
                      "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "effective_from": "2026-11-24",
                      "creator": "qms-author",
                      "snapshot": {
                        "request": {
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "effective_from": "2026-11-24",
                          "feature": "reporting_initial_deadline",
                          "reason": "가상 기존 소프트웨어 검증 기록",
                          "requirement_ids": [
                            "REQ-SW-DUE-001",
                            "REQ-SW-DUE-002",
                            "REQ-SW-DUE-003"
                          ],
                          "preservation_case_ids": [
                            "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                          ],
                          "reviewer": "qms-author"
                        },
                        "requirements": [
                          {
                            "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                            "identifier": "REQ-SW-DUE-001",
                            "version": 1,
                            "title": "신규 건 적용 시작일 경계",
                            "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                            "identifier": "REQ-SW-DUE-002",
                            "version": 1,
                            "title": "기존 확정 기한 보존",
                            "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                            "identifier": "REQ-SW-DUE-003",
                            "version": 1,
                            "title": "기산 정보 누락 시 미확정",
                            "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                            "mandatory": true
                          }
                        ],
                        "preservation_cases": [
                          {
                            "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                            "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "deadline_version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          }
                        ],
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    }
                  ],
                  "applications": [
                    {
                      "id": "7bb01ad2-bb91-405f-999e-8b5a0481d142",
                      "setting_id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "decision_id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                      "request_key": "historical-applied",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "reviewer": "qms-qa",
                        "applied_at": "2026-12-01T00:32:45.125860+00:00",
                        "decision": {
                          "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                          "request_key": "historical-qa",
                          "request_hash": "synthetic-fixture",
                          "snapshot": {
                            "choice": "approve",
                            "reviewer": "qms-qa",
                            "decided_at": "2026-12-01T00:32:45.125860+00:00",
                            "reason": "합성 이전 스키마의 QA 기록",
                            "gate": {
                              "can_approve": true,
                              "blockers": [],
                              "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                              "setting": {
                                "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                                "product_id": "IVD-HIV-DEMO",
                                "market": "KR",
                                "active_change_id": null,
                                "epoch": 0
                              }
                            },
                            "change": {
                              "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "product_id": "IVD-HIV-DEMO",
                              "market": "KR",
                              "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "revision": 1,
                              "parent_id": null,
                              "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "effective_from": "2026-11-24",
                              "creator": "qms-author",
                              "snapshot": {
                                "request": {
                                  "product_id": "IVD-HIV-DEMO",
                                  "market": "KR",
                                  "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "effective_from": "2026-11-24",
                                  "feature": "reporting_initial_deadline",
                                  "reason": "가상 기존 소프트웨어 검증 기록",
                                  "requirement_ids": [
                                    "REQ-SW-DUE-001",
                                    "REQ-SW-DUE-002",
                                    "REQ-SW-DUE-003"
                                  ],
                                  "preservation_case_ids": [
                                    "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                                  ],
                                  "reviewer": "qms-author"
                                },
                                "requirements": [
                                  {
                                    "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                    "identifier": "REQ-SW-DUE-001",
                                    "version": 1,
                                    "title": "신규 건 적용 시작일 경계",
                                    "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                    "identifier": "REQ-SW-DUE-002",
                                    "version": 1,
                                    "title": "기존 확정 기한 보존",
                                    "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                    "identifier": "REQ-SW-DUE-003",
                                    "version": 1,
                                    "title": "기산 정보 누락 시 미확정",
                                    "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                    "mandatory": true
                                  }
                                ],
                                "preservation_cases": [
                                  {
                                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                    "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                    "deadline_version": 1,
                                    "snapshot": {
                                      "status": "confirmed",
                                      "label": "검토 승인 기준으로 산정",
                                      "missing": [],
                                      "basis_at": "2026-11-23T10:00:00+09:00",
                                      "basis_source": "awareness",
                                      "basis_overridden": false,
                                      "due_at": "2026-11-24T10:00:00+09:00",
                                      "due_at_utc": "2026-11-24T01:00:00+00:00",
                                      "time_inputs": {
                                        "received_on": "2026-11-23",
                                        "awareness_at": "2026-11-23T10:00:00+09:00"
                                      },
                                      "rule": {
                                        "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                        "definition": {
                                          "code": "MIGRATION-RULE",
                                          "version": 1,
                                          "market": "KR",
                                          "effective_from": "2020-01-01",
                                          "effective_until": "2035-12-31",
                                          "anchor": "awareness",
                                          "period_days": 1,
                                          "day_kind": "business",
                                          "timezone": "Asia/Seoul",
                                          "fictional": true,
                                          "reviewer": "legacy-qa",
                                          "approval_reason": "가상 내부 규칙"
                                        },
                                        "basis": {
                                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                          "definition": {
                                            "code": "MIGRATION-BASIS",
                                            "version": 1,
                                            "market": "KR",
                                            "fictional": true,
                                            "source_id": "KR-MFDS",
                                            "clause_or_page": "가상 내부 검증 §1",
                                            "application_reason": "가상 제품 · 내부 검증 예시",
                                            "reviewer": "legacy-qa"
                                          },
                                          "label": "가상 내부 근거"
                                        },
                                        "calendar": {
                                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                          "definition": {
                                            "code": "MIGRATION-HOLIDAY",
                                            "version": 1,
                                            "market": "KR",
                                            "timezone": "Asia/Seoul",
                                            "coverage_from": "2020-01-01",
                                            "coverage_until": "2035-12-31",
                                            "holidays": [
                                              "2026-11-30"
                                            ],
                                            "fictional": true,
                                            "reason": "가상 월요일 휴일"
                                          }
                                        },
                                        "label": "가상 내부 규칙"
                                      },
                                      "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                      "calculation_evidence_refs": [
                                        {
                                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                          "revision": 1
                                        }
                                      ],
                                      "reviewer": "legacy-qa",
                                      "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                      "change_reason": "합성 기존 산정 근거 보존"
                                    }
                                  }
                                ],
                                "configuration": {
                                  "baseline": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "candidate": {
                                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 2,
                                        "market": "KR",
                                        "effective_from": "2026-11-24",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 2,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "effective_from": "2026-11-24"
                                },
                                "watermark": "가상 제품 · 내부 검증 예시"
                              },
                              "created_at": "2026-12-01T00:32:45.125860+00:00"
                            },
                            "run": {
                              "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                              "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "request_key": "historical-source-run",
                              "request_hash": "synthetic-fixture",
                              "snapshot": {
                                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                                "configuration": {
                                  "baseline": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "candidate": {
                                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 2,
                                        "market": "KR",
                                        "effective_from": "2026-11-24",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 2,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "effective_from": "2026-11-24"
                                },
                                "requirements": [
                                  {
                                    "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                    "identifier": "REQ-SW-DUE-001",
                                    "version": 1,
                                    "title": "신규 건 적용 시작일 경계",
                                    "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                    "identifier": "REQ-SW-DUE-002",
                                    "version": 1,
                                    "title": "기존 확정 기한 보존",
                                    "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                    "identifier": "REQ-SW-DUE-003",
                                    "version": 1,
                                    "title": "기산 정보 누락 시 미확정",
                                    "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                    "mandatory": true
                                  }
                                ],
                                "results": [
                                  {
                                    "case_id": "CUTOVER-BEFORE",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-23T00:00:00+09:00",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "expected": {
                                      "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "due_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "actual": {
                                      "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "due_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "CUTOVER-ON",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-24T00:00:00+09:00",
                                      "awareness_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "expected": {
                                      "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                      "due_at": "2026-11-26T10:00:00+09:00"
                                    },
                                    "actual": {
                                      "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                      "due_at": "2026-11-26T10:00:00+09:00"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "WEEKEND-HOLIDAY",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-27T00:00:00+09:00",
                                      "awareness_at": "2026-11-27T10:00:00+09:00",
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      }
                                    },
                                    "expected": {
                                      "due_at": "2026-12-02T10:00:00+09:00",
                                      "status": "confirmed"
                                    },
                                    "actual": {
                                      "due_at": "2026-12-02T10:00:00+09:00",
                                      "status": "confirmed"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "PRESERVE-CONFIRMED",
                                    "requirement_id": "REQ-SW-DUE-002",
                                    "input": {
                                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                                    },
                                    "expected": {
                                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                      "version": 1,
                                      "snapshot": {
                                        "status": "confirmed",
                                        "label": "검토 승인 기준으로 산정",
                                        "missing": [],
                                        "basis_at": "2026-11-23T10:00:00+09:00",
                                        "basis_source": "awareness",
                                        "basis_overridden": false,
                                        "due_at": "2026-11-24T10:00:00+09:00",
                                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                                        "time_inputs": {
                                          "received_on": "2026-11-23",
                                          "awareness_at": "2026-11-23T10:00:00+09:00"
                                        },
                                        "rule": {
                                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                          "definition": {
                                            "code": "MIGRATION-RULE",
                                            "version": 1,
                                            "market": "KR",
                                            "effective_from": "2020-01-01",
                                            "effective_until": "2035-12-31",
                                            "anchor": "awareness",
                                            "period_days": 1,
                                            "day_kind": "business",
                                            "timezone": "Asia/Seoul",
                                            "fictional": true,
                                            "reviewer": "legacy-qa",
                                            "approval_reason": "가상 내부 규칙"
                                          },
                                          "basis": {
                                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                            "definition": {
                                              "code": "MIGRATION-BASIS",
                                              "version": 1,
                                              "market": "KR",
                                              "fictional": true,
                                              "source_id": "KR-MFDS",
                                              "clause_or_page": "가상 내부 검증 §1",
                                              "application_reason": "가상 제품 · 내부 검증 예시",
                                              "reviewer": "legacy-qa"
                                            },
                                            "label": "가상 내부 근거"
                                          },
                                          "calendar": {
                                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                            "definition": {
                                              "code": "MIGRATION-HOLIDAY",
                                              "version": 1,
                                              "market": "KR",
                                              "timezone": "Asia/Seoul",
                                              "coverage_from": "2020-01-01",
                                              "coverage_until": "2035-12-31",
                                              "holidays": [
                                                "2026-11-30"
                                              ],
                                              "fictional": true,
                                              "reason": "가상 월요일 휴일"
                                            }
                                          },
                                          "label": "가상 내부 규칙"
                                        },
                                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                        "calculation_evidence_refs": [
                                          {
                                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                            "revision": 1
                                          }
                                        ],
                                        "reviewer": "legacy-qa",
                                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                        "change_reason": "합성 기존 산정 근거 보존"
                                      }
                                    },
                                    "actual": {
                                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                      "version": 1,
                                      "snapshot": {
                                        "status": "confirmed",
                                        "label": "검토 승인 기준으로 산정",
                                        "missing": [],
                                        "basis_at": "2026-11-23T10:00:00+09:00",
                                        "basis_source": "awareness",
                                        "basis_overridden": false,
                                        "due_at": "2026-11-24T10:00:00+09:00",
                                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                                        "time_inputs": {
                                          "received_on": "2026-11-23",
                                          "awareness_at": "2026-11-23T10:00:00+09:00"
                                        },
                                        "rule": {
                                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                          "definition": {
                                            "code": "MIGRATION-RULE",
                                            "version": 1,
                                            "market": "KR",
                                            "effective_from": "2020-01-01",
                                            "effective_until": "2035-12-31",
                                            "anchor": "awareness",
                                            "period_days": 1,
                                            "day_kind": "business",
                                            "timezone": "Asia/Seoul",
                                            "fictional": true,
                                            "reviewer": "legacy-qa",
                                            "approval_reason": "가상 내부 규칙"
                                          },
                                          "basis": {
                                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                            "definition": {
                                              "code": "MIGRATION-BASIS",
                                              "version": 1,
                                              "market": "KR",
                                              "fictional": true,
                                              "source_id": "KR-MFDS",
                                              "clause_or_page": "가상 내부 검증 §1",
                                              "application_reason": "가상 제품 · 내부 검증 예시",
                                              "reviewer": "legacy-qa"
                                            },
                                            "label": "가상 내부 근거"
                                          },
                                          "calendar": {
                                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                            "definition": {
                                              "code": "MIGRATION-HOLIDAY",
                                              "version": 1,
                                              "market": "KR",
                                              "timezone": "Asia/Seoul",
                                              "coverage_from": "2020-01-01",
                                              "coverage_until": "2035-12-31",
                                              "holidays": [
                                                "2026-11-30"
                                              ],
                                              "fictional": true,
                                              "reason": "가상 월요일 휴일"
                                            }
                                          },
                                          "label": "가상 내부 규칙"
                                        },
                                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                        "calculation_evidence_refs": [
                                          {
                                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                            "revision": 1
                                          }
                                        ],
                                        "reviewer": "legacy-qa",
                                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                        "change_reason": "합성 기존 산정 근거 보존"
                                      }
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "MISSING-RULE",
                                    "requirement_id": "REQ-SW-DUE-003",
                                    "input": {
                                      "rule": null
                                    },
                                    "expected": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "actual": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "MISSING-ANCHOR",
                                    "requirement_id": "REQ-SW-DUE-003",
                                    "input": {
                                      "awareness_at": null
                                    },
                                    "expected": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "actual": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  }
                                ],
                                "provenance": {
                                  "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                                  "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                                  "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                                  "executor": "server-contract-tests-v1",
                                  "watermark": "가상 제품 · 내부 검증 예시"
                                },
                                "executed_at": "2026-12-01T00:32:45.125860+00:00",
                                "executor_account": "qms-author",
                                "watermark": "가상 제품 · 내부 검증 예시"
                              },
                              "created_at": "2026-12-01T00:32:45.125860+00:00"
                            },
                            "unresolved": [],
                            "watermark": "가상 제품 · 내부 검증 예시"
                          }
                        },
                        "reason": "합성 이전 적용 이력",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      }
                    }
                  ],
                  "decisions": [
                    {
                      "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                      "request_key": "historical-qa",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "choice": "approve",
                        "reviewer": "qms-qa",
                        "decided_at": "2026-12-01T00:32:45.125860+00:00",
                        "reason": "합성 이전 스키마의 QA 기록",
                        "gate": {
                          "can_approve": true,
                          "blockers": [],
                          "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                          "setting": {
                            "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "active_change_id": null,
                            "epoch": 0
                          }
                        },
                        "change": {
                          "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "revision": 1,
                          "parent_id": null,
                          "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "effective_from": "2026-11-24",
                          "creator": "qms-author",
                          "snapshot": {
                            "request": {
                              "product_id": "IVD-HIV-DEMO",
                              "market": "KR",
                              "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "effective_from": "2026-11-24",
                              "feature": "reporting_initial_deadline",
                              "reason": "가상 기존 소프트웨어 검증 기록",
                              "requirement_ids": [
                                "REQ-SW-DUE-001",
                                "REQ-SW-DUE-002",
                                "REQ-SW-DUE-003"
                              ],
                              "preservation_case_ids": [
                                "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                              ],
                              "reviewer": "qms-author"
                            },
                            "requirements": [
                              {
                                "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                "identifier": "REQ-SW-DUE-001",
                                "version": 1,
                                "title": "신규 건 적용 시작일 경계",
                                "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                "identifier": "REQ-SW-DUE-002",
                                "version": 1,
                                "title": "기존 확정 기한 보존",
                                "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                "identifier": "REQ-SW-DUE-003",
                                "version": 1,
                                "title": "기산 정보 누락 시 미확정",
                                "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                "mandatory": true
                              }
                            ],
                            "preservation_cases": [
                              {
                                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "deadline_version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              }
                            ],
                            "configuration": {
                              "baseline": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "candidate": {
                                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "effective_from": "2026-11-24",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 2,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "effective_from": "2026-11-24"
                            },
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "created_at": "2026-12-01T00:32:45.125860+00:00"
                        },
                        "run": {
                          "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "request_key": "historical-source-run",
                          "request_hash": "synthetic-fixture",
                          "snapshot": {
                            "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                            "configuration": {
                              "baseline": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "candidate": {
                                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "effective_from": "2026-11-24",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 2,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "effective_from": "2026-11-24"
                            },
                            "requirements": [
                              {
                                "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                "identifier": "REQ-SW-DUE-001",
                                "version": 1,
                                "title": "신규 건 적용 시작일 경계",
                                "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                "identifier": "REQ-SW-DUE-002",
                                "version": 1,
                                "title": "기존 확정 기한 보존",
                                "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                "identifier": "REQ-SW-DUE-003",
                                "version": 1,
                                "title": "기산 정보 누락 시 미확정",
                                "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                "mandatory": true
                              }
                            ],
                            "results": [
                              {
                                "case_id": "CUTOVER-BEFORE",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-23T00:00:00+09:00",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "expected": {
                                  "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "due_at": "2026-11-24T10:00:00+09:00"
                                },
                                "actual": {
                                  "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "due_at": "2026-11-24T10:00:00+09:00"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "CUTOVER-ON",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-24T00:00:00+09:00",
                                  "awareness_at": "2026-11-24T10:00:00+09:00"
                                },
                                "expected": {
                                  "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "due_at": "2026-11-26T10:00:00+09:00"
                                },
                                "actual": {
                                  "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "due_at": "2026-11-26T10:00:00+09:00"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "WEEKEND-HOLIDAY",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-27T00:00:00+09:00",
                                  "awareness_at": "2026-11-27T10:00:00+09:00",
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  }
                                },
                                "expected": {
                                  "due_at": "2026-12-02T10:00:00+09:00",
                                  "status": "confirmed"
                                },
                                "actual": {
                                  "due_at": "2026-12-02T10:00:00+09:00",
                                  "status": "confirmed"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "PRESERVE-CONFIRMED",
                                "requirement_id": "REQ-SW-DUE-002",
                                "input": {
                                  "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                  "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                                },
                                "expected": {
                                  "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                  "version": 1,
                                  "snapshot": {
                                    "status": "confirmed",
                                    "label": "검토 승인 기준으로 산정",
                                    "missing": [],
                                    "basis_at": "2026-11-23T10:00:00+09:00",
                                    "basis_source": "awareness",
                                    "basis_overridden": false,
                                    "due_at": "2026-11-24T10:00:00+09:00",
                                    "due_at_utc": "2026-11-24T01:00:00+00:00",
                                    "time_inputs": {
                                      "received_on": "2026-11-23",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "rule": {
                                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    },
                                    "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                    "calculation_evidence_refs": [
                                      {
                                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                        "revision": 1
                                      }
                                    ],
                                    "reviewer": "legacy-qa",
                                    "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                    "change_reason": "합성 기존 산정 근거 보존"
                                  }
                                },
                                "actual": {
                                  "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                  "version": 1,
                                  "snapshot": {
                                    "status": "confirmed",
                                    "label": "검토 승인 기준으로 산정",
                                    "missing": [],
                                    "basis_at": "2026-11-23T10:00:00+09:00",
                                    "basis_source": "awareness",
                                    "basis_overridden": false,
                                    "due_at": "2026-11-24T10:00:00+09:00",
                                    "due_at_utc": "2026-11-24T01:00:00+00:00",
                                    "time_inputs": {
                                      "received_on": "2026-11-23",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "rule": {
                                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    },
                                    "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                    "calculation_evidence_refs": [
                                      {
                                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                        "revision": 1
                                      }
                                    ],
                                    "reviewer": "legacy-qa",
                                    "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                    "change_reason": "합성 기존 산정 근거 보존"
                                  }
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "MISSING-RULE",
                                "requirement_id": "REQ-SW-DUE-003",
                                "input": {
                                  "rule": null
                                },
                                "expected": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "actual": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "MISSING-ANCHOR",
                                "requirement_id": "REQ-SW-DUE-003",
                                "input": {
                                  "awareness_at": null
                                },
                                "expected": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "actual": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "passed": true,
                                "failure_reason": null
                              }
                            ],
                            "provenance": {
                              "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                              "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                              "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                              "executor": "server-contract-tests-v1",
                              "watermark": "가상 제품 · 내부 검증 예시"
                            },
                            "executed_at": "2026-12-01T00:32:45.125860+00:00",
                            "executor_account": "qms-author",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "created_at": "2026-12-01T00:32:45.125860+00:00"
                        },
                        "unresolved": [],
                        "watermark": "가상 제품 · 내부 검증 예시"
                      }
                    }
                  ],
                  "runs": [
                    {
                      "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "request_key": "historical-source-run",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "requirements": [
                          {
                            "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                            "identifier": "REQ-SW-DUE-001",
                            "version": 1,
                            "title": "신규 건 적용 시작일 경계",
                            "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                            "identifier": "REQ-SW-DUE-002",
                            "version": 1,
                            "title": "기존 확정 기한 보존",
                            "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                            "identifier": "REQ-SW-DUE-003",
                            "version": 1,
                            "title": "기산 정보 누락 시 미확정",
                            "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                            "mandatory": true
                          }
                        ],
                        "results": [
                          {
                            "case_id": "CUTOVER-BEFORE",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-23T00:00:00+09:00",
                              "awareness_at": "2026-11-23T10:00:00+09:00"
                            },
                            "expected": {
                              "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "due_at": "2026-11-24T10:00:00+09:00"
                            },
                            "actual": {
                              "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "due_at": "2026-11-24T10:00:00+09:00"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "CUTOVER-ON",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-24T00:00:00+09:00",
                              "awareness_at": "2026-11-24T10:00:00+09:00"
                            },
                            "expected": {
                              "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "due_at": "2026-11-26T10:00:00+09:00"
                            },
                            "actual": {
                              "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "due_at": "2026-11-26T10:00:00+09:00"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "WEEKEND-HOLIDAY",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-27T00:00:00+09:00",
                              "awareness_at": "2026-11-27T10:00:00+09:00",
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              }
                            },
                            "expected": {
                              "due_at": "2026-12-02T10:00:00+09:00",
                              "status": "confirmed"
                            },
                            "actual": {
                              "due_at": "2026-12-02T10:00:00+09:00",
                              "status": "confirmed"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "PRESERVE-CONFIRMED",
                            "requirement_id": "REQ-SW-DUE-002",
                            "input": {
                              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                            },
                            "expected": {
                              "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            },
                            "actual": {
                              "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "MISSING-RULE",
                            "requirement_id": "REQ-SW-DUE-003",
                            "input": {
                              "rule": null
                            },
                            "expected": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "actual": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "MISSING-ANCHOR",
                            "requirement_id": "REQ-SW-DUE-003",
                            "input": {
                              "awareness_at": null
                            },
                            "expected": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "actual": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "passed": true,
                            "failure_reason": null
                          }
                        ],
                        "provenance": {
                          "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                          "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                          "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                          "executor": "server-contract-tests-v1",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "executed_at": "2026-12-01T00:32:45.125860+00:00",
                        "executor_account": "qms-author",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    }
                  ]
                },
                "schema_version": "0025",
                "rows": [
                  {
                    "evidence_catalog": [],
                    "rule_catalog": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                    "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                    "market": "KR",
                    "deadline": {
                      "id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                      "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-24T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-26T10:00:00+09:00",
                        "due_at_utc": "2026-11-26T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-24",
                          "awareness_at": "2026-11-24T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "effective_from": "2026-11-24",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 2,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                      "source_snapshot": {
                        "id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-24",
                      "awareness_at": "2026-11-24T10:00:00+09:00",
                      "decision": "required",
                      "evidence_ids": [],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                        "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                      "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                      "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  },
                  {
                    "evidence_catalog": [
                      {
                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                        "product_id": "IVD-HIV-DEMO",
                        "evidence_key": "legacy-calc-proof",
                        "revision": 1,
                        "title": "가상 산정 증빙",
                        "summary": "가상 제품 · 내부 검증 예시",
                        "citation": "synthetic://calculation",
                        "previous_id": null
                      }
                    ],
                    "rule_catalog": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                    "market": "KR",
                    "deadline": {
                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                      "source_snapshot": {
                        "id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": "2026-11-23T10:00:00+09:00",
                      "decision": "required",
                      "evidence_ids": [
                        "29ad61cf-48dc-44ea-9155-01da5411226a"
                      ],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  },
                  {
                    "evidence_catalog": [
                      {
                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                        "product_id": "IVD-HIV-DEMO",
                        "evidence_key": "legacy-calc-proof",
                        "revision": 1,
                        "title": "가상 산정 증빙",
                        "summary": "가상 제품 · 내부 검증 예시",
                        "citation": "synthetic://calculation",
                        "previous_id": null
                      }
                    ],
                    "rule_catalog": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                    "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                    "market": "KR",
                    "deadline": {
                      "id": "b730202c-0091-4383-b9a4-506c0602117a",
                      "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "snapshot": {
                        "status": "unconfirmed",
                        "label": "기한 미확정",
                        "missing": [
                          "조직 인지 일시 누락"
                        ],
                        "basis_at": null,
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": null,
                        "due_at_utc": null,
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": null
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                      "source_snapshot": {
                        "id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": null,
                      "decision": "required",
                      "evidence_ids": [
                        "29ad61cf-48dc-44ea-9155-01da5411226a"
                      ],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                        "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                      "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                      "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  },
                  {
                    "evidence_catalog": [],
                    "rule_catalog": null,
                    "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                    "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                    "market": "KR",
                    "deadline": {
                      "id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                      "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": null,
                      "snapshot": {
                        "status": "confirmed",
                        "label": "기존 확정 값 · 규칙 자료 미확인",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": null,
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                      "source_snapshot": {
                        "id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": "2026-11-23T10:00:00+09:00",
                      "decision": "needs_review",
                      "evidence_ids": [],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                      "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                      "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": null,
                      "basis_revision_id": null,
                      "evidence_revisions": [],
                      "review_status": "review_needed",
                      "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  }
                ],
                "market_counts": {
                  "KR": 4
                },
                "case_ids": [
                  "1c577408-cd26-44c6-a5e2-0b9354a12019",
                  "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                  "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                  "5b489cac-379b-47fa-962b-a603d983e1f5"
                ],
                "case_count": 4,
                "deadline_count": 4,
                "confirmed_count": 3,
                "broken_references": [],
                "watermark": "가상 제품 · 데이터 전환 검증 예시"
              },
              "sql": {
                "classifications": [
                  {
                    "target_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                    "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                    "category": "보존",
                    "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
                  },
                  {
                    "target_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                    "category": "보존",
                    "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
                  },
                  {
                    "target_id": "b730202c-0091-4383-b9a4-506c0602117a",
                    "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                    "category": "보존",
                    "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
                  },
                  {
                    "target_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                    "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                    "category": "보존",
                    "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음"
                  }
                ],
                "mismatches": [],
                "counts": {
                  "보존": 4,
                  "예상된 변경": 0,
                  "확인 필요": 0,
                  "불일치": 0
                },
                "mismatch_count": 0
              },
              "schema_version": "0025",
              "elapsed_seconds": 0.2166619999334216,
              "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
            }
          },
          {
            "id": "1abf4ea9-3174-4113-be00-3119f715442d",
            "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
            "name": "qa_review",
            "status": "pending",
            "started_at": null,
            "ended_at": null,
            "snapshot": {
              "reason": "별도 QA 결정 대기"
            }
          },
          {
            "id": "74dd213d-3233-4d65-bf5d-f387d4187b6d",
            "attempt_id": "625872a5-cf09-4a52-8d13-567e4f32372b",
            "name": "sql_reconciliation",
            "status": "passed",
            "started_at": "2026-12-01T00:33:15.259709+00:00",
            "ended_at": "2026-12-01T00:33:15.585219+00:00",
            "snapshot": {
              "passed": true,
              "before": {
                "software_links": {
                  "settings": [
                    {
                      "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "epoch": 1
                    }
                  ],
                  "changes": [
                    {
                      "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "revision": 1,
                      "parent_id": null,
                      "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "effective_from": "2026-11-24",
                      "creator": "qms-author",
                      "snapshot": {
                        "request": {
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "effective_from": "2026-11-24",
                          "feature": "reporting_initial_deadline",
                          "reason": "가상 기존 소프트웨어 검증 기록",
                          "requirement_ids": [
                            "REQ-SW-DUE-001",
                            "REQ-SW-DUE-002",
                            "REQ-SW-DUE-003"
                          ],
                          "preservation_case_ids": [
                            "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                          ],
                          "reviewer": "qms-author"
                        },
                        "requirements": [
                          {
                            "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                            "identifier": "REQ-SW-DUE-001",
                            "version": 1,
                            "title": "신규 건 적용 시작일 경계",
                            "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                            "identifier": "REQ-SW-DUE-002",
                            "version": 1,
                            "title": "기존 확정 기한 보존",
                            "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                            "identifier": "REQ-SW-DUE-003",
                            "version": 1,
                            "title": "기산 정보 누락 시 미확정",
                            "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                            "mandatory": true
                          }
                        ],
                        "preservation_cases": [
                          {
                            "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                            "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "deadline_version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          }
                        ],
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    }
                  ],
                  "applications": [
                    {
                      "id": "7bb01ad2-bb91-405f-999e-8b5a0481d142",
                      "setting_id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "decision_id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                      "request_key": "historical-applied",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "reviewer": "qms-qa",
                        "applied_at": "2026-12-01T00:32:45.125860+00:00",
                        "decision": {
                          "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                          "request_key": "historical-qa",
                          "request_hash": "synthetic-fixture",
                          "snapshot": {
                            "choice": "approve",
                            "reviewer": "qms-qa",
                            "decided_at": "2026-12-01T00:32:45.125860+00:00",
                            "reason": "합성 이전 스키마의 QA 기록",
                            "gate": {
                              "can_approve": true,
                              "blockers": [],
                              "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                              "setting": {
                                "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                                "product_id": "IVD-HIV-DEMO",
                                "market": "KR",
                                "active_change_id": null,
                                "epoch": 0
                              }
                            },
                            "change": {
                              "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "product_id": "IVD-HIV-DEMO",
                              "market": "KR",
                              "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "revision": 1,
                              "parent_id": null,
                              "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "effective_from": "2026-11-24",
                              "creator": "qms-author",
                              "snapshot": {
                                "request": {
                                  "product_id": "IVD-HIV-DEMO",
                                  "market": "KR",
                                  "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "effective_from": "2026-11-24",
                                  "feature": "reporting_initial_deadline",
                                  "reason": "가상 기존 소프트웨어 검증 기록",
                                  "requirement_ids": [
                                    "REQ-SW-DUE-001",
                                    "REQ-SW-DUE-002",
                                    "REQ-SW-DUE-003"
                                  ],
                                  "preservation_case_ids": [
                                    "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                                  ],
                                  "reviewer": "qms-author"
                                },
                                "requirements": [
                                  {
                                    "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                    "identifier": "REQ-SW-DUE-001",
                                    "version": 1,
                                    "title": "신규 건 적용 시작일 경계",
                                    "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                    "identifier": "REQ-SW-DUE-002",
                                    "version": 1,
                                    "title": "기존 확정 기한 보존",
                                    "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                    "identifier": "REQ-SW-DUE-003",
                                    "version": 1,
                                    "title": "기산 정보 누락 시 미확정",
                                    "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                    "mandatory": true
                                  }
                                ],
                                "preservation_cases": [
                                  {
                                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                    "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                    "deadline_version": 1,
                                    "snapshot": {
                                      "status": "confirmed",
                                      "label": "검토 승인 기준으로 산정",
                                      "missing": [],
                                      "basis_at": "2026-11-23T10:00:00+09:00",
                                      "basis_source": "awareness",
                                      "basis_overridden": false,
                                      "due_at": "2026-11-24T10:00:00+09:00",
                                      "due_at_utc": "2026-11-24T01:00:00+00:00",
                                      "time_inputs": {
                                        "received_on": "2026-11-23",
                                        "awareness_at": "2026-11-23T10:00:00+09:00"
                                      },
                                      "rule": {
                                        "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                        "definition": {
                                          "code": "MIGRATION-RULE",
                                          "version": 1,
                                          "market": "KR",
                                          "effective_from": "2020-01-01",
                                          "effective_until": "2035-12-31",
                                          "anchor": "awareness",
                                          "period_days": 1,
                                          "day_kind": "business",
                                          "timezone": "Asia/Seoul",
                                          "fictional": true,
                                          "reviewer": "legacy-qa",
                                          "approval_reason": "가상 내부 규칙"
                                        },
                                        "basis": {
                                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                          "definition": {
                                            "code": "MIGRATION-BASIS",
                                            "version": 1,
                                            "market": "KR",
                                            "fictional": true,
                                            "source_id": "KR-MFDS",
                                            "clause_or_page": "가상 내부 검증 §1",
                                            "application_reason": "가상 제품 · 내부 검증 예시",
                                            "reviewer": "legacy-qa"
                                          },
                                          "label": "가상 내부 근거"
                                        },
                                        "calendar": {
                                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                          "definition": {
                                            "code": "MIGRATION-HOLIDAY",
                                            "version": 1,
                                            "market": "KR",
                                            "timezone": "Asia/Seoul",
                                            "coverage_from": "2020-01-01",
                                            "coverage_until": "2035-12-31",
                                            "holidays": [
                                              "2026-11-30"
                                            ],
                                            "fictional": true,
                                            "reason": "가상 월요일 휴일"
                                          }
                                        },
                                        "label": "가상 내부 규칙"
                                      },
                                      "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                      "calculation_evidence_refs": [
                                        {
                                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                          "revision": 1
                                        }
                                      ],
                                      "reviewer": "legacy-qa",
                                      "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                      "change_reason": "합성 기존 산정 근거 보존"
                                    }
                                  }
                                ],
                                "configuration": {
                                  "baseline": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "candidate": {
                                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 2,
                                        "market": "KR",
                                        "effective_from": "2026-11-24",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 2,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "effective_from": "2026-11-24"
                                },
                                "watermark": "가상 제품 · 내부 검증 예시"
                              },
                              "created_at": "2026-12-01T00:32:45.125860+00:00"
                            },
                            "run": {
                              "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                              "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "request_key": "historical-source-run",
                              "request_hash": "synthetic-fixture",
                              "snapshot": {
                                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                                "configuration": {
                                  "baseline": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "candidate": {
                                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 2,
                                        "market": "KR",
                                        "effective_from": "2026-11-24",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 2,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "effective_from": "2026-11-24"
                                },
                                "requirements": [
                                  {
                                    "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                    "identifier": "REQ-SW-DUE-001",
                                    "version": 1,
                                    "title": "신규 건 적용 시작일 경계",
                                    "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                    "identifier": "REQ-SW-DUE-002",
                                    "version": 1,
                                    "title": "기존 확정 기한 보존",
                                    "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                    "identifier": "REQ-SW-DUE-003",
                                    "version": 1,
                                    "title": "기산 정보 누락 시 미확정",
                                    "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                    "mandatory": true
                                  }
                                ],
                                "results": [
                                  {
                                    "case_id": "CUTOVER-BEFORE",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-23T00:00:00+09:00",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "expected": {
                                      "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "due_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "actual": {
                                      "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "due_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "CUTOVER-ON",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-24T00:00:00+09:00",
                                      "awareness_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "expected": {
                                      "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                      "due_at": "2026-11-26T10:00:00+09:00"
                                    },
                                    "actual": {
                                      "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                      "due_at": "2026-11-26T10:00:00+09:00"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "WEEKEND-HOLIDAY",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-27T00:00:00+09:00",
                                      "awareness_at": "2026-11-27T10:00:00+09:00",
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      }
                                    },
                                    "expected": {
                                      "due_at": "2026-12-02T10:00:00+09:00",
                                      "status": "confirmed"
                                    },
                                    "actual": {
                                      "due_at": "2026-12-02T10:00:00+09:00",
                                      "status": "confirmed"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "PRESERVE-CONFIRMED",
                                    "requirement_id": "REQ-SW-DUE-002",
                                    "input": {
                                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                                    },
                                    "expected": {
                                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                      "version": 1,
                                      "snapshot": {
                                        "status": "confirmed",
                                        "label": "검토 승인 기준으로 산정",
                                        "missing": [],
                                        "basis_at": "2026-11-23T10:00:00+09:00",
                                        "basis_source": "awareness",
                                        "basis_overridden": false,
                                        "due_at": "2026-11-24T10:00:00+09:00",
                                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                                        "time_inputs": {
                                          "received_on": "2026-11-23",
                                          "awareness_at": "2026-11-23T10:00:00+09:00"
                                        },
                                        "rule": {
                                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                          "definition": {
                                            "code": "MIGRATION-RULE",
                                            "version": 1,
                                            "market": "KR",
                                            "effective_from": "2020-01-01",
                                            "effective_until": "2035-12-31",
                                            "anchor": "awareness",
                                            "period_days": 1,
                                            "day_kind": "business",
                                            "timezone": "Asia/Seoul",
                                            "fictional": true,
                                            "reviewer": "legacy-qa",
                                            "approval_reason": "가상 내부 규칙"
                                          },
                                          "basis": {
                                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                            "definition": {
                                              "code": "MIGRATION-BASIS",
                                              "version": 1,
                                              "market": "KR",
                                              "fictional": true,
                                              "source_id": "KR-MFDS",
                                              "clause_or_page": "가상 내부 검증 §1",
                                              "application_reason": "가상 제품 · 내부 검증 예시",
                                              "reviewer": "legacy-qa"
                                            },
                                            "label": "가상 내부 근거"
                                          },
                                          "calendar": {
                                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                            "definition": {
                                              "code": "MIGRATION-HOLIDAY",
                                              "version": 1,
                                              "market": "KR",
                                              "timezone": "Asia/Seoul",
                                              "coverage_from": "2020-01-01",
                                              "coverage_until": "2035-12-31",
                                              "holidays": [
                                                "2026-11-30"
                                              ],
                                              "fictional": true,
                                              "reason": "가상 월요일 휴일"
                                            }
                                          },
                                          "label": "가상 내부 규칙"
                                        },
                                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                        "calculation_evidence_refs": [
                                          {
                                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                            "revision": 1
                                          }
                                        ],
                                        "reviewer": "legacy-qa",
                                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                        "change_reason": "합성 기존 산정 근거 보존"
                                      }
                                    },
                                    "actual": {
                                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                      "version": 1,
                                      "snapshot": {
                                        "status": "confirmed",
                                        "label": "검토 승인 기준으로 산정",
                                        "missing": [],
                                        "basis_at": "2026-11-23T10:00:00+09:00",
                                        "basis_source": "awareness",
                                        "basis_overridden": false,
                                        "due_at": "2026-11-24T10:00:00+09:00",
                                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                                        "time_inputs": {
                                          "received_on": "2026-11-23",
                                          "awareness_at": "2026-11-23T10:00:00+09:00"
                                        },
                                        "rule": {
                                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                          "definition": {
                                            "code": "MIGRATION-RULE",
                                            "version": 1,
                                            "market": "KR",
                                            "effective_from": "2020-01-01",
                                            "effective_until": "2035-12-31",
                                            "anchor": "awareness",
                                            "period_days": 1,
                                            "day_kind": "business",
                                            "timezone": "Asia/Seoul",
                                            "fictional": true,
                                            "reviewer": "legacy-qa",
                                            "approval_reason": "가상 내부 규칙"
                                          },
                                          "basis": {
                                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                            "definition": {
                                              "code": "MIGRATION-BASIS",
                                              "version": 1,
                                              "market": "KR",
                                              "fictional": true,
                                              "source_id": "KR-MFDS",
                                              "clause_or_page": "가상 내부 검증 §1",
                                              "application_reason": "가상 제품 · 내부 검증 예시",
                                              "reviewer": "legacy-qa"
                                            },
                                            "label": "가상 내부 근거"
                                          },
                                          "calendar": {
                                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                            "definition": {
                                              "code": "MIGRATION-HOLIDAY",
                                              "version": 1,
                                              "market": "KR",
                                              "timezone": "Asia/Seoul",
                                              "coverage_from": "2020-01-01",
                                              "coverage_until": "2035-12-31",
                                              "holidays": [
                                                "2026-11-30"
                                              ],
                                              "fictional": true,
                                              "reason": "가상 월요일 휴일"
                                            }
                                          },
                                          "label": "가상 내부 규칙"
                                        },
                                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                        "calculation_evidence_refs": [
                                          {
                                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                            "revision": 1
                                          }
                                        ],
                                        "reviewer": "legacy-qa",
                                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                        "change_reason": "합성 기존 산정 근거 보존"
                                      }
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "MISSING-RULE",
                                    "requirement_id": "REQ-SW-DUE-003",
                                    "input": {
                                      "rule": null
                                    },
                                    "expected": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "actual": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "MISSING-ANCHOR",
                                    "requirement_id": "REQ-SW-DUE-003",
                                    "input": {
                                      "awareness_at": null
                                    },
                                    "expected": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "actual": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  }
                                ],
                                "provenance": {
                                  "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                                  "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                                  "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                                  "executor": "server-contract-tests-v1",
                                  "watermark": "가상 제품 · 내부 검증 예시"
                                },
                                "executed_at": "2026-12-01T00:32:45.125860+00:00",
                                "executor_account": "qms-author",
                                "watermark": "가상 제품 · 내부 검증 예시"
                              },
                              "created_at": "2026-12-01T00:32:45.125860+00:00"
                            },
                            "unresolved": [],
                            "watermark": "가상 제품 · 내부 검증 예시"
                          }
                        },
                        "reason": "합성 이전 적용 이력",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      }
                    }
                  ],
                  "decisions": [
                    {
                      "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                      "request_key": "historical-qa",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "choice": "approve",
                        "reviewer": "qms-qa",
                        "decided_at": "2026-12-01T00:32:45.125860+00:00",
                        "reason": "합성 이전 스키마의 QA 기록",
                        "gate": {
                          "can_approve": true,
                          "blockers": [],
                          "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                          "setting": {
                            "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "active_change_id": null,
                            "epoch": 0
                          }
                        },
                        "change": {
                          "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "revision": 1,
                          "parent_id": null,
                          "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "effective_from": "2026-11-24",
                          "creator": "qms-author",
                          "snapshot": {
                            "request": {
                              "product_id": "IVD-HIV-DEMO",
                              "market": "KR",
                              "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "effective_from": "2026-11-24",
                              "feature": "reporting_initial_deadline",
                              "reason": "가상 기존 소프트웨어 검증 기록",
                              "requirement_ids": [
                                "REQ-SW-DUE-001",
                                "REQ-SW-DUE-002",
                                "REQ-SW-DUE-003"
                              ],
                              "preservation_case_ids": [
                                "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                              ],
                              "reviewer": "qms-author"
                            },
                            "requirements": [
                              {
                                "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                "identifier": "REQ-SW-DUE-001",
                                "version": 1,
                                "title": "신규 건 적용 시작일 경계",
                                "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                "identifier": "REQ-SW-DUE-002",
                                "version": 1,
                                "title": "기존 확정 기한 보존",
                                "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                "identifier": "REQ-SW-DUE-003",
                                "version": 1,
                                "title": "기산 정보 누락 시 미확정",
                                "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                "mandatory": true
                              }
                            ],
                            "preservation_cases": [
                              {
                                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "deadline_version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              }
                            ],
                            "configuration": {
                              "baseline": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "candidate": {
                                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "effective_from": "2026-11-24",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 2,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "effective_from": "2026-11-24"
                            },
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "created_at": "2026-12-01T00:32:45.125860+00:00"
                        },
                        "run": {
                          "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "request_key": "historical-source-run",
                          "request_hash": "synthetic-fixture",
                          "snapshot": {
                            "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                            "configuration": {
                              "baseline": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "candidate": {
                                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "effective_from": "2026-11-24",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 2,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "effective_from": "2026-11-24"
                            },
                            "requirements": [
                              {
                                "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                "identifier": "REQ-SW-DUE-001",
                                "version": 1,
                                "title": "신규 건 적용 시작일 경계",
                                "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                "identifier": "REQ-SW-DUE-002",
                                "version": 1,
                                "title": "기존 확정 기한 보존",
                                "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                "identifier": "REQ-SW-DUE-003",
                                "version": 1,
                                "title": "기산 정보 누락 시 미확정",
                                "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                "mandatory": true
                              }
                            ],
                            "results": [
                              {
                                "case_id": "CUTOVER-BEFORE",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-23T00:00:00+09:00",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "expected": {
                                  "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "due_at": "2026-11-24T10:00:00+09:00"
                                },
                                "actual": {
                                  "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "due_at": "2026-11-24T10:00:00+09:00"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "CUTOVER-ON",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-24T00:00:00+09:00",
                                  "awareness_at": "2026-11-24T10:00:00+09:00"
                                },
                                "expected": {
                                  "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "due_at": "2026-11-26T10:00:00+09:00"
                                },
                                "actual": {
                                  "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "due_at": "2026-11-26T10:00:00+09:00"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "WEEKEND-HOLIDAY",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-27T00:00:00+09:00",
                                  "awareness_at": "2026-11-27T10:00:00+09:00",
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  }
                                },
                                "expected": {
                                  "due_at": "2026-12-02T10:00:00+09:00",
                                  "status": "confirmed"
                                },
                                "actual": {
                                  "due_at": "2026-12-02T10:00:00+09:00",
                                  "status": "confirmed"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "PRESERVE-CONFIRMED",
                                "requirement_id": "REQ-SW-DUE-002",
                                "input": {
                                  "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                  "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                                },
                                "expected": {
                                  "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                  "version": 1,
                                  "snapshot": {
                                    "status": "confirmed",
                                    "label": "검토 승인 기준으로 산정",
                                    "missing": [],
                                    "basis_at": "2026-11-23T10:00:00+09:00",
                                    "basis_source": "awareness",
                                    "basis_overridden": false,
                                    "due_at": "2026-11-24T10:00:00+09:00",
                                    "due_at_utc": "2026-11-24T01:00:00+00:00",
                                    "time_inputs": {
                                      "received_on": "2026-11-23",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "rule": {
                                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    },
                                    "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                    "calculation_evidence_refs": [
                                      {
                                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                        "revision": 1
                                      }
                                    ],
                                    "reviewer": "legacy-qa",
                                    "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                    "change_reason": "합성 기존 산정 근거 보존"
                                  }
                                },
                                "actual": {
                                  "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                  "version": 1,
                                  "snapshot": {
                                    "status": "confirmed",
                                    "label": "검토 승인 기준으로 산정",
                                    "missing": [],
                                    "basis_at": "2026-11-23T10:00:00+09:00",
                                    "basis_source": "awareness",
                                    "basis_overridden": false,
                                    "due_at": "2026-11-24T10:00:00+09:00",
                                    "due_at_utc": "2026-11-24T01:00:00+00:00",
                                    "time_inputs": {
                                      "received_on": "2026-11-23",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "rule": {
                                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    },
                                    "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                    "calculation_evidence_refs": [
                                      {
                                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                        "revision": 1
                                      }
                                    ],
                                    "reviewer": "legacy-qa",
                                    "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                    "change_reason": "합성 기존 산정 근거 보존"
                                  }
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "MISSING-RULE",
                                "requirement_id": "REQ-SW-DUE-003",
                                "input": {
                                  "rule": null
                                },
                                "expected": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "actual": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "MISSING-ANCHOR",
                                "requirement_id": "REQ-SW-DUE-003",
                                "input": {
                                  "awareness_at": null
                                },
                                "expected": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "actual": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "passed": true,
                                "failure_reason": null
                              }
                            ],
                            "provenance": {
                              "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                              "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                              "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                              "executor": "server-contract-tests-v1",
                              "watermark": "가상 제품 · 내부 검증 예시"
                            },
                            "executed_at": "2026-12-01T00:32:45.125860+00:00",
                            "executor_account": "qms-author",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "created_at": "2026-12-01T00:32:45.125860+00:00"
                        },
                        "unresolved": [],
                        "watermark": "가상 제품 · 내부 검증 예시"
                      }
                    }
                  ],
                  "runs": [
                    {
                      "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "request_key": "historical-source-run",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "requirements": [
                          {
                            "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                            "identifier": "REQ-SW-DUE-001",
                            "version": 1,
                            "title": "신규 건 적용 시작일 경계",
                            "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                            "identifier": "REQ-SW-DUE-002",
                            "version": 1,
                            "title": "기존 확정 기한 보존",
                            "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                            "identifier": "REQ-SW-DUE-003",
                            "version": 1,
                            "title": "기산 정보 누락 시 미확정",
                            "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                            "mandatory": true
                          }
                        ],
                        "results": [
                          {
                            "case_id": "CUTOVER-BEFORE",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-23T00:00:00+09:00",
                              "awareness_at": "2026-11-23T10:00:00+09:00"
                            },
                            "expected": {
                              "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "due_at": "2026-11-24T10:00:00+09:00"
                            },
                            "actual": {
                              "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "due_at": "2026-11-24T10:00:00+09:00"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "CUTOVER-ON",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-24T00:00:00+09:00",
                              "awareness_at": "2026-11-24T10:00:00+09:00"
                            },
                            "expected": {
                              "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "due_at": "2026-11-26T10:00:00+09:00"
                            },
                            "actual": {
                              "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "due_at": "2026-11-26T10:00:00+09:00"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "WEEKEND-HOLIDAY",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-27T00:00:00+09:00",
                              "awareness_at": "2026-11-27T10:00:00+09:00",
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              }
                            },
                            "expected": {
                              "due_at": "2026-12-02T10:00:00+09:00",
                              "status": "confirmed"
                            },
                            "actual": {
                              "due_at": "2026-12-02T10:00:00+09:00",
                              "status": "confirmed"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "PRESERVE-CONFIRMED",
                            "requirement_id": "REQ-SW-DUE-002",
                            "input": {
                              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                            },
                            "expected": {
                              "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            },
                            "actual": {
                              "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "MISSING-RULE",
                            "requirement_id": "REQ-SW-DUE-003",
                            "input": {
                              "rule": null
                            },
                            "expected": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "actual": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "MISSING-ANCHOR",
                            "requirement_id": "REQ-SW-DUE-003",
                            "input": {
                              "awareness_at": null
                            },
                            "expected": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "actual": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "passed": true,
                            "failure_reason": null
                          }
                        ],
                        "provenance": {
                          "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                          "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                          "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                          "executor": "server-contract-tests-v1",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "executed_at": "2026-12-01T00:32:45.125860+00:00",
                        "executor_account": "qms-author",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    }
                  ]
                },
                "schema_version": "0025",
                "rows": [
                  {
                    "evidence_catalog": [],
                    "rule_catalog": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                    "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                    "market": "KR",
                    "deadline": {
                      "id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                      "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-24T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-26T10:00:00+09:00",
                        "due_at_utc": "2026-11-26T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-24",
                          "awareness_at": "2026-11-24T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "effective_from": "2026-11-24",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 2,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                      "source_snapshot": {
                        "id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-24",
                      "awareness_at": "2026-11-24T10:00:00+09:00",
                      "decision": "required",
                      "evidence_ids": [],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                        "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                      "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                      "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  },
                  {
                    "evidence_catalog": [
                      {
                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                        "product_id": "IVD-HIV-DEMO",
                        "evidence_key": "legacy-calc-proof",
                        "revision": 1,
                        "title": "가상 산정 증빙",
                        "summary": "가상 제품 · 내부 검증 예시",
                        "citation": "synthetic://calculation",
                        "previous_id": null
                      }
                    ],
                    "rule_catalog": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                    "market": "KR",
                    "deadline": {
                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                      "source_snapshot": {
                        "id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": "2026-11-23T10:00:00+09:00",
                      "decision": "required",
                      "evidence_ids": [
                        "29ad61cf-48dc-44ea-9155-01da5411226a"
                      ],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  },
                  {
                    "evidence_catalog": [
                      {
                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                        "product_id": "IVD-HIV-DEMO",
                        "evidence_key": "legacy-calc-proof",
                        "revision": 1,
                        "title": "가상 산정 증빙",
                        "summary": "가상 제품 · 내부 검증 예시",
                        "citation": "synthetic://calculation",
                        "previous_id": null
                      }
                    ],
                    "rule_catalog": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                    "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                    "market": "KR",
                    "deadline": {
                      "id": "b730202c-0091-4383-b9a4-506c0602117a",
                      "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "snapshot": {
                        "status": "unconfirmed",
                        "label": "기한 미확정",
                        "missing": [
                          "조직 인지 일시 누락"
                        ],
                        "basis_at": null,
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": null,
                        "due_at_utc": null,
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": null
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                      "source_snapshot": {
                        "id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": null,
                      "decision": "required",
                      "evidence_ids": [
                        "29ad61cf-48dc-44ea-9155-01da5411226a"
                      ],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                        "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                      "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                      "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  },
                  {
                    "evidence_catalog": [],
                    "rule_catalog": null,
                    "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                    "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                    "market": "KR",
                    "deadline": {
                      "id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                      "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": null,
                      "snapshot": {
                        "status": "confirmed",
                        "label": "기존 확정 값 · 규칙 자료 미확인",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": null,
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                      "source_snapshot": {
                        "id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": "2026-11-23T10:00:00+09:00",
                      "decision": "needs_review",
                      "evidence_ids": [],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                      "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                      "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": null,
                      "basis_revision_id": null,
                      "evidence_revisions": [],
                      "review_status": "review_needed",
                      "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                      "source_revision": "0026"
                    },
                    "provenance": null
                  }
                ],
                "market_counts": {
                  "KR": 4
                },
                "case_ids": [
                  "1c577408-cd26-44c6-a5e2-0b9354a12019",
                  "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                  "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                  "5b489cac-379b-47fa-962b-a603d983e1f5"
                ],
                "case_count": 4,
                "deadline_count": 4,
                "confirmed_count": 3,
                "broken_references": [],
                "watermark": "가상 제품 · 데이터 전환 검증 예시"
              },
              "after": {
                "software_links": {
                  "settings": [
                    {
                      "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "epoch": 1
                    }
                  ],
                  "changes": [
                    {
                      "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "revision": 1,
                      "parent_id": null,
                      "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "effective_from": "2026-11-24",
                      "creator": "qms-author",
                      "snapshot": {
                        "request": {
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "effective_from": "2026-11-24",
                          "feature": "reporting_initial_deadline",
                          "reason": "가상 기존 소프트웨어 검증 기록",
                          "requirement_ids": [
                            "REQ-SW-DUE-001",
                            "REQ-SW-DUE-002",
                            "REQ-SW-DUE-003"
                          ],
                          "preservation_case_ids": [
                            "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                          ],
                          "reviewer": "qms-author"
                        },
                        "requirements": [
                          {
                            "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                            "identifier": "REQ-SW-DUE-001",
                            "version": 1,
                            "title": "신규 건 적용 시작일 경계",
                            "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                            "identifier": "REQ-SW-DUE-002",
                            "version": 1,
                            "title": "기존 확정 기한 보존",
                            "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                            "identifier": "REQ-SW-DUE-003",
                            "version": 1,
                            "title": "기산 정보 누락 시 미확정",
                            "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                            "mandatory": true
                          }
                        ],
                        "preservation_cases": [
                          {
                            "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                            "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                            "deadline_version": 1,
                            "snapshot": {
                              "status": "confirmed",
                              "label": "검토 승인 기준으로 산정",
                              "missing": [],
                              "basis_at": "2026-11-23T10:00:00+09:00",
                              "basis_source": "awareness",
                              "basis_overridden": false,
                              "due_at": "2026-11-24T10:00:00+09:00",
                              "due_at_utc": "2026-11-24T01:00:00+00:00",
                              "time_inputs": {
                                "received_on": "2026-11-23",
                                "awareness_at": "2026-11-23T10:00:00+09:00"
                              },
                              "rule": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "definition": {
                                  "code": "MIGRATION-RULE",
                                  "version": 1,
                                  "market": "KR",
                                  "effective_from": "2020-01-01",
                                  "effective_until": "2035-12-31",
                                  "anchor": "awareness",
                                  "period_days": 1,
                                  "day_kind": "business",
                                  "timezone": "Asia/Seoul",
                                  "fictional": true,
                                  "reviewer": "legacy-qa",
                                  "approval_reason": "가상 내부 규칙"
                                },
                                "basis": {
                                  "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                  "definition": {
                                    "code": "MIGRATION-BASIS",
                                    "version": 1,
                                    "market": "KR",
                                    "fictional": true,
                                    "source_id": "KR-MFDS",
                                    "clause_or_page": "가상 내부 검증 §1",
                                    "application_reason": "가상 제품 · 내부 검증 예시",
                                    "reviewer": "legacy-qa"
                                  },
                                  "label": "가상 내부 근거"
                                },
                                "calendar": {
                                  "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                  "definition": {
                                    "code": "MIGRATION-HOLIDAY",
                                    "version": 1,
                                    "market": "KR",
                                    "timezone": "Asia/Seoul",
                                    "coverage_from": "2020-01-01",
                                    "coverage_until": "2035-12-31",
                                    "holidays": [
                                      "2026-11-30"
                                    ],
                                    "fictional": true,
                                    "reason": "가상 월요일 휴일"
                                  }
                                },
                                "label": "가상 내부 규칙"
                              },
                              "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                              "calculation_evidence_refs": [
                                {
                                  "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-12-01T00:32:45.125860+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          }
                        ],
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    }
                  ],
                  "applications": [
                    {
                      "id": "7bb01ad2-bb91-405f-999e-8b5a0481d142",
                      "setting_id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "decision_id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                      "request_key": "historical-applied",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "reviewer": "qms-qa",
                        "applied_at": "2026-12-01T00:32:45.125860+00:00",
                        "decision": {
                          "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                          "request_key": "historical-qa",
                          "request_hash": "synthetic-fixture",
                          "snapshot": {
                            "choice": "approve",
                            "reviewer": "qms-qa",
                            "decided_at": "2026-12-01T00:32:45.125860+00:00",
                            "reason": "합성 이전 스키마의 QA 기록",
                            "gate": {
                              "can_approve": true,
                              "blockers": [],
                              "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                              "setting": {
                                "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                                "product_id": "IVD-HIV-DEMO",
                                "market": "KR",
                                "active_change_id": null,
                                "epoch": 0
                              }
                            },
                            "change": {
                              "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "product_id": "IVD-HIV-DEMO",
                              "market": "KR",
                              "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "revision": 1,
                              "parent_id": null,
                              "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "effective_from": "2026-11-24",
                              "creator": "qms-author",
                              "snapshot": {
                                "request": {
                                  "product_id": "IVD-HIV-DEMO",
                                  "market": "KR",
                                  "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "effective_from": "2026-11-24",
                                  "feature": "reporting_initial_deadline",
                                  "reason": "가상 기존 소프트웨어 검증 기록",
                                  "requirement_ids": [
                                    "REQ-SW-DUE-001",
                                    "REQ-SW-DUE-002",
                                    "REQ-SW-DUE-003"
                                  ],
                                  "preservation_case_ids": [
                                    "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                                  ],
                                  "reviewer": "qms-author"
                                },
                                "requirements": [
                                  {
                                    "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                    "identifier": "REQ-SW-DUE-001",
                                    "version": 1,
                                    "title": "신규 건 적용 시작일 경계",
                                    "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                    "identifier": "REQ-SW-DUE-002",
                                    "version": 1,
                                    "title": "기존 확정 기한 보존",
                                    "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                    "identifier": "REQ-SW-DUE-003",
                                    "version": 1,
                                    "title": "기산 정보 누락 시 미확정",
                                    "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                    "mandatory": true
                                  }
                                ],
                                "preservation_cases": [
                                  {
                                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                    "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                    "deadline_version": 1,
                                    "snapshot": {
                                      "status": "confirmed",
                                      "label": "검토 승인 기준으로 산정",
                                      "missing": [],
                                      "basis_at": "2026-11-23T10:00:00+09:00",
                                      "basis_source": "awareness",
                                      "basis_overridden": false,
                                      "due_at": "2026-11-24T10:00:00+09:00",
                                      "due_at_utc": "2026-11-24T01:00:00+00:00",
                                      "time_inputs": {
                                        "received_on": "2026-11-23",
                                        "awareness_at": "2026-11-23T10:00:00+09:00"
                                      },
                                      "rule": {
                                        "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                        "definition": {
                                          "code": "MIGRATION-RULE",
                                          "version": 1,
                                          "market": "KR",
                                          "effective_from": "2020-01-01",
                                          "effective_until": "2035-12-31",
                                          "anchor": "awareness",
                                          "period_days": 1,
                                          "day_kind": "business",
                                          "timezone": "Asia/Seoul",
                                          "fictional": true,
                                          "reviewer": "legacy-qa",
                                          "approval_reason": "가상 내부 규칙"
                                        },
                                        "basis": {
                                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                          "definition": {
                                            "code": "MIGRATION-BASIS",
                                            "version": 1,
                                            "market": "KR",
                                            "fictional": true,
                                            "source_id": "KR-MFDS",
                                            "clause_or_page": "가상 내부 검증 §1",
                                            "application_reason": "가상 제품 · 내부 검증 예시",
                                            "reviewer": "legacy-qa"
                                          },
                                          "label": "가상 내부 근거"
                                        },
                                        "calendar": {
                                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                          "definition": {
                                            "code": "MIGRATION-HOLIDAY",
                                            "version": 1,
                                            "market": "KR",
                                            "timezone": "Asia/Seoul",
                                            "coverage_from": "2020-01-01",
                                            "coverage_until": "2035-12-31",
                                            "holidays": [
                                              "2026-11-30"
                                            ],
                                            "fictional": true,
                                            "reason": "가상 월요일 휴일"
                                          }
                                        },
                                        "label": "가상 내부 규칙"
                                      },
                                      "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                      "calculation_evidence_refs": [
                                        {
                                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                          "revision": 1
                                        }
                                      ],
                                      "reviewer": "legacy-qa",
                                      "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                      "change_reason": "합성 기존 산정 근거 보존"
                                    }
                                  }
                                ],
                                "configuration": {
                                  "baseline": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "candidate": {
                                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 2,
                                        "market": "KR",
                                        "effective_from": "2026-11-24",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 2,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "effective_from": "2026-11-24"
                                },
                                "watermark": "가상 제품 · 내부 검증 예시"
                              },
                              "created_at": "2026-12-01T00:32:45.125860+00:00"
                            },
                            "run": {
                              "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                              "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                              "request_key": "historical-source-run",
                              "request_hash": "synthetic-fixture",
                              "snapshot": {
                                "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                                "configuration": {
                                  "baseline": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "candidate": {
                                    "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "snapshot": {
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 2,
                                        "market": "KR",
                                        "effective_from": "2026-11-24",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 2,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    }
                                  },
                                  "effective_from": "2026-11-24"
                                },
                                "requirements": [
                                  {
                                    "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                    "identifier": "REQ-SW-DUE-001",
                                    "version": 1,
                                    "title": "신규 건 적용 시작일 경계",
                                    "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                    "identifier": "REQ-SW-DUE-002",
                                    "version": 1,
                                    "title": "기존 확정 기한 보존",
                                    "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                    "mandatory": true
                                  },
                                  {
                                    "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                    "identifier": "REQ-SW-DUE-003",
                                    "version": 1,
                                    "title": "기산 정보 누락 시 미확정",
                                    "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                    "mandatory": true
                                  }
                                ],
                                "results": [
                                  {
                                    "case_id": "CUTOVER-BEFORE",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-23T00:00:00+09:00",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "expected": {
                                      "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "due_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "actual": {
                                      "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "due_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "CUTOVER-ON",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-24T00:00:00+09:00",
                                      "awareness_at": "2026-11-24T10:00:00+09:00"
                                    },
                                    "expected": {
                                      "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                      "due_at": "2026-11-26T10:00:00+09:00"
                                    },
                                    "actual": {
                                      "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                      "due_at": "2026-11-26T10:00:00+09:00"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "WEEKEND-HOLIDAY",
                                    "requirement_id": "REQ-SW-DUE-001",
                                    "input": {
                                      "created_at": "2026-11-27T00:00:00+09:00",
                                      "awareness_at": "2026-11-27T10:00:00+09:00",
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      }
                                    },
                                    "expected": {
                                      "due_at": "2026-12-02T10:00:00+09:00",
                                      "status": "confirmed"
                                    },
                                    "actual": {
                                      "due_at": "2026-12-02T10:00:00+09:00",
                                      "status": "confirmed"
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "PRESERVE-CONFIRMED",
                                    "requirement_id": "REQ-SW-DUE-002",
                                    "input": {
                                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                                    },
                                    "expected": {
                                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                      "version": 1,
                                      "snapshot": {
                                        "status": "confirmed",
                                        "label": "검토 승인 기준으로 산정",
                                        "missing": [],
                                        "basis_at": "2026-11-23T10:00:00+09:00",
                                        "basis_source": "awareness",
                                        "basis_overridden": false,
                                        "due_at": "2026-11-24T10:00:00+09:00",
                                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                                        "time_inputs": {
                                          "received_on": "2026-11-23",
                                          "awareness_at": "2026-11-23T10:00:00+09:00"
                                        },
                                        "rule": {
                                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                          "definition": {
                                            "code": "MIGRATION-RULE",
                                            "version": 1,
                                            "market": "KR",
                                            "effective_from": "2020-01-01",
                                            "effective_until": "2035-12-31",
                                            "anchor": "awareness",
                                            "period_days": 1,
                                            "day_kind": "business",
                                            "timezone": "Asia/Seoul",
                                            "fictional": true,
                                            "reviewer": "legacy-qa",
                                            "approval_reason": "가상 내부 규칙"
                                          },
                                          "basis": {
                                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                            "definition": {
                                              "code": "MIGRATION-BASIS",
                                              "version": 1,
                                              "market": "KR",
                                              "fictional": true,
                                              "source_id": "KR-MFDS",
                                              "clause_or_page": "가상 내부 검증 §1",
                                              "application_reason": "가상 제품 · 내부 검증 예시",
                                              "reviewer": "legacy-qa"
                                            },
                                            "label": "가상 내부 근거"
                                          },
                                          "calendar": {
                                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                            "definition": {
                                              "code": "MIGRATION-HOLIDAY",
                                              "version": 1,
                                              "market": "KR",
                                              "timezone": "Asia/Seoul",
                                              "coverage_from": "2020-01-01",
                                              "coverage_until": "2035-12-31",
                                              "holidays": [
                                                "2026-11-30"
                                              ],
                                              "fictional": true,
                                              "reason": "가상 월요일 휴일"
                                            }
                                          },
                                          "label": "가상 내부 규칙"
                                        },
                                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                        "calculation_evidence_refs": [
                                          {
                                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                            "revision": 1
                                          }
                                        ],
                                        "reviewer": "legacy-qa",
                                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                        "change_reason": "합성 기존 산정 근거 보존"
                                      }
                                    },
                                    "actual": {
                                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                      "version": 1,
                                      "snapshot": {
                                        "status": "confirmed",
                                        "label": "검토 승인 기준으로 산정",
                                        "missing": [],
                                        "basis_at": "2026-11-23T10:00:00+09:00",
                                        "basis_source": "awareness",
                                        "basis_overridden": false,
                                        "due_at": "2026-11-24T10:00:00+09:00",
                                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                                        "time_inputs": {
                                          "received_on": "2026-11-23",
                                          "awareness_at": "2026-11-23T10:00:00+09:00"
                                        },
                                        "rule": {
                                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                          "definition": {
                                            "code": "MIGRATION-RULE",
                                            "version": 1,
                                            "market": "KR",
                                            "effective_from": "2020-01-01",
                                            "effective_until": "2035-12-31",
                                            "anchor": "awareness",
                                            "period_days": 1,
                                            "day_kind": "business",
                                            "timezone": "Asia/Seoul",
                                            "fictional": true,
                                            "reviewer": "legacy-qa",
                                            "approval_reason": "가상 내부 규칙"
                                          },
                                          "basis": {
                                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                            "definition": {
                                              "code": "MIGRATION-BASIS",
                                              "version": 1,
                                              "market": "KR",
                                              "fictional": true,
                                              "source_id": "KR-MFDS",
                                              "clause_or_page": "가상 내부 검증 §1",
                                              "application_reason": "가상 제품 · 내부 검증 예시",
                                              "reviewer": "legacy-qa"
                                            },
                                            "label": "가상 내부 근거"
                                          },
                                          "calendar": {
                                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                            "definition": {
                                              "code": "MIGRATION-HOLIDAY",
                                              "version": 1,
                                              "market": "KR",
                                              "timezone": "Asia/Seoul",
                                              "coverage_from": "2020-01-01",
                                              "coverage_until": "2035-12-31",
                                              "holidays": [
                                                "2026-11-30"
                                              ],
                                              "fictional": true,
                                              "reason": "가상 월요일 휴일"
                                            }
                                          },
                                          "label": "가상 내부 규칙"
                                        },
                                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                        "calculation_evidence_refs": [
                                          {
                                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                            "revision": 1
                                          }
                                        ],
                                        "reviewer": "legacy-qa",
                                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                        "change_reason": "합성 기존 산정 근거 보존"
                                      }
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "MISSING-RULE",
                                    "requirement_id": "REQ-SW-DUE-003",
                                    "input": {
                                      "rule": null
                                    },
                                    "expected": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "actual": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  },
                                  {
                                    "case_id": "MISSING-ANCHOR",
                                    "requirement_id": "REQ-SW-DUE-003",
                                    "input": {
                                      "awareness_at": null
                                    },
                                    "expected": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "actual": {
                                      "status": "unconfirmed",
                                      "due_at": null
                                    },
                                    "passed": true,
                                    "failure_reason": null
                                  }
                                ],
                                "provenance": {
                                  "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                                  "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                                  "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                                  "executor": "server-contract-tests-v1",
                                  "watermark": "가상 제품 · 내부 검증 예시"
                                },
                                "executed_at": "2026-12-01T00:32:45.125860+00:00",
                                "executor_account": "qms-author",
                                "watermark": "가상 제품 · 내부 검증 예시"
                              },
                              "created_at": "2026-12-01T00:32:45.125860+00:00"
                            },
                            "unresolved": [],
                            "watermark": "가상 제품 · 내부 검증 예시"
                          }
                        },
                        "reason": "합성 이전 적용 이력",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      }
                    }
                  ],
                  "decisions": [
                    {
                      "id": "8fe5b487-750f-4a77-a322-89f77057ea01",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "run_id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                      "request_key": "historical-qa",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "choice": "approve",
                        "reviewer": "qms-qa",
                        "decided_at": "2026-12-01T00:32:45.125860+00:00",
                        "reason": "합성 이전 스키마의 QA 기록",
                        "gate": {
                          "can_approve": true,
                          "blockers": [],
                          "review_token": "674a29f1587d4401c5f66b112960961cfa47c7d654135cb83685d71a832e2899",
                          "setting": {
                            "id": "b2792d93-87bc-4063-9558-6d32aa77594e",
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "active_change_id": null,
                            "epoch": 0
                          }
                        },
                        "change": {
                          "id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "family_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "revision": 1,
                          "parent_id": null,
                          "baseline_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "candidate_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "effective_from": "2026-11-24",
                          "creator": "qms-author",
                          "snapshot": {
                            "request": {
                              "product_id": "IVD-HIV-DEMO",
                              "market": "KR",
                              "baseline_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "candidate_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "effective_from": "2026-11-24",
                              "feature": "reporting_initial_deadline",
                              "reason": "가상 기존 소프트웨어 검증 기록",
                              "requirement_ids": [
                                "REQ-SW-DUE-001",
                                "REQ-SW-DUE-002",
                                "REQ-SW-DUE-003"
                              ],
                              "preservation_case_ids": [
                                "24fdd1c5-302c-465a-9b1b-1d48638fc23b"
                              ],
                              "reviewer": "qms-author"
                            },
                            "requirements": [
                              {
                                "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                "identifier": "REQ-SW-DUE-001",
                                "version": 1,
                                "title": "신규 건 적용 시작일 경계",
                                "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                "identifier": "REQ-SW-DUE-002",
                                "version": 1,
                                "title": "기존 확정 기한 보존",
                                "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                "identifier": "REQ-SW-DUE-003",
                                "version": 1,
                                "title": "기산 정보 누락 시 미확정",
                                "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                "mandatory": true
                              }
                            ],
                            "preservation_cases": [
                              {
                                "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                "deadline_version": 1,
                                "snapshot": {
                                  "status": "confirmed",
                                  "label": "검토 승인 기준으로 산정",
                                  "missing": [],
                                  "basis_at": "2026-11-23T10:00:00+09:00",
                                  "basis_source": "awareness",
                                  "basis_overridden": false,
                                  "due_at": "2026-11-24T10:00:00+09:00",
                                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                                  "time_inputs": {
                                    "received_on": "2026-11-23",
                                    "awareness_at": "2026-11-23T10:00:00+09:00"
                                  },
                                  "rule": {
                                    "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                    "definition": {
                                      "code": "MIGRATION-RULE",
                                      "version": 1,
                                      "market": "KR",
                                      "effective_from": "2020-01-01",
                                      "effective_until": "2035-12-31",
                                      "anchor": "awareness",
                                      "period_days": 1,
                                      "day_kind": "business",
                                      "timezone": "Asia/Seoul",
                                      "fictional": true,
                                      "reviewer": "legacy-qa",
                                      "approval_reason": "가상 내부 규칙"
                                    },
                                    "basis": {
                                      "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                      "definition": {
                                        "code": "MIGRATION-BASIS",
                                        "version": 1,
                                        "market": "KR",
                                        "fictional": true,
                                        "source_id": "KR-MFDS",
                                        "clause_or_page": "가상 내부 검증 §1",
                                        "application_reason": "가상 제품 · 내부 검증 예시",
                                        "reviewer": "legacy-qa"
                                      },
                                      "label": "가상 내부 근거"
                                    },
                                    "calendar": {
                                      "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                      "definition": {
                                        "code": "MIGRATION-HOLIDAY",
                                        "version": 1,
                                        "market": "KR",
                                        "timezone": "Asia/Seoul",
                                        "coverage_from": "2020-01-01",
                                        "coverage_until": "2035-12-31",
                                        "holidays": [
                                          "2026-11-30"
                                        ],
                                        "fictional": true,
                                        "reason": "가상 월요일 휴일"
                                      }
                                    },
                                    "label": "가상 내부 규칙"
                                  },
                                  "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              }
                            ],
                            "configuration": {
                              "baseline": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "candidate": {
                                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "effective_from": "2026-11-24",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 2,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "effective_from": "2026-11-24"
                            },
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "created_at": "2026-12-01T00:32:45.125860+00:00"
                        },
                        "run": {
                          "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                          "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                          "request_key": "historical-source-run",
                          "request_hash": "synthetic-fixture",
                          "snapshot": {
                            "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                            "configuration": {
                              "baseline": {
                                "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "candidate": {
                                "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "snapshot": {
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 2,
                                    "market": "KR",
                                    "effective_from": "2026-11-24",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 2,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                }
                              },
                              "effective_from": "2026-11-24"
                            },
                            "requirements": [
                              {
                                "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                                "identifier": "REQ-SW-DUE-001",
                                "version": 1,
                                "title": "신규 건 적용 시작일 경계",
                                "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                                "identifier": "REQ-SW-DUE-002",
                                "version": 1,
                                "title": "기존 확정 기한 보존",
                                "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                                "mandatory": true
                              },
                              {
                                "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                                "identifier": "REQ-SW-DUE-003",
                                "version": 1,
                                "title": "기산 정보 누락 시 미확정",
                                "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                                "mandatory": true
                              }
                            ],
                            "results": [
                              {
                                "case_id": "CUTOVER-BEFORE",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-23T00:00:00+09:00",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "expected": {
                                  "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "due_at": "2026-11-24T10:00:00+09:00"
                                },
                                "actual": {
                                  "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "due_at": "2026-11-24T10:00:00+09:00"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "CUTOVER-ON",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-24T00:00:00+09:00",
                                  "awareness_at": "2026-11-24T10:00:00+09:00"
                                },
                                "expected": {
                                  "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "due_at": "2026-11-26T10:00:00+09:00"
                                },
                                "actual": {
                                  "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                                  "due_at": "2026-11-26T10:00:00+09:00"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "WEEKEND-HOLIDAY",
                                "requirement_id": "REQ-SW-DUE-001",
                                "input": {
                                  "created_at": "2026-11-27T00:00:00+09:00",
                                  "awareness_at": "2026-11-27T10:00:00+09:00",
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  }
                                },
                                "expected": {
                                  "due_at": "2026-12-02T10:00:00+09:00",
                                  "status": "confirmed"
                                },
                                "actual": {
                                  "due_at": "2026-12-02T10:00:00+09:00",
                                  "status": "confirmed"
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "PRESERVE-CONFIRMED",
                                "requirement_id": "REQ-SW-DUE-002",
                                "input": {
                                  "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                                  "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                                },
                                "expected": {
                                  "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                  "version": 1,
                                  "snapshot": {
                                    "status": "confirmed",
                                    "label": "검토 승인 기준으로 산정",
                                    "missing": [],
                                    "basis_at": "2026-11-23T10:00:00+09:00",
                                    "basis_source": "awareness",
                                    "basis_overridden": false,
                                    "due_at": "2026-11-24T10:00:00+09:00",
                                    "due_at_utc": "2026-11-24T01:00:00+00:00",
                                    "time_inputs": {
                                      "received_on": "2026-11-23",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "rule": {
                                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    },
                                    "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                    "calculation_evidence_refs": [
                                      {
                                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                        "revision": 1
                                      }
                                    ],
                                    "reviewer": "legacy-qa",
                                    "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                    "change_reason": "합성 기존 산정 근거 보존"
                                  }
                                },
                                "actual": {
                                  "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                                  "version": 1,
                                  "snapshot": {
                                    "status": "confirmed",
                                    "label": "검토 승인 기준으로 산정",
                                    "missing": [],
                                    "basis_at": "2026-11-23T10:00:00+09:00",
                                    "basis_source": "awareness",
                                    "basis_overridden": false,
                                    "due_at": "2026-11-24T10:00:00+09:00",
                                    "due_at_utc": "2026-11-24T01:00:00+00:00",
                                    "time_inputs": {
                                      "received_on": "2026-11-23",
                                      "awareness_at": "2026-11-23T10:00:00+09:00"
                                    },
                                    "rule": {
                                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                      "definition": {
                                        "code": "MIGRATION-RULE",
                                        "version": 1,
                                        "market": "KR",
                                        "effective_from": "2020-01-01",
                                        "effective_until": "2035-12-31",
                                        "anchor": "awareness",
                                        "period_days": 1,
                                        "day_kind": "business",
                                        "timezone": "Asia/Seoul",
                                        "fictional": true,
                                        "reviewer": "legacy-qa",
                                        "approval_reason": "가상 내부 규칙"
                                      },
                                      "basis": {
                                        "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                        "definition": {
                                          "code": "MIGRATION-BASIS",
                                          "version": 1,
                                          "market": "KR",
                                          "fictional": true,
                                          "source_id": "KR-MFDS",
                                          "clause_or_page": "가상 내부 검증 §1",
                                          "application_reason": "가상 제품 · 내부 검증 예시",
                                          "reviewer": "legacy-qa"
                                        },
                                        "label": "가상 내부 근거"
                                      },
                                      "calendar": {
                                        "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                        "definition": {
                                          "code": "MIGRATION-HOLIDAY",
                                          "version": 1,
                                          "market": "KR",
                                          "timezone": "Asia/Seoul",
                                          "coverage_from": "2020-01-01",
                                          "coverage_until": "2035-12-31",
                                          "holidays": [
                                            "2026-11-30"
                                          ],
                                          "fictional": true,
                                          "reason": "가상 월요일 휴일"
                                        }
                                      },
                                      "label": "가상 내부 규칙"
                                    },
                                    "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                    "calculation_evidence_refs": [
                                      {
                                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                        "revision": 1
                                      }
                                    ],
                                    "reviewer": "legacy-qa",
                                    "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                    "change_reason": "합성 기존 산정 근거 보존"
                                  }
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "MISSING-RULE",
                                "requirement_id": "REQ-SW-DUE-003",
                                "input": {
                                  "rule": null
                                },
                                "expected": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "actual": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "passed": true,
                                "failure_reason": null
                              },
                              {
                                "case_id": "MISSING-ANCHOR",
                                "requirement_id": "REQ-SW-DUE-003",
                                "input": {
                                  "awareness_at": null
                                },
                                "expected": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "actual": {
                                  "status": "unconfirmed",
                                  "due_at": null
                                },
                                "passed": true,
                                "failure_reason": null
                              }
                            ],
                            "provenance": {
                              "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                              "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                              "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                              "executor": "server-contract-tests-v1",
                              "watermark": "가상 제품 · 내부 검증 예시"
                            },
                            "executed_at": "2026-12-01T00:32:45.125860+00:00",
                            "executor_account": "qms-author",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "created_at": "2026-12-01T00:32:45.125860+00:00"
                        },
                        "unresolved": [],
                        "watermark": "가상 제품 · 내부 검증 예시"
                      }
                    }
                  ],
                  "runs": [
                    {
                      "id": "c702c7a2-28ad-435b-b217-d16f2da818e1",
                      "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                      "request_key": "historical-source-run",
                      "request_hash": "synthetic-fixture",
                      "snapshot": {
                        "change_id": "4056b36f-0a80-4039-87f7-72f3430bd812",
                        "configuration": {
                          "baseline": {
                            "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 1,
                                "market": "KR",
                                "effective_from": "2020-01-01",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 1,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "candidate": {
                            "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "snapshot": {
                              "definition": {
                                "code": "MIGRATION-RULE",
                                "version": 2,
                                "market": "KR",
                                "effective_from": "2026-11-24",
                                "effective_until": "2035-12-31",
                                "anchor": "awareness",
                                "period_days": 2,
                                "day_kind": "business",
                                "timezone": "Asia/Seoul",
                                "fictional": true,
                                "reviewer": "legacy-qa",
                                "approval_reason": "가상 내부 규칙"
                              },
                              "basis": {
                                "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                "definition": {
                                  "code": "MIGRATION-BASIS",
                                  "version": 1,
                                  "market": "KR",
                                  "fictional": true,
                                  "source_id": "KR-MFDS",
                                  "clause_or_page": "가상 내부 검증 §1",
                                  "application_reason": "가상 제품 · 내부 검증 예시",
                                  "reviewer": "legacy-qa"
                                },
                                "label": "가상 내부 근거"
                              },
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              },
                              "label": "가상 내부 규칙"
                            }
                          },
                          "effective_from": "2026-11-24"
                        },
                        "requirements": [
                          {
                            "id": "ede8a294-9eb6-4ae0-b88d-9b14276959e4",
                            "identifier": "REQ-SW-DUE-001",
                            "version": 1,
                            "title": "신규 건 적용 시작일 경계",
                            "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a3fd54fc-f0c7-4279-a17e-1c91449e0f04",
                            "identifier": "REQ-SW-DUE-002",
                            "version": 1,
                            "title": "기존 확정 기한 보존",
                            "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                            "mandatory": true
                          },
                          {
                            "id": "a7319ae5-77f6-44e9-90be-81e5e20f7125",
                            "identifier": "REQ-SW-DUE-003",
                            "version": 1,
                            "title": "기산 정보 누락 시 미확정",
                            "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                            "mandatory": true
                          }
                        ],
                        "results": [
                          {
                            "case_id": "CUTOVER-BEFORE",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-23T00:00:00+09:00",
                              "awareness_at": "2026-11-23T10:00:00+09:00"
                            },
                            "expected": {
                              "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "due_at": "2026-11-24T10:00:00+09:00"
                            },
                            "actual": {
                              "selected_rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                              "due_at": "2026-11-24T10:00:00+09:00"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "CUTOVER-ON",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-24T00:00:00+09:00",
                              "awareness_at": "2026-11-24T10:00:00+09:00"
                            },
                            "expected": {
                              "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "due_at": "2026-11-26T10:00:00+09:00"
                            },
                            "actual": {
                              "selected_rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                              "due_at": "2026-11-26T10:00:00+09:00"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "WEEKEND-HOLIDAY",
                            "requirement_id": "REQ-SW-DUE-001",
                            "input": {
                              "created_at": "2026-11-27T00:00:00+09:00",
                              "awareness_at": "2026-11-27T10:00:00+09:00",
                              "calendar": {
                                "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                "definition": {
                                  "code": "MIGRATION-HOLIDAY",
                                  "version": 1,
                                  "market": "KR",
                                  "timezone": "Asia/Seoul",
                                  "coverage_from": "2020-01-01",
                                  "coverage_until": "2035-12-31",
                                  "holidays": [
                                    "2026-11-30"
                                  ],
                                  "fictional": true,
                                  "reason": "가상 월요일 휴일"
                                }
                              }
                            },
                            "expected": {
                              "due_at": "2026-12-02T10:00:00+09:00",
                              "status": "confirmed"
                            },
                            "actual": {
                              "due_at": "2026-12-02T10:00:00+09:00",
                              "status": "confirmed"
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "PRESERVE-CONFIRMED",
                            "requirement_id": "REQ-SW-DUE-002",
                            "input": {
                              "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                              "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e"
                            },
                            "expected": {
                              "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            },
                            "actual": {
                              "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                              "version": 1,
                              "snapshot": {
                                "status": "confirmed",
                                "label": "검토 승인 기준으로 산정",
                                "missing": [],
                                "basis_at": "2026-11-23T10:00:00+09:00",
                                "basis_source": "awareness",
                                "basis_overridden": false,
                                "due_at": "2026-11-24T10:00:00+09:00",
                                "due_at_utc": "2026-11-24T01:00:00+00:00",
                                "time_inputs": {
                                  "received_on": "2026-11-23",
                                  "awareness_at": "2026-11-23T10:00:00+09:00"
                                },
                                "rule": {
                                  "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                                  "definition": {
                                    "code": "MIGRATION-RULE",
                                    "version": 1,
                                    "market": "KR",
                                    "effective_from": "2020-01-01",
                                    "effective_until": "2035-12-31",
                                    "anchor": "awareness",
                                    "period_days": 1,
                                    "day_kind": "business",
                                    "timezone": "Asia/Seoul",
                                    "fictional": true,
                                    "reviewer": "legacy-qa",
                                    "approval_reason": "가상 내부 규칙"
                                  },
                                  "basis": {
                                    "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                                    "definition": {
                                      "code": "MIGRATION-BASIS",
                                      "version": 1,
                                      "market": "KR",
                                      "fictional": true,
                                      "source_id": "KR-MFDS",
                                      "clause_or_page": "가상 내부 검증 §1",
                                      "application_reason": "가상 제품 · 내부 검증 예시",
                                      "reviewer": "legacy-qa"
                                    },
                                    "label": "가상 내부 근거"
                                  },
                                  "calendar": {
                                    "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                                    "definition": {
                                      "code": "MIGRATION-HOLIDAY",
                                      "version": 1,
                                      "market": "KR",
                                      "timezone": "Asia/Seoul",
                                      "coverage_from": "2020-01-01",
                                      "coverage_until": "2035-12-31",
                                      "holidays": [
                                        "2026-11-30"
                                      ],
                                      "fictional": true,
                                      "reason": "가상 월요일 휴일"
                                    }
                                  },
                                  "label": "가상 내부 규칙"
                                },
                                "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-12-01T00:32:45.125860+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "MISSING-RULE",
                            "requirement_id": "REQ-SW-DUE-003",
                            "input": {
                              "rule": null
                            },
                            "expected": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "actual": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "passed": true,
                            "failure_reason": null
                          },
                          {
                            "case_id": "MISSING-ANCHOR",
                            "requirement_id": "REQ-SW-DUE-003",
                            "input": {
                              "awareness_at": null
                            },
                            "expected": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "actual": {
                              "status": "unconfirmed",
                              "due_at": null
                            },
                            "passed": true,
                            "failure_reason": null
                          }
                        ],
                        "provenance": {
                          "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
                          "code_sha256": "cd211ecb6839905e990783057d435f098ed59dd431f2c79197e45c76f901a0b5",
                          "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                          "executor": "server-contract-tests-v1",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "executed_at": "2026-12-01T00:32:45.125860+00:00",
                        "executor_account": "qms-author",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    }
                  ]
                },
                "schema_version": "0026",
                "rows": [
                  {
                    "evidence_catalog": [],
                    "rule_catalog": {
                      "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "code": "MIGRATION-RULE",
                      "version": 2,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 2,
                          "market": "KR",
                          "effective_from": "2026-11-24",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 2,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                    "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                    "market": "KR",
                    "deadline": {
                      "id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                      "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-24T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-26T10:00:00+09:00",
                        "due_at_utc": "2026-11-26T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-24",
                          "awareness_at": "2026-11-24T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 2,
                            "market": "KR",
                            "effective_from": "2026-11-24",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 2,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                      "source_snapshot": {
                        "id": "c707141c-f6e2-431d-9766-29cfac56efe8",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-24",
                      "awareness_at": "2026-11-24T10:00:00+09:00",
                      "decision": "required",
                      "evidence_ids": [],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "1b1389e8-6856-4515-9921-3f0030fa8bfa",
                        "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                      "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                      "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": {
                      "id": "c95aa125-b02c-5695-81d0-1ec1bcf9c1ac",
                      "deadline_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                      "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "9699699e-41f1-4132-b03e-b6a86fdc13b8",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    }
                  },
                  {
                    "evidence_catalog": [
                      {
                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                        "product_id": "IVD-HIV-DEMO",
                        "evidence_key": "legacy-calc-proof",
                        "revision": 1,
                        "title": "가상 산정 증빙",
                        "summary": "가상 제품 · 내부 검증 예시",
                        "citation": "synthetic://calculation",
                        "previous_id": null
                      }
                    ],
                    "rule_catalog": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                    "market": "KR",
                    "deadline": {
                      "id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "snapshot": {
                        "status": "confirmed",
                        "label": "검토 승인 기준으로 산정",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                      "source_snapshot": {
                        "id": "f02d1fa3-1ee5-4f48-8360-0830b0f29a99",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": "2026-11-23T10:00:00+09:00",
                      "decision": "required",
                      "evidence_ids": [
                        "29ad61cf-48dc-44ea-9155-01da5411226a"
                      ],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "45d146a6-aea7-4e3f-ba5f-37a356a76c7b",
                        "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": {
                      "id": "00d28c40-ee2e-5afb-bf1e-97734b736185",
                      "deadline_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                      "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    }
                  },
                  {
                    "evidence_catalog": [
                      {
                        "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                        "product_id": "IVD-HIV-DEMO",
                        "evidence_key": "legacy-calc-proof",
                        "revision": 1,
                        "title": "가상 산정 증빙",
                        "summary": "가상 제품 · 내부 검증 예시",
                        "citation": "synthetic://calculation",
                        "previous_id": null
                      }
                    ],
                    "rule_catalog": {
                      "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "code": "MIGRATION-RULE",
                      "version": 1,
                      "market": "KR",
                      "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "calendar_id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                      "snapshot": {
                        "definition": {
                          "code": "MIGRATION-RULE",
                          "version": 1,
                          "market": "KR",
                          "effective_from": "2020-01-01",
                          "effective_until": "2035-12-31",
                          "anchor": "awareness",
                          "period_days": 1,
                          "day_kind": "business",
                          "timezone": "Asia/Seoul",
                          "fictional": true,
                          "reviewer": "legacy-qa",
                          "approval_reason": "가상 내부 규칙"
                        },
                        "basis": {
                          "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                          "definition": {
                            "code": "MIGRATION-BASIS",
                            "version": 1,
                            "market": "KR",
                            "fictional": true,
                            "source_id": "KR-MFDS",
                            "clause_or_page": "가상 내부 검증 §1",
                            "application_reason": "가상 제품 · 내부 검증 예시",
                            "reviewer": "legacy-qa"
                          },
                          "label": "가상 내부 근거"
                        },
                        "calendar": {
                          "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                          "definition": {
                            "code": "MIGRATION-HOLIDAY",
                            "version": 1,
                            "market": "KR",
                            "timezone": "Asia/Seoul",
                            "coverage_from": "2020-01-01",
                            "coverage_until": "2035-12-31",
                            "holidays": [
                              "2026-11-30"
                            ],
                            "fictional": true,
                            "reason": "가상 월요일 휴일"
                          }
                        },
                        "label": "가상 내부 규칙"
                      }
                    },
                    "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                    "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                    "market": "KR",
                    "deadline": {
                      "id": "b730202c-0091-4383-b9a4-506c0602117a",
                      "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "snapshot": {
                        "status": "unconfirmed",
                        "label": "기한 미확정",
                        "missing": [
                          "조직 인지 일시 누락"
                        ],
                        "basis_at": null,
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": null,
                        "due_at_utc": null,
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": null
                        },
                        "rule": {
                          "id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                          "definition": {
                            "code": "MIGRATION-RULE",
                            "version": 1,
                            "market": "KR",
                            "effective_from": "2020-01-01",
                            "effective_until": "2035-12-31",
                            "anchor": "awareness",
                            "period_days": 1,
                            "day_kind": "business",
                            "timezone": "Asia/Seoul",
                            "fictional": true,
                            "reviewer": "legacy-qa",
                            "approval_reason": "가상 내부 규칙"
                          },
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "calendar": {
                            "id": "4ccd3403-3441-434e-8a83-2075837afaaa",
                            "definition": {
                              "code": "MIGRATION-HOLIDAY",
                              "version": 1,
                              "market": "KR",
                              "timezone": "Asia/Seoul",
                              "coverage_from": "2020-01-01",
                              "coverage_until": "2035-12-31",
                              "holidays": [
                                "2026-11-30"
                              ],
                              "fictional": true,
                              "reason": "가상 월요일 휴일"
                            }
                          },
                          "label": "가상 내부 규칙"
                        },
                        "calculation_decision_id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                        "calculation_evidence_refs": [
                          {
                            "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                      "source_snapshot": {
                        "id": "76730351-ac35-4643-9d72-035fbb8b4bda",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": null,
                      "decision": "required",
                      "evidence_ids": [
                        "29ad61cf-48dc-44ea-9155-01da5411226a"
                      ],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [
                      {
                        "id": "490fadc9-61da-46b2-b623-dbb2f947d728",
                        "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                        "version": 1,
                        "basis_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                        "snapshot": {
                          "decision": "required",
                          "reviewer": "legacy-qa",
                          "reason": "합성 기존 검토 기록",
                          "basis": {
                            "id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                            "definition": {
                              "code": "MIGRATION-BASIS",
                              "version": 1,
                              "market": "KR",
                              "fictional": true,
                              "source_id": "KR-MFDS",
                              "clause_or_page": "가상 내부 검증 §1",
                              "application_reason": "가상 제품 · 내부 검증 예시",
                              "reviewer": "legacy-qa"
                            },
                            "label": "가상 내부 근거"
                          },
                          "evidence_ids": [
                            "29ad61cf-48dc-44ea-9155-01da5411226a"
                          ]
                        }
                      }
                    ],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                      "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                      "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    },
                    "provenance": {
                      "id": "19bc48c3-bb18-57ba-8af9-6ab7f51f8455",
                      "deadline_id": "b730202c-0091-4383-b9a4-506c0602117a",
                      "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": "0d30d7ab-7f43-4e6d-b7f5-9a83d39eb594",
                      "basis_revision_id": "67752f7e-05b8-419a-9cb9-98576fd82e64",
                      "evidence_revisions": [
                        {
                          "id": "29ad61cf-48dc-44ea-9155-01da5411226a",
                          "revision": 1
                        }
                      ],
                      "review_status": "linked",
                      "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                      "source_revision": "0026"
                    }
                  },
                  {
                    "evidence_catalog": [],
                    "rule_catalog": null,
                    "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                    "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                    "market": "KR",
                    "deadline": {
                      "id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                      "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "version": 1,
                      "phase": "initial",
                      "rule_id": null,
                      "snapshot": {
                        "status": "confirmed",
                        "label": "기존 확정 값 · 규칙 자료 미확인",
                        "missing": [],
                        "basis_at": "2026-11-23T10:00:00+09:00",
                        "basis_source": "awareness",
                        "basis_overridden": false,
                        "due_at": "2026-11-24T10:00:00+09:00",
                        "due_at_utc": "2026-11-24T01:00:00+00:00",
                        "time_inputs": {
                          "received_on": "2026-11-23",
                          "awareness_at": "2026-11-23T10:00:00+09:00"
                        },
                        "rule": null,
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-12-01T00:32:45.125860+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    },
                    "case": {
                      "id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "product_id": "IVD-HIV-DEMO",
                      "source_kind": "complaint",
                      "source_id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                      "source_snapshot": {
                        "id": "a0c6945d-f8a6-4fe4-bad3-b734e1655d6b",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "synthetic": true
                      },
                      "market": "KR",
                      "owner": "legacy-owner",
                      "received_on": "2026-11-23",
                      "awareness_at": "2026-11-23T10:00:00+09:00",
                      "decision": "needs_review",
                      "evidence_ids": [],
                      "followup_pending": 0,
                      "epoch": 0,
                      "created_at": "2026-12-01T00:32:45.125860+00:00"
                    },
                    "decisions": [],
                    "reports": [],
                    "submissions": [],
                    "expected_provenance": {
                      "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                      "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                      "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": null,
                      "basis_revision_id": null,
                      "evidence_revisions": [],
                      "review_status": "review_needed",
                      "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                      "source_revision": "0026"
                    },
                    "provenance": {
                      "id": "32602f96-6b72-53c8-a392-63e600c0587d",
                      "deadline_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                      "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "rule_revision_id": null,
                      "basis_revision_id": null,
                      "evidence_revisions": [],
                      "review_status": "review_needed",
                      "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음",
                      "source_revision": "0026"
                    }
                  }
                ],
                "market_counts": {
                  "KR": 4
                },
                "case_ids": [
                  "1c577408-cd26-44c6-a5e2-0b9354a12019",
                  "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                  "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                  "5b489cac-379b-47fa-962b-a603d983e1f5"
                ],
                "case_count": 4,
                "deadline_count": 4,
                "confirmed_count": 3,
                "broken_references": [],
                "watermark": "가상 제품 · 데이터 전환 검증 예시"
              },
              "comparison": {
                "classifications": [
                  {
                    "target_id": "1c697308-68ae-4ceb-98c3-c3dc4f2dbbd5",
                    "case_id": "5b489cac-379b-47fa-962b-a603d983e1f5",
                    "category": "예상된 변경",
                    "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
                  },
                  {
                    "target_id": "3333bdbc-d4e3-4be0-a1fd-7df0cc90c53e",
                    "case_id": "24fdd1c5-302c-465a-9b1b-1d48638fc23b",
                    "category": "예상된 변경",
                    "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
                  },
                  {
                    "target_id": "b730202c-0091-4383-b9a4-506c0602117a",
                    "case_id": "3c6aee1b-1ae1-49fc-be5e-f42ad3653e44",
                    "category": "예상된 변경",
                    "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
                  },
                  {
                    "target_id": "d71e0d72-456e-42e4-8677-7105b0db8951",
                    "case_id": "1c577408-cd26-44c6-a5e2-0b9354a12019",
                    "category": "확인 필요",
                    "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음"
                  }
                ],
                "mismatches": [],
                "counts": {
                  "보존": 0,
                  "예상된 변경": 3,
                  "확인 필요": 1,
                  "불일치": 0
                },
                "mismatch_count": 0
              },
              "reason": null,
              "elapsed_seconds": 0.15845710004214197,
              "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
            }
          }
        ],
        "qa_review": null,
        "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
      },
      "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
    }
  },
  "watermark": "합성 데이터 · 로컬 전환 리허설 측정값"
}
```
