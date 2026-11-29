# IVD 불만 추세·품질 신호 기간 보고서
가상 제품 · 검토용 예시
보고서 8bf69ef8-f36d-47ff-ab79-e018c733c0f0 / v1 / 확정 검토자 가상 보고서 검토자
제품 IVD-HIV-DEMO / 시장 EU / 유형 outdated_ifu
불만 관찰 2026-11-25 ~ 2026-11-25
출고 기간 2026-11-25 ~ 2026-11-25
접수 7 / 전체 사건 6 / 비율 분자 사건 6 / 로트 미확인 0
분모 출고 1000 / 출고 1,000개당 6.000건/1,000개 / 내부 규칙 평가 가능
- 보류 사유: []
- 확정 사유: 두 로트 반복의 신호·CAPA 근거를 확인하여 기간 보고 확정

## 로트별 추적
| 로트 | 접수 | 사건 | 출고 | 1,000개당 |
|---|---:|---:|---:|---:|
| HIV-TREND-A-cd60413e | 4 | 3 | 500 | 6.0 |
| HIV-TREND-B-cd60413e | 3 | 3 | 500 | 6.0 |

## rule_evaluations
```json
[
  {
    "rule": {
      "id": "93c2702d-c097-41b6-9e37-3cc7f42b1324",
      "code": "TREND-RATE-001",
      "version": 1,
      "title": "내부 검토: 출고 1,000개당 사건 비율",
      "kind": "rate",
      "threshold": 5.0,
      "min_shipments": 100,
      "min_incidents": 2,
      "effective_from": "2000-01-01",
      "effective_until": "2100-12-31"
    },
    "status": "detected",
    "observed": 6.0,
    "threshold": 5.0,
    "hold_reasons": [],
    "incident_ids": [
      "0eea7815-4900-41b0-8a07-a224cbec728d",
      "1171592e-4981-4efb-a88d-47130370c051",
      "147fcc40-0115-4204-bd60-4bec5ab4942d",
      "578eebbc-6597-49f6-ad46-c5dc23c1e235",
      "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
      "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
    ]
  },
  {
    "rule": {
      "id": "f8659c3b-cbdf-4f41-aec7-6447aa2af426",
      "code": "TREND-LOTS-001",
      "version": 1,
      "title": "내부 검토: 같은 유형의 다중 로트 반복",
      "kind": "multi_lot",
      "threshold": 2.0,
      "min_shipments": 100,
      "min_incidents": 2,
      "effective_from": "2000-01-01",
      "effective_until": "2100-12-31"
    },
    "status": "detected",
    "observed": 2,
    "threshold": 2.0,
    "hold_reasons": [],
    "incident_ids": [
      "0eea7815-4900-41b0-8a07-a224cbec728d",
      "1171592e-4981-4efb-a88d-47130370c051",
      "147fcc40-0115-4204-bd60-4bec5ab4942d",
      "578eebbc-6597-49f6-ad46-c5dc23c1e235",
      "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
      "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
    ]
  }
]
```

