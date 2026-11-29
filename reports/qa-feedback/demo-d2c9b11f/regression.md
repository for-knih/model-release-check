# QA 회귀 평가 · 모의 응답

가상 제품 · 검토용 예시

```json
{
  "id": "fd170ee6-c23d-4079-bf4d-ae4a881d5bca",
  "dataset_id": "aba0af8b-bb96-4dfd-80e5-0eabcdcee029",
  "product_id": "IVD-HIV-DEMO",
  "market": "EU",
  "signature": "582c6445ebd400f8fbfbfd3edfa323e88a2bba996c8d558978c5826ca0ed987e",
  "snapshot": {
    "conditions": {
      "reference_revisions": {
        "2136eabc-2372-4ab9-9a2e-ead725a9d967": [
          {
            "id": "0cdf1bf1-8cdc-4cc8-936d-ad71fd6da3b1",
            "revision": 1,
            "kind": "evidence"
          },
          {
            "id": "5a7da943-9863-4b72-8e3f-53004ec19e78",
            "revision": 1,
            "kind": "evidence"
          },
          {
            "id": "b026ff63-38d0-4e02-b94f-29fe0a4ec03e",
            "revision": 1,
            "kind": "document"
          }
        ]
      },
      "dataset_id": "aba0af8b-bb96-4dfd-80e5-0eabcdcee029",
      "dataset_version": 1,
      "dataset_digest": "30b4e81249fa6da014946ada7589aa40ae90ce8ccf96609c28a310d91f985d0d",
      "evaluation_code_version": "qa-regression-v1",
      "evaluation_code_sha256": "e4f760c17206020d36b2b75c4500e6c6773961b2da07d2eab7374fe76d4a0ef9",
      "baseline": {
        "variant": "complete",
        "model_version": "mock-baseline-v1",
        "prompt_version": "mock-prompt-v1"
      },
      "candidate": {
        "variant": "omit_lot",
        "model_version": "mock-candidate-v2",
        "prompt_version": "mock-prompt-v2"
      },
      "method": "mock",
      "baseline_behavior_fingerprint": "15f387cde68ae8d43ae86748e576d6786f12af7b5555f29103e2b7e7725cff5f",
      "candidate_behavior_fingerprint": "7e64b89ac68d6c7f32092e928820fa83a6f1d767584cb7cbb4b717ff781427f9",
      "actual_external_calls": 0
    },
    "server_rules": {
      "cases": [
        {
          "case_id": "2136eabc-2372-4ab9-9a2e-ead725a9d967",
          "missing_impact_item_ids": [],
          "extra_impact_item_ids": [],
          "mode": "frozen_server_rule_output_replay",
          "rule_versions": [
            {
              "id": "37a5e015-acda-434b-864c-83438821b2d2",
              "field": "ifu_document",
              "market": "EU",
              "section": "labeling",
              "version": 1,
              "reason": "가상 내부 사용설명서 연결 규칙"
            }
          ]
        }
      ],
      "missing_impact_item_count": 0,
      "extra_impact_item_count": 0
    },
    "baseline": {
      "metrics": {
        "case_count": 1,
        "schema_pass_cases": 1,
        "missing_impact_item_count": 0,
        "extra_impact_item_count": 0,
        "outside_evidence_count": 0,
        "structural_pass_cases": 1
      },
      "cases": [
        {
          "case_id": "2136eabc-2372-4ab9-9a2e-ead725a9d967",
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
      ]
    },
    "candidate": {
      "metrics": {
        "case_count": 1,
        "schema_pass_cases": 1,
        "missing_impact_item_count": 1,
        "extra_impact_item_count": 0,
        "outside_evidence_count": 0,
        "structural_pass_cases": 0
      },
      "cases": [
        {
          "case_id": "2136eabc-2372-4ab9-9a2e-ead725a9d967",
          "schema_pass": true,
          "missing_impact_item_ids": [
            "6f641adb-651c-4e71-a8c7-96218efa8772"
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
      ]
    },
    "regressed_case_ids": [
      "2136eabc-2372-4ab9-9a2e-ead725a9d967"
    ],
    "human_review_status": "리뷰 미실시 · 합성 QA 기록만 있음",
    "watermark": "가상 제품 · 검토용 예시"
  },
  "created_at": "2026-11-27T05:31:26.967828+00:00"
}
```
