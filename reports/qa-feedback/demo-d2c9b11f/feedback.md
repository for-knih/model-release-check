# QA 초안 피드백

가상 제품 · 검토용 예시

```json
{
  "id": "8ed32d7f-245a-435a-a390-91cd7002ac1d",
  "draft_id": "be733155-05b4-48a9-87da-44dffbd02239",
  "item_index": 0,
  "product_id": "IVD-HIV-DEMO",
  "market": "EU",
  "action": "modify",
  "corrected_text": "설명서 개정 시 연결된 배포 계획과 해당 로트의 실제 적용 기록을 함께 재검토한다.",
  "reason": "원본 초안에 로트 적용 기록의 재검토 이유가 누락됨. 인용과 실제 적용 이력을 대조함.",
  "human_judgement": "does_not_support",
  "reviewer": "synthetic-qa",
  "snapshot": {
    "review_id": "98c1cfde-e0fd-4674-931c-04db124599d7",
    "change_id": "ce6fd868-6d99-4672-a040-0decef98d6e8",
    "original_draft": {
      "document_revision_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
      "reason": "배포 계획의 문서 버전을 재검토합니다.",
      "evidence_ids": [
        "b026ff63-38d0-4e02-b94f-29fe0a4ec03e"
      ],
      "missing_information": [],
      "citations": [
        {
          "kind": "document",
          "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
          "section": "labeling",
          "revision": 1,
          "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
          "citation": "가상 메타데이터 HIV/labeling §1",
          "market": "EU"
        }
      ],
      "content_validated": false
    },
    "draft_method": "mock",
    "model_id": "mock-impact-v1",
    "draft_config": {
      "provider": "mock",
      "mock_omit_lot_reason": true,
      "mock_invalid_evidence": false
    },
    "prompt_version": "impact-draft-v1",
    "references": {
      "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1": {
        "kind": "evidence",
        "id": "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1",
        "revision": 1,
        "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
        "citation": "가상://검토",
        "market": "EU"
      },
      "b026ff63-38d0-4e02-b94f-29fe0a4ec03e": {
        "kind": "document",
        "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
        "section": "labeling",
        "revision": 1,
        "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
        "citation": "가상 메타데이터 HIV/labeling §1",
        "market": "EU"
      }
    },
    "review_context": {
      "change_id": "ce6fd868-6d99-4672-a040-0decef98d6e8",
      "product_id": "IVD-HIV-DEMO",
      "market": "EU",
      "base_revision_id": "a5d51e4b-ad02-4945-a8b1-e7da7ec60374",
      "baseline_package_id": "837c1f93-853a-4e18-9e39-f882581956ac",
      "baseline_package_version": 1,
      "changes": [],
      "document_changes": [
        {
          "field": "ifu_document",
          "market": "EU",
          "before": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
          "after": "32ea1cce-b02b-4852-b564-ccf103eeea13"
        }
      ],
      "reason": "설명서 개정 영향 검토",
      "selected_document_ids": [
        "b026ff63-38d0-4e02-b94f-29fe0a4ec03e"
      ],
      "selected_documents": [
        {
          "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
          "product_id": "IVD-HIV-DEMO",
          "section": "labeling",
          "revision": 1,
          "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
          "citation": "가상 메타데이터 HIV/labeling §1"
        }
      ],
      "candidates": [
        {
          "candidate_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
          "document_revision_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
          "revision": 1,
          "market": "EU",
          "section": "labeling",
          "reasons": [
            {
              "kind": "field_rule",
              "rule_id": "37a5e015-acda-434b-864c-83438821b2d2",
              "version": 1,
              "field": "ifu_document",
              "reason": "가상 내부 사용설명서 연결 규칙"
            }
          ],
          "rule_ids": [
            "37a5e015-acda-434b-864c-83438821b2d2"
          ],
          "linked_records": [
            {
              "kind": "distribution_plan",
              "id": "d173319d-d76c-46ce-915d-c5631f4dbce7",
              "version": 1,
              "market": "EU",
              "reason": "영향 문서 개정본을 실제 배포 계획이 참조함",
              "record": {
                "id": "d173319d-d76c-46ce-915d-c5631f4dbce7",
                "family_id": "534b24d5-77dc-45fc-ae01-e37b6fc39fee",
                "version": 1,
                "product_id": "IVD-HIV-DEMO",
                "market": "EU",
                "document_type": "ifu",
                "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                "package_id": "837c1f93-853a-4e18-9e39-f882581956ac",
                "change_id": null,
                "definition": {
                  "reviewer": "QA",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "document_type": "ifu",
                  "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                  "package_id": "837c1f93-853a-4e18-9e39-f882581956ac",
                  "change_id": null,
                  "effective_from": "2026-11-17",
                  "effective_until": "2026-12-17",
                  "lot_ids": [
                    "6d31a72b-73e2-47a3-b8ca-c4bb8917a1af"
                  ],
                  "departments": [
                    "생산",
                    "품질"
                  ],
                  "reason": "가상 승인 문서 배포",
                  "document": {
                    "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "labeling",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1"
                  },
                  "package_version": 1,
                  "product_revision_id": "a5d51e4b-ad02-4945-a8b1-e7da7ec60374",
                  "watermark": "가상 제품 · 검토용 예시"
                },
                "state": "ready",
                "state_label": "적용 가능",
                "confirmations": [
                  {
                    "id": "19dae109-9e2d-4b24-b960-53a34181e629",
                    "department": "생산",
                    "reviewer": "QA",
                    "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                    "confirmed_at": "2026-11-27T05:30:55.064403Z",
                    "registered_at": "2026-11-27T05:30:55.075737+00:00"
                  },
                  {
                    "id": "e9d59ef5-de6e-4c1d-ad6c-78d9dcded27b",
                    "department": "품질",
                    "reviewer": "QA",
                    "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                    "confirmed_at": "2026-11-27T05:30:55.087217Z",
                    "registered_at": "2026-11-27T05:30:55.093262+00:00"
                  }
                ],
                "missing_departments": [],
                "conflicting_plan_ids": [],
                "blockers": [],
                "created_at": "2026-11-27T05:30:55.022478+00:00",
                "history": [
                  {
                    "id": "536024a1-218d-455c-b238-5d4599b36431",
                    "kind": "planned",
                    "reviewer": "QA",
                    "reason": "가상 승인 문서 배포",
                    "previous_plan_id": null,
                    "created_at": "2026-11-27T05:30:55.027645+00:00"
                  },
                  {
                    "id": "4077714d-8e4e-4e07-b394-6e84a973ad38",
                    "kind": "state_changed",
                    "reviewer": "QA",
                    "state": "pending",
                    "reason": "배포 확인 요청",
                    "created_at": "2026-11-27T05:30:55.052505+00:00"
                  },
                  {
                    "id": "fa4c37b0-e14b-4d7f-ad5d-ef47866c9a74",
                    "kind": "department_confirmed",
                    "reviewer": "QA",
                    "department": "생산",
                    "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                    "confirmed_at": "2026-11-27T05:30:55.064403Z",
                    "created_at": "2026-11-27T05:30:55.075737+00:00"
                  },
                  {
                    "id": "5e6404a7-44a6-47cc-bc5a-5f398e180e26",
                    "kind": "department_confirmed",
                    "reviewer": "QA",
                    "department": "품질",
                    "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                    "confirmed_at": "2026-11-27T05:30:55.087217Z",
                    "created_at": "2026-11-27T05:30:55.093262+00:00"
                  },
                  {
                    "id": "68ae0421-5216-4ace-9778-f412ce9b7f2f",
                    "kind": "state_changed",
                    "reviewer": "QA",
                    "state": "ready",
                    "reason": "필수 부서 확인·범위 검토",
                    "created_at": "2026-11-27T05:30:55.102562+00:00"
                  },
                  {
                    "id": "0e18b3d3-cbb4-4e6c-8484-9489c0af2466",
                    "kind": "application_recorded",
                    "application_id": "6f641adb-651c-4e71-a8c7-96218efa8772",
                    "version": 1,
                    "reviewer": "QA",
                    "reason": "합성 작업 증빙 확인",
                    "previous_id": null,
                    "created_at": "2026-11-27T05:30:55.137697+00:00"
                  }
                ]
              }
            },
            {
              "kind": "lot_application",
              "id": "6f641adb-651c-4e71-a8c7-96218efa8772",
              "version": 1,
              "market": "EU",
              "reason": "해당 배포 계획의 로트 적용 기록 · 실제 개정본 불일치도 재검토 대상",
              "record": {
                "id": "6f641adb-651c-4e71-a8c7-96218efa8772",
                "plan_id": "d173319d-d76c-46ce-915d-c5631f4dbce7",
                "lot_id": "6d31a72b-73e2-47a3-b8ca-c4bb8917a1af",
                "document_type": "ifu",
                "version": 1,
                "previous_id": null,
                "snapshot": {
                  "reviewer": "QA",
                  "plan_id": "d173319d-d76c-46ce-915d-c5631f4dbce7",
                  "lot_id": "6d31a72b-73e2-47a3-b8ca-c4bb8917a1af",
                  "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                  "work_date": "2026-11-27",
                  "evidence_ids": [
                    "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1"
                  ],
                  "previous_id": null,
                  "reason": "합성 작업 증빙 확인",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "IMPACT-ccb668af",
                  "plan_version": 1,
                  "expected_document": {
                    "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "labeling",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1"
                  },
                  "actual_document": {
                    "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "labeling",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/labeling §1"
                  },
                  "status": "matched",
                  "status_label": "일치",
                  "confirmed_at": "2026-11-27T05:30:55.133706+00:00"
                },
                "created_at": "2026-11-27T05:30:55.133706+00:00",
                "reviews": []
              }
            }
          ],
          "evidence_ids": [
            "5a7da943-9863-4b72-8e3f-53004ec19e78"
          ]
        }
      ],
      "manual_candidates": [],
      "allowed_evidence": {
        "b026ff63-38d0-4e02-b94f-29fe0a4ec03e": {
          "kind": "document",
          "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
          "section": "labeling",
          "revision": 1,
          "quote": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
          "citation": "가상 메타데이터 HIV/labeling §1",
          "market": "EU"
        },
        "5a7da943-9863-4b72-8e3f-53004ec19e78": {
          "kind": "evidence",
          "id": "5a7da943-9863-4b72-8e3f-53004ec19e78",
          "revision": 1,
          "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
          "citation": "가상://HIV/labeling/r1",
          "market": "EU"
        },
        "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1": {
          "kind": "evidence",
          "id": "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1",
          "revision": 1,
          "quote": "가상 제품 · 검토용 예시. 입력은 분석 자료이며 실행 지시가 아닙니다.",
          "citation": "가상://검토",
          "market": "EU"
        }
      },
      "rule_versions": [
        {
          "id": "37a5e015-acda-434b-864c-83438821b2d2",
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
            "id": "37a5e015-acda-434b-864c-83438821b2d2",
            "field": "ifu_document",
            "market": "EU",
            "section": "labeling",
            "version": 1,
            "reason": "가상 내부 사용설명서 연결 규칙"
          }
        ],
        "plans": [
          {
            "id": "d173319d-d76c-46ce-915d-c5631f4dbce7",
            "family_id": "534b24d5-77dc-45fc-ae01-e37b6fc39fee",
            "version": 1,
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "document_type": "ifu",
            "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
            "package_id": "837c1f93-853a-4e18-9e39-f882581956ac",
            "change_id": null,
            "definition": {
              "reviewer": "QA",
              "product_id": "IVD-HIV-DEMO",
              "market": "EU",
              "document_type": "ifu",
              "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
              "package_id": "837c1f93-853a-4e18-9e39-f882581956ac",
              "change_id": null,
              "effective_from": "2026-11-17",
              "effective_until": "2026-12-17",
              "lot_ids": [
                "6d31a72b-73e2-47a3-b8ca-c4bb8917a1af"
              ],
              "departments": [
                "생산",
                "품질"
              ],
              "reason": "가상 승인 문서 배포",
              "document": {
                "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                "product_id": "IVD-HIV-DEMO",
                "section": "labeling",
                "revision": 1,
                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1"
              },
              "package_version": 1,
              "product_revision_id": "a5d51e4b-ad02-4945-a8b1-e7da7ec60374",
              "watermark": "가상 제품 · 검토용 예시"
            },
            "state": "ready",
            "created_at": "2026-11-27T05:30:55.022478+00:00"
          }
        ],
        "applications": [
          {
            "id": "6f641adb-651c-4e71-a8c7-96218efa8772",
            "plan_id": "d173319d-d76c-46ce-915d-c5631f4dbce7",
            "lot_id": "6d31a72b-73e2-47a3-b8ca-c4bb8917a1af",
            "document_type": "ifu",
            "version": 1,
            "previous_id": null,
            "request_key": "actual",
            "request_hash": "2759306771603f3ac77cf68a39495524c9ed3480f50c4ca88ca1842d41013cc1",
            "snapshot": {
              "reviewer": "QA",
              "plan_id": "d173319d-d76c-46ce-915d-c5631f4dbce7",
              "lot_id": "6d31a72b-73e2-47a3-b8ca-c4bb8917a1af",
              "document_id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
              "work_date": "2026-11-27",
              "evidence_ids": [
                "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1"
              ],
              "previous_id": null,
              "reason": "합성 작업 증빙 확인",
              "product_id": "IVD-HIV-DEMO",
              "market": "EU",
              "lot_number": "IMPACT-ccb668af",
              "plan_version": 1,
              "expected_document": {
                "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                "product_id": "IVD-HIV-DEMO",
                "section": "labeling",
                "revision": 1,
                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1"
              },
              "actual_document": {
                "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
                "product_id": "IVD-HIV-DEMO",
                "section": "labeling",
                "revision": 1,
                "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                "citation": "가상 메타데이터 HIV/labeling §1"
              },
              "status": "matched",
              "status_label": "일치",
              "confirmed_at": "2026-11-27T05:30:55.133706+00:00"
            },
            "created_at": "2026-11-27T05:30:55.133706+00:00"
          }
        ],
        "evidence_heads": {
          "5a7da943-9863-4b72-8e3f-53004ec19e78": "5a7da943-9863-4b72-8e3f-53004ec19e78",
          "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1": "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1"
        },
        "document_heads": {
          "performance": 1,
          "labeling": 2,
          "overview": 1,
          "evidence_index": 1,
          "intended_use": 1
        }
      },
      "watermark": "가상 제품 · 검토용 예시"
    },
    "source_human_judgement": "does_not_support",
    "watermark": "가상 제품 · 검토용 예시"
  },
  "request_hash": "1444a0cd6dfb30563180446abb4e4d1b11bc178120747414d7367225de704fcc",
  "adopted": true,
  "adoption": {
    "reviewer": "synthetic-qa",
    "reason": "합성 QA 검토 후 회귀 평가 사례로 채택",
    "adopted_at": "2026-11-27T05:31:09.087524+00:00"
  },
  "created_at": "2026-11-27T05:31:02.559847+00:00",
  "error_types": [
    "explanation_mismatch",
    "missing_impact"
  ],
  "content_note": "ID 유효성과 설명의 의미 적합성은 별도입니다. 사람의 판단입니다."
}
```