## signals
```json
[
  {
    "id": "48f6d1f1-b942-45ee-b1b1-dc0bd4b97045",
    "rule_id": "93c2702d-c097-41b6-9e37-3cc7f42b1324",
    "product_id": "IVD-HIV-DEMO",
    "market": "EU",
    "status": "pending",
    "snapshot": {
      "automatic_detection": {
        "rule": {
          "id": "93c2702d-c097-41b6-9e37-3cc7f42b1324",
          "code": "TREND-RATE-001",
          "version": 1,
          "title": "내부 검토: 출고 1,000개당 사건 비율",
          "kind": "rate",
          "threshold": 5.0,
          "min_shipments": 100,
          "min_incidents": 2,
          "effective_from": "2000-01-01",
          "effective_until": "2100-12-31"
        },
        "status": "detected",
        "observed": 6.0,
        "threshold": 5.0,
        "hold_reasons": [],
        "incident_ids": [
          "0eea7815-4900-41b0-8a07-a224cbec728d",
          "1171592e-4981-4efb-a88d-47130370c051",
          "147fcc40-0115-4204-bd60-4bec5ab4942d",
          "578eebbc-6597-49f6-ad46-c5dc23c1e235",
          "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
          "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
        ]
      },
      "aggregation": {
        "watermark": "가상 제품 · 검토용 예시",
        "query": {
          "product_id": "IVD-HIV-DEMO",
          "market": "EU",
          "lot_ids": [
            "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "2586ed8b-40a8-44a3-bb13-2d295316b59f"
          ],
          "problem_type": "outdated_ifu",
          "complaint_start": "2026-11-25",
          "complaint_end": "2026-11-25",
          "shipment_start": "2026-11-25",
          "shipment_end": "2026-11-25",
          "min_shipments": 100,
          "min_incidents": 1
        },
        "raw_receipts": 7,
        "known_lot_receipts": 7,
        "unconfirmed_lot_receipts": 0,
        "all_incident_count": 6,
        "incident_count": 6,
        "shipment_quantity": 1000,
        "missing_lot_ids": [],
        "rate_per_1000": 6.0,
        "rate_label": "6.000건/1,000개",
        "judgment": "내부 규칙 평가 가능",
        "hold_reasons": [],
        "exclusions": [
          {
            "complaint_id": "a3b0b5c2-af3f-476b-b71b-33066e1eeb53",
            "reason": "검토자가 동일 사건으로 확정: 대표 건 578eebbc-6597-49f6-ad46-c5dc23c1e235"
          }
        ],
        "groups": [
          {
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "lot_number": "HIV-TREND-A-cd60413e",
            "raw_receipts": 4,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "0eea7815-4900-41b0-8a07-a224cbec728d",
              "1171592e-4981-4efb-a88d-47130370c051",
              "578eebbc-6597-49f6-ad46-c5dc23c1e235",
              "a3b0b5c2-af3f-476b-b71b-33066e1eeb53"
            ]
          },
          {
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "lot_number": "HIV-TREND-B-cd60413e",
            "raw_receipts": 3,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "147fcc40-0115-4204-bd60-4bec5ab4942d",
              "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
              "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
            ]
          }
        ],
        "incident_lot_count": 2,
        "incident_ids": [
          "0eea7815-4900-41b0-8a07-a224cbec728d",
          "1171592e-4981-4efb-a88d-47130370c051",
          "147fcc40-0115-4204-bd60-4bec5ab4942d",
          "578eebbc-6597-49f6-ad46-c5dc23c1e235",
          "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
          "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
        ],
        "complaints": [
          {
            "id": "0eea7815-4900-41b0-8a07-a224cbec728d",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 19,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.082322+00:00"
              }
            ]
          },
          {
            "id": "1171592e-4981-4efb-a88d-47130370c051",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 20,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.092942+00:00"
              }
            ]
          },
          {
            "id": "147fcc40-0115-4204-bd60-4bec5ab4942d",
            "received_on": "2026-11-25",
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 21,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.118165+00:00"
              }
            ]
          },
          {
            "id": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 18,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.070635+00:00"
              }
            ]
          },
          {
            "id": "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
            "received_on": "2026-11-25",
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 22,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.130586+00:00"
              }
            ]
          },
          {
            "id": "a3b0b5c2-af3f-476b-b71b-33066e1eeb53",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
            "duplicate_review_confirmed": true,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 24,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.153538+00:00"
              },
              {
                "id": 25,
                "actor": "가상 품질 검토자",
                "action": "duplicate_confirmed",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "representative_id": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
                  "reason": "같은 사진·같은 사건으로 검토 확정"
                },
                "created_at": "2026-11-25T00:29:46.164447+00:00"
              }
            ]
          },
          {
            "id": "d529cd21-8e23-4cd2-b9e9-c06a94cae224",
            "received_on": "2026-11-25",
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 23,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.141257+00:00"
              }
            ]
          }
        ],
        "shipments": [
          {
            "id": "2e850559-7ded-4618-9bf0-24996c83cb97",
            "revision_id": "6fd496e1-4e02-4126-92f3-af877de22c2d",
            "version": 1,
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-B-cd60413e-cd60413e",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-B-cd60413e",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-B-cd60413e-cd60413e",
              "line_no": "1",
              "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T00:29:46.110727+00:00"
            }
          },
          {
            "id": "37444b02-7926-44cb-971b-bdc589ac8d92",
            "revision_id": "00b962b2-2cdd-4fa4-bf33-223c608d28f6",
            "version": 1,
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-A-cd60413e-cd60413e",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-A-cd60413e",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-A-cd60413e-cd60413e",
              "line_no": "1",
              "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T00:29:46.060603+00:00"
            }
          }
        ],
        "lots": [
          {
            "id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "number": "HIV-TREND-A-cd60413e",
            "product_revision_id": "0b23ed06-e835-4ca9-8490-43a299278066",
            "package_id": "e0ae977c-f50b-4f36-a2d3-015305abac5f"
          },
          {
            "id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "number": "HIV-TREND-B-cd60413e",
            "product_revision_id": "0b23ed06-e835-4ca9-8490-43a299278066",
            "package_id": "e0ae977c-f50b-4f36-a2d3-015305abac5f"
          }
        ]
      },
      "legal_reporting": "자동 법정 보고 판정 아님: 근거 불만의 담당자 보고 검토 참조"
    },
    "review": null,
    "created_at": "2026-11-25T00:29:46.190592+00:00",
    "history": []
  },
  {
    "id": "aaff89ed-15a6-4b71-9b2a-772206b6287f",
    "rule_id": "f8659c3b-cbdf-4f41-aec7-6447aa2af426",
    "product_id": "IVD-HIV-DEMO",
    "market": "EU",
    "status": "action_linked",
    "snapshot": {
      "automatic_detection": {
        "rule": {
          "id": "f8659c3b-cbdf-4f41-aec7-6447aa2af426",
          "code": "TREND-LOTS-001",
          "version": 1,
          "title": "내부 검토: 같은 유형의 다중 로트 반복",
          "kind": "multi_lot",
          "threshold": 2.0,
          "min_shipments": 100,
          "min_incidents": 2,
          "effective_from": "2000-01-01",
          "effective_until": "2100-12-31"
        },
        "status": "detected",
        "observed": 2,
        "threshold": 2.0,
        "hold_reasons": [],
        "incident_ids": [
          "0eea7815-4900-41b0-8a07-a224cbec728d",
          "1171592e-4981-4efb-a88d-47130370c051",
          "147fcc40-0115-4204-bd60-4bec5ab4942d",
          "578eebbc-6597-49f6-ad46-c5dc23c1e235",
          "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
          "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
        ]
      },
      "aggregation": {
        "watermark": "가상 제품 · 검토용 예시",
        "query": {
          "product_id": "IVD-HIV-DEMO",
          "market": "EU",
          "lot_ids": [
            "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "2586ed8b-40a8-44a3-bb13-2d295316b59f"
          ],
          "problem_type": "outdated_ifu",
          "complaint_start": "2026-11-25",
          "complaint_end": "2026-11-25",
          "shipment_start": "2026-11-25",
          "shipment_end": "2026-11-25",
          "min_shipments": 100,
          "min_incidents": 1
        },
        "raw_receipts": 7,
        "known_lot_receipts": 7,
        "unconfirmed_lot_receipts": 0,
        "all_incident_count": 6,
        "incident_count": 6,
        "shipment_quantity": 1000,
        "missing_lot_ids": [],
        "rate_per_1000": 6.0,
        "rate_label": "6.000건/1,000개",
        "judgment": "내부 규칙 평가 가능",
        "hold_reasons": [],
        "exclusions": [
          {
            "complaint_id": "a3b0b5c2-af3f-476b-b71b-33066e1eeb53",
            "reason": "검토자가 동일 사건으로 확정: 대표 건 578eebbc-6597-49f6-ad46-c5dc23c1e235"
          }
        ],
        "groups": [
          {
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "lot_number": "HIV-TREND-A-cd60413e",
            "raw_receipts": 4,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "0eea7815-4900-41b0-8a07-a224cbec728d",
              "1171592e-4981-4efb-a88d-47130370c051",
              "578eebbc-6597-49f6-ad46-c5dc23c1e235",
              "a3b0b5c2-af3f-476b-b71b-33066e1eeb53"
            ]
          },
          {
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "lot_number": "HIV-TREND-B-cd60413e",
            "raw_receipts": 3,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "147fcc40-0115-4204-bd60-4bec5ab4942d",
              "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
              "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
            ]
          }
        ],
        "incident_lot_count": 2,
        "incident_ids": [
          "0eea7815-4900-41b0-8a07-a224cbec728d",
          "1171592e-4981-4efb-a88d-47130370c051",
          "147fcc40-0115-4204-bd60-4bec5ab4942d",
          "578eebbc-6597-49f6-ad46-c5dc23c1e235",
          "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
          "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
        ],
        "complaints": [
          {
            "id": "0eea7815-4900-41b0-8a07-a224cbec728d",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 19,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.082322+00:00"
              }
            ]
          },
          {
            "id": "1171592e-4981-4efb-a88d-47130370c051",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 20,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.092942+00:00"
              }
            ]
          },
          {
            "id": "147fcc40-0115-4204-bd60-4bec5ab4942d",
            "received_on": "2026-11-25",
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 21,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.118165+00:00"
              }
            ]
          },
          {
            "id": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 18,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.070635+00:00"
              }
            ]
          },
          {
            "id": "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
            "received_on": "2026-11-25",
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 22,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.130586+00:00"
              }
            ]
          },
          {
            "id": "a3b0b5c2-af3f-476b-b71b-33066e1eeb53",
            "received_on": "2026-11-25",
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
            "duplicate_review_confirmed": true,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 24,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.153538+00:00"
              },
              {
                "id": 25,
                "actor": "가상 품질 검토자",
                "action": "duplicate_confirmed",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "representative_id": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
                  "reason": "같은 사진·같은 사건으로 검토 확정"
                },
                "created_at": "2026-11-25T00:29:46.164447+00:00"
              }
            ]
          },
          {
            "id": "d529cd21-8e23-4cd2-b9e9-c06a94cae224",
            "received_on": "2026-11-25",
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 23,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-cd60413e",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.141257+00:00"
              }
            ]
          }
        ],
        "shipments": [
          {
            "id": "2e850559-7ded-4618-9bf0-24996c83cb97",
            "revision_id": "6fd496e1-4e02-4126-92f3-af877de22c2d",
            "version": 1,
            "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-B-cd60413e-cd60413e",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-B-cd60413e",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-B-cd60413e-cd60413e",
              "line_no": "1",
              "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T00:29:46.110727+00:00"
            }
          },
          {
            "id": "37444b02-7926-44cb-971b-bdc589ac8d92",
            "revision_id": "00b962b2-2cdd-4fa4-bf33-223c608d28f6",
            "version": 1,
            "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-A-cd60413e-cd60413e",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-A-cd60413e",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-A-cd60413e-cd60413e",
              "line_no": "1",
              "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T00:29:46.060603+00:00"
            }
          }
        ],
        "lots": [
          {
            "id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
            "number": "HIV-TREND-A-cd60413e",
            "product_revision_id": "0b23ed06-e835-4ca9-8490-43a299278066",
            "package_id": "e0ae977c-f50b-4f36-a2d3-015305abac5f"
          },
          {
            "id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
            "number": "HIV-TREND-B-cd60413e",
            "product_revision_id": "0b23ed06-e835-4ca9-8490-43a299278066",
            "package_id": "e0ae977c-f50b-4f36-a2d3-015305abac5f"
          }
        ]
      },
      "legal_reporting": "자동 법정 보고 판정 아님: 근거 불만의 담당자 보고 검토 참조"
    },
    "review": {
      "reviewer": "가상 품질 검토자",
      "status": "action_linked",
      "reason": "기존 설명서 개정 CAPA의 조사·효과성 자료로 연결",
      "complaint_id": null,
      "capa_id": "f1419163-0bbe-433a-bd4c-f00b6f2d15f1",
      "recall_id": null,
      "decided_at": "2026-11-25T00:29:46.231750+00:00"
    },
    "created_at": "2026-11-25T00:29:46.195597+00:00",
    "history": [
      {
        "reviewer": "가상 품질 검토자",
        "status": "investigating",
        "reason": "같은 유형이 두 로트에 반복되어 등록 근거 조사",
        "complaint_id": null,
        "capa_id": null,
        "recall_id": null,
        "decided_at": "2026-11-25T00:29:46.220633+00:00"
      },
      {
        "reviewer": "가상 품질 검토자",
        "status": "action_linked",
        "reason": "기존 설명서 개정 CAPA의 조사·효과성 자료로 연결",
        "complaint_id": null,
        "capa_id": "f1419163-0bbe-433a-bd4c-f00b6f2d15f1",
        "recall_id": null,
        "decided_at": "2026-11-25T00:29:46.231750+00:00"
      }
    ]
  }
]
```

