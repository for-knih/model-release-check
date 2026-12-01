# 데이터 전환 검증 · 가상 제품 · 데이터 전환 검증 예시

가상 제품 · 검토용 예시

```json
{
  "id": "f02fc015-d8d4-47fe-8ef8-583beb78a55a",
  "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
  "product_id": "IVD-HIV-DEMO",
  "market": "KR",
  "creator": "qms-author",
  "snapshot": {
    "watermark": "가상 제품 · 데이터 전환 검증 예시",
    "scenario": "bad",
    "legacy_schema": "0025",
    "fixture_record_ids": {
      "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
      "product_id": "IVD-HIV-DEMO",
      "market": "KR",
      "case_ids": {
        "known": "243195d1-edb9-432b-b499-a3a3954696af",
        "unconfirmed": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
        "unknown": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
        "candidate": "21392cf0-6351-4b05-a178-eeb30102ba9f"
      },
      "deadline_ids": {
        "known": "9ab5ae66-5915-42c8-8755-cda72a886d54",
        "unconfirmed": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
        "unknown": "f1200b24-3067-4204-916c-e982e5895eb7",
        "candidate": "28dad52a-5a3c-464b-83b8-48cb6904a567"
      },
      "decision_ids": {
        "known": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
        "unconfirmed": "743fd7f1-27f1-4886-85c2-7a72cc0aa081",
        "candidate": "6e4cb95c-58bf-440b-8202-94cc806d7ccb"
      },
      "evidence_id": "1869ff72-1916-4206-8404-c97386583287",
      "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478"
    },
    "scope": "separate synthetic SQLite database only"
  },
  "gate": {
    "software_test_run_id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
    "can_approve": false,
    "blockers": [
      {
        "target_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
        "field": "case.evidence_ids",
        "expected": [
          "1869ff72-1916-4206-8404-c97386583287"
        ],
        "actual": [
          "BROKEN-EVIDENCE"
        ]
      },
      {
        "target_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
        "field": "evidence_catalog",
        "expected": [
          {
            "id": "1869ff72-1916-4206-8404-c97386583287",
            "product_id": "IVD-HIV-DEMO",
            "evidence_key": "legacy-calc-proof",
            "revision": 1,
            "title": "가상 산정 증빙",
            "summary": "가상 제품 · 내부 검증 예시",
            "citation": "synthetic://calculation",
            "previous_id": null
          }
        ],
        "actual": [
          {
            "id": "1869ff72-1916-4206-8404-c97386583287",
            "product_id": "IVD-HIV-DEMO",
            "evidence_key": "legacy-calc-proof",
            "revision": 1,
            "title": "가상 산정 증빙",
            "summary": "가상 제품 · 내부 검증 예시",
            "citation": "synthetic://calculation",
            "previous_id": null
          },
          {
            "id": "BROKEN-EVIDENCE",
            "missing_or_invalid_scope": true
          }
        ]
      },
      {
        "target_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
        "field": "deadline.snapshot.due_at",
        "expected": "2026-11-24T10:00:00+09:00",
        "actual": "2099-01-01T10:00:00+09:00"
      },
      {
        "target_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
        "field": "evidence_ids",
        "expected": "유효한 동일 건·범위의 참조",
        "actual": "BROKEN-EVIDENCE",
        "reason": "끊어졌거나 다른 건의 승인·근거 참조"
      },
      {
        "target_id": "f02fc015-d8d4-47fe-8ef8-583beb78a55a",
        "reason": "최신 대사에 대한 실제 백업 복원 검증 필요"
      }
    ],
    "reconciliation_id": "a733ee76-78d1-4ac8-973a-095d2ec25289",
    "recovery_id": null,
    "acknowledgement_required": [
      "f1200b24-3067-4204-916c-e982e5895eb7"
    ]
  },
  "inspections": [
    {
      "id": "070c1d13-bdaa-4f71-9888-4e30d6bb7d2d",
      "sandbox_id": "f02fc015-d8d4-47fe-8ef8-583beb78a55a",
      "snapshot": {
        "manifest": {
          "software_links": {
            "settings": [
              {
                "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "active_change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "epoch": 1
              }
            ],
            "changes": [
              {
                "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "revision": 1,
                "parent_id": null,
                "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "effective_from": "2026-11-24",
                "creator": "qms-author",
                "snapshot": {
                  "request": {
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                    "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                    "effective_from": "2026-11-24",
                    "feature": "reporting_initial_deadline",
                    "reason": "가상 기존 소프트웨어 검증 기록",
                    "requirement_ids": [
                      "REQ-SW-DUE-001",
                      "REQ-SW-DUE-002",
                      "REQ-SW-DUE-003"
                    ],
                    "preservation_case_ids": [
                      "243195d1-edb9-432b-b499-a3a3954696af"
                    ],
                    "reviewer": "qms-author"
                  },
                  "requirements": [
                    {
                      "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "preservation_cases": [
                    {
                      "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                      "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                            "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                            "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                        "calculation_evidence_refs": [
                          {
                            "id": "1869ff72-1916-4206-8404-c97386583287",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-11-30T06:26:10.938868+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    }
                  ],
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              }
            ],
            "applications": [
              {
                "id": "c26096b0-0bdf-4fee-84f4-04a6ce5beb2c",
                "setting_id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "decision_id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                "request_key": "historical-applied",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "applied_at": "2026-11-30T06:26:10.938868+00:00",
                  "decision": {
                    "id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                    "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "run_id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                    "request_key": "historical-qa",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "choice": "approve",
                      "reviewer": "qms-qa",
                      "decided_at": "2026-11-30T06:26:10.938868+00:00",
                      "reason": "합성 이전 스키마의 QA 기록",
                      "gate": {
                        "can_approve": true,
                        "blockers": [],
                        "review_token": "67eb1b5e02b4d954a66252b364928e2984b8cf010cdf59ff3fbad4f2c37efe8f",
                        "setting": {
                          "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "active_change_id": null,
                          "epoch": 0
                        }
                      },
                      "change": {
                        "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "revision": 1,
                        "parent_id": null,
                        "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "effective_from": "2026-11-24",
                        "creator": "qms-author",
                        "snapshot": {
                          "request": {
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                            "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                            "effective_from": "2026-11-24",
                            "feature": "reporting_initial_deadline",
                            "reason": "가상 기존 소프트웨어 검증 기록",
                            "requirement_ids": [
                              "REQ-SW-DUE-001",
                              "REQ-SW-DUE-002",
                              "REQ-SW-DUE-003"
                            ],
                            "preservation_case_ids": [
                              "243195d1-edb9-432b-b499-a3a3954696af"
                            ],
                            "reviewer": "qms-author"
                          },
                          "requirements": [
                            {
                              "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "preservation_cases": [
                            {
                              "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                              "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                  "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "1869ff72-1916-4206-8404-c97386583287",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-11-30T06:26:10.938868+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            }
                          ],
                          "configuration": {
                            "baseline": {
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "created_at": "2026-11-30T06:26:10.938868+00:00"
                      },
                      "run": {
                        "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                        "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "request_key": "historical-source-run",
                        "request_hash": "synthetic-fixture",
                        "snapshot": {
                          "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                          "configuration": {
                            "baseline": {
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                                "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                                "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                              },
                              "expected": {
                                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "1869ff72-1916-4206-8404-c97386583287",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "actual": {
                                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "1869ff72-1916-4206-8404-c97386583287",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                            "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                            "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                            "executor": "server-contract-tests-v1",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "executed_at": "2026-11-30T06:26:10.938868+00:00",
                          "executor_account": "qms-author",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-11-30T06:26:10.938868+00:00"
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
                "id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "run_id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                "request_key": "historical-qa",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "choice": "approve",
                  "reviewer": "qms-qa",
                  "decided_at": "2026-11-30T06:26:10.938868+00:00",
                  "reason": "합성 이전 스키마의 QA 기록",
                  "gate": {
                    "can_approve": true,
                    "blockers": [],
                    "review_token": "67eb1b5e02b4d954a66252b364928e2984b8cf010cdf59ff3fbad4f2c37efe8f",
                    "setting": {
                      "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": null,
                      "epoch": 0
                    }
                  },
                  "change": {
                    "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "revision": 1,
                    "parent_id": null,
                    "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                    "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                    "effective_from": "2026-11-24",
                    "creator": "qms-author",
                    "snapshot": {
                      "request": {
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "effective_from": "2026-11-24",
                        "feature": "reporting_initial_deadline",
                        "reason": "가상 기존 소프트웨어 검증 기록",
                        "requirement_ids": [
                          "REQ-SW-DUE-001",
                          "REQ-SW-DUE-002",
                          "REQ-SW-DUE-003"
                        ],
                        "preservation_case_ids": [
                          "243195d1-edb9-432b-b499-a3a3954696af"
                        ],
                        "reviewer": "qms-author"
                      },
                      "requirements": [
                        {
                          "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "preservation_cases": [
                        {
                          "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                          "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                            "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                            "calculation_evidence_refs": [
                              {
                                "id": "1869ff72-1916-4206-8404-c97386583287",
                                "revision": 1
                              }
                            ],
                            "reviewer": "legacy-qa",
                            "approved_at": "2026-11-30T06:26:10.938868+00:00",
                            "change_reason": "합성 기존 산정 근거 보존"
                          }
                        }
                      ],
                      "configuration": {
                        "baseline": {
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "created_at": "2026-11-30T06:26:10.938868+00:00"
                  },
                  "run": {
                    "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                    "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "request_key": "historical-source-run",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                      "configuration": {
                        "baseline": {
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                            "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                            "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                            "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                            "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                          },
                          "expected": {
                            "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                              "calculation_evidence_refs": [
                                {
                                  "id": "1869ff72-1916-4206-8404-c97386583287",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-11-30T06:26:10.938868+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "actual": {
                            "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                              "calculation_evidence_refs": [
                                {
                                  "id": "1869ff72-1916-4206-8404-c97386583287",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                        "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                        "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                        "executor": "server-contract-tests-v1",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "executed_at": "2026-11-30T06:26:10.938868+00:00",
                      "executor_account": "qms-author",
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-11-30T06:26:10.938868+00:00"
                  },
                  "unresolved": [],
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "runs": [
              {
                "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "request_key": "historical-source-run",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                        "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                        "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                        "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                      },
                      "expected": {
                        "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                            "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                          "calculation_evidence_refs": [
                            {
                              "id": "1869ff72-1916-4206-8404-c97386583287",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-11-30T06:26:10.938868+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "actual": {
                        "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                            "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                          "calculation_evidence_refs": [
                            {
                              "id": "1869ff72-1916-4206-8404-c97386583287",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                    "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                    "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                    "executor": "server-contract-tests-v1",
                    "watermark": "가상 제품 · 내부 검증 예시"
                  },
                  "executed_at": "2026-11-30T06:26:10.938868+00:00",
                  "executor_account": "qms-author",
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              }
            ]
          },
          "schema_version": "0025",
          "rows": [
            {
              "evidence_catalog": [],
              "rule_catalog": {
                "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "code": "MIGRATION-RULE",
                "version": 2,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
              "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
              "market": "KR",
              "deadline": {
                "id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
                "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "version": 1,
                "phase": "initial",
                "rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                    "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "6e4cb95c-58bf-440b-8202-94cc806d7ccb",
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "3584e460-39e6-4d7e-9029-02e12ec6e2e9",
                "source_snapshot": {
                  "id": "3584e460-39e6-4d7e-9029-02e12ec6e2e9",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "6e4cb95c-58bf-440b-8202-94cc806d7ccb",
                  "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "9383e72b-202d-5640-9515-4888e634b0fb",
                "deadline_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
                "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                  "id": "1869ff72-1916-4206-8404-c97386583287",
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
                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
              "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
              "market": "KR",
              "deadline": {
                "id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
                "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "version": 1,
                "phase": "initial",
                "rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "743fd7f1-27f1-4886-85c2-7a72cc0aa081",
                  "calculation_evidence_refs": [
                    {
                      "id": "1869ff72-1916-4206-8404-c97386583287",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "086f759a-f71d-48f3-b48d-2c5b153f7a1d",
                "source_snapshot": {
                  "id": "086f759a-f71d-48f3-b48d-2c5b153f7a1d",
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
                  "1869ff72-1916-4206-8404-c97386583287"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "743fd7f1-27f1-4886-85c2-7a72cc0aa081",
                  "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c57fdc83-6608-54ad-a9d5-b2185e657f7c",
                "deadline_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
                "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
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
                  "id": "1869ff72-1916-4206-8404-c97386583287",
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
                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
              "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
              "market": "KR",
              "deadline": {
                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                "version": 1,
                "phase": "initial",
                "rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                  "calculation_evidence_refs": [
                    {
                      "id": "1869ff72-1916-4206-8404-c97386583287",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "243195d1-edb9-432b-b499-a3a3954696af",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "015727c6-cc91-4f16-8a04-71c169bbb56f",
                "source_snapshot": {
                  "id": "015727c6-cc91-4f16-8a04-71c169bbb56f",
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
                  "1869ff72-1916-4206-8404-c97386583287"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                  "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "83e8ba1a-f4e6-5680-832f-28df6eca4b29",
                "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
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
              "deadline_id": "f1200b24-3067-4204-916c-e982e5895eb7",
              "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
              "market": "KR",
              "deadline": {
                "id": "f1200b24-3067-4204-916c-e982e5895eb7",
                "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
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
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "c6f88941-25aa-4bd4-89e2-79794d38e000",
                "source_snapshot": {
                  "id": "c6f88941-25aa-4bd4-89e2-79794d38e000",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c9f3dc19-6dde-54c3-9a80-fca0407c4ce7",
                "deadline_id": "f1200b24-3067-4204-916c-e982e5895eb7",
                "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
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
            "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
            "21392cf0-6351-4b05-a178-eeb30102ba9f",
            "216c5695-491f-4183-85fd-9ef4bcff8e2f",
            "243195d1-edb9-432b-b499-a3a3954696af"
          ],
          "case_count": 4,
          "deadline_count": 4,
          "confirmed_count": 3,
          "broken_references": [],
          "watermark": "가상 제품 · 데이터 전환 검증 예시"
        },
        "source_sha256": "42ae67e8f61a48e945827d23a06d47cb2e929a159a4f048554e5be75cb9c9ed1",
        "source_unchanged": true,
        "planned_reference_count": 4,
        "review_needed_ids": [
          "f1200b24-3067-4204-916c-e982e5895eb7"
        ],
        "code_commit": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
        "validation_code_sha256": "27830cd7b153eb66a5c66d539b6ccd69aebe7681b0260cb34644679619c858e6",
        "migration_revision": "0026",
        "reason": "합성 데이터 전환 검증",
        "reviewer": "qms-author"
      },
      "created_at": "2026-11-30T06:26:11.405785+00:00"
    }
  ],
  "reconciliations": [
    {
      "id": "a733ee76-78d1-4ac8-973a-095d2ec25289",
      "sandbox_id": "f02fc015-d8d4-47fe-8ef8-583beb78a55a",
      "inspection_id": "070c1d13-bdaa-4f71-9888-4e30d6bb7d2d",
      "signature": "ab566a853f07ddbee4cf9c30bbf4f1243fb12fc3bc8a303dbaca0bc7d4bb434c",
      "snapshot": {
        "before_schema": "0025",
        "after_schema": "0026",
        "migration_revision": "0026",
        "before": {
          "software_links": {
            "settings": [
              {
                "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "active_change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "epoch": 1
              }
            ],
            "changes": [
              {
                "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "revision": 1,
                "parent_id": null,
                "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "effective_from": "2026-11-24",
                "creator": "qms-author",
                "snapshot": {
                  "request": {
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                    "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                    "effective_from": "2026-11-24",
                    "feature": "reporting_initial_deadline",
                    "reason": "가상 기존 소프트웨어 검증 기록",
                    "requirement_ids": [
                      "REQ-SW-DUE-001",
                      "REQ-SW-DUE-002",
                      "REQ-SW-DUE-003"
                    ],
                    "preservation_case_ids": [
                      "243195d1-edb9-432b-b499-a3a3954696af"
                    ],
                    "reviewer": "qms-author"
                  },
                  "requirements": [
                    {
                      "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "preservation_cases": [
                    {
                      "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                      "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                            "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                            "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                        "calculation_evidence_refs": [
                          {
                            "id": "1869ff72-1916-4206-8404-c97386583287",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-11-30T06:26:10.938868+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    }
                  ],
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              }
            ],
            "applications": [
              {
                "id": "c26096b0-0bdf-4fee-84f4-04a6ce5beb2c",
                "setting_id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "decision_id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                "request_key": "historical-applied",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "applied_at": "2026-11-30T06:26:10.938868+00:00",
                  "decision": {
                    "id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                    "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "run_id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                    "request_key": "historical-qa",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "choice": "approve",
                      "reviewer": "qms-qa",
                      "decided_at": "2026-11-30T06:26:10.938868+00:00",
                      "reason": "합성 이전 스키마의 QA 기록",
                      "gate": {
                        "can_approve": true,
                        "blockers": [],
                        "review_token": "67eb1b5e02b4d954a66252b364928e2984b8cf010cdf59ff3fbad4f2c37efe8f",
                        "setting": {
                          "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "active_change_id": null,
                          "epoch": 0
                        }
                      },
                      "change": {
                        "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "revision": 1,
                        "parent_id": null,
                        "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "effective_from": "2026-11-24",
                        "creator": "qms-author",
                        "snapshot": {
                          "request": {
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                            "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                            "effective_from": "2026-11-24",
                            "feature": "reporting_initial_deadline",
                            "reason": "가상 기존 소프트웨어 검증 기록",
                            "requirement_ids": [
                              "REQ-SW-DUE-001",
                              "REQ-SW-DUE-002",
                              "REQ-SW-DUE-003"
                            ],
                            "preservation_case_ids": [
                              "243195d1-edb9-432b-b499-a3a3954696af"
                            ],
                            "reviewer": "qms-author"
                          },
                          "requirements": [
                            {
                              "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "preservation_cases": [
                            {
                              "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                              "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                  "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "1869ff72-1916-4206-8404-c97386583287",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-11-30T06:26:10.938868+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            }
                          ],
                          "configuration": {
                            "baseline": {
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "created_at": "2026-11-30T06:26:10.938868+00:00"
                      },
                      "run": {
                        "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                        "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "request_key": "historical-source-run",
                        "request_hash": "synthetic-fixture",
                        "snapshot": {
                          "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                          "configuration": {
                            "baseline": {
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                                "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                                "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                              },
                              "expected": {
                                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "1869ff72-1916-4206-8404-c97386583287",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "actual": {
                                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "1869ff72-1916-4206-8404-c97386583287",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                            "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                            "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                            "executor": "server-contract-tests-v1",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "executed_at": "2026-11-30T06:26:10.938868+00:00",
                          "executor_account": "qms-author",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-11-30T06:26:10.938868+00:00"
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
                "id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "run_id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                "request_key": "historical-qa",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "choice": "approve",
                  "reviewer": "qms-qa",
                  "decided_at": "2026-11-30T06:26:10.938868+00:00",
                  "reason": "합성 이전 스키마의 QA 기록",
                  "gate": {
                    "can_approve": true,
                    "blockers": [],
                    "review_token": "67eb1b5e02b4d954a66252b364928e2984b8cf010cdf59ff3fbad4f2c37efe8f",
                    "setting": {
                      "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": null,
                      "epoch": 0
                    }
                  },
                  "change": {
                    "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "revision": 1,
                    "parent_id": null,
                    "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                    "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                    "effective_from": "2026-11-24",
                    "creator": "qms-author",
                    "snapshot": {
                      "request": {
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "effective_from": "2026-11-24",
                        "feature": "reporting_initial_deadline",
                        "reason": "가상 기존 소프트웨어 검증 기록",
                        "requirement_ids": [
                          "REQ-SW-DUE-001",
                          "REQ-SW-DUE-002",
                          "REQ-SW-DUE-003"
                        ],
                        "preservation_case_ids": [
                          "243195d1-edb9-432b-b499-a3a3954696af"
                        ],
                        "reviewer": "qms-author"
                      },
                      "requirements": [
                        {
                          "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "preservation_cases": [
                        {
                          "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                          "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                            "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                            "calculation_evidence_refs": [
                              {
                                "id": "1869ff72-1916-4206-8404-c97386583287",
                                "revision": 1
                              }
                            ],
                            "reviewer": "legacy-qa",
                            "approved_at": "2026-11-30T06:26:10.938868+00:00",
                            "change_reason": "합성 기존 산정 근거 보존"
                          }
                        }
                      ],
                      "configuration": {
                        "baseline": {
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "created_at": "2026-11-30T06:26:10.938868+00:00"
                  },
                  "run": {
                    "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                    "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "request_key": "historical-source-run",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                      "configuration": {
                        "baseline": {
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                            "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                            "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                            "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                            "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                          },
                          "expected": {
                            "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                              "calculation_evidence_refs": [
                                {
                                  "id": "1869ff72-1916-4206-8404-c97386583287",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-11-30T06:26:10.938868+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "actual": {
                            "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                              "calculation_evidence_refs": [
                                {
                                  "id": "1869ff72-1916-4206-8404-c97386583287",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                        "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                        "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                        "executor": "server-contract-tests-v1",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "executed_at": "2026-11-30T06:26:10.938868+00:00",
                      "executor_account": "qms-author",
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-11-30T06:26:10.938868+00:00"
                  },
                  "unresolved": [],
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "runs": [
              {
                "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "request_key": "historical-source-run",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                        "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                        "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                        "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                      },
                      "expected": {
                        "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                            "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                          "calculation_evidence_refs": [
                            {
                              "id": "1869ff72-1916-4206-8404-c97386583287",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-11-30T06:26:10.938868+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "actual": {
                        "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                            "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                          "calculation_evidence_refs": [
                            {
                              "id": "1869ff72-1916-4206-8404-c97386583287",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                    "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                    "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                    "executor": "server-contract-tests-v1",
                    "watermark": "가상 제품 · 내부 검증 예시"
                  },
                  "executed_at": "2026-11-30T06:26:10.938868+00:00",
                  "executor_account": "qms-author",
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              }
            ]
          },
          "schema_version": "0025",
          "rows": [
            {
              "evidence_catalog": [],
              "rule_catalog": {
                "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "code": "MIGRATION-RULE",
                "version": 2,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
              "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
              "market": "KR",
              "deadline": {
                "id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
                "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "version": 1,
                "phase": "initial",
                "rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                    "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "6e4cb95c-58bf-440b-8202-94cc806d7ccb",
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "3584e460-39e6-4d7e-9029-02e12ec6e2e9",
                "source_snapshot": {
                  "id": "3584e460-39e6-4d7e-9029-02e12ec6e2e9",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "6e4cb95c-58bf-440b-8202-94cc806d7ccb",
                  "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "9383e72b-202d-5640-9515-4888e634b0fb",
                "deadline_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
                "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                  "id": "1869ff72-1916-4206-8404-c97386583287",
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
                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
              "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
              "market": "KR",
              "deadline": {
                "id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
                "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "version": 1,
                "phase": "initial",
                "rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "743fd7f1-27f1-4886-85c2-7a72cc0aa081",
                  "calculation_evidence_refs": [
                    {
                      "id": "1869ff72-1916-4206-8404-c97386583287",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "086f759a-f71d-48f3-b48d-2c5b153f7a1d",
                "source_snapshot": {
                  "id": "086f759a-f71d-48f3-b48d-2c5b153f7a1d",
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
                  "1869ff72-1916-4206-8404-c97386583287"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "743fd7f1-27f1-4886-85c2-7a72cc0aa081",
                  "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c57fdc83-6608-54ad-a9d5-b2185e657f7c",
                "deadline_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
                "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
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
                  "id": "1869ff72-1916-4206-8404-c97386583287",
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
                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
              "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
              "market": "KR",
              "deadline": {
                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                "version": 1,
                "phase": "initial",
                "rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                  "calculation_evidence_refs": [
                    {
                      "id": "1869ff72-1916-4206-8404-c97386583287",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "243195d1-edb9-432b-b499-a3a3954696af",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "015727c6-cc91-4f16-8a04-71c169bbb56f",
                "source_snapshot": {
                  "id": "015727c6-cc91-4f16-8a04-71c169bbb56f",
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
                  "1869ff72-1916-4206-8404-c97386583287"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                  "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "83e8ba1a-f4e6-5680-832f-28df6eca4b29",
                "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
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
              "deadline_id": "f1200b24-3067-4204-916c-e982e5895eb7",
              "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
              "market": "KR",
              "deadline": {
                "id": "f1200b24-3067-4204-916c-e982e5895eb7",
                "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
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
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "c6f88941-25aa-4bd4-89e2-79794d38e000",
                "source_snapshot": {
                  "id": "c6f88941-25aa-4bd4-89e2-79794d38e000",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c9f3dc19-6dde-54c3-9a80-fca0407c4ce7",
                "deadline_id": "f1200b24-3067-4204-916c-e982e5895eb7",
                "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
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
            "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
            "21392cf0-6351-4b05-a178-eeb30102ba9f",
            "216c5695-491f-4183-85fd-9ef4bcff8e2f",
            "243195d1-edb9-432b-b499-a3a3954696af"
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
                "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "active_change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "epoch": 1
              }
            ],
            "changes": [
              {
                "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "revision": 1,
                "parent_id": null,
                "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "effective_from": "2026-11-24",
                "creator": "qms-author",
                "snapshot": {
                  "request": {
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                    "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                    "effective_from": "2026-11-24",
                    "feature": "reporting_initial_deadline",
                    "reason": "가상 기존 소프트웨어 검증 기록",
                    "requirement_ids": [
                      "REQ-SW-DUE-001",
                      "REQ-SW-DUE-002",
                      "REQ-SW-DUE-003"
                    ],
                    "preservation_case_ids": [
                      "243195d1-edb9-432b-b499-a3a3954696af"
                    ],
                    "reviewer": "qms-author"
                  },
                  "requirements": [
                    {
                      "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                      "identifier": "REQ-SW-DUE-003",
                      "version": 1,
                      "title": "기산 정보 누락 시 미확정",
                      "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                      "mandatory": true
                    }
                  ],
                  "preservation_cases": [
                    {
                      "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                      "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                            "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                            "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                        "calculation_evidence_refs": [
                          {
                            "id": "1869ff72-1916-4206-8404-c97386583287",
                            "revision": 1
                          }
                        ],
                        "reviewer": "legacy-qa",
                        "approved_at": "2026-11-30T06:26:10.938868+00:00",
                        "change_reason": "합성 기존 산정 근거 보존"
                      }
                    }
                  ],
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              }
            ],
            "applications": [
              {
                "id": "c26096b0-0bdf-4fee-84f4-04a6ce5beb2c",
                "setting_id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "decision_id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                "request_key": "historical-applied",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "applied_at": "2026-11-30T06:26:10.938868+00:00",
                  "decision": {
                    "id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                    "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "run_id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                    "request_key": "historical-qa",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "choice": "approve",
                      "reviewer": "qms-qa",
                      "decided_at": "2026-11-30T06:26:10.938868+00:00",
                      "reason": "합성 이전 스키마의 QA 기록",
                      "gate": {
                        "can_approve": true,
                        "blockers": [],
                        "review_token": "67eb1b5e02b4d954a66252b364928e2984b8cf010cdf59ff3fbad4f2c37efe8f",
                        "setting": {
                          "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "KR",
                          "active_change_id": null,
                          "epoch": 0
                        }
                      },
                      "change": {
                        "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "revision": 1,
                        "parent_id": null,
                        "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "effective_from": "2026-11-24",
                        "creator": "qms-author",
                        "snapshot": {
                          "request": {
                            "product_id": "IVD-HIV-DEMO",
                            "market": "KR",
                            "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                            "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                            "effective_from": "2026-11-24",
                            "feature": "reporting_initial_deadline",
                            "reason": "가상 기존 소프트웨어 검증 기록",
                            "requirement_ids": [
                              "REQ-SW-DUE-001",
                              "REQ-SW-DUE-002",
                              "REQ-SW-DUE-003"
                            ],
                            "preservation_case_ids": [
                              "243195d1-edb9-432b-b499-a3a3954696af"
                            ],
                            "reviewer": "qms-author"
                          },
                          "requirements": [
                            {
                              "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                              "identifier": "REQ-SW-DUE-003",
                              "version": 1,
                              "title": "기산 정보 누락 시 미확정",
                              "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                              "mandatory": true
                            }
                          ],
                          "preservation_cases": [
                            {
                              "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                              "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                  "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                "calculation_evidence_refs": [
                                  {
                                    "id": "1869ff72-1916-4206-8404-c97386583287",
                                    "revision": 1
                                  }
                                ],
                                "reviewer": "legacy-qa",
                                "approved_at": "2026-11-30T06:26:10.938868+00:00",
                                "change_reason": "합성 기존 산정 근거 보존"
                              }
                            }
                          ],
                          "configuration": {
                            "baseline": {
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "created_at": "2026-11-30T06:26:10.938868+00:00"
                      },
                      "run": {
                        "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                        "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                        "request_key": "historical-source-run",
                        "request_hash": "synthetic-fixture",
                        "snapshot": {
                          "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                          "configuration": {
                            "baseline": {
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                              "identifier": "REQ-SW-DUE-001",
                              "version": 1,
                              "title": "신규 건 적용 시작일 경계",
                              "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                              "mandatory": true
                            },
                            {
                              "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                              "identifier": "REQ-SW-DUE-002",
                              "version": 1,
                              "title": "기존 확정 기한 보존",
                              "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                              "mandatory": true
                            },
                            {
                              "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                                "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                                "due_at": "2026-11-24T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                                "due_at": "2026-11-26T10:00:00+09:00"
                              },
                              "actual": {
                                "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                                "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                              },
                              "expected": {
                                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "1869ff72-1916-4206-8404-c97386583287",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                                  "change_reason": "합성 기존 산정 근거 보존"
                                }
                              },
                              "actual": {
                                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                                  "calculation_evidence_refs": [
                                    {
                                      "id": "1869ff72-1916-4206-8404-c97386583287",
                                      "revision": 1
                                    }
                                  ],
                                  "reviewer": "legacy-qa",
                                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                            "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                            "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                            "executor": "server-contract-tests-v1",
                            "watermark": "가상 제품 · 내부 검증 예시"
                          },
                          "executed_at": "2026-11-30T06:26:10.938868+00:00",
                          "executor_account": "qms-author",
                          "watermark": "가상 제품 · 내부 검증 예시"
                        },
                        "created_at": "2026-11-30T06:26:10.938868+00:00"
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
                "id": "bb18dd4e-6145-4428-b12b-72e045eb9c7f",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "run_id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                "request_key": "historical-qa",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "choice": "approve",
                  "reviewer": "qms-qa",
                  "decided_at": "2026-11-30T06:26:10.938868+00:00",
                  "reason": "합성 이전 스키마의 QA 기록",
                  "gate": {
                    "can_approve": true,
                    "blockers": [],
                    "review_token": "67eb1b5e02b4d954a66252b364928e2984b8cf010cdf59ff3fbad4f2c37efe8f",
                    "setting": {
                      "id": "b9327812-8021-4ede-a4fa-0696d70d7755",
                      "product_id": "IVD-HIV-DEMO",
                      "market": "KR",
                      "active_change_id": null,
                      "epoch": 0
                    }
                  },
                  "change": {
                    "id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "KR",
                    "family_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "revision": 1,
                    "parent_id": null,
                    "baseline_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                    "candidate_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                    "effective_from": "2026-11-24",
                    "creator": "qms-author",
                    "snapshot": {
                      "request": {
                        "product_id": "IVD-HIV-DEMO",
                        "market": "KR",
                        "baseline_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "candidate_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "effective_from": "2026-11-24",
                        "feature": "reporting_initial_deadline",
                        "reason": "가상 기존 소프트웨어 검증 기록",
                        "requirement_ids": [
                          "REQ-SW-DUE-001",
                          "REQ-SW-DUE-002",
                          "REQ-SW-DUE-003"
                        ],
                        "preservation_case_ids": [
                          "243195d1-edb9-432b-b499-a3a3954696af"
                        ],
                        "reviewer": "qms-author"
                      },
                      "requirements": [
                        {
                          "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
                          "identifier": "REQ-SW-DUE-003",
                          "version": 1,
                          "title": "기산 정보 누락 시 미확정",
                          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
                          "mandatory": true
                        }
                      ],
                      "preservation_cases": [
                        {
                          "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                          "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                              "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                            "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                            "calculation_evidence_refs": [
                              {
                                "id": "1869ff72-1916-4206-8404-c97386583287",
                                "revision": 1
                              }
                            ],
                            "reviewer": "legacy-qa",
                            "approved_at": "2026-11-30T06:26:10.938868+00:00",
                            "change_reason": "합성 기존 산정 근거 보존"
                          }
                        }
                      ],
                      "configuration": {
                        "baseline": {
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "created_at": "2026-11-30T06:26:10.938868+00:00"
                  },
                  "run": {
                    "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                    "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                    "request_key": "historical-source-run",
                    "request_hash": "synthetic-fixture",
                    "snapshot": {
                      "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                      "configuration": {
                        "baseline": {
                          "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                          "identifier": "REQ-SW-DUE-001",
                          "version": 1,
                          "title": "신규 건 적용 시작일 경계",
                          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                          "mandatory": true
                        },
                        {
                          "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                          "identifier": "REQ-SW-DUE-002",
                          "version": 1,
                          "title": "기존 확정 기한 보존",
                          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                          "mandatory": true
                        },
                        {
                          "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                            "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                            "due_at": "2026-11-24T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                            "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                            "due_at": "2026-11-26T10:00:00+09:00"
                          },
                          "actual": {
                            "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                            "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                            "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                          },
                          "expected": {
                            "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                              "calculation_evidence_refs": [
                                {
                                  "id": "1869ff72-1916-4206-8404-c97386583287",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-11-30T06:26:10.938868+00:00",
                              "change_reason": "합성 기존 산정 근거 보존"
                            }
                          },
                          "actual": {
                            "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                                  "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                                  "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                              "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                              "calculation_evidence_refs": [
                                {
                                  "id": "1869ff72-1916-4206-8404-c97386583287",
                                  "revision": 1
                                }
                              ],
                              "reviewer": "legacy-qa",
                              "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                        "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                        "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                        "executor": "server-contract-tests-v1",
                        "watermark": "가상 제품 · 내부 검증 예시"
                      },
                      "executed_at": "2026-11-30T06:26:10.938868+00:00",
                      "executor_account": "qms-author",
                      "watermark": "가상 제품 · 내부 검증 예시"
                    },
                    "created_at": "2026-11-30T06:26:10.938868+00:00"
                  },
                  "unresolved": [],
                  "watermark": "가상 제품 · 내부 검증 예시"
                }
              }
            ],
            "runs": [
              {
                "id": "83d1fccb-97cc-49ba-bb3d-826d0aca2167",
                "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                "request_key": "historical-source-run",
                "request_hash": "synthetic-fixture",
                "snapshot": {
                  "change_id": "3ab4e435-62b0-413d-a054-b5f5736769a8",
                  "configuration": {
                    "baseline": {
                      "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                      "id": "92997a73-bacb-4926-8acf-52f242e976fb",
                      "identifier": "REQ-SW-DUE-001",
                      "version": 1,
                      "title": "신규 건 적용 시작일 경계",
                      "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
                      "mandatory": true
                    },
                    {
                      "id": "127e990e-076b-4481-b165-1ba632d16bc8",
                      "identifier": "REQ-SW-DUE-002",
                      "version": 1,
                      "title": "기존 확정 기한 보존",
                      "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
                      "mandatory": true
                    },
                    {
                      "id": "d1d2f5e7-1279-4d6b-bd82-1640ba37b8fb",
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
                        "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                        "due_at": "2026-11-24T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                        "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                        "due_at": "2026-11-26T10:00:00+09:00"
                      },
                      "actual": {
                        "selected_rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                          "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                        "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                        "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54"
                      },
                      "expected": {
                        "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                            "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                          "calculation_evidence_refs": [
                            {
                              "id": "1869ff72-1916-4206-8404-c97386583287",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-11-30T06:26:10.938868+00:00",
                          "change_reason": "합성 기존 산정 근거 보존"
                        }
                      },
                      "actual": {
                        "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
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
                            "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                              "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                              "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                          "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                          "calculation_evidence_refs": [
                            {
                              "id": "1869ff72-1916-4206-8404-c97386583287",
                              "revision": 1
                            }
                          ],
                          "reviewer": "legacy-qa",
                          "approved_at": "2026-11-30T06:26:10.938868+00:00",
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
                    "code_sha256": "c7d24b1318c06c25e45bffafbc1047e1e5620557b3c835c43c89b725ec6e3bc6",
                    "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
                    "executor": "server-contract-tests-v1",
                    "watermark": "가상 제품 · 내부 검증 예시"
                  },
                  "executed_at": "2026-11-30T06:26:10.938868+00:00",
                  "executor_account": "qms-author",
                  "watermark": "가상 제품 · 내부 검증 예시"
                },
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              }
            ]
          },
          "schema_version": "0026",
          "rows": [
            {
              "evidence_catalog": [],
              "rule_catalog": {
                "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "code": "MIGRATION-RULE",
                "version": 2,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
              "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
              "market": "KR",
              "deadline": {
                "id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
                "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "version": 1,
                "phase": "initial",
                "rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                    "id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "6e4cb95c-58bf-440b-8202-94cc806d7ccb",
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "3584e460-39e6-4d7e-9029-02e12ec6e2e9",
                "source_snapshot": {
                  "id": "3584e460-39e6-4d7e-9029-02e12ec6e2e9",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "6e4cb95c-58bf-440b-8202-94cc806d7ccb",
                  "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "9383e72b-202d-5640-9515-4888e634b0fb",
                "deadline_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
                "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": {
                "id": "9383e72b-202d-5640-9515-4888e634b0fb",
                "deadline_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
                "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "e027e8ca-10c8-4215-8d57-17d6a6464478",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              }
            },
            {
              "evidence_catalog": [
                {
                  "id": "1869ff72-1916-4206-8404-c97386583287",
                  "product_id": "IVD-HIV-DEMO",
                  "evidence_key": "legacy-calc-proof",
                  "revision": 1,
                  "title": "가상 산정 증빙",
                  "summary": "가상 제품 · 내부 검증 예시",
                  "citation": "synthetic://calculation",
                  "previous_id": null
                },
                {
                  "id": "BROKEN-EVIDENCE",
                  "missing_or_invalid_scope": true
                }
              ],
              "rule_catalog": {
                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
              "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
              "market": "KR",
              "deadline": {
                "id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
                "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "version": 1,
                "phase": "initial",
                "rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "743fd7f1-27f1-4886-85c2-7a72cc0aa081",
                  "calculation_evidence_refs": [
                    {
                      "id": "1869ff72-1916-4206-8404-c97386583287",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "086f759a-f71d-48f3-b48d-2c5b153f7a1d",
                "source_snapshot": {
                  "id": "086f759a-f71d-48f3-b48d-2c5b153f7a1d",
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
                  "BROKEN-EVIDENCE"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "743fd7f1-27f1-4886-85c2-7a72cc0aa081",
                  "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c57fdc83-6608-54ad-a9d5-b2185e657f7c",
                "deadline_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
                "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": {
                "id": "c57fdc83-6608-54ad-a9d5-b2185e657f7c",
                "deadline_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
                "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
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
                  "id": "1869ff72-1916-4206-8404-c97386583287",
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
                "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "code": "MIGRATION-RULE",
                "version": 1,
                "market": "KR",
                "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "calendar_id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                    "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                    "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
              "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
              "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
              "market": "KR",
              "deadline": {
                "id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                "version": 1,
                "phase": "initial",
                "rule_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "snapshot": {
                  "status": "confirmed",
                  "label": "검토 승인 기준으로 산정",
                  "missing": [],
                  "basis_at": "2026-11-23T10:00:00+09:00",
                  "basis_source": "awareness",
                  "basis_overridden": false,
                  "due_at": "2099-01-01T10:00:00+09:00",
                  "due_at_utc": "2026-11-24T01:00:00+00:00",
                  "time_inputs": {
                    "received_on": "2026-11-23",
                    "awareness_at": "2026-11-23T10:00:00+09:00"
                  },
                  "rule": {
                    "id": "cb12d331-f451-4aff-a5e6-806913914bb4",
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
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "id": "286fe91a-32a4-4a43-a3c5-4fda16dc73b3",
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
                  "calculation_decision_id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                  "calculation_evidence_refs": [
                    {
                      "id": "1869ff72-1916-4206-8404-c97386583287",
                      "revision": 1
                    }
                  ],
                  "reviewer": "legacy-qa",
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "243195d1-edb9-432b-b499-a3a3954696af",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "015727c6-cc91-4f16-8a04-71c169bbb56f",
                "source_snapshot": {
                  "id": "015727c6-cc91-4f16-8a04-71c169bbb56f",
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
                  "1869ff72-1916-4206-8404-c97386583287"
                ],
                "followup_pending": 0,
                "epoch": 0,
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [
                {
                  "id": "2e6a8550-8153-4e16-9bf0-b12fe7ee5f6a",
                  "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                  "version": 1,
                  "basis_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                  "snapshot": {
                    "decision": "required",
                    "reviewer": "legacy-qa",
                    "reason": "합성 기존 검토 기록",
                    "basis": {
                      "id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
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
                      "1869ff72-1916-4206-8404-c97386583287"
                    ]
                  }
                }
              ],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "83e8ba1a-f4e6-5680-832f-28df6eca4b29",
                "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
                    "revision": 1
                  }
                ],
                "review_status": "linked",
                "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치",
                "source_revision": "0026"
              },
              "provenance": {
                "id": "83e8ba1a-f4e6-5680-832f-28df6eca4b29",
                "deadline_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
                "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
                "product_id": "IVD-HIV-DEMO",
                "market": "KR",
                "rule_revision_id": "cb12d331-f451-4aff-a5e6-806913914bb4",
                "basis_revision_id": "34e2edba-1d9d-43c8-8e5c-67f11b858de9",
                "evidence_revisions": [
                  {
                    "id": "1869ff72-1916-4206-8404-c97386583287",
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
              "deadline_id": "f1200b24-3067-4204-916c-e982e5895eb7",
              "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
              "market": "KR",
              "deadline": {
                "id": "f1200b24-3067-4204-916c-e982e5895eb7",
                "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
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
                  "approved_at": "2026-11-30T06:26:10.938868+00:00",
                  "change_reason": "합성 기존 산정 근거 보존"
                }
              },
              "case": {
                "id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
                "product_id": "IVD-HIV-DEMO",
                "source_kind": "complaint",
                "source_id": "c6f88941-25aa-4bd4-89e2-79794d38e000",
                "source_snapshot": {
                  "id": "c6f88941-25aa-4bd4-89e2-79794d38e000",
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
                "created_at": "2026-11-30T06:26:10.938868+00:00"
              },
              "decisions": [],
              "reports": [],
              "submissions": [],
              "expected_provenance": {
                "id": "c9f3dc19-6dde-54c3-9a80-fca0407c4ce7",
                "deadline_id": "f1200b24-3067-4204-916c-e982e5895eb7",
                "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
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
                "id": "c9f3dc19-6dde-54c3-9a80-fca0407c4ce7",
                "deadline_id": "f1200b24-3067-4204-916c-e982e5895eb7",
                "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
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
            "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
            "21392cf0-6351-4b05-a178-eeb30102ba9f",
            "216c5695-491f-4183-85fd-9ef4bcff8e2f",
            "243195d1-edb9-432b-b499-a3a3954696af"
          ],
          "case_count": 4,
          "deadline_count": 4,
          "confirmed_count": 3,
          "broken_references": [
            {
              "target_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
              "field": "evidence_ids",
              "reference_id": "BROKEN-EVIDENCE",
              "reason": "끊어졌거나 다른 건의 승인·근거 참조"
            }
          ],
          "watermark": "가상 제품 · 데이터 전환 검증 예시"
        },
        "classifications": [
          {
            "target_id": "28dad52a-5a3c-464b-83b8-48cb6904a567",
            "case_id": "21392cf0-6351-4b05-a178-eeb30102ba9f",
            "category": "예상된 변경",
            "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
          },
          {
            "target_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
            "case_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
            "category": "불일치",
            "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
          },
          {
            "target_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
            "case_id": "243195d1-edb9-432b-b499-a3a3954696af",
            "category": "불일치",
            "reason": "기존 산정 FK·아카이브 규칙·근거 개정본 대조 일치"
          },
          {
            "target_id": "f1200b24-3067-4204-916c-e982e5895eb7",
            "case_id": "03a0177c-9712-47d7-b2c2-e2b9b97e2104",
            "category": "확인 필요",
            "reason": "과거 산정 근거 확인 필요: 과거 규칙 스냅샷 없음"
          }
        ],
        "mismatches": [
          {
            "target_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
            "field": "case.evidence_ids",
            "expected": [
              "1869ff72-1916-4206-8404-c97386583287"
            ],
            "actual": [
              "BROKEN-EVIDENCE"
            ]
          },
          {
            "target_id": "8ce9663f-066c-47c8-a94e-12acaeb4be3b",
            "field": "evidence_catalog",
            "expected": [
              {
                "id": "1869ff72-1916-4206-8404-c97386583287",
                "product_id": "IVD-HIV-DEMO",
                "evidence_key": "legacy-calc-proof",
                "revision": 1,
                "title": "가상 산정 증빙",
                "summary": "가상 제품 · 내부 검증 예시",
                "citation": "synthetic://calculation",
                "previous_id": null
              }
            ],
            "actual": [
              {
                "id": "1869ff72-1916-4206-8404-c97386583287",
                "product_id": "IVD-HIV-DEMO",
                "evidence_key": "legacy-calc-proof",
                "revision": 1,
                "title": "가상 산정 증빙",
                "summary": "가상 제품 · 내부 검증 예시",
                "citation": "synthetic://calculation",
                "previous_id": null
              },
              {
                "id": "BROKEN-EVIDENCE",
                "missing_or_invalid_scope": true
              }
            ]
          },
          {
            "target_id": "9ab5ae66-5915-42c8-8755-cda72a886d54",
            "field": "deadline.snapshot.due_at",
            "expected": "2026-11-24T10:00:00+09:00",
            "actual": "2099-01-01T10:00:00+09:00"
          },
          {
            "target_id": "216c5695-491f-4183-85fd-9ef4bcff8e2f",
            "field": "evidence_ids",
            "expected": "유효한 동일 건·범위의 참조",
            "actual": "BROKEN-EVIDENCE",
            "reason": "끊어졌거나 다른 건의 승인·근거 참조"
          }
        ],
        "counts": {
          "보존": 0,
          "예상된 변경": 1,
          "확인 필요": 1,
          "불일치": 2
        },
        "mismatch_count": 4,
        "new_case_api": {
          "passed": true,
          "actual": {
            "status": "confirmed",
            "due_at": "2026-11-26T10:00:00+09:00",
            "rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478"
          },
          "expected": {
            "status": "confirmed",
            "due_at": "2026-11-26T10:00:00+09:00",
            "rule_id": "e027e8ca-10c8-4215-8d57-17d6a6464478"
          },
          "case_id": "784ee96d-c0f0-41a8-b458-418d90a32562",
          "deadline_id": "d8e8885a-52cc-445d-8eb2-af19daee7316",
          "request_path": "POST /ivd/reporting-cases",
          "method": "actual FastAPI TestClient in isolated process",
          "watermark": "가상 제품 · 데이터 전환 검증 예시",
          "process_exit_code": 0,
          "database_file": "probe-a733ee76-78d1-4ac8-973a-095d2ec25289.db",
          "database_sha256": "7a7e7dfc110d12899faf658cf4fcc266d47c6522a6435d510db2e50f4f9781b2"
        },
        "code_commit": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
        "validation_code_sha256": "27830cd7b153eb66a5c66d539b6ccd69aebe7681b0260cb34644679619c858e6",
        "reviewer": "qms-qa",
        "executed_at": "2026-11-30T06:26:16.321839+00:00",
        "watermark": "가상 제품 · 데이터 전환 검증 예시"
      },
      "created_at": "2026-11-30T06:26:16.321839+00:00"
    }
  ],
  "recoveries": [],
  "decisions": []
}
```
