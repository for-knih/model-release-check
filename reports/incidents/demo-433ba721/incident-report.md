# AI 품질 사고 · 합성 데이터 · 모의 평가

가상 제품 · 검토용 예시

```json
{
  "id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
  "product_id": "IVD-HIV-DEMO",
  "market": "EU",
  "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
  "plan_revision_id": "5085786c-b3f6-4e79-8e6f-672def719c3a",
  "first_draft_id": "78aad02a-93a0-48a2-84ce-1415de612b8e",
  "status": "closed",
  "owner": "합성 조사 담당",
  "due_date": "2026-12-10",
  "snapshot": {
    "error_type": "missing_impact",
    "reason": "필수 로트 적용 누락",
    "observed_facts": [],
    "cause_hypotheses": [],
    "confirmed_cause": null,
    "capa_ids": []
  },
  "created_at": "2026-11-30T00:47:50.941573+00:00",
  "watermark": "합성 데이터 · 모의 평가",
  "corrective_evaluations": [
    {
      "evaluation_id": "bd0cf1f0-62e4-4e61-911a-809a966e45c3",
      "version_id": "6f61599e-f90e-4e90-b2b3-2288b9fdd9dd",
      "dataset_id": "341a601f-4dba-4a57-9af2-cd9071d9492e",
      "mandatory_cases": [
        {
          "case_id": "3687aabf-c383-4176-aae1-7a95278f4764",
          "schema_pass": true,
          "missing_impact_item_ids": [
            "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2"
          ],
          "extra_impact_item_ids": [],
          "outside_evidence_count": 0,
          "missing_expected_evidence_ids": [],
          "validation_errors": [],
          "structural_pass": false,
          "source_human_judgement": "does_not_support",
          "new_explanation_judgement": "not_assessed",
          "judgement_note": "원본 초안의 QA 판단만 보존합니다. 새 응답의 의미 적합성은 자동 채점하지 않습니다."
        }
      ],
      "regressed_case_ids": [
        "3687aabf-c383-4176-aae1-7a95278f4764",
        "fc092001-6307-4879-994b-3e6f93181068"
      ],
      "incident_blockers": [
        {
          "code": "incident_mandatory_failed",
          "case_id": "3687aabf-c383-4176-aae1-7a95278f4764",
          "reason": "사고 필수 사례 미포함·실패·신규 회귀"
        }
      ]
    },
    {
      "evaluation_id": "61d87ddb-18fc-4410-b0ae-1b8a8badcfe6",
      "version_id": "d875cfc3-5471-4ba4-83b7-c333d6047a9f",
      "dataset_id": "341a601f-4dba-4a57-9af2-cd9071d9492e",
      "mandatory_cases": [
        {
          "case_id": "3687aabf-c383-4176-aae1-7a95278f4764",
          "schema_pass": true,
          "missing_impact_item_ids": [],
          "extra_impact_item_ids": [],
          "outside_evidence_count": 0,
          "missing_expected_evidence_ids": [],
          "validation_errors": [],
          "structural_pass": true,
          "source_human_judgement": "does_not_support",
          "new_explanation_judgement": "not_assessed",
          "judgement_note": "원본 초안의 QA 판단만 보존합니다. 새 응답의 의미 적합성은 자동 채점하지 않습니다."
        }
      ],
      "regressed_case_ids": [],
      "incident_blockers": []
    }
  ],
  "impact_count": 2,
  "targets": [
    {
      "id": "fe4bd102-5ab6-48d8-b4e6-3ba3121f05dc",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "draft_id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
      "state": "completed",
      "snapshot": {
        "original": {
          "draft_id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
          "draft_snapshot": {
            "status": "valid",
            "items": [
              {
                "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                "evidence_ids": [
                  "7e953f14-8941-4f56-9042-fb7faa08d926",
                  "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                  "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                ],
                "missing_information": [],
                "citations": [
                  {
                    "kind": "document",
                    "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "revision": 1,
                    "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                    "citation": "가상://검토",
                    "market": "EU"
                  }
                ],
                "content_validated": false
              }
            ],
            "errors": [],
            "schema_pass": true,
            "schema_valid_items": 1,
            "total_items": 1,
            "invalid_evidence_count": 0,
            "predicted_document_ids": [
              "7e953f14-8941-4f56-9042-fb7faa08d926"
            ],
            "content_review": "미검증 · 검토자 대조 필요",
            "raw": {
              "items": [
                {
                  "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                  "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                  "evidence_ids": [
                    "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                  ],
                  "missing_information": [],
                  "citations": [
                    {
                      "kind": "document",
                      "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "section": "labeling",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "revision": 1,
                      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                      "citation": "가상://검토",
                      "market": "EU"
                    }
                  ],
                  "content_validated": false
                }
              ]
            },
            "draft_config": {
              "provider": "mock",
              "mock_omit_lot_reason": false,
              "mock_invalid_evidence": false
            },
            "method": "mock",
            "ai_used": false,
            "mock": true,
            "prompt_version": "prompt-limited",
            "model_id": "mock-impact-limited",
            "content_validated": false,
            "shadow_request_id": null,
            "processing_ms": 0.34220004454255104,
            "impact_item_ids": [
              "7e953f14-8941-4f56-9042-fb7faa08d926",
              "efbde193-8719-438d-9d3c-ae4c0d8063e5"
            ],
            "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
            "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
            "settings_snapshot": {
              "mode": "managed",
              "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
              "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
              "config": {
                "model_id": "mock-impact-limited",
                "prompt_revision": "prompt-limited",
                "prompt_text": "가상 검토용 근거 기반 설명",
                "response_schema_version": "impact-draft-v1",
                "inference": {
                  "provider": "mock",
                  "variant": "conditional_omit_lot",
                  "mock_delay_ms": 0,
                  "temperature": 0.0,
                  "max_tokens": 1000
                }
              }
            },
            "response_schema_version": "impact-draft-v1"
          },
          "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
          "review_version": 1,
          "assignment_id": "a93e31c7-bc27-4646-b486-ad1f3b59cabd",
          "plan_revision_id": "5085786c-b3f6-4e79-8e6f-672def719c3a",
          "references": {
            "7e953f14-8941-4f56-9042-fb7faa08d926": {
              "kind": "document",
              "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
              "section": "labeling",
              "revision": 1,
              "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
              "citation": "가상 메타데이터 HIV/labeling §1",
              "market": "EU"
            },
            "a9cb9a10-6096-424d-86f1-3712dec9e18c": {
              "kind": "evidence",
              "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
              "revision": 1,
              "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
              "citation": "가상://HIV/labeling/r1",
              "market": "EU"
            },
            "2a1d66ec-978b-4d37-a367-c7e6741b837f": {
              "kind": "evidence",
              "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
              "revision": 1,
              "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
              "citation": "가상://검토",
              "market": "EU"
            }
          },
          "decisions": {
            "7e953f14-8941-4f56-9042-fb7faa08d926": {
              "draft_id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
              "reviewer": "release-qa",
              "candidate_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
              "choice": "revise",
              "reason": "합성 QA 인용 원문 대조",
              "evidence_ids": [
                "7e953f14-8941-4f56-9042-fb7faa08d926"
              ],
              "decided_at": "2026-11-30T00:47:47.789236+00:00",
              "citations": [
                {
                  "kind": "document",
                  "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                  "section": "labeling",
                  "revision": 1,
                  "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 HIV/labeling §1",
                  "market": "EU"
                }
              ]
            }
          },
          "finals": [
            {
              "final_id": "496a3109-f0c2-4639-9ab5-b916ae026863",
              "export_id": "f5bbce79-dd5a-4f5c-a924-c48f65bdc898",
              "snapshot": {
                "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
                "version": 1,
                "change_id": "83ee1f27-3c24-459e-83c5-ca2874d8a554",
                "product_id": "IVD-HIV-DEMO",
                "market": "EU",
                "base_revision_id": "15c16c49-79f5-4dcc-9efc-ef801ce97f67",
                "baseline_package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                "baseline_package_version": 1,
                "changes": [],
                "document_changes": [
                  {
                    "field": "ifu_document",
                    "market": "EU",
                    "before": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "after": "71c2b8ab-9e5a-40d1-b191-e5ad75f975f7"
                  }
                ],
                "reason": "합성 설명서 변경 [LIMITED-LOT]",
                "selected_document_ids": [
                  "7e953f14-8941-4f56-9042-fb7faa08d926"
                ],
                "selected_documents": [
                  {
                    "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "labeling",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1"
                  }
                ],
                "candidates": [
                  {
                    "candidate_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "revision": 1,
                    "market": "EU",
                    "section": "labeling",
                    "reasons": [
                      {
                        "kind": "field_rule",
                        "rule_id": "63536ae9-5961-49eb-96b9-66f6877c2630",
                        "version": 1,
                        "field": "ifu_document",
                        "reason": "가상 내부 사용설명서 연결 규칙"
                      }
                    ],
                    "rule_ids": [
                      "63536ae9-5961-49eb-96b9-66f6877c2630"
                    ],
                    "linked_records": [
                      {
                        "kind": "distribution_plan",
                        "id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                        "version": 1,
                        "market": "EU",
                        "reason": "영향 문서 개정본을 실제 배포 계획이 참조함",
                        "record": {
                          "id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                          "family_id": "93acad1c-3bc9-4404-8c3e-0be6eda9992a",
                          "version": 1,
                          "product_id": "IVD-HIV-DEMO",
                          "market": "EU",
                          "document_type": "ifu",
                          "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                          "change_id": null,
                          "definition": {
                            "reviewer": "QA",
                            "product_id": "IVD-HIV-DEMO",
                            "market": "EU",
                            "document_type": "ifu",
                            "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                            "change_id": null,
                            "effective_from": "2026-11-20",
                            "effective_until": "2026-12-20",
                            "lot_ids": [
                              "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b"
                            ],
                            "departments": [
                              "생산",
                              "품질"
                            ],
                            "reason": "가상 승인 문서 배포",
                            "document": {
                              "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "product_id": "IVD-HIV-DEMO",
                              "section": "labeling",
                              "revision": 1,
                              "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                              "citation": "가상 메타데이터 HIV/labeling §1"
                            },
                            "package_version": 1,
                            "product_revision_id": "15c16c49-79f5-4dcc-9efc-ef801ce97f67",
                            "watermark": "가상 제품 · 검토용 예시"
                          },
                          "state": "ready",
                          "state_label": "적용 가능",
                          "confirmations": [
                            {
                              "id": "b262b871-1182-4bd0-8f8e-05a4f6ca4316",
                              "department": "생산",
                              "reviewer": "QA",
                              "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "confirmed_at": "2026-11-30T00:47:02.019756Z",
                              "registered_at": "2026-11-30T00:47:02.039524+00:00"
                            },
                            {
                              "id": "803de03d-b1e7-44c3-a9f2-af84fe44592f",
                              "department": "품질",
                              "reviewer": "QA",
                              "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "confirmed_at": "2026-11-30T00:47:02.066776Z",
                              "registered_at": "2026-11-30T00:47:02.066776+00:00"
                            }
                          ],
                          "missing_departments": [],
                          "conflicting_plan_ids": [],
                          "blockers": [],
                          "created_at": "2026-11-30T00:47:01.957265+00:00",
                          "history": [
                            {
                              "id": "756cf49f-c12d-4426-b393-18abf5f9ef65",
                              "kind": "planned",
                              "reviewer": "QA",
                              "reason": "가상 승인 문서 배포",
                              "previous_plan_id": null,
                              "created_at": "2026-11-30T00:47:01.957265+00:00"
                            },
                            {
                              "id": "bf476cf5-52c6-4d9b-b0b3-995a31bb6e0e",
                              "kind": "state_changed",
                              "reviewer": "QA",
                              "state": "pending",
                              "reason": "배포 확인 요청",
                              "created_at": "2026-11-30T00:47:02.004144+00:00"
                            },
                            {
                              "id": "b3f62c91-5acf-42d0-affc-fa89da25d8b0",
                              "kind": "department_confirmed",
                              "reviewer": "QA",
                              "department": "생산",
                              "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "confirmed_at": "2026-11-30T00:47:02.019756Z",
                              "created_at": "2026-11-30T00:47:02.039524+00:00"
                            },
                            {
                              "id": "d93c27d9-955f-4be7-8dee-c08e5ac979c1",
                              "kind": "department_confirmed",
                              "reviewer": "QA",
                              "department": "품질",
                              "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "confirmed_at": "2026-11-30T00:47:02.066776Z",
                              "created_at": "2026-11-30T00:47:02.066776+00:00"
                            },
                            {
                              "id": "bf84ec9f-eefe-4d48-af3f-b0d962b341fe",
                              "kind": "state_changed",
                              "reviewer": "QA",
                              "state": "ready",
                              "reason": "필수 부서 확인·범위 검토",
                              "created_at": "2026-11-30T00:47:02.098017+00:00"
                            },
                            {
                              "id": "b12db00a-2761-4635-a75b-929b4c125e27",
                              "kind": "application_recorded",
                              "application_id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                              "version": 1,
                              "reviewer": "QA",
                              "reason": "합성 작업 증빙 확인",
                              "previous_id": null,
                              "created_at": "2026-11-30T00:47:02.160956+00:00"
                            }
                          ]
                        }
                      },
                      {
                        "kind": "lot_application",
                        "id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                        "version": 1,
                        "market": "EU",
                        "reason": "해당 배포 계획의 로트 적용 기록 · 실제 개정본 불일치도 재검토 대상",
                        "record": {
                          "id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                          "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                          "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                          "document_type": "ifu",
                          "version": 1,
                          "previous_id": null,
                          "snapshot": {
                            "reviewer": "QA",
                            "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                            "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                            "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "work_date": "2026-11-30",
                            "evidence_ids": [
                              "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                            ],
                            "previous_id": null,
                            "reason": "합성 작업 증빙 확인",
                            "product_id": "IVD-HIV-DEMO",
                            "market": "EU",
                            "lot_number": "IMPACT-20e8a549",
                            "plan_version": 1,
                            "expected_document": {
                              "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "product_id": "IVD-HIV-DEMO",
                              "section": "labeling",
                              "revision": 1,
                              "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                              "citation": "가상 메타데이터 HIV/labeling §1"
                            },
                            "actual_document": {
                              "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "product_id": "IVD-HIV-DEMO",
                              "section": "labeling",
                              "revision": 1,
                              "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                              "citation": "가상 메타데이터 HIV/labeling §1"
                            },
                            "status": "matched",
                            "status_label": "일치",
                            "confirmed_at": "2026-11-30T00:47:02.145312+00:00"
                          },
                          "created_at": "2026-11-30T00:47:02.145312+00:00",
                          "reviews": []
                        }
                      }
                    ],
                    "evidence_ids": [
                      "a9cb9a10-6096-424d-86f1-3712dec9e18c"
                    ]
                  }
                ],
                "manual_candidates": [],
                "allowed_evidence": {
                  "7e953f14-8941-4f56-9042-fb7faa08d926": {
                    "kind": "document",
                    "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  },
                  "a9cb9a10-6096-424d-86f1-3712dec9e18c": {
                    "kind": "evidence",
                    "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "revision": 1,
                    "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "market": "EU"
                  },
                  "2a1d66ec-978b-4d37-a367-c7e6741b837f": {
                    "kind": "evidence",
                    "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                    "citation": "가상://검토",
                    "market": "EU"
                  }
                },
                "rule_versions": [
                  {
                    "id": "63536ae9-5961-49eb-96b9-66f6877c2630",
                    "field": "ifu_document",
                    "market": "EU",
                    "section": "labeling",
                    "version": 1,
                    "reason": "가상 내부 사용설명서 연결 규칙"
                  },
                  {
                    "id": "8c46be32-4c6c-46ab-99ec-da3d0d3d85f1",
                    "field": "name",
                    "market": "EU",
                    "section": "overview",
                    "version": 1,
                    "reason": "가상 개요서 명칭 규칙"
                  }
                ],
                "registry": {
                  "product_revision": 1,
                  "package_head": 1,
                  "rules": [
                    {
                      "id": "63536ae9-5961-49eb-96b9-66f6877c2630",
                      "field": "ifu_document",
                      "market": "EU",
                      "section": "labeling",
                      "version": 1,
                      "reason": "가상 내부 사용설명서 연결 규칙"
                    },
                    {
                      "id": "8c46be32-4c6c-46ab-99ec-da3d0d3d85f1",
                      "field": "name",
                      "market": "EU",
                      "section": "overview",
                      "version": 1,
                      "reason": "가상 개요서 명칭 규칙"
                    }
                  ],
                  "plans": [
                    {
                      "id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                      "family_id": "93acad1c-3bc9-4404-8c3e-0be6eda9992a",
                      "version": 1,
                      "product_id": "IVD-HIV-DEMO",
                      "market": "EU",
                      "document_type": "ifu",
                      "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                      "change_id": null,
                      "definition": {
                        "reviewer": "QA",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "EU",
                        "document_type": "ifu",
                        "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                        "change_id": null,
                        "effective_from": "2026-11-20",
                        "effective_until": "2026-12-20",
                        "lot_ids": [
                          "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b"
                        ],
                        "departments": [
                          "생산",
                          "품질"
                        ],
                        "reason": "가상 승인 문서 배포",
                        "document": {
                          "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "package_version": 1,
                        "product_revision_id": "15c16c49-79f5-4dcc-9efc-ef801ce97f67",
                        "watermark": "가상 제품 · 검토용 예시"
                      },
                      "state": "ready",
                      "created_at": "2026-11-30T00:47:01.957265+00:00"
                    }
                  ],
                  "applications": [
                    {
                      "id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                      "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                      "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                      "document_type": "ifu",
                      "version": 1,
                      "previous_id": null,
                      "request_key": "actual",
                      "request_hash": "435c54b7350f7e81310d8f6e696e43b2231897fdd5ff3f6418ebf232651259db",
                      "snapshot": {
                        "reviewer": "QA",
                        "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                        "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                        "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "work_date": "2026-11-30",
                        "evidence_ids": [
                          "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                        ],
                        "previous_id": null,
                        "reason": "합성 작업 증빙 확인",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "EU",
                        "lot_number": "IMPACT-20e8a549",
                        "plan_version": 1,
                        "expected_document": {
                          "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "actual_document": {
                          "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "status": "matched",
                        "status_label": "일치",
                        "confirmed_at": "2026-11-30T00:47:02.145312+00:00"
                      },
                      "created_at": "2026-11-30T00:47:02.145312+00:00"
                    }
                  ],
                  "evidence_heads": {
                    "a9cb9a10-6096-424d-86f1-3712dec9e18c": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "2a1d66ec-978b-4d37-a367-c7e6741b837f": "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                  },
                  "document_heads": {
                    "performance": 1,
                    "intended_use": 1,
                    "labeling": 2,
                    "evidence_index": 1,
                    "overview": 1
                  }
                },
                "watermark": "가상 제품 · 검토용 예시",
                "decisions": {
                  "7e953f14-8941-4f56-9042-fb7faa08d926": {
                    "draft_id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
                    "reviewer": "release-qa",
                    "candidate_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "choice": "revise",
                    "reason": "합성 QA 인용 원문 대조",
                    "evidence_ids": [
                      "7e953f14-8941-4f56-9042-fb7faa08d926"
                    ],
                    "decided_at": "2026-11-30T00:47:47.789236+00:00",
                    "citations": [
                      {
                        "kind": "document",
                        "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "section": "labeling",
                        "revision": 1,
                        "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                        "citation": "가상 메타데이터 HIV/labeling §1",
                        "market": "EU"
                      }
                    ]
                  }
                },
                "drafts": [
                  {
                    "id": "78aad02a-93a0-48a2-84ce-1415de612b8e",
                    "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
                    "provider": "mock",
                    "snapshot": {
                      "status": "valid",
                      "items": [
                        {
                          "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                          "evidence_ids": [
                            "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                            "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                          ],
                          "missing_information": [],
                          "citations": [
                            {
                              "kind": "document",
                              "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "section": "labeling",
                              "revision": 1,
                              "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                              "citation": "가상 메타데이터 HIV/labeling §1",
                              "market": "EU"
                            },
                            {
                              "kind": "evidence",
                              "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                              "revision": 1,
                              "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                              "citation": "가상://HIV/labeling/r1",
                              "market": "EU"
                            },
                            {
                              "kind": "evidence",
                              "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                              "revision": 1,
                              "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                              "citation": "가상://검토",
                              "market": "EU"
                            }
                          ],
                          "content_validated": false
                        }
                      ],
                      "errors": [],
                      "schema_pass": true,
                      "schema_valid_items": 1,
                      "total_items": 1,
                      "invalid_evidence_count": 0,
                      "predicted_document_ids": [
                        "7e953f14-8941-4f56-9042-fb7faa08d926"
                      ],
                      "content_review": "미검증 · 검토자 대조 필요",
                      "raw": {
                        "items": [
                          {
                            "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                            "evidence_ids": [
                              "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                              "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                            ],
                            "missing_information": [],
                            "citations": [
                              {
                                "kind": "document",
                                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "section": "labeling",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                "citation": "가상 메타데이터 HIV/labeling §1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                "revision": 1,
                                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                                "citation": "가상://HIV/labeling/r1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                                "citation": "가상://검토",
                                "market": "EU"
                              }
                            ],
                            "content_validated": false
                          }
                        ]
                      },
                      "draft_config": {
                        "provider": "mock",
                        "mock_omit_lot_reason": false,
                        "mock_invalid_evidence": false
                      },
                      "method": "mock",
                      "ai_used": false,
                      "mock": true,
                      "prompt_version": "prompt-limited",
                      "model_id": "mock-impact-limited",
                      "content_validated": false,
                      "shadow_request_id": null,
                      "processing_ms": 0.20769995171576738,
                      "impact_item_ids": [
                        "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "efbde193-8719-438d-9d3c-ae4c0d8063e5"
                      ],
                      "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
                      "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                      "settings_snapshot": {
                        "mode": "managed",
                        "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                        "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
                        "config": {
                          "model_id": "mock-impact-limited",
                          "prompt_revision": "prompt-limited",
                          "prompt_text": "가상 검토용 근거 기반 설명",
                          "response_schema_version": "impact-draft-v1",
                          "inference": {
                            "provider": "mock",
                            "variant": "conditional_omit_lot",
                            "mock_delay_ms": 0,
                            "temperature": 0.0,
                            "max_tokens": 1000
                          }
                        }
                      },
                      "response_schema_version": "impact-draft-v1"
                    },
                    "created_at": "2026-11-30T00:47:40.629762+00:00"
                  },
                  {
                    "id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
                    "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
                    "provider": "mock",
                    "snapshot": {
                      "status": "valid",
                      "items": [
                        {
                          "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                          "evidence_ids": [
                            "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                            "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                          ],
                          "missing_information": [],
                          "citations": [
                            {
                              "kind": "document",
                              "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "section": "labeling",
                              "revision": 1,
                              "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                              "citation": "가상 메타데이터 HIV/labeling §1",
                              "market": "EU"
                            },
                            {
                              "kind": "evidence",
                              "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                              "revision": 1,
                              "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                              "citation": "가상://HIV/labeling/r1",
                              "market": "EU"
                            },
                            {
                              "kind": "evidence",
                              "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                              "revision": 1,
                              "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                              "citation": "가상://검토",
                              "market": "EU"
                            }
                          ],
                          "content_validated": false
                        }
                      ],
                      "errors": [],
                      "schema_pass": true,
                      "schema_valid_items": 1,
                      "total_items": 1,
                      "invalid_evidence_count": 0,
                      "predicted_document_ids": [
                        "7e953f14-8941-4f56-9042-fb7faa08d926"
                      ],
                      "content_review": "미검증 · 검토자 대조 필요",
                      "raw": {
                        "items": [
                          {
                            "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                            "evidence_ids": [
                              "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                              "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                            ],
                            "missing_information": [],
                            "citations": [
                              {
                                "kind": "document",
                                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "section": "labeling",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                "citation": "가상 메타데이터 HIV/labeling §1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                "revision": 1,
                                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                                "citation": "가상://HIV/labeling/r1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                                "citation": "가상://검토",
                                "market": "EU"
                              }
                            ],
                            "content_validated": false
                          }
                        ]
                      },
                      "draft_config": {
                        "provider": "mock",
                        "mock_omit_lot_reason": false,
                        "mock_invalid_evidence": false
                      },
                      "method": "mock",
                      "ai_used": false,
                      "mock": true,
                      "prompt_version": "prompt-limited",
                      "model_id": "mock-impact-limited",
                      "content_validated": false,
                      "shadow_request_id": null,
                      "processing_ms": 0.34220004454255104,
                      "impact_item_ids": [
                        "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "efbde193-8719-438d-9d3c-ae4c0d8063e5"
                      ],
                      "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
                      "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                      "settings_snapshot": {
                        "mode": "managed",
                        "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                        "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
                        "config": {
                          "model_id": "mock-impact-limited",
                          "prompt_revision": "prompt-limited",
                          "prompt_text": "가상 검토용 근거 기반 설명",
                          "response_schema_version": "impact-draft-v1",
                          "inference": {
                            "provider": "mock",
                            "variant": "conditional_omit_lot",
                            "mock_delay_ms": 0,
                            "temperature": 0.0,
                            "max_tokens": 1000
                          }
                        }
                      },
                      "response_schema_version": "impact-draft-v1"
                    },
                    "created_at": "2026-11-30T00:47:42.523022+00:00"
                  }
                ],
                "reviewer": "release-qa",
                "confirmed_at": "2026-11-30T00:47:49.457686+00:00",
                "confirmation_reason": "합성 QA 별도 승인",
                "content_note": "초안 ID 검증과 문장 내용 검토는 별개이며 최종 내용 판단은 검토자 기록입니다."
              }
            }
          ],
          "labels": [
            "이미 확정된 결정",
            "내보내기 이력이 있는 결과"
          ],
          "scope_status": "연결됨"
        },
        "reviews": [
          {
            "reviewer": "release-qa",
            "decided_at": "2026-11-30T00:48:58.835829+00:00",
            "state": "completed",
            "reason": "기준 버전 재생성과 원문 대조",
            "evidence_ids": [
              "7e953f14-8941-4f56-9042-fb7faa08d926"
            ],
            "correction_final_id": "8e60d291-5e3b-4a30-9545-072384d150be",
            "regenerated_draft_id": "237aa5ba-1bd2-4517-a100-ac8ebf110551"
          }
        ]
      }
    },
    {
      "id": "ecc0d8c4-f8fe-4184-985e-0eea857f9351",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "draft_id": "78aad02a-93a0-48a2-84ce-1415de612b8e",
      "state": "completed",
      "snapshot": {
        "original": {
          "draft_id": "78aad02a-93a0-48a2-84ce-1415de612b8e",
          "draft_snapshot": {
            "status": "valid",
            "items": [
              {
                "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                "evidence_ids": [
                  "7e953f14-8941-4f56-9042-fb7faa08d926",
                  "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                  "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                ],
                "missing_information": [],
                "citations": [
                  {
                    "kind": "document",
                    "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "revision": 1,
                    "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                    "citation": "가상://검토",
                    "market": "EU"
                  }
                ],
                "content_validated": false
              }
            ],
            "errors": [],
            "schema_pass": true,
            "schema_valid_items": 1,
            "total_items": 1,
            "invalid_evidence_count": 0,
            "predicted_document_ids": [
              "7e953f14-8941-4f56-9042-fb7faa08d926"
            ],
            "content_review": "미검증 · 검토자 대조 필요",
            "raw": {
              "items": [
                {
                  "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                  "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                  "evidence_ids": [
                    "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                  ],
                  "missing_information": [],
                  "citations": [
                    {
                      "kind": "document",
                      "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "section": "labeling",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "revision": 1,
                      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                      "citation": "가상://검토",
                      "market": "EU"
                    }
                  ],
                  "content_validated": false
                }
              ]
            },
            "draft_config": {
              "provider": "mock",
              "mock_omit_lot_reason": false,
              "mock_invalid_evidence": false
            },
            "method": "mock",
            "ai_used": false,
            "mock": true,
            "prompt_version": "prompt-limited",
            "model_id": "mock-impact-limited",
            "content_validated": false,
            "shadow_request_id": null,
            "processing_ms": 0.20769995171576738,
            "impact_item_ids": [
              "7e953f14-8941-4f56-9042-fb7faa08d926",
              "efbde193-8719-438d-9d3c-ae4c0d8063e5"
            ],
            "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
            "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
            "settings_snapshot": {
              "mode": "managed",
              "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
              "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
              "config": {
                "model_id": "mock-impact-limited",
                "prompt_revision": "prompt-limited",
                "prompt_text": "가상 검토용 근거 기반 설명",
                "response_schema_version": "impact-draft-v1",
                "inference": {
                  "provider": "mock",
                  "variant": "conditional_omit_lot",
                  "mock_delay_ms": 0,
                  "temperature": 0.0,
                  "max_tokens": 1000
                }
              }
            },
            "response_schema_version": "impact-draft-v1"
          },
          "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
          "review_version": 1,
          "assignment_id": "a876662d-902c-462f-a529-959c6cbe08bb",
          "plan_revision_id": "5085786c-b3f6-4e79-8e6f-672def719c3a",
          "references": {
            "7e953f14-8941-4f56-9042-fb7faa08d926": {
              "kind": "document",
              "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
              "section": "labeling",
              "revision": 1,
              "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
              "citation": "가상 메타데이터 HIV/labeling §1",
              "market": "EU"
            },
            "a9cb9a10-6096-424d-86f1-3712dec9e18c": {
              "kind": "evidence",
              "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
              "revision": 1,
              "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
              "citation": "가상://HIV/labeling/r1",
              "market": "EU"
            },
            "2a1d66ec-978b-4d37-a367-c7e6741b837f": {
              "kind": "evidence",
              "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
              "revision": 1,
              "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
              "citation": "가상://검토",
              "market": "EU"
            }
          },
          "decisions": {},
          "finals": [],
          "labels": [
            "검토 전 초안"
          ],
          "scope_status": "연결됨"
        },
        "reviews": [
          {
            "reviewer": "release-qa",
            "decided_at": "2026-11-30T00:48:13.516479+00:00",
            "state": "completed",
            "reason": "기준 버전 재생성과 원문 대조",
            "evidence_ids": [
              "7e953f14-8941-4f56-9042-fb7faa08d926"
            ],
            "correction_final_id": null,
            "regenerated_draft_id": "c807a374-27be-4259-a3a5-a1395d5d3bf8"
          }
        ]
      }
    }
  ],
  "new_discoveries": [],
  "scope_revisions": [
    {
      "id": "b72df4e2-db4c-41de-9c84-b0a034d256de",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "version": 1,
      "snapshot": {
        "reviewer": "release-qa",
        "reason": "미확정·확정 결과 영향 범위 확정",
        "confirmed_at": "2026-11-30T00:47:56.449319+00:00",
        "targets": [
          {
            "draft_id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
            "draft_snapshot": {
              "status": "valid",
              "items": [
                {
                  "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                  "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                  "evidence_ids": [
                    "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                  ],
                  "missing_information": [],
                  "citations": [
                    {
                      "kind": "document",
                      "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "section": "labeling",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "revision": 1,
                      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                      "citation": "가상://검토",
                      "market": "EU"
                    }
                  ],
                  "content_validated": false
                }
              ],
              "errors": [],
              "schema_pass": true,
              "schema_valid_items": 1,
              "total_items": 1,
              "invalid_evidence_count": 0,
              "predicted_document_ids": [
                "7e953f14-8941-4f56-9042-fb7faa08d926"
              ],
              "content_review": "미검증 · 검토자 대조 필요",
              "raw": {
                "items": [
                  {
                    "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                    "evidence_ids": [
                      "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                    ],
                    "missing_information": [],
                    "citations": [
                      {
                        "kind": "document",
                        "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "section": "labeling",
                        "revision": 1,
                        "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                        "citation": "가상 메타데이터 HIV/labeling §1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                        "revision": 1,
                        "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                        "citation": "가상://HIV/labeling/r1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                        "revision": 1,
                        "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                        "citation": "가상://검토",
                        "market": "EU"
                      }
                    ],
                    "content_validated": false
                  }
                ]
              },
              "draft_config": {
                "provider": "mock",
                "mock_omit_lot_reason": false,
                "mock_invalid_evidence": false
              },
              "method": "mock",
              "ai_used": false,
              "mock": true,
              "prompt_version": "prompt-limited",
              "model_id": "mock-impact-limited",
              "content_validated": false,
              "shadow_request_id": null,
              "processing_ms": 0.34220004454255104,
              "impact_item_ids": [
                "7e953f14-8941-4f56-9042-fb7faa08d926",
                "efbde193-8719-438d-9d3c-ae4c0d8063e5"
              ],
              "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
              "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
              "settings_snapshot": {
                "mode": "managed",
                "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
                "config": {
                  "model_id": "mock-impact-limited",
                  "prompt_revision": "prompt-limited",
                  "prompt_text": "가상 검토용 근거 기반 설명",
                  "response_schema_version": "impact-draft-v1",
                  "inference": {
                    "provider": "mock",
                    "variant": "conditional_omit_lot",
                    "mock_delay_ms": 0,
                    "temperature": 0.0,
                    "max_tokens": 1000
                  }
                }
              },
              "response_schema_version": "impact-draft-v1"
            },
            "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
            "review_version": 1,
            "assignment_id": "a93e31c7-bc27-4646-b486-ad1f3b59cabd",
            "plan_revision_id": "5085786c-b3f6-4e79-8e6f-672def719c3a",
            "references": {
              "7e953f14-8941-4f56-9042-fb7faa08d926": {
                "kind": "document",
                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                "section": "labeling",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1",
                "market": "EU"
              },
              "a9cb9a10-6096-424d-86f1-3712dec9e18c": {
                "kind": "evidence",
                "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                "revision": 1,
                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/labeling/r1",
                "market": "EU"
              },
              "2a1d66ec-978b-4d37-a367-c7e6741b837f": {
                "kind": "evidence",
                "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                "citation": "가상://검토",
                "market": "EU"
              }
            },
            "decisions": {
              "7e953f14-8941-4f56-9042-fb7faa08d926": {
                "draft_id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
                "reviewer": "release-qa",
                "candidate_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                "choice": "revise",
                "reason": "합성 QA 인용 원문 대조",
                "evidence_ids": [
                  "7e953f14-8941-4f56-9042-fb7faa08d926"
                ],
                "decided_at": "2026-11-30T00:47:47.789236+00:00",
                "citations": [
                  {
                    "kind": "document",
                    "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  }
                ]
              }
            },
            "finals": [
              {
                "final_id": "496a3109-f0c2-4639-9ab5-b916ae026863",
                "export_id": "f5bbce79-dd5a-4f5c-a924-c48f65bdc898",
                "snapshot": {
                  "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
                  "version": 1,
                  "change_id": "83ee1f27-3c24-459e-83c5-ca2874d8a554",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "base_revision_id": "15c16c49-79f5-4dcc-9efc-ef801ce97f67",
                  "baseline_package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                  "baseline_package_version": 1,
                  "changes": [],
                  "document_changes": [
                    {
                      "field": "ifu_document",
                      "market": "EU",
                      "before": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "after": "71c2b8ab-9e5a-40d1-b191-e5ad75f975f7"
                    }
                  ],
                  "reason": "합성 설명서 변경 [LIMITED-LOT]",
                  "selected_document_ids": [
                    "7e953f14-8941-4f56-9042-fb7faa08d926"
                  ],
                  "selected_documents": [
                    {
                      "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "product_id": "IVD-HIV-DEMO",
                      "section": "labeling",
                      "revision": 1,
                      "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1"
                    }
                  ],
                  "candidates": [
                    {
                      "candidate_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "revision": 1,
                      "market": "EU",
                      "section": "labeling",
                      "reasons": [
                        {
                          "kind": "field_rule",
                          "rule_id": "63536ae9-5961-49eb-96b9-66f6877c2630",
                          "version": 1,
                          "field": "ifu_document",
                          "reason": "가상 내부 사용설명서 연결 규칙"
                        }
                      ],
                      "rule_ids": [
                        "63536ae9-5961-49eb-96b9-66f6877c2630"
                      ],
                      "linked_records": [
                        {
                          "kind": "distribution_plan",
                          "id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                          "version": 1,
                          "market": "EU",
                          "reason": "영향 문서 개정본을 실제 배포 계획이 참조함",
                          "record": {
                            "id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                            "family_id": "93acad1c-3bc9-4404-8c3e-0be6eda9992a",
                            "version": 1,
                            "product_id": "IVD-HIV-DEMO",
                            "market": "EU",
                            "document_type": "ifu",
                            "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                            "change_id": null,
                            "definition": {
                              "reviewer": "QA",
                              "product_id": "IVD-HIV-DEMO",
                              "market": "EU",
                              "document_type": "ifu",
                              "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                              "change_id": null,
                              "effective_from": "2026-11-20",
                              "effective_until": "2026-12-20",
                              "lot_ids": [
                                "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b"
                              ],
                              "departments": [
                                "생산",
                                "품질"
                              ],
                              "reason": "가상 승인 문서 배포",
                              "document": {
                                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "product_id": "IVD-HIV-DEMO",
                                "section": "labeling",
                                "revision": 1,
                                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                "citation": "가상 메타데이터 HIV/labeling §1"
                              },
                              "package_version": 1,
                              "product_revision_id": "15c16c49-79f5-4dcc-9efc-ef801ce97f67",
                              "watermark": "가상 제품 · 검토용 예시"
                            },
                            "state": "ready",
                            "state_label": "적용 가능",
                            "confirmations": [
                              {
                                "id": "b262b871-1182-4bd0-8f8e-05a4f6ca4316",
                                "department": "생산",
                                "reviewer": "QA",
                                "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "confirmed_at": "2026-11-30T00:47:02.019756Z",
                                "registered_at": "2026-11-30T00:47:02.039524+00:00"
                              },
                              {
                                "id": "803de03d-b1e7-44c3-a9f2-af84fe44592f",
                                "department": "품질",
                                "reviewer": "QA",
                                "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "confirmed_at": "2026-11-30T00:47:02.066776Z",
                                "registered_at": "2026-11-30T00:47:02.066776+00:00"
                              }
                            ],
                            "missing_departments": [],
                            "conflicting_plan_ids": [],
                            "blockers": [],
                            "created_at": "2026-11-30T00:47:01.957265+00:00",
                            "history": [
                              {
                                "id": "756cf49f-c12d-4426-b393-18abf5f9ef65",
                                "kind": "planned",
                                "reviewer": "QA",
                                "reason": "가상 승인 문서 배포",
                                "previous_plan_id": null,
                                "created_at": "2026-11-30T00:47:01.957265+00:00"
                              },
                              {
                                "id": "bf476cf5-52c6-4d9b-b0b3-995a31bb6e0e",
                                "kind": "state_changed",
                                "reviewer": "QA",
                                "state": "pending",
                                "reason": "배포 확인 요청",
                                "created_at": "2026-11-30T00:47:02.004144+00:00"
                              },
                              {
                                "id": "b3f62c91-5acf-42d0-affc-fa89da25d8b0",
                                "kind": "department_confirmed",
                                "reviewer": "QA",
                                "department": "생산",
                                "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "confirmed_at": "2026-11-30T00:47:02.019756Z",
                                "created_at": "2026-11-30T00:47:02.039524+00:00"
                              },
                              {
                                "id": "d93c27d9-955f-4be7-8dee-c08e5ac979c1",
                                "kind": "department_confirmed",
                                "reviewer": "QA",
                                "department": "품질",
                                "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "confirmed_at": "2026-11-30T00:47:02.066776Z",
                                "created_at": "2026-11-30T00:47:02.066776+00:00"
                              },
                              {
                                "id": "bf84ec9f-eefe-4d48-af3f-b0d962b341fe",
                                "kind": "state_changed",
                                "reviewer": "QA",
                                "state": "ready",
                                "reason": "필수 부서 확인·범위 검토",
                                "created_at": "2026-11-30T00:47:02.098017+00:00"
                              },
                              {
                                "id": "b12db00a-2761-4635-a75b-929b4c125e27",
                                "kind": "application_recorded",
                                "application_id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                                "version": 1,
                                "reviewer": "QA",
                                "reason": "합성 작업 증빙 확인",
                                "previous_id": null,
                                "created_at": "2026-11-30T00:47:02.160956+00:00"
                              }
                            ]
                          }
                        },
                        {
                          "kind": "lot_application",
                          "id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                          "version": 1,
                          "market": "EU",
                          "reason": "해당 배포 계획의 로트 적용 기록 · 실제 개정본 불일치도 재검토 대상",
                          "record": {
                            "id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                            "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                            "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                            "document_type": "ifu",
                            "version": 1,
                            "previous_id": null,
                            "snapshot": {
                              "reviewer": "QA",
                              "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                              "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                              "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "work_date": "2026-11-30",
                              "evidence_ids": [
                                "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                              ],
                              "previous_id": null,
                              "reason": "합성 작업 증빙 확인",
                              "product_id": "IVD-HIV-DEMO",
                              "market": "EU",
                              "lot_number": "IMPACT-20e8a549",
                              "plan_version": 1,
                              "expected_document": {
                                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "product_id": "IVD-HIV-DEMO",
                                "section": "labeling",
                                "revision": 1,
                                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                "citation": "가상 메타데이터 HIV/labeling §1"
                              },
                              "actual_document": {
                                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "product_id": "IVD-HIV-DEMO",
                                "section": "labeling",
                                "revision": 1,
                                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                "citation": "가상 메타데이터 HIV/labeling §1"
                              },
                              "status": "matched",
                              "status_label": "일치",
                              "confirmed_at": "2026-11-30T00:47:02.145312+00:00"
                            },
                            "created_at": "2026-11-30T00:47:02.145312+00:00",
                            "reviews": []
                          }
                        }
                      ],
                      "evidence_ids": [
                        "a9cb9a10-6096-424d-86f1-3712dec9e18c"
                      ]
                    }
                  ],
                  "manual_candidates": [],
                  "allowed_evidence": {
                    "7e953f14-8941-4f56-9042-fb7faa08d926": {
                      "kind": "document",
                      "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "section": "labeling",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1",
                      "market": "EU"
                    },
                    "a9cb9a10-6096-424d-86f1-3712dec9e18c": {
                      "kind": "evidence",
                      "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "revision": 1,
                      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "market": "EU"
                    },
                    "2a1d66ec-978b-4d37-a367-c7e6741b837f": {
                      "kind": "evidence",
                      "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                      "citation": "가상://검토",
                      "market": "EU"
                    }
                  },
                  "rule_versions": [
                    {
                      "id": "63536ae9-5961-49eb-96b9-66f6877c2630",
                      "field": "ifu_document",
                      "market": "EU",
                      "section": "labeling",
                      "version": 1,
                      "reason": "가상 내부 사용설명서 연결 규칙"
                    },
                    {
                      "id": "8c46be32-4c6c-46ab-99ec-da3d0d3d85f1",
                      "field": "name",
                      "market": "EU",
                      "section": "overview",
                      "version": 1,
                      "reason": "가상 개요서 명칭 규칙"
                    }
                  ],
                  "registry": {
                    "product_revision": 1,
                    "package_head": 1,
                    "rules": [
                      {
                        "id": "63536ae9-5961-49eb-96b9-66f6877c2630",
                        "field": "ifu_document",
                        "market": "EU",
                        "section": "labeling",
                        "version": 1,
                        "reason": "가상 내부 사용설명서 연결 규칙"
                      },
                      {
                        "id": "8c46be32-4c6c-46ab-99ec-da3d0d3d85f1",
                        "field": "name",
                        "market": "EU",
                        "section": "overview",
                        "version": 1,
                        "reason": "가상 개요서 명칭 규칙"
                      }
                    ],
                    "plans": [
                      {
                        "id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                        "family_id": "93acad1c-3bc9-4404-8c3e-0be6eda9992a",
                        "version": 1,
                        "product_id": "IVD-HIV-DEMO",
                        "market": "EU",
                        "document_type": "ifu",
                        "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                        "change_id": null,
                        "definition": {
                          "reviewer": "QA",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "EU",
                          "document_type": "ifu",
                          "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "package_id": "87aa5a3c-b516-47a8-8f51-4d8a9254012d",
                          "change_id": null,
                          "effective_from": "2026-11-20",
                          "effective_until": "2026-12-20",
                          "lot_ids": [
                            "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b"
                          ],
                          "departments": [
                            "생산",
                            "품질"
                          ],
                          "reason": "가상 승인 문서 배포",
                          "document": {
                            "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "product_id": "IVD-HIV-DEMO",
                            "section": "labeling",
                            "revision": 1,
                            "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                            "citation": "가상 메타데이터 HIV/labeling §1"
                          },
                          "package_version": 1,
                          "product_revision_id": "15c16c49-79f5-4dcc-9efc-ef801ce97f67",
                          "watermark": "가상 제품 · 검토용 예시"
                        },
                        "state": "ready",
                        "created_at": "2026-11-30T00:47:01.957265+00:00"
                      }
                    ],
                    "applications": [
                      {
                        "id": "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2",
                        "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                        "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                        "document_type": "ifu",
                        "version": 1,
                        "previous_id": null,
                        "request_key": "actual",
                        "request_hash": "435c54b7350f7e81310d8f6e696e43b2231897fdd5ff3f6418ebf232651259db",
                        "snapshot": {
                          "reviewer": "QA",
                          "plan_id": "efbde193-8719-438d-9d3c-ae4c0d8063e5",
                          "lot_id": "1619fc87-e4f8-4ec2-8d0d-bc6c9726919b",
                          "document_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "work_date": "2026-11-30",
                          "evidence_ids": [
                            "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                          ],
                          "previous_id": null,
                          "reason": "합성 작업 증빙 확인",
                          "product_id": "IVD-HIV-DEMO",
                          "market": "EU",
                          "lot_number": "IMPACT-20e8a549",
                          "plan_version": 1,
                          "expected_document": {
                            "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "product_id": "IVD-HIV-DEMO",
                            "section": "labeling",
                            "revision": 1,
                            "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                            "citation": "가상 메타데이터 HIV/labeling §1"
                          },
                          "actual_document": {
                            "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "product_id": "IVD-HIV-DEMO",
                            "section": "labeling",
                            "revision": 1,
                            "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                            "citation": "가상 메타데이터 HIV/labeling §1"
                          },
                          "status": "matched",
                          "status_label": "일치",
                          "confirmed_at": "2026-11-30T00:47:02.145312+00:00"
                        },
                        "created_at": "2026-11-30T00:47:02.145312+00:00"
                      }
                    ],
                    "evidence_heads": {
                      "a9cb9a10-6096-424d-86f1-3712dec9e18c": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "2a1d66ec-978b-4d37-a367-c7e6741b837f": "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                    },
                    "document_heads": {
                      "performance": 1,
                      "intended_use": 1,
                      "labeling": 2,
                      "evidence_index": 1,
                      "overview": 1
                    }
                  },
                  "watermark": "가상 제품 · 검토용 예시",
                  "decisions": {
                    "7e953f14-8941-4f56-9042-fb7faa08d926": {
                      "draft_id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
                      "reviewer": "release-qa",
                      "candidate_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "choice": "revise",
                      "reason": "합성 QA 인용 원문 대조",
                      "evidence_ids": [
                        "7e953f14-8941-4f56-9042-fb7faa08d926"
                      ],
                      "decided_at": "2026-11-30T00:47:47.789236+00:00",
                      "citations": [
                        {
                          "kind": "document",
                          "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "section": "labeling",
                          "revision": 1,
                          "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1",
                          "market": "EU"
                        }
                      ]
                    }
                  },
                  "drafts": [
                    {
                      "id": "78aad02a-93a0-48a2-84ce-1415de612b8e",
                      "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
                      "provider": "mock",
                      "snapshot": {
                        "status": "valid",
                        "items": [
                          {
                            "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                            "evidence_ids": [
                              "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                              "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                            ],
                            "missing_information": [],
                            "citations": [
                              {
                                "kind": "document",
                                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "section": "labeling",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                "citation": "가상 메타데이터 HIV/labeling §1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                "revision": 1,
                                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                                "citation": "가상://HIV/labeling/r1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                                "citation": "가상://검토",
                                "market": "EU"
                              }
                            ],
                            "content_validated": false
                          }
                        ],
                        "errors": [],
                        "schema_pass": true,
                        "schema_valid_items": 1,
                        "total_items": 1,
                        "invalid_evidence_count": 0,
                        "predicted_document_ids": [
                          "7e953f14-8941-4f56-9042-fb7faa08d926"
                        ],
                        "content_review": "미검증 · 검토자 대조 필요",
                        "raw": {
                          "items": [
                            {
                              "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                              "evidence_ids": [
                                "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                              ],
                              "missing_information": [],
                              "citations": [
                                {
                                  "kind": "document",
                                  "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                  "section": "labeling",
                                  "revision": 1,
                                  "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                  "citation": "가상 메타데이터 HIV/labeling §1",
                                  "market": "EU"
                                },
                                {
                                  "kind": "evidence",
                                  "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                  "revision": 1,
                                  "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                                  "citation": "가상://HIV/labeling/r1",
                                  "market": "EU"
                                },
                                {
                                  "kind": "evidence",
                                  "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                                  "revision": 1,
                                  "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                                  "citation": "가상://검토",
                                  "market": "EU"
                                }
                              ],
                              "content_validated": false
                            }
                          ]
                        },
                        "draft_config": {
                          "provider": "mock",
                          "mock_omit_lot_reason": false,
                          "mock_invalid_evidence": false
                        },
                        "method": "mock",
                        "ai_used": false,
                        "mock": true,
                        "prompt_version": "prompt-limited",
                        "model_id": "mock-impact-limited",
                        "content_validated": false,
                        "shadow_request_id": null,
                        "processing_ms": 0.20769995171576738,
                        "impact_item_ids": [
                          "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "efbde193-8719-438d-9d3c-ae4c0d8063e5"
                        ],
                        "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
                        "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                        "settings_snapshot": {
                          "mode": "managed",
                          "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                          "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
                          "config": {
                            "model_id": "mock-impact-limited",
                            "prompt_revision": "prompt-limited",
                            "prompt_text": "가상 검토용 근거 기반 설명",
                            "response_schema_version": "impact-draft-v1",
                            "inference": {
                              "provider": "mock",
                              "variant": "conditional_omit_lot",
                              "mock_delay_ms": 0,
                              "temperature": 0.0,
                              "max_tokens": 1000
                            }
                          }
                        },
                        "response_schema_version": "impact-draft-v1"
                      },
                      "created_at": "2026-11-30T00:47:40.629762+00:00"
                    },
                    {
                      "id": "69cc26cb-6dec-4f43-9ef9-b24c60d3581c",
                      "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
                      "provider": "mock",
                      "snapshot": {
                        "status": "valid",
                        "items": [
                          {
                            "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                            "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                            "evidence_ids": [
                              "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                              "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                            ],
                            "missing_information": [],
                            "citations": [
                              {
                                "kind": "document",
                                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "section": "labeling",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                "citation": "가상 메타데이터 HIV/labeling §1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                "revision": 1,
                                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                                "citation": "가상://HIV/labeling/r1",
                                "market": "EU"
                              },
                              {
                                "kind": "evidence",
                                "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                                "revision": 1,
                                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                                "citation": "가상://검토",
                                "market": "EU"
                              }
                            ],
                            "content_validated": false
                          }
                        ],
                        "errors": [],
                        "schema_pass": true,
                        "schema_valid_items": 1,
                        "total_items": 1,
                        "invalid_evidence_count": 0,
                        "predicted_document_ids": [
                          "7e953f14-8941-4f56-9042-fb7faa08d926"
                        ],
                        "content_review": "미검증 · 검토자 대조 필요",
                        "raw": {
                          "items": [
                            {
                              "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                              "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                              "evidence_ids": [
                                "7e953f14-8941-4f56-9042-fb7faa08d926",
                                "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                              ],
                              "missing_information": [],
                              "citations": [
                                {
                                  "kind": "document",
                                  "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                                  "section": "labeling",
                                  "revision": 1,
                                  "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                                  "citation": "가상 메타데이터 HIV/labeling §1",
                                  "market": "EU"
                                },
                                {
                                  "kind": "evidence",
                                  "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                                  "revision": 1,
                                  "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                                  "citation": "가상://HIV/labeling/r1",
                                  "market": "EU"
                                },
                                {
                                  "kind": "evidence",
                                  "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                                  "revision": 1,
                                  "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                                  "citation": "가상://검토",
                                  "market": "EU"
                                }
                              ],
                              "content_validated": false
                            }
                          ]
                        },
                        "draft_config": {
                          "provider": "mock",
                          "mock_omit_lot_reason": false,
                          "mock_invalid_evidence": false
                        },
                        "method": "mock",
                        "ai_used": false,
                        "mock": true,
                        "prompt_version": "prompt-limited",
                        "model_id": "mock-impact-limited",
                        "content_validated": false,
                        "shadow_request_id": null,
                        "processing_ms": 0.34220004454255104,
                        "impact_item_ids": [
                          "7e953f14-8941-4f56-9042-fb7faa08d926",
                          "efbde193-8719-438d-9d3c-ae4c0d8063e5"
                        ],
                        "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
                        "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                        "settings_snapshot": {
                          "mode": "managed",
                          "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                          "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
                          "config": {
                            "model_id": "mock-impact-limited",
                            "prompt_revision": "prompt-limited",
                            "prompt_text": "가상 검토용 근거 기반 설명",
                            "response_schema_version": "impact-draft-v1",
                            "inference": {
                              "provider": "mock",
                              "variant": "conditional_omit_lot",
                              "mock_delay_ms": 0,
                              "temperature": 0.0,
                              "max_tokens": 1000
                            }
                          }
                        },
                        "response_schema_version": "impact-draft-v1"
                      },
                      "created_at": "2026-11-30T00:47:42.523022+00:00"
                    }
                  ],
                  "reviewer": "release-qa",
                  "confirmed_at": "2026-11-30T00:47:49.457686+00:00",
                  "confirmation_reason": "합성 QA 별도 승인",
                  "content_note": "초안 ID 검증과 문장 내용 검토는 별개이며 최종 내용 판단은 검토자 기록입니다."
                }
              }
            ],
            "labels": [
              "이미 확정된 결정",
              "내보내기 이력이 있는 결과"
            ],
            "scope_status": "연결됨"
          },
          {
            "draft_id": "78aad02a-93a0-48a2-84ce-1415de612b8e",
            "draft_snapshot": {
              "status": "valid",
              "items": [
                {
                  "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                  "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                  "evidence_ids": [
                    "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                    "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                  ],
                  "missing_information": [],
                  "citations": [
                    {
                      "kind": "document",
                      "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "section": "labeling",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "revision": 1,
                      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                      "citation": "가상://검토",
                      "market": "EU"
                    }
                  ],
                  "content_validated": false
                }
              ],
              "errors": [],
              "schema_pass": true,
              "schema_valid_items": 1,
              "total_items": 1,
              "invalid_evidence_count": 0,
              "predicted_document_ids": [
                "7e953f14-8941-4f56-9042-fb7faa08d926"
              ],
              "content_review": "미검증 · 검토자 대조 필요",
              "raw": {
                "items": [
                  {
                    "document_revision_id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                    "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                    "evidence_ids": [
                      "7e953f14-8941-4f56-9042-fb7faa08d926",
                      "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                      "2a1d66ec-978b-4d37-a367-c7e6741b837f"
                    ],
                    "missing_information": [],
                    "citations": [
                      {
                        "kind": "document",
                        "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                        "section": "labeling",
                        "revision": 1,
                        "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                        "citation": "가상 메타데이터 HIV/labeling §1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                        "revision": 1,
                        "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                        "citation": "가상://HIV/labeling/r1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                        "revision": 1,
                        "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                        "citation": "가상://검토",
                        "market": "EU"
                      }
                    ],
                    "content_validated": false
                  }
                ]
              },
              "draft_config": {
                "provider": "mock",
                "mock_omit_lot_reason": false,
                "mock_invalid_evidence": false
              },
              "method": "mock",
              "ai_used": false,
              "mock": true,
              "prompt_version": "prompt-limited",
              "model_id": "mock-impact-limited",
              "content_validated": false,
              "shadow_request_id": null,
              "processing_ms": 0.20769995171576738,
              "impact_item_ids": [
                "7e953f14-8941-4f56-9042-fb7faa08d926",
                "efbde193-8719-438d-9d3c-ae4c0d8063e5"
              ],
              "input_snapshot_digest": "16a95923f61c50cd1ae90c6af7e424113492cd6ecb78735c773ac8004ec80e71",
              "used_setting_version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
              "settings_snapshot": {
                "mode": "managed",
                "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
                "config_hash": "b76672d94b7a905e98fe10bf9dffa539e1c44e9c0068680d5cf12e33a16c64bd",
                "config": {
                  "model_id": "mock-impact-limited",
                  "prompt_revision": "prompt-limited",
                  "prompt_text": "가상 검토용 근거 기반 설명",
                  "response_schema_version": "impact-draft-v1",
                  "inference": {
                    "provider": "mock",
                    "variant": "conditional_omit_lot",
                    "mock_delay_ms": 0,
                    "temperature": 0.0,
                    "max_tokens": 1000
                  }
                }
              },
              "response_schema_version": "impact-draft-v1"
            },
            "review_id": "90158259-3283-483f-89f0-59a6ec8a2950",
            "review_version": 1,
            "assignment_id": "a876662d-902c-462f-a529-959c6cbe08bb",
            "plan_revision_id": "5085786c-b3f6-4e79-8e6f-672def719c3a",
            "references": {
              "7e953f14-8941-4f56-9042-fb7faa08d926": {
                "kind": "document",
                "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
                "section": "labeling",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1",
                "market": "EU"
              },
              "a9cb9a10-6096-424d-86f1-3712dec9e18c": {
                "kind": "evidence",
                "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
                "revision": 1,
                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/labeling/r1",
                "market": "EU"
              },
              "2a1d66ec-978b-4d37-a367-c7e6741b837f": {
                "kind": "evidence",
                "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                "citation": "가상://검토",
                "market": "EU"
              }
            },
            "decisions": {},
            "finals": [],
            "labels": [
              "검토 전 초안"
            ],
            "scope_status": "연결됨"
          }
        ]
      }
    }
  ],
  "history": [
    {
      "id": "69f106d7-9d4d-47cf-a30a-9298e6ca0185",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "kind": "created",
      "request_key": "incident",
      "request_hash": "9d12b731b8170361ce349ec8dd226ba0915f3c5925674c1ce300c98c9834941e",
      "snapshot": {
        "reviewer": "release-qa",
        "product_id": "IVD-HIV-DEMO",
        "market": "EU",
        "version_id": "70f0b7da-e64d-4ab6-8155-9b4ee8c6345d",
        "plan_revision_id": "5085786c-b3f6-4e79-8e6f-672def719c3a",
        "first_draft_id": "78aad02a-93a0-48a2-84ce-1415de612b8e",
        "error_type": "missing_impact",
        "owner": "합성 조사 담당",
        "due_date": "2026-12-10",
        "reason": "필수 로트 적용 누락"
      },
      "created_at": "2026-11-30T00:47:52.044452+00:00"
    },
    {
      "id": "dcfab87b-e9ab-4dae-a6c0-16fd41ca0667",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "kind": "scope_confirmed",
      "request_key": "scope",
      "request_hash": "2de2f5f42ba27e978e1ba0ff585d8d8777271665d7eab5f6113768f127c58201",
      "snapshot": {
        "reviewer": "release-qa",
        "draft_ids": [
          "78aad02a-93a0-48a2-84ce-1415de612b8e",
          "69cc26cb-6dec-4f43-9ef9-b24c60d3581c"
        ],
        "reason": "미확정·확정 결과 영향 범위 확정"
      },
      "created_at": "2026-11-30T00:47:54.544183+00:00"
    },
    {
      "id": "f885ef04-8091-4e64-9faa-64670cf617cc",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "kind": "target_review",
      "request_key": "review-fixed-0",
      "request_hash": "557be673018f313b08a332b0bd571570ceff8187cba17f22008d526789ec40bd",
      "snapshot": {
        "target_id": "ecc0d8c4-f8fe-4184-985e-0eea857f9351",
        "reviewer": "release-qa",
        "state": "completed",
        "reason": "기준 버전 재생성과 원문 대조",
        "evidence_ids": [
          "7e953f14-8941-4f56-9042-fb7faa08d926"
        ],
        "correction_final_id": null,
        "regenerated_draft_id": "c807a374-27be-4259-a3a5-a1395d5d3bf8"
      },
      "created_at": "2026-11-30T00:48:12.874793+00:00"
    },
    {
      "id": "31f5f3e2-51bf-409f-a1eb-7667639fcd1f",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "kind": "target_review",
      "request_key": "review-fixed-1",
      "request_hash": "1ded83627a3bb6048f81e4bf22f4c06459be02328a12f63d6c046e35dcc616f2",
      "snapshot": {
        "target_id": "fe4bd102-5ab6-48d8-b4e6-3ba3121f05dc",
        "reviewer": "release-qa",
        "state": "completed",
        "reason": "기준 버전 재생성과 원문 대조",
        "evidence_ids": [
          "7e953f14-8941-4f56-9042-fb7faa08d926"
        ],
        "correction_final_id": "8e60d291-5e3b-4a30-9545-072384d150be",
        "regenerated_draft_id": "237aa5ba-1bd2-4517-a100-ac8ebf110551"
      },
      "created_at": "2026-11-30T00:48:58.265282+00:00"
    },
    {
      "id": "43a38326-c0b4-4441-832e-37a5abf69f97",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "kind": "regression_added",
      "request_key": "regression-c4bd42a9-0284-49d8-94e0-5e09fc7ca9a8",
      "request_hash": "83ce01887da384cd0f3690cac0ff1d8150b3e69b3b34f8a471a16b115cb18668",
      "snapshot": {
        "case_id": "3687aabf-c383-4176-aae1-7a95278f4764",
        "dataset_id": "341a601f-4dba-4a57-9af2-cd9071d9492e",
        "target_id": "ecc0d8c4-f8fe-4184-985e-0eea857f9351"
      },
      "created_at": "2026-11-30T00:49:04.250403+00:00"
    },
    {
      "id": "efb548aa-eedc-4425-9eb0-49314f7adcbd",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "kind": "closed",
      "request_key": "close",
      "request_hash": "88c882787a299ad849997b8bfffaebb14c9aa75382b5f02d2d4126e96abcf709",
      "snapshot": {
        "reviewer": "release-author",
        "reason": "합성 대상 정정과 필수 회귀 평가 완료"
      },
      "created_at": "2026-11-30T00:49:16.342693+00:00"
    }
  ],
  "preventions": [
    {
      "id": "c4bd42a9-0284-49d8-94e0-5e09fc7ca9a8",
      "incident_id": "58b928cc-7472-48f2-bc7a-c496b5c9f142",
      "target_id": "ecc0d8c4-f8fe-4184-985e-0eea857f9351",
      "case_id": "3687aabf-c383-4176-aae1-7a95278f4764",
      "dataset_id": "341a601f-4dba-4a57-9af2-cd9071d9492e",
      "snapshot": {
        "request": {
          "reviewer": "release-qa",
          "impact_item_ids": [
            "7e953f14-8941-4f56-9042-fb7faa08d926",
            "efbde193-8719-438d-9d3c-ae4c0d8063e5",
            "f9cfa12e-4ca4-44dd-a46b-b8bf607629e2"
          ],
          "evidence_ids": [
            "7e953f14-8941-4f56-9042-fb7faa08d926"
          ],
          "reason": "사고 필수 회귀 등록",
          "feedback_id": "90ec5287-6331-441a-9405-ec3b73958a10",
          "parent_dataset_id": "a6abcb02-2925-43f2-b4e4-6821e0e51ed1"
        },
        "mandatory": true,
        "evidence_revisions": {
          "7e953f14-8941-4f56-9042-fb7faa08d926": {
            "kind": "document",
            "id": "7e953f14-8941-4f56-9042-fb7faa08d926",
            "section": "labeling",
            "revision": 1,
            "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
            "citation": "가상 메타데이터 HIV/labeling §1",
            "market": "EU"
          },
          "a9cb9a10-6096-424d-86f1-3712dec9e18c": {
            "kind": "evidence",
            "id": "a9cb9a10-6096-424d-86f1-3712dec9e18c",
            "revision": 1,
            "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
            "citation": "가상://HIV/labeling/r1",
            "market": "EU"
          },
          "2a1d66ec-978b-4d37-a367-c7e6741b837f": {
            "kind": "evidence",
            "id": "2a1d66ec-978b-4d37-a367-c7e6741b837f",
            "revision": 1,
            "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
            "citation": "가상://검토",
            "market": "EU"
          }
        }
      }
    }
  ]
}
```
