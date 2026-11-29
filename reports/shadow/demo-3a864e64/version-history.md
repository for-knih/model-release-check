# 영향평가 AI 승인·활성화·복귀 이력

가상 제품 · 검토용 예시

```json
{
  "id": "4963ed32-bf2e-4583-aa67-e7e28b3c8810",
  "product_id": "IVD-HIV-DEMO",
  "market": "EU",
  "schema_version": "impact-draft-v1",
  "active_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
  "epoch": 3,
  "active_version": {
    "id": "fefea04e-3a61-4806-995a-6e52f533c260",
    "product_id": "IVD-HIV-DEMO",
    "market": "EU",
    "version": 1,
    "name": "G",
    "baseline_id": null,
    "parent_id": null,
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
    "config_hash": "e9ed8c7fbeef09094582c81fdda1eaacecbe9748f2fafa0075b82905438c1822",
    "creator": "synthetic-author",
    "created_at": "2026-11-29T00:14:33.404927+00:00"
  },
  "transitions": [
    {
      "id": "7ddef4f1-1832-48ed-8eb6-c419965823c5",
      "scope_id": "4963ed32-bf2e-4583-aa67-e7e28b3c8810",
      "from_version_id": null,
      "to_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
      "decision_id": "bc6c65a3-8629-4ff6-8ac7-7a53f600fdd7",
      "kind": "activate",
      "epoch": 1,
      "snapshot": {
        "from_version_id": null,
        "to_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
        "to_config": {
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
        "config_hash": "e9ed8c7fbeef09094582c81fdda1eaacecbe9748f2fafa0075b82905438c1822",
        "reviewer": "synthetic-qa",
        "reason": "승인 근거 재확인 후 활성화",
        "decided_at": "2026-11-29T00:14:34.932215+00:00",
        "product_id": "IVD-HIV-DEMO",
        "market": "EU",
        "approval_id": "bc6c65a3-8629-4ff6-8ac7-7a53f600fdd7",
        "evaluation_id": "768fd88f-0687-4b32-8b1b-6d73decf5592",
        "review_token": "5021c3294698b8aeb4234cd3d12e60c822b26bbcd3cbd37c42e2933c484523c5"
      },
      "request_key": "fefea04e-3a61-4806-995a-6e52f533c260-activate",
      "request_hash": "0993a2e13295f8a32db99346402007ed01cba648e1d7706220c857626d9c0055",
      "created_at": "2026-11-29T00:14:34.932215+00:00"
    },
    {
      "id": "88e28bda-ac90-4849-973f-5a852abf4cf4",
      "scope_id": "4963ed32-bf2e-4583-aa67-e7e28b3c8810",
      "from_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
      "to_version_id": "e9ffc0e5-4d3c-4ef5-8f5a-c4db35c29ff4",
      "decision_id": "6d7e63ce-07da-41f0-80cc-85279fbbfa25",
      "kind": "activate",
      "epoch": 2,
      "snapshot": {
        "from_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
        "to_version_id": "e9ffc0e5-4d3c-4ef5-8f5a-c4db35c29ff4",
        "to_config": {
          "model_id": "mock-impact-B",
          "prompt_revision": "prompt-B",
          "prompt_text": "가상 검토용 근거 기반 설명",
          "response_schema_version": "impact-draft-v1",
          "inference": {
            "provider": "mock",
            "variant": "complete",
            "mock_delay_ms": 5,
            "temperature": 0.0,
            "max_tokens": 1000
          }
        },
        "config_hash": "83fad9419211445a7a894dcfbc99d50ecaf439bf066f18182b48d653038bdbad",
        "reviewer": "synthetic-qa",
        "reason": "승인 근거 재확인 후 활성화",
        "decided_at": "2026-11-29T00:14:54.137203+00:00",
        "product_id": "IVD-HIV-DEMO",
        "market": "EU",
        "approval_id": "6d7e63ce-07da-41f0-80cc-85279fbbfa25",
        "evaluation_id": "13c36f0b-7734-4de9-b2d4-32f082824d81",
        "review_token": "ddfd65ee9c16556af01b4ecaca6303937928efb1c18a02f981e709bd1fc9b4f5"
      },
      "request_key": "e9ffc0e5-4d3c-4ef5-8f5a-c4db35c29ff4-activate",
      "request_hash": "c8ab551d1003bff0510fa6eb7eea92a125103c1a290d81cb2c22281443235447",
      "created_at": "2026-11-29T00:14:54.137203+00:00"
    },
    {
      "id": "5e395d65-bda1-43de-9a6b-759649b7e93b",
      "scope_id": "4963ed32-bf2e-4583-aa67-e7e28b3c8810",
      "from_version_id": "e9ffc0e5-4d3c-4ef5-8f5a-c4db35c29ff4",
      "to_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
      "decision_id": "bc6c65a3-8629-4ff6-8ac7-7a53f600fdd7",
      "kind": "rollback",
      "epoch": 3,
      "snapshot": {
        "from_version_id": "e9ffc0e5-4d3c-4ef5-8f5a-c4db35c29ff4",
        "to_version_id": "fefea04e-3a61-4806-995a-6e52f533c260",
        "to_config": {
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
        "config_hash": "e9ed8c7fbeef09094582c81fdda1eaacecbe9748f2fafa0075b82905438c1822",
        "reviewer": "synthetic-qa",
        "reason": "이전 승인 버전으로 모의 복귀",
        "decided_at": "2026-11-29T00:14:58.464600+00:00",
        "product_id": "IVD-HIV-DEMO",
        "market": "EU",
        "issue_id": "c7ec88c6-dc34-48fb-8773-91b888ec6096",
        "issue_case_ids": [
          "b9c70f8a-015f-4582-b993-2c2fde4a629d"
        ],
        "original_approval_id": "bc6c65a3-8629-4ff6-8ac7-7a53f600fdd7",
        "evaluation_id": "768fd88f-0687-4b32-8b1b-6d73decf5592"
      },
      "request_key": "shadow-rollback",
      "request_hash": "91188f2b6406cd75d18a58c111d2ab14dfc7c7f3c38b7c6bcde75e5eafd88769",
      "created_at": "2026-11-29T00:14:58.464600+00:00"
    }
  ],
  "issues": [
    {
      "id": "c7ec88c6-dc34-48fb-8773-91b888ec6096",
      "scope_id": "4963ed32-bf2e-4583-aa67-e7e28b3c8810",
      "version_id": "e9ffc0e5-4d3c-4ef5-8f5a-c4db35c29ff4",
      "snapshot": {
        "reason": "합성 운영 이슈",
        "case_ids": [
          "b9c70f8a-015f-4582-b993-2c2fde4a629d"
        ],
        "reporter": "synthetic-author",
        "watermark": "가상 제품 · 검토용 예시"
      },
      "created_at": "2026-11-29T00:14:58.193049+00:00"
    }
  ]
}
```