## aggregation
```json
{
  "watermark": "가상 제품 · 검토용 예시",
  "query": {
    "product_id": "IVD-HIV-DEMO",
    "market": "EU",
    "lot_ids": [
      "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "2586ed8b-40a8-44a3-bb13-2d295316b59f"
    ],
    "problem_type": "outdated_ifu",
    "complaint_start": "2026-11-25",
    "complaint_end": "2026-11-25",
    "shipment_start": "2026-11-25",
    "shipment_end": "2026-11-25",
    "min_shipments": 100,
    "min_incidents": 1
  },
  "raw_receipts": 7,
  "known_lot_receipts": 7,
  "unconfirmed_lot_receipts": 0,
  "all_incident_count": 6,
  "incident_count": 6,
  "shipment_quantity": 1000,
  "missing_lot_ids": [],
  "rate_per_1000": 6.0,
  "rate_label": "6.000건/1,000개",
  "judgment": "내부 규칙 평가 가능",
  "hold_reasons": [],
  "exclusions": [
    {
      "complaint_id": "a3b0b5c2-af3f-476b-b71b-33066e1eeb53",
      "reason": "검토자가 동일 사건으로 확정: 대표 건 578eebbc-6597-49f6-ad46-c5dc23c1e235"
    }
  ],
  "groups": [
    {
      "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "lot_number": "HIV-TREND-A-cd60413e",
      "raw_receipts": 4,
      "incidents": 3,
      "shipment_quantity": 500,
      "rate_per_1000": 6.0,
      "complaint_ids": [
        "0eea7815-4900-41b0-8a07-a224cbec728d",
        "1171592e-4981-4efb-a88d-47130370c051",
        "578eebbc-6597-49f6-ad46-c5dc23c1e235",
        "a3b0b5c2-af3f-476b-b71b-33066e1eeb53"
      ]
    },
    {
      "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
      "lot_number": "HIV-TREND-B-cd60413e",
      "raw_receipts": 3,
      "incidents": 3,
      "shipment_quantity": 500,
      "rate_per_1000": 6.0,
      "complaint_ids": [
        "147fcc40-0115-4204-bd60-4bec5ab4942d",
        "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
        "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
      ]
    }
  ],
  "incident_lot_count": 2,
  "incident_ids": [
    "0eea7815-4900-41b0-8a07-a224cbec728d",
    "1171592e-4981-4efb-a88d-47130370c051",
    "147fcc40-0115-4204-bd60-4bec5ab4942d",
    "578eebbc-6597-49f6-ad46-c5dc23c1e235",
    "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
    "d529cd21-8e23-4cd2-b9e9-c06a94cae224"
  ],
  "complaints": [
    {
      "id": "0eea7815-4900-41b0-8a07-a224cbec728d",
      "received_on": "2026-11-25",
      "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 19,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-cd60413e",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.082322+00:00"
        }
      ]
    },
    {
      "id": "1171592e-4981-4efb-a88d-47130370c051",
      "received_on": "2026-11-25",
      "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 20,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-cd60413e",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.092942+00:00"
        }
      ]
    },
    {
      "id": "147fcc40-0115-4204-bd60-4bec5ab4942d",
      "received_on": "2026-11-25",
      "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 21,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-B-cd60413e",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.118165+00:00"
        }
      ]
    },
    {
      "id": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
      "received_on": "2026-11-25",
      "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 18,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-cd60413e",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.070635+00:00"
        }
      ]
    },
    {
      "id": "5e5a6d62-6531-4ebc-b53b-a1cc627e07bd",
      "received_on": "2026-11-25",
      "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 22,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-B-cd60413e",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.130586+00:00"
        }
      ]
    },
    {
      "id": "a3b0b5c2-af3f-476b-b71b-33066e1eeb53",
      "received_on": "2026-11-25",
      "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
      "duplicate_review_confirmed": true,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 24,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-cd60413e",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.153538+00:00"
        },
        {
          "id": 25,
          "actor": "가상 품질 검토자",
          "action": "duplicate_confirmed",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "representative_id": "578eebbc-6597-49f6-ad46-c5dc23c1e235",
            "reason": "같은 사진·같은 사건으로 검토 확정"
          },
          "created_at": "2026-11-25T00:29:46.164447+00:00"
        }
      ]
    },
    {
      "id": "d529cd21-8e23-4cd2-b9e9-c06a94cae224",
      "received_on": "2026-11-25",
      "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 23,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-B-cd60413e",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.141257+00:00"
        }
      ]
    }
  ],
  "shipments": [
    {
      "id": "2e850559-7ded-4618-9bf0-24996c83cb97",
      "revision_id": "6fd496e1-4e02-4126-92f3-af877de22c2d",
      "version": 1,
      "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
      "quantity": 500,
      "shipped_on": "2026-11-25",
      "slip_no": "HIV-TREND-B-cd60413e-cd60413e",
      "line_no": "1",
      "customer": "가상 추세 거래처",
      "record": {
        "product_id": "IVD-HIV-DEMO",
        "lot_number": "HIV-TREND-B-cd60413e",
        "customer": "가상 추세 거래처",
        "market": "EU",
        "shipped_on": "2026-11-25",
        "quantity": 500,
        "slip_no": "HIV-TREND-B-cd60413e-cd60413e",
        "line_no": "1",
        "lot_id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
        "reviewer": "가상 출고 담당자",
        "reason": "CSV 최초 등록",
        "created_at": "2026-11-25T00:29:46.110727+00:00"
      }
    },
    {
      "id": "37444b02-7926-44cb-971b-bdc589ac8d92",
      "revision_id": "00b962b2-2cdd-4fa4-bf33-223c608d28f6",
      "version": 1,
      "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "quantity": 500,
      "shipped_on": "2026-11-25",
      "slip_no": "HIV-TREND-A-cd60413e-cd60413e",
      "line_no": "1",
      "customer": "가상 추세 거래처",
      "record": {
        "product_id": "IVD-HIV-DEMO",
        "lot_number": "HIV-TREND-A-cd60413e",
        "customer": "가상 추세 거래처",
        "market": "EU",
        "shipped_on": "2026-11-25",
        "quantity": 500,
        "slip_no": "HIV-TREND-A-cd60413e-cd60413e",
        "line_no": "1",
        "lot_id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
        "reviewer": "가상 출고 담당자",
        "reason": "CSV 최초 등록",
        "created_at": "2026-11-25T00:29:46.060603+00:00"
      }
    }
  ],
  "lots": [
    {
      "id": "13dc287d-2e15-47e7-bc04-9c20277a67e9",
      "number": "HIV-TREND-A-cd60413e",
      "product_revision_id": "0b23ed06-e835-4ca9-8490-43a299278066",
      "package_id": "e0ae977c-f50b-4f36-a2d3-015305abac5f"
    },
    {
      "id": "2586ed8b-40a8-44a3-bb13-2d295316b59f",
      "number": "HIV-TREND-B-cd60413e",
      "product_revision_id": "0b23ed06-e835-4ca9-8490-43a299278066",
      "package_id": "e0ae977c-f50b-4f36-a2d3-015305abac5f"
    }
  ]
}
```
