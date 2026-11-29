# AI 섀도 평가 보고서

합성 데이터 · 모의 평가

```json
{
  "id": "36606d92-a168-43dc-af06-4057998b55f2",
  "policy_id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
  "snapshot": {
    "policy": {
      "id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
      "product_id": "IVD-HIV-DEMO",
      "market": "EU",
      "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
      "version": 1,
      "config": {
        "product_id": "IVD-HIV-DEMO",
        "market": "EU",
        "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
        "sample_basis_points": 10000,
        "minimum_samples": 2,
        "timeout_ms": 30000,
        "concurrency_limit": 1,
        "maximum_failure_rate": 0.2,
        "maximum_missing_items": 0,
        "required_kinds": [
          "lot_application"
        ],
        "reason": "합성 섀도 내부 기준",
        "reviewer": "synthetic-qa",
        "candidate_settings": {
          "mode": "managed",
          "version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
          "config_hash": "ff9c6950c5585b52a3746b297c673320d65ab5c1148ef913b851cc5859056917",
          "config": {
            "model_id": "mock-impact-A",
            "prompt_revision": "prompt-A",
            "prompt_text": "가상 검토용 근거 기반 설명",
            "response_schema_version": "impact-draft-v1",
            "inference": {
              "provider": "mock",
              "variant": "omit_lot",
              "mock_delay_ms": 5,
              "temperature": 0.0,
              "max_tokens": 1000
            }
          }
        },
        "sampling_algorithm": "sha256-request-policy-v1"
      },
      "created_at": "2026-11-29T00:14:35.414818+00:00"
    },
    "summary": {
      "policy_id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
      "policy_version": 1,
      "product_id": "IVD-HIV-DEMO",
      "market": "EU",
      "candidate_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
      "period": {
        "start": null,
        "end": null,
        "timezone": "UTC"
      },
      "groups": [
        {
          "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
          "candidate_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
          "market": "EU",
          "registered_requests": 2,
          "target_count": 2,
          "comparison_completed_count": 2,
          "comparison_metric_denominator": 2,
          "candidate_failed_count": 0,
          "candidate_executed_denominator": 2,
          "candidate_failure_rate": 0.0,
          "qa_completed_count": 1,
          "not_executed_count": 0,
          "cancelled_count": 0,
          "candidate_pending_count": 0,
          "candidate_missing_item_count": 2,
          "candidate_extra_item_count": 0,
          "candidate_invalid_evidence_count": 0,
          "candidate_mandatory_missing_count": 2,
          "candidate_average_processing_ms": 5.897349998122081,
          "quality_status": "내부 검토 필요",
          "quality_reason": "고정 후보·근거 ID 기준의 내부 검토 지표",
          "failure_rate_status": "기준 충족"
        }
      ],
      "evidence_cases": [
        {
          "request_id": "f83f19dc-950f-4b15-beb1-61373aede720",
          "pair_id": "df490d40-e058-4a69-bec3-199dace56289",
          "state": "succeeded",
          "reason": null,
          "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
          "comparison": {
            "baseline": {
              "missing_impact_ids": [],
              "extra_impact_ids": [],
              "invalid_evidence_count": 0,
              "mandatory_missing_ids": [],
              "processing_ms": 80.67140000639483,
              "wall_ms": null
            },
            "candidate": {
              "missing_impact_ids": [
                "04dae368-5d78-4204-a259-942fab461eba"
              ],
              "extra_impact_ids": [],
              "invalid_evidence_count": 0,
              "mandatory_missing_ids": [
                "04dae368-5d78-4204-a259-942fab461eba"
              ],
              "processing_ms": 5.851800029631704,
              "wall_ms": 2992.579100013245
            },
            "difference": {
              "missing": [
                "04dae368-5d78-4204-a259-942fab461eba"
              ],
              "extra": []
            },
            "basis": "고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님",
            "input_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3"
          }
        },
        {
          "request_id": "9be3f37c-c952-40ee-93c3-d7e4784e5cbf",
          "pair_id": "42d1d9d7-0fef-47e5-84eb-ee06d10fd331",
          "state": "succeeded",
          "reason": null,
          "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
          "comparison": {
            "baseline": {
              "missing_impact_ids": [],
              "extra_impact_ids": [],
              "invalid_evidence_count": 0,
              "mandatory_missing_ids": [],
              "processing_ms": 80.50109999021515,
              "wall_ms": null
            },
            "candidate": {
              "missing_impact_ids": [
                "04dae368-5d78-4204-a259-942fab461eba"
              ],
              "extra_impact_ids": [],
              "invalid_evidence_count": 0,
              "mandatory_missing_ids": [
                "04dae368-5d78-4204-a259-942fab461eba"
              ],
              "processing_ms": 5.942899966612458,
              "wall_ms": 2864.177400013432
            },
            "difference": {
              "missing": [
                "04dae368-5d78-4204-a259-942fab461eba"
              ],
              "extra": []
            },
            "basis": "고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님",
            "input_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649"
          }
        }
      ],
      "not_executed_reasons": {},
      "historical_failed_attempts": 0,
      "empty_status": null,
      "watermark": "합성 데이터 · 모의 평가"
    },
    "comparisons": [
      {
        "id": "f83f19dc-950f-4b15-beb1-61373aede720",
        "product_id": "IVD-HIV-DEMO",
        "market": "EU",
        "account_id": "synthetic-author",
        "review_id": "e9b22f2b-e6d3-46cf-be1c-9f2da1d62b6a",
        "job_id": "39a85d52-7cdd-476a-8b52-bc558dd529fb",
        "policy_id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
        "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
        "request_key": "shadow-demo-1",
        "request_hash": "8499bde8b70dc7d15241d4e8e210dc30d39c20b37fba9abb4486cd8346cba34e",
        "selected": true,
        "snapshot": {
          "input": {
            "change_id": "981c42e0-65f7-4228-bf59-da6772535ca3",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "base_revision_id": "ee0a52a8-76e8-469b-bfd1-ab5e4836a5bc",
            "baseline_package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
            "baseline_package_version": 1,
            "changes": [],
            "document_changes": [
              {
                "field": "ifu_document",
                "market": "EU",
                "before": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "after": "8679b0b3-2a54-416b-acae-b6fc48333fbf"
              }
            ],
            "reason": "설명서 개정 영향 검토",
            "selected_document_ids": [
              "2f62a367-921b-4fdd-be80-fda5f54bfdda"
            ],
            "selected_documents": [
              {
                "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "product_id": "IVD-HIV-DEMO",
                "section": "labeling",
                "revision": 1,
                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1"
              }
            ],
            "candidates": [
              {
                "candidate_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "revision": 1,
                "market": "EU",
                "section": "labeling",
                "reasons": [
                  {
                    "kind": "field_rule",
                    "rule_id": "0810ffa3-743f-44c0-b1b9-29591d4abaef",
                    "version": 1,
                    "field": "ifu_document",
                    "reason": "가상 내부 사용설명서 연결 규칙"
                  }
                ],
                "rule_ids": [
                  "0810ffa3-743f-44c0-b1b9-29591d4abaef"
                ],
                "linked_records": [
                  {
                    "kind": "distribution_plan",
                    "id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                    "version": 1,
                    "market": "EU",
                    "reason": "영향 문서 개정본을 실제 배포 계획이 참조함",
                    "record": {
                      "id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                      "family_id": "525e161c-8bf6-4ba5-8433-e19462aa379f",
                      "version": 1,
                      "product_id": "IVD-HIV-DEMO",
                      "market": "EU",
                      "document_type": "ifu",
                      "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                      "change_id": null,
                      "definition": {
                        "reviewer": "QA",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "EU",
                        "document_type": "ifu",
                        "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                        "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                        "change_id": null,
                        "effective_from": "2026-11-19",
                        "effective_until": "2026-12-19",
                        "lot_ids": [
                          "78dd066f-6c23-4a44-9d49-f9afdc72deee"
                        ],
                        "departments": [
                          "생산",
                          "품질"
                        ],
                        "reason": "가상 승인 문서 배포",
                        "document": {
                          "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "package_version": 1,
                        "product_revision_id": "ee0a52a8-76e8-469b-bfd1-ab5e4836a5bc",
                        "watermark": "가상 제품 · 검토용 예시"
                      },
                      "state": "ready",
                      "state_label": "적용 가능",
                      "confirmations": [
                        {
                          "id": "21f1c9e7-54d0-4ad1-acf2-6b7d5e7fd381",
                          "department": "생산",
                          "reviewer": "QA",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.756830Z",
                          "registered_at": "2026-11-29T00:14:32.762069+00:00"
                        },
                        {
                          "id": "85117761-5d3e-4b58-ad7a-7dd2842075e3",
                          "department": "품질",
                          "reviewer": "QA",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.767926Z",
                          "registered_at": "2026-11-29T00:14:32.772059+00:00"
                        }
                      ],
                      "missing_departments": [],
                      "conflicting_plan_ids": [],
                      "blockers": [],
                      "created_at": "2026-11-29T00:14:32.736491+00:00",
                      "history": [
                        {
                          "id": "be718945-f2cd-4726-95fa-287fb38cdb52",
                          "kind": "planned",
                          "reviewer": "QA",
                          "reason": "가상 승인 문서 배포",
                          "previous_plan_id": null,
                          "created_at": "2026-11-29T00:14:32.737583+00:00"
                        },
                        {
                          "id": "b0913933-31d6-4663-b13b-507d31a4ccfd",
                          "kind": "state_changed",
                          "reviewer": "QA",
                          "state": "pending",
                          "reason": "배포 확인 요청",
                          "created_at": "2026-11-29T00:14:32.750918+00:00"
                        },
                        {
                          "id": "63a5c713-f3e9-4a47-a4cb-ca8b041c7859",
                          "kind": "department_confirmed",
                          "reviewer": "QA",
                          "department": "생산",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.756830Z",
                          "created_at": "2026-11-29T00:14:32.762069+00:00"
                        },
                        {
                          "id": "2ea7b2a1-fb62-4039-ac20-dd468a42efd3",
                          "kind": "department_confirmed",
                          "reviewer": "QA",
                          "department": "품질",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.767926Z",
                          "created_at": "2026-11-29T00:14:32.772059+00:00"
                        },
                        {
                          "id": "aa2201f8-be22-4f70-88e8-210055bd169d",
                          "kind": "state_changed",
                          "reviewer": "QA",
                          "state": "ready",
                          "reason": "필수 부서 확인·범위 검토",
                          "created_at": "2026-11-29T00:14:32.781179+00:00"
                        },
                        {
                          "id": "74525219-a3a1-4482-bd1b-7f34d40d9c57",
                          "kind": "application_recorded",
                          "application_id": "04dae368-5d78-4204-a259-942fab461eba",
                          "version": 1,
                          "reviewer": "QA",
                          "reason": "합성 작업 증빙 확인",
                          "previous_id": null,
                          "created_at": "2026-11-29T00:14:32.794662+00:00"
                        }
                      ]
                    }
                  },
                  {
                    "kind": "lot_application",
                    "id": "04dae368-5d78-4204-a259-942fab461eba",
                    "version": 1,
                    "market": "EU",
                    "reason": "해당 배포 계획의 로트 적용 기록 · 실제 개정본 불일치도 재검토 대상",
                    "record": {
                      "id": "04dae368-5d78-4204-a259-942fab461eba",
                      "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                      "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                      "document_type": "ifu",
                      "version": 1,
                      "previous_id": null,
                      "snapshot": {
                        "reviewer": "QA",
                        "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                        "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                        "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                        "work_date": "2026-11-29",
                        "evidence_ids": [
                          "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                        ],
                        "previous_id": null,
                        "reason": "합성 작업 증빙 확인",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "EU",
                        "lot_number": "IMPACT-3cb02981",
                        "plan_version": 1,
                        "expected_document": {
                          "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "actual_document": {
                          "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "status": "matched",
                        "status_label": "일치",
                        "confirmed_at": "2026-11-29T00:14:32.794662+00:00"
                      },
                      "created_at": "2026-11-29T00:14:32.794662+00:00",
                      "reviews": []
                    }
                  }
                ],
                "evidence_ids": [
                  "06462a4f-08fd-4228-82ab-41b966c1ac34"
                ]
              }
            ],
            "manual_candidates": [],
            "allowed_evidence": {
              "2f62a367-921b-4fdd-be80-fda5f54bfdda": {
                "kind": "document",
                "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "section": "labeling",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1",
                "market": "EU"
              },
              "06462a4f-08fd-4228-82ab-41b966c1ac34": {
                "kind": "evidence",
                "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                "revision": 1,
                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/labeling/r1",
                "market": "EU"
              },
              "afbe15cf-4bc3-402a-827d-7507d738fbdc": {
                "kind": "evidence",
                "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                "citation": "가상://검토",
                "market": "EU"
              }
            },
            "rule_versions": [
              {
                "id": "0810ffa3-743f-44c0-b1b9-29591d4abaef",
                "field": "ifu_document",
                "market": "EU",
                "section": "labeling",
                "version": 1,
                "reason": "가상 내부 사용설명서 연결 규칙"
              }
            ],
            "registry": {
              "product_revision": 1,
              "package_head": 1,
              "rules": [
                {
                  "id": "0810ffa3-743f-44c0-b1b9-29591d4abaef",
                  "field": "ifu_document",
                  "market": "EU",
                  "section": "labeling",
                  "version": 1,
                  "reason": "가상 내부 사용설명서 연결 규칙"
                }
              ],
              "plans": [
                {
                  "id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                  "family_id": "525e161c-8bf6-4ba5-8433-e19462aa379f",
                  "version": 1,
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "document_type": "ifu",
                  "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                  "change_id": null,
                  "definition": {
                    "reviewer": "QA",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "EU",
                    "document_type": "ifu",
                    "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                    "change_id": null,
                    "effective_from": "2026-11-19",
                    "effective_until": "2026-12-19",
                    "lot_ids": [
                      "78dd066f-6c23-4a44-9d49-f9afdc72deee"
                    ],
                    "departments": [
                      "생산",
                      "품질"
                    ],
                    "reason": "가상 승인 문서 배포",
                    "document": {
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "product_id": "IVD-HIV-DEMO",
                      "section": "labeling",
                      "revision": 1,
                      "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1"
                    },
                    "package_version": 1,
                    "product_revision_id": "ee0a52a8-76e8-469b-bfd1-ab5e4836a5bc",
                    "watermark": "가상 제품 · 검토용 예시"
                  },
                  "state": "ready",
                  "created_at": "2026-11-29T00:14:32.736491+00:00"
                }
              ],
              "applications": [
                {
                  "id": "04dae368-5d78-4204-a259-942fab461eba",
                  "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                  "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                  "document_type": "ifu",
                  "version": 1,
                  "previous_id": null,
                  "request_key": "actual",
                  "request_hash": "0d9cdf2b72f5a3e9a5ded29ca4d1b926683f1a6172884e7964d061c6023c609c",
                  "snapshot": {
                    "reviewer": "QA",
                    "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                    "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                    "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "work_date": "2026-11-29",
                    "evidence_ids": [
                      "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                    ],
                    "previous_id": null,
                    "reason": "합성 작업 증빙 확인",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "EU",
                    "lot_number": "IMPACT-3cb02981",
                    "plan_version": 1,
                    "expected_document": {
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "product_id": "IVD-HIV-DEMO",
                      "section": "labeling",
                      "revision": 1,
                      "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1"
                    },
                    "actual_document": {
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "product_id": "IVD-HIV-DEMO",
                      "section": "labeling",
                      "revision": 1,
                      "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1"
                    },
                    "status": "matched",
                    "status_label": "일치",
                    "confirmed_at": "2026-11-29T00:14:32.794662+00:00"
                  },
                  "created_at": "2026-11-29T00:14:32.794662+00:00"
                }
              ],
              "evidence_heads": {
                "06462a4f-08fd-4228-82ab-41b966c1ac34": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                "afbe15cf-4bc3-402a-827d-7507d738fbdc": "afbe15cf-4bc3-402a-827d-7507d738fbdc"
              },
              "document_heads": {
                "labeling": 2,
                "evidence_index": 1,
                "performance": 1,
                "overview": 1,
                "intended_use": 1
              }
            },
            "watermark": "가상 제품 · 검토용 예시"
          },
          "input_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3",
          "baseline_settings": {
            "mode": "managed",
            "version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
            "config_hash": "e9ed8c7fbeef09094582c81fdda1eaacecbe9748f2fafa0075b82905438c1822",
            "config": {
              "model_id": "mock-impact-G",
              "prompt_revision": "prompt-G",
              "prompt_text": "가상 검토용 근거 기반 설명",
              "response_schema_version": "impact-draft-v1",
              "inference": {
                "provider": "mock",
                "variant": "only_lot",
                "mock_delay_ms": 80,
                "temperature": 0.0,
                "max_tokens": 1000
              }
            },
            "active_epoch_at_registration": 1
          },
          "policy": {
            "id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
            "version": 1,
            "config": {
              "product_id": "IVD-HIV-DEMO",
              "market": "EU",
              "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
              "sample_basis_points": 10000,
              "minimum_samples": 2,
              "timeout_ms": 30000,
              "concurrency_limit": 1,
              "maximum_failure_rate": 0.2,
              "maximum_missing_items": 0,
              "required_kinds": [
                "lot_application"
              ],
              "reason": "합성 섀도 내부 기준",
              "reviewer": "synthetic-qa",
              "candidate_settings": {
                "mode": "managed",
                "version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
                "config_hash": "ff9c6950c5585b52a3746b297c673320d65ab5c1148ef913b851cc5859056917",
                "config": {
                  "model_id": "mock-impact-A",
                  "prompt_revision": "prompt-A",
                  "prompt_text": "가상 검토용 근거 기반 설명",
                  "response_schema_version": "impact-draft-v1",
                  "inference": {
                    "provider": "mock",
                    "variant": "omit_lot",
                    "mock_delay_ms": 5,
                    "temperature": 0.0,
                    "max_tokens": 1000
                  }
                }
              },
              "sampling_algorithm": "sha256-request-policy-v1"
            },
            "created_at": "2026-11-29T00:14:35.414818+00:00"
          },
          "sampling_bucket": 4465,
          "sampling_threshold": 10000,
          "sampling_algorithm": "sha256-request-policy-v1",
          "watermark": "합성 데이터 · 모의 평가"
        },
        "created_at": "2026-11-29T00:14:35.512049+00:00",
        "business_job": {
          "id": "39a85d52-7cdd-476a-8b52-bc558dd529fb",
          "status": "succeeded",
          "version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
          "result": {
            "id": "c6d13948-0d39-4050-a361-5a6d9fb391b7",
            "status": "valid",
            "items": [
              {
                "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "reason": "가상 검토용 근거 기반 설명 · 배포 계획과 로트 적용 기록의 문서 개정본 재검토",
                "evidence_ids": [
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "06462a4f-08fd-4228-82ab-41b966c1ac34",
                  "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                ],
                "missing_information": [],
                "citations": [
                  {
                    "kind": "document",
                    "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                    "revision": 1,
                    "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
              "2f62a367-921b-4fdd-be80-fda5f54bfdda"
            ],
            "content_review": "미검증 · 검토자 대조 필요",
            "raw": {
              "items": [
                {
                  "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "reason": "가상 검토용 근거 기반 설명 · 배포 계획과 로트 적용 기록의 문서 개정본 재검토",
                  "evidence_ids": [
                    "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "06462a4f-08fd-4228-82ab-41b966c1ac34",
                    "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                  ],
                  "missing_information": [],
                  "citations": [
                    {
                      "kind": "document",
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "section": "labeling",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                      "revision": 1,
                      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
            "prompt_version": "prompt-G",
            "model_id": "mock-impact-G",
            "content_validated": false,
            "shadow_request_id": null,
            "processing_ms": 80.67140000639483,
            "impact_item_ids": [
              "2f62a367-921b-4fdd-be80-fda5f54bfdda",
              "805c2361-cd7a-4420-a434-7d997e7effb1",
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "input_snapshot_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3",
            "used_setting_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
            "settings_snapshot": {
              "mode": "managed",
              "version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
              "config_hash": "e9ed8c7fbeef09094582c81fdda1eaacecbe9748f2fafa0075b82905438c1822",
              "config": {
                "model_id": "mock-impact-G",
                "prompt_revision": "prompt-G",
                "prompt_text": "가상 검토용 근거 기반 설명",
                "response_schema_version": "impact-draft-v1",
                "inference": {
                  "provider": "mock",
                  "variant": "only_lot",
                  "mock_delay_ms": 80,
                  "temperature": 0.0,
                  "max_tokens": 1000
                }
              },
              "active_epoch_at_registration": 1
            },
            "response_schema_version": "impact-draft-v1",
            "needs_review": true
          }
        },
        "pair": {
          "id": "df490d40-e058-4a69-bec3-199dace56289",
          "request_id": "f83f19dc-950f-4b15-beb1-61373aede720",
          "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
          "state": "succeeded",
          "attempts": 1,
          "missing_count": 1,
          "extra_count": 0,
          "invalid_count": 0,
          "mandatory_count": 1,
          "processing_ms": 5.851800029631704,
          "lease_until": null,
          "claim_token": "faa7c215-1048-4967-9394-da366cd27102",
          "result": {
            "status": "valid",
            "items": [
              {
                "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                "evidence_ids": [
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "06462a4f-08fd-4228-82ab-41b966c1ac34",
                  "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                ],
                "missing_information": [],
                "citations": [
                  {
                    "kind": "document",
                    "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                    "revision": 1,
                    "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
              "2f62a367-921b-4fdd-be80-fda5f54bfdda"
            ],
            "content_review": "미검증 · 검토자 대조 필요",
            "impact_item_ids": [
              "2f62a367-921b-4fdd-be80-fda5f54bfdda",
              "805c2361-cd7a-4420-a434-7d997e7effb1"
            ],
            "processing_ms": 5.851800029631704,
            "used_setting_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
            "model_id": "mock-impact-A",
            "prompt_version": "prompt-A",
            "response_schema_version": "impact-draft-v1",
            "input_snapshot_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3",
            "method": "mock",
            "wall_ms": 2992.579100013245
          },
          "failure_reason": null
        },
        "comparison": {
          "baseline": {
            "missing_impact_ids": [],
            "extra_impact_ids": [],
            "invalid_evidence_count": 0,
            "mandatory_missing_ids": [],
            "processing_ms": 80.67140000639483,
            "wall_ms": null
          },
          "candidate": {
            "missing_impact_ids": [
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "extra_impact_ids": [],
            "invalid_evidence_count": 0,
            "mandatory_missing_ids": [
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "processing_ms": 5.851800029631704,
            "wall_ms": 2992.579100013245
          },
          "difference": {
            "missing": [
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "extra": []
          },
          "basis": "고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님",
          "input_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3"
        },
        "qa_review": {
          "id": "2f5737d9-4396-4610-8065-cefec487b50c",
          "pair_id": "df490d40-e058-4a69-bec3-199dace56289",
          "version": 1,
          "verdict": "baseline_preferred",
          "snapshot": {
            "verdict": "baseline_preferred",
            "reason": "인용 원문과 필수 로트 적용 기록을 대조해 후보 누락 확인",
            "evidence_ids": [
              "2f62a367-921b-4fdd-be80-fda5f54bfdda"
            ],
            "reviewer": "synthetic-qa",
            "references": {
              "2f62a367-921b-4fdd-be80-fda5f54bfdda": {
                "kind": "document",
                "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "section": "labeling",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1",
                "market": "EU"
              }
            },
            "input_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3",
            "comparison": {
              "baseline": {
                "missing_impact_ids": [],
                "extra_impact_ids": [],
                "invalid_evidence_count": 0,
                "mandatory_missing_ids": [],
                "processing_ms": 80.67140000639483,
                "wall_ms": null
              },
              "candidate": {
                "missing_impact_ids": [
                  "04dae368-5d78-4204-a259-942fab461eba"
                ],
                "extra_impact_ids": [],
                "invalid_evidence_count": 0,
                "mandatory_missing_ids": [
                  "04dae368-5d78-4204-a259-942fab461eba"
                ],
                "processing_ms": 5.851800029631704,
                "wall_ms": 2992.579100013245
              },
              "difference": {
                "missing": [
                  "04dae368-5d78-4204-a259-942fab461eba"
                ],
                "extra": []
              },
              "basis": "고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님",
              "input_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3"
            }
          },
          "request_key": "shadow-qa",
          "request_hash": "476099fee4710eac15a655c0f6dbdaf3a291ea249a5ee93a14aba3b65272f00c",
          "created_at": "2026-11-29T00:14:40.427469+00:00"
        },
        "attempts": [
          {
            "id": "53cd1c58-339d-4496-b785-8683aa34d38a",
            "pair_id": "df490d40-e058-4a69-bec3-199dace56289",
            "number": 1,
            "snapshot": {
              "state": "succeeded",
              "reason": null,
              "result": {
                "status": "valid",
                "items": [
                  {
                    "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                    "evidence_ids": [
                      "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "06462a4f-08fd-4228-82ab-41b966c1ac34",
                      "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                    ],
                    "missing_information": [],
                    "citations": [
                      {
                        "kind": "document",
                        "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                        "section": "labeling",
                        "revision": 1,
                        "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                        "citation": "가상 메타데이터 HIV/labeling §1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                        "revision": 1,
                        "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                        "citation": "가상://HIV/labeling/r1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda"
                ],
                "content_review": "미검증 · 검토자 대조 필요",
                "impact_item_ids": [
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "805c2361-cd7a-4420-a434-7d997e7effb1"
                ],
                "processing_ms": 5.851800029631704,
                "used_setting_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
                "model_id": "mock-impact-A",
                "prompt_version": "prompt-A",
                "response_schema_version": "impact-draft-v1",
                "input_snapshot_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3",
                "method": "mock",
                "wall_ms": 2992.579100013245
              },
              "input_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3",
              "candidate_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd"
            },
            "created_at": "2026-11-29T00:14:39.710698+00:00"
          }
        ],
        "comparison_token": "3711fb2e1648c74a28568e3b775c7848bfc39d1b4acb9ead4bd14e052159b262"
      },
      {
        "id": "9be3f37c-c952-40ee-93c3-d7e4784e5cbf",
        "product_id": "IVD-HIV-DEMO",
        "market": "EU",
        "account_id": "synthetic-author",
        "review_id": "81defd10-bb79-4c32-bfbd-302dc3fae664",
        "job_id": "4b4a259a-11a9-4fa3-be5b-0ac2cd3d5af5",
        "policy_id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
        "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
        "request_key": "shadow-demo-2",
        "request_hash": "6e5e05e72290fdec9f3b5942fe4e5e78d3a6f72275f7fcad52621421ea3122a6",
        "selected": true,
        "snapshot": {
          "input": {
            "change_id": "b157b768-4782-439f-b60a-c4b4ec6d3614",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "base_revision_id": "ee0a52a8-76e8-469b-bfd1-ab5e4836a5bc",
            "baseline_package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
            "baseline_package_version": 1,
            "changes": [],
            "document_changes": [
              {
                "field": "ifu_document",
                "market": "EU",
                "before": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "after": "8679b0b3-2a54-416b-acae-b6fc48333fbf"
              }
            ],
            "reason": "별도 합성 사용설명서 변경 요청 · 두 번째 관찰",
            "selected_document_ids": [
              "2f62a367-921b-4fdd-be80-fda5f54bfdda"
            ],
            "selected_documents": [
              {
                "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "product_id": "IVD-HIV-DEMO",
                "section": "labeling",
                "revision": 1,
                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1"
              }
            ],
            "candidates": [
              {
                "candidate_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "revision": 1,
                "market": "EU",
                "section": "labeling",
                "reasons": [
                  {
                    "kind": "field_rule",
                    "rule_id": "0810ffa3-743f-44c0-b1b9-29591d4abaef",
                    "version": 1,
                    "field": "ifu_document",
                    "reason": "가상 내부 사용설명서 연결 규칙"
                  }
                ],
                "rule_ids": [
                  "0810ffa3-743f-44c0-b1b9-29591d4abaef"
                ],
                "linked_records": [
                  {
                    "kind": "distribution_plan",
                    "id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                    "version": 1,
                    "market": "EU",
                    "reason": "영향 문서 개정본을 실제 배포 계획이 참조함",
                    "record": {
                      "id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                      "family_id": "525e161c-8bf6-4ba5-8433-e19462aa379f",
                      "version": 1,
                      "product_id": "IVD-HIV-DEMO",
                      "market": "EU",
                      "document_type": "ifu",
                      "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                      "change_id": null,
                      "definition": {
                        "reviewer": "QA",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "EU",
                        "document_type": "ifu",
                        "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                        "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                        "change_id": null,
                        "effective_from": "2026-11-19",
                        "effective_until": "2026-12-19",
                        "lot_ids": [
                          "78dd066f-6c23-4a44-9d49-f9afdc72deee"
                        ],
                        "departments": [
                          "생산",
                          "품질"
                        ],
                        "reason": "가상 승인 문서 배포",
                        "document": {
                          "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "package_version": 1,
                        "product_revision_id": "ee0a52a8-76e8-469b-bfd1-ab5e4836a5bc",
                        "watermark": "가상 제품 · 검토용 예시"
                      },
                      "state": "ready",
                      "state_label": "적용 가능",
                      "confirmations": [
                        {
                          "id": "21f1c9e7-54d0-4ad1-acf2-6b7d5e7fd381",
                          "department": "생산",
                          "reviewer": "QA",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.756830Z",
                          "registered_at": "2026-11-29T00:14:32.762069+00:00"
                        },
                        {
                          "id": "85117761-5d3e-4b58-ad7a-7dd2842075e3",
                          "department": "품질",
                          "reviewer": "QA",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.767926Z",
                          "registered_at": "2026-11-29T00:14:32.772059+00:00"
                        }
                      ],
                      "missing_departments": [],
                      "conflicting_plan_ids": [],
                      "blockers": [],
                      "created_at": "2026-11-29T00:14:32.736491+00:00",
                      "history": [
                        {
                          "id": "be718945-f2cd-4726-95fa-287fb38cdb52",
                          "kind": "planned",
                          "reviewer": "QA",
                          "reason": "가상 승인 문서 배포",
                          "previous_plan_id": null,
                          "created_at": "2026-11-29T00:14:32.737583+00:00"
                        },
                        {
                          "id": "b0913933-31d6-4663-b13b-507d31a4ccfd",
                          "kind": "state_changed",
                          "reviewer": "QA",
                          "state": "pending",
                          "reason": "배포 확인 요청",
                          "created_at": "2026-11-29T00:14:32.750918+00:00"
                        },
                        {
                          "id": "63a5c713-f3e9-4a47-a4cb-ca8b041c7859",
                          "kind": "department_confirmed",
                          "reviewer": "QA",
                          "department": "생산",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.756830Z",
                          "created_at": "2026-11-29T00:14:32.762069+00:00"
                        },
                        {
                          "id": "2ea7b2a1-fb62-4039-ac20-dd468a42efd3",
                          "kind": "department_confirmed",
                          "reviewer": "QA",
                          "department": "품질",
                          "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "confirmed_at": "2026-11-29T00:14:32.767926Z",
                          "created_at": "2026-11-29T00:14:32.772059+00:00"
                        },
                        {
                          "id": "aa2201f8-be22-4f70-88e8-210055bd169d",
                          "kind": "state_changed",
                          "reviewer": "QA",
                          "state": "ready",
                          "reason": "필수 부서 확인·범위 검토",
                          "created_at": "2026-11-29T00:14:32.781179+00:00"
                        },
                        {
                          "id": "74525219-a3a1-4482-bd1b-7f34d40d9c57",
                          "kind": "application_recorded",
                          "application_id": "04dae368-5d78-4204-a259-942fab461eba",
                          "version": 1,
                          "reviewer": "QA",
                          "reason": "합성 작업 증빙 확인",
                          "previous_id": null,
                          "created_at": "2026-11-29T00:14:32.794662+00:00"
                        }
                      ]
                    }
                  },
                  {
                    "kind": "lot_application",
                    "id": "04dae368-5d78-4204-a259-942fab461eba",
                    "version": 1,
                    "market": "EU",
                    "reason": "해당 배포 계획의 로트 적용 기록 · 실제 개정본 불일치도 재검토 대상",
                    "record": {
                      "id": "04dae368-5d78-4204-a259-942fab461eba",
                      "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                      "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                      "document_type": "ifu",
                      "version": 1,
                      "previous_id": null,
                      "snapshot": {
                        "reviewer": "QA",
                        "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                        "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                        "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                        "work_date": "2026-11-29",
                        "evidence_ids": [
                          "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                        ],
                        "previous_id": null,
                        "reason": "합성 작업 증빙 확인",
                        "product_id": "IVD-HIV-DEMO",
                        "market": "EU",
                        "lot_number": "IMPACT-3cb02981",
                        "plan_version": 1,
                        "expected_document": {
                          "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "actual_document": {
                          "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                          "product_id": "IVD-HIV-DEMO",
                          "section": "labeling",
                          "revision": 1,
                          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                          "citation": "가상 메타데이터 HIV/labeling §1"
                        },
                        "status": "matched",
                        "status_label": "일치",
                        "confirmed_at": "2026-11-29T00:14:32.794662+00:00"
                      },
                      "created_at": "2026-11-29T00:14:32.794662+00:00",
                      "reviews": []
                    }
                  }
                ],
                "evidence_ids": [
                  "06462a4f-08fd-4228-82ab-41b966c1ac34"
                ]
              }
            ],
            "manual_candidates": [],
            "allowed_evidence": {
              "2f62a367-921b-4fdd-be80-fda5f54bfdda": {
                "kind": "document",
                "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "section": "labeling",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1",
                "market": "EU"
              },
              "06462a4f-08fd-4228-82ab-41b966c1ac34": {
                "kind": "evidence",
                "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                "revision": 1,
                "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/labeling/r1",
                "market": "EU"
              },
              "afbe15cf-4bc3-402a-827d-7507d738fbdc": {
                "kind": "evidence",
                "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
                "revision": 1,
                "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
                "citation": "가상://검토",
                "market": "EU"
              }
            },
            "rule_versions": [
              {
                "id": "0810ffa3-743f-44c0-b1b9-29591d4abaef",
                "field": "ifu_document",
                "market": "EU",
                "section": "labeling",
                "version": 1,
                "reason": "가상 내부 사용설명서 연결 규칙"
              },
              {
                "id": "d5762eee-7971-4916-99fb-78cd7f624ea9",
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
                  "id": "0810ffa3-743f-44c0-b1b9-29591d4abaef",
                  "field": "ifu_document",
                  "market": "EU",
                  "section": "labeling",
                  "version": 1,
                  "reason": "가상 내부 사용설명서 연결 규칙"
                },
                {
                  "id": "d5762eee-7971-4916-99fb-78cd7f624ea9",
                  "field": "name",
                  "market": "EU",
                  "section": "overview",
                  "version": 1,
                  "reason": "가상 개요서 명칭 규칙"
                }
              ],
              "plans": [
                {
                  "id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                  "family_id": "525e161c-8bf6-4ba5-8433-e19462aa379f",
                  "version": 1,
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "document_type": "ifu",
                  "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                  "change_id": null,
                  "definition": {
                    "reviewer": "QA",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "EU",
                    "document_type": "ifu",
                    "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "package_id": "bad8ca37-953c-4733-90fd-73dd564c8dfe",
                    "change_id": null,
                    "effective_from": "2026-11-19",
                    "effective_until": "2026-12-19",
                    "lot_ids": [
                      "78dd066f-6c23-4a44-9d49-f9afdc72deee"
                    ],
                    "departments": [
                      "생산",
                      "품질"
                    ],
                    "reason": "가상 승인 문서 배포",
                    "document": {
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "product_id": "IVD-HIV-DEMO",
                      "section": "labeling",
                      "revision": 1,
                      "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1"
                    },
                    "package_version": 1,
                    "product_revision_id": "ee0a52a8-76e8-469b-bfd1-ab5e4836a5bc",
                    "watermark": "가상 제품 · 검토용 예시"
                  },
                  "state": "ready",
                  "created_at": "2026-11-29T00:14:32.736491+00:00"
                }
              ],
              "applications": [
                {
                  "id": "04dae368-5d78-4204-a259-942fab461eba",
                  "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                  "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                  "document_type": "ifu",
                  "version": 1,
                  "previous_id": null,
                  "request_key": "actual",
                  "request_hash": "0d9cdf2b72f5a3e9a5ded29ca4d1b926683f1a6172884e7964d061c6023c609c",
                  "snapshot": {
                    "reviewer": "QA",
                    "plan_id": "805c2361-cd7a-4420-a434-7d997e7effb1",
                    "lot_id": "78dd066f-6c23-4a44-9d49-f9afdc72deee",
                    "document_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "work_date": "2026-11-29",
                    "evidence_ids": [
                      "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                    ],
                    "previous_id": null,
                    "reason": "합성 작업 증빙 확인",
                    "product_id": "IVD-HIV-DEMO",
                    "market": "EU",
                    "lot_number": "IMPACT-3cb02981",
                    "plan_version": 1,
                    "expected_document": {
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "product_id": "IVD-HIV-DEMO",
                      "section": "labeling",
                      "revision": 1,
                      "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1"
                    },
                    "actual_document": {
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "product_id": "IVD-HIV-DEMO",
                      "section": "labeling",
                      "revision": 1,
                      "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1"
                    },
                    "status": "matched",
                    "status_label": "일치",
                    "confirmed_at": "2026-11-29T00:14:32.794662+00:00"
                  },
                  "created_at": "2026-11-29T00:14:32.794662+00:00"
                }
              ],
              "evidence_heads": {
                "06462a4f-08fd-4228-82ab-41b966c1ac34": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                "afbe15cf-4bc3-402a-827d-7507d738fbdc": "afbe15cf-4bc3-402a-827d-7507d738fbdc"
              },
              "document_heads": {
                "labeling": 2,
                "evidence_index": 1,
                "performance": 1,
                "overview": 1,
                "intended_use": 1
              }
            },
            "watermark": "가상 제품 · 검토용 예시"
          },
          "input_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649",
          "baseline_settings": {
            "mode": "managed",
            "version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
            "config_hash": "e9ed8c7fbeef09094582c81fdda1eaacecbe9748f2fafa0075b82905438c1822",
            "config": {
              "model_id": "mock-impact-G",
              "prompt_revision": "prompt-G",
              "prompt_text": "가상 검토용 근거 기반 설명",
              "response_schema_version": "impact-draft-v1",
              "inference": {
                "provider": "mock",
                "variant": "only_lot",
                "mock_delay_ms": 80,
                "temperature": 0.0,
                "max_tokens": 1000
              }
            },
            "active_epoch_at_registration": 1
          },
          "policy": {
            "id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
            "version": 1,
            "config": {
              "product_id": "IVD-HIV-DEMO",
              "market": "EU",
              "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
              "sample_basis_points": 10000,
              "minimum_samples": 2,
              "timeout_ms": 30000,
              "concurrency_limit": 1,
              "maximum_failure_rate": 0.2,
              "maximum_missing_items": 0,
              "required_kinds": [
                "lot_application"
              ],
              "reason": "합성 섀도 내부 기준",
              "reviewer": "synthetic-qa",
              "candidate_settings": {
                "mode": "managed",
                "version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
                "config_hash": "ff9c6950c5585b52a3746b297c673320d65ab5c1148ef913b851cc5859056917",
                "config": {
                  "model_id": "mock-impact-A",
                  "prompt_revision": "prompt-A",
                  "prompt_text": "가상 검토용 근거 기반 설명",
                  "response_schema_version": "impact-draft-v1",
                  "inference": {
                    "provider": "mock",
                    "variant": "omit_lot",
                    "mock_delay_ms": 5,
                    "temperature": 0.0,
                    "max_tokens": 1000
                  }
                }
              },
              "sampling_algorithm": "sha256-request-policy-v1"
            },
            "created_at": "2026-11-29T00:14:35.414818+00:00"
          },
          "sampling_bucket": 9137,
          "sampling_threshold": 10000,
          "sampling_algorithm": "sha256-request-policy-v1",
          "watermark": "합성 데이터 · 모의 평가"
        },
        "created_at": "2026-11-29T00:14:41.244493+00:00",
        "business_job": {
          "id": "4b4a259a-11a9-4fa3-be5b-0ac2cd3d5af5",
          "status": "succeeded",
          "version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
          "result": {
            "id": "274f1bb3-b7d8-4b59-b33d-8fcf12db0976",
            "status": "valid",
            "items": [
              {
                "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "reason": "가상 검토용 근거 기반 설명 · 배포 계획과 로트 적용 기록의 문서 개정본 재검토",
                "evidence_ids": [
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "06462a4f-08fd-4228-82ab-41b966c1ac34",
                  "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                ],
                "missing_information": [],
                "citations": [
                  {
                    "kind": "document",
                    "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                    "revision": 1,
                    "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
              "2f62a367-921b-4fdd-be80-fda5f54bfdda"
            ],
            "content_review": "미검증 · 검토자 대조 필요",
            "raw": {
              "items": [
                {
                  "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "reason": "가상 검토용 근거 기반 설명 · 배포 계획과 로트 적용 기록의 문서 개정본 재검토",
                  "evidence_ids": [
                    "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "06462a4f-08fd-4228-82ab-41b966c1ac34",
                    "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                  ],
                  "missing_information": [],
                  "citations": [
                    {
                      "kind": "document",
                      "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "section": "labeling",
                      "revision": 1,
                      "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                      "citation": "가상 메타데이터 HIV/labeling §1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                      "revision": 1,
                      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "market": "EU"
                    },
                    {
                      "kind": "evidence",
                      "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
            "prompt_version": "prompt-G",
            "model_id": "mock-impact-G",
            "content_validated": false,
            "shadow_request_id": null,
            "processing_ms": 80.50109999021515,
            "impact_item_ids": [
              "2f62a367-921b-4fdd-be80-fda5f54bfdda",
              "805c2361-cd7a-4420-a434-7d997e7effb1",
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "input_snapshot_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649",
            "used_setting_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
            "settings_snapshot": {
              "mode": "managed",
              "version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
              "config_hash": "e9ed8c7fbeef09094582c81fdda1eaacecbe9748f2fafa0075b82905438c1822",
              "config": {
                "model_id": "mock-impact-G",
                "prompt_revision": "prompt-G",
                "prompt_text": "가상 검토용 근거 기반 설명",
                "response_schema_version": "impact-draft-v1",
                "inference": {
                  "provider": "mock",
                  "variant": "only_lot",
                  "mock_delay_ms": 80,
                  "temperature": 0.0,
                  "max_tokens": 1000
                }
              },
              "active_epoch_at_registration": 1
            },
            "response_schema_version": "impact-draft-v1",
            "needs_review": false
          }
        },
        "pair": {
          "id": "42d1d9d7-0fef-47e5-84eb-ee06d10fd331",
          "request_id": "9be3f37c-c952-40ee-93c3-d7e4784e5cbf",
          "candidate_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
          "state": "succeeded",
          "attempts": 1,
          "missing_count": 1,
          "extra_count": 0,
          "invalid_count": 0,
          "mandatory_count": 1,
          "processing_ms": 5.942899966612458,
          "lease_until": null,
          "claim_token": "0218fcf0-85a8-4416-bdd8-5c899b8220a9",
          "result": {
            "status": "valid",
            "items": [
              {
                "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                "evidence_ids": [
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "06462a4f-08fd-4228-82ab-41b966c1ac34",
                  "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                ],
                "missing_information": [],
                "citations": [
                  {
                    "kind": "document",
                    "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "section": "labeling",
                    "revision": 1,
                    "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                    "revision": 1,
                    "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "market": "EU"
                  },
                  {
                    "kind": "evidence",
                    "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
              "2f62a367-921b-4fdd-be80-fda5f54bfdda"
            ],
            "content_review": "미검증 · 검토자 대조 필요",
            "impact_item_ids": [
              "2f62a367-921b-4fdd-be80-fda5f54bfdda",
              "805c2361-cd7a-4420-a434-7d997e7effb1"
            ],
            "processing_ms": 5.942899966612458,
            "used_setting_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
            "model_id": "mock-impact-A",
            "prompt_version": "prompt-A",
            "response_schema_version": "impact-draft-v1",
            "input_snapshot_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649",
            "method": "mock",
            "wall_ms": 2864.177400013432
          },
          "failure_reason": null
        },
        "comparison": {
          "baseline": {
            "missing_impact_ids": [],
            "extra_impact_ids": [],
            "invalid_evidence_count": 0,
            "mandatory_missing_ids": [],
            "processing_ms": 80.50109999021515,
            "wall_ms": null
          },
          "candidate": {
            "missing_impact_ids": [
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "extra_impact_ids": [],
            "invalid_evidence_count": 0,
            "mandatory_missing_ids": [
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "processing_ms": 5.942899966612458,
            "wall_ms": 2864.177400013432
          },
          "difference": {
            "missing": [
              "04dae368-5d78-4204-a259-942fab461eba"
            ],
            "extra": []
          },
          "basis": "고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님",
          "input_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649"
        },
        "qa_review": null,
        "attempts": [
          {
            "id": "31a08e05-badd-424b-9509-bcff3a202f06",
            "pair_id": "42d1d9d7-0fef-47e5-84eb-ee06d10fd331",
            "number": 1,
            "snapshot": {
              "state": "succeeded",
              "reason": null,
              "result": {
                "status": "valid",
                "items": [
                  {
                    "document_revision_id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                    "reason": "가상 검토용 근거 기반 설명 · 배포 계획 검토",
                    "evidence_ids": [
                      "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                      "06462a4f-08fd-4228-82ab-41b966c1ac34",
                      "afbe15cf-4bc3-402a-827d-7507d738fbdc"
                    ],
                    "missing_information": [],
                    "citations": [
                      {
                        "kind": "document",
                        "id": "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                        "section": "labeling",
                        "revision": 1,
                        "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                        "citation": "가상 메타데이터 HIV/labeling §1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "06462a4f-08fd-4228-82ab-41b966c1ac34",
                        "revision": 1,
                        "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                        "citation": "가상://HIV/labeling/r1",
                        "market": "EU"
                      },
                      {
                        "kind": "evidence",
                        "id": "afbe15cf-4bc3-402a-827d-7507d738fbdc",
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
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda"
                ],
                "content_review": "미검증 · 검토자 대조 필요",
                "impact_item_ids": [
                  "2f62a367-921b-4fdd-be80-fda5f54bfdda",
                  "805c2361-cd7a-4420-a434-7d997e7effb1"
                ],
                "processing_ms": 5.942899966612458,
                "used_setting_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
                "model_id": "mock-impact-A",
                "prompt_version": "prompt-A",
                "response_schema_version": "impact-draft-v1",
                "input_snapshot_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649",
                "method": "mock",
                "wall_ms": 2864.177400013432
              },
              "input_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649",
              "candidate_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd"
            },
            "created_at": "2026-11-29T00:14:44.866042+00:00"
          }
        ],
        "comparison_token": "b3edabd9f5ff68b293f866ad6f55f175413821f9f153161de3748b848015719c"
      }
    ],
    "signals": [
      {
        "id": "8f7575d3-af32-45b2-9a49-3a294b8cd35d",
        "policy_id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
        "signature": "02f178647b1663e2afedc556c2453861811597ac5d9a459fee9d181cdc8208b0",
        "state": "linked",
        "snapshot": {
          "assessment": {
            "policy_id": "f8a2ee1e-2142-4b44-83eb-c78f7983322a",
            "policy_version": 1,
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "candidate_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
            "period": {
              "start": null,
              "end": null,
              "timezone": "UTC"
            },
            "groups": [
              {
                "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
                "candidate_version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
                "market": "EU",
                "registered_requests": 2,
                "target_count": 2,
                "comparison_completed_count": 2,
                "comparison_metric_denominator": 2,
                "candidate_failed_count": 0,
                "candidate_executed_denominator": 2,
                "candidate_failure_rate": 0.0,
                "qa_completed_count": 1,
                "not_executed_count": 0,
                "cancelled_count": 0,
                "candidate_pending_count": 0,
                "candidate_missing_item_count": 2,
                "candidate_extra_item_count": 0,
                "candidate_invalid_evidence_count": 0,
                "candidate_mandatory_missing_count": 2,
                "candidate_average_processing_ms": 5.897349998122081,
                "quality_status": "내부 검토 필요",
                "quality_reason": "고정 후보·근거 ID 기준의 내부 검토 지표",
                "failure_rate_status": "기준 충족"
              }
            ],
            "evidence_cases": [
              {
                "request_id": "f83f19dc-950f-4b15-beb1-61373aede720",
                "pair_id": "df490d40-e058-4a69-bec3-199dace56289",
                "state": "succeeded",
                "reason": null,
                "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
                "comparison": {
                  "baseline": {
                    "missing_impact_ids": [],
                    "extra_impact_ids": [],
                    "invalid_evidence_count": 0,
                    "mandatory_missing_ids": [],
                    "processing_ms": 80.67140000639483,
                    "wall_ms": null
                  },
                  "candidate": {
                    "missing_impact_ids": [
                      "04dae368-5d78-4204-a259-942fab461eba"
                    ],
                    "extra_impact_ids": [],
                    "invalid_evidence_count": 0,
                    "mandatory_missing_ids": [
                      "04dae368-5d78-4204-a259-942fab461eba"
                    ],
                    "processing_ms": 5.851800029631704,
                    "wall_ms": 2992.579100013245
                  },
                  "difference": {
                    "missing": [
                      "04dae368-5d78-4204-a259-942fab461eba"
                    ],
                    "extra": []
                  },
                  "basis": "고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님",
                  "input_digest": "f666d59ff3e9cfba249c6ec68f062a70c532877fcdf7ae9abf7dcb9cca30f7c3"
                }
              },
              {
                "request_id": "9be3f37c-c952-40ee-93c3-d7e4784e5cbf",
                "pair_id": "42d1d9d7-0fef-47e5-84eb-ee06d10fd331",
                "state": "succeeded",
                "reason": null,
                "baseline_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
                "comparison": {
                  "baseline": {
                    "missing_impact_ids": [],
                    "extra_impact_ids": [],
                    "invalid_evidence_count": 0,
                    "mandatory_missing_ids": [],
                    "processing_ms": 80.50109999021515,
                    "wall_ms": null
                  },
                  "candidate": {
                    "missing_impact_ids": [
                      "04dae368-5d78-4204-a259-942fab461eba"
                    ],
                    "extra_impact_ids": [],
                    "invalid_evidence_count": 0,
                    "mandatory_missing_ids": [
                      "04dae368-5d78-4204-a259-942fab461eba"
                    ],
                    "processing_ms": 5.942899966612458,
                    "wall_ms": 2864.177400013432
                  },
                  "difference": {
                    "missing": [
                      "04dae368-5d78-4204-a259-942fab461eba"
                    ],
                    "extra": []
                  },
                  "basis": "고정 서버 후보 대비 구조화된 포함 ID 비교; 설명 의미의 자동 판정 아님",
                  "input_digest": "217ac67ff20881f36f706f4b931637097d510e90d0c4226e370a79d02c391649"
                }
              }
            ],
            "not_executed_reasons": {},
            "historical_failed_attempts": 0,
            "empty_status": null,
            "watermark": "합성 데이터 · 모의 평가"
          },
          "reason": "필수 로트 누락 2건에 대한 검토 의뢰",
          "next_action": "별도 QA가 후보 승인·보류 또는 활성 버전 이슈/복귀 화면에서 판단",
          "action": {
            "version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
            "decision_id": "2ee5b185-1bed-4ba0-9215-662b9514b8d9",
            "decision": "hold",
            "reviewer": "synthetic-qa",
            "reason": "비교 근거 확인 후 후보 적용 보류",
            "linked_at": "2026-11-29T00:14:46.517865+00:00"
          },
          "actions": [
            {
              "version_id": "14a8de7c-c020-4c55-9d7f-27d9bfda97dd",
              "decision_id": "2ee5b185-1bed-4ba0-9215-662b9514b8d9",
              "decision": "hold",
              "reviewer": "synthetic-qa",
              "reason": "비교 근거 확인 후 후보 적용 보류",
              "linked_at": "2026-11-29T00:14:46.517865+00:00"
            }
          ]
        },
        "created_at": "2026-11-29T00:14:45.365001+00:00"
      }
    ],
    "reviewer": "synthetic-qa",
    "reason": "버전 전환 전 비교 결과 확정",
    "frozen_at": "2026-11-29T00:14:46.852550+00:00",
    "watermark": "합성 데이터 · 모의 평가"
  },
  "request_key": "shadow-report",
  "request_hash": "ac0b5ccf004a7564d035068e49102d0802b08adb1f497da11aa8be63bb6c5b0b",
  "created_at": "2026-11-29T00:14:46.852550+00:00"
}
```