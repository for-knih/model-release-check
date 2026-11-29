# IVD 불만 추세·품질 신호 기간 보고서
가상 제품 · 검토용 예시
보고서 096ff251-9632-4bea-ab7b-b0d1f803a51e / v2 / 확정 검토자 가상 보고서 검토자
제품 IVD-COVID-DEMO / 시장 KR / 유형 missing_lot_label
불만 관찰 2026-11-25 ~ 2026-11-25
출고 기간 2026-11-25 ~ 2026-11-25
접수 3 / 전체 사건 2 / 비율 분자 사건 1 / 로트 미확인 1
분모 출고 1000 / 출고 1,000개당 1.000건/1,000개 / 내부 규칙 평가 가능
- 보류 사유: []
- 확정 사유: 수량 정정 후 최신 집계를 별도 개정 보고로 확정

## 로트별 추적
| 로트 | 접수 | 사건 | 출고 | 1,000개당 |
|---|---:|---:|---:|---:|
| COVID-TREND-cd60413e | 2 | 1 | 1000 | 1.0 |

## rule_evaluations
```json
[
  {
    "rule": {
      "id": "c8118e22-68ce-48e5-ad1b-9e0819752948",
      "code": "TREND-DEMO-CD60413E",
      "version": 1,
      "title": "가상 수량 정정 시연의 내부 비율 규칙",
      "kind": "rate",
      "threshold": 0.5,
      "min_shipments": 100,
      "min_incidents": 1,
      "effective_from": "2000-01-01",
      "effective_until": "2100-12-31"
    },
    "status": "detected",
    "observed": 1.0,
    "threshold": 0.5,
    "hold_reasons": [],
    "incident_ids": [
      "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b"
    ]
  }
]
```

## signals
```json
[
  {
    "id": "e9fbd94a-968d-4110-b27f-479932045089",
    "rule_id": "c8118e22-68ce-48e5-ad1b-9e0819752948",
    "product_id": "IVD-COVID-DEMO",
    "market": "KR",
    "status": "pending",
    "snapshot": {
      "automatic_detection": {
        "rule": {
          "id": "c8118e22-68ce-48e5-ad1b-9e0819752948",
          "code": "TREND-DEMO-CD60413E",
          "version": 1,
          "title": "가상 수량 정정 시연의 내부 비율 규칙",
          "kind": "rate",
          "threshold": 0.5,
          "min_shipments": 100,
          "min_incidents": 1,
          "effective_from": "2000-01-01",
          "effective_until": "2100-12-31"
        },
        "status": "detected",
        "observed": 1.0,
        "threshold": 0.5,
        "hold_reasons": [],
        "incident_ids": [
          "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b"
        ]
      },
      "aggregation": {
        "watermark": "가상 제품 · 검토용 예시",
        "query": {
          "product_id": "IVD-COVID-DEMO",
          "market": "KR",
          "lot_ids": [
            "e27bd7b6-f89e-435e-86a7-907e631428ef"
          ],
          "problem_type": "missing_lot_label",
          "complaint_start": "2026-11-25",
          "complaint_end": "2026-11-25",
          "shipment_start": "2026-11-25",
          "shipment_end": "2026-11-25",
          "min_shipments": 100,
          "min_incidents": 1
        },
        "raw_receipts": 3,
        "known_lot_receipts": 2,
        "unconfirmed_lot_receipts": 1,
        "all_incident_count": 2,
        "incident_count": 1,
        "shipment_quantity": 1000,
        "missing_lot_ids": [],
        "rate_per_1000": 1.0,
        "rate_label": "1.000건/1,000개",
        "judgment": "내부 규칙 평가 가능",
        "hold_reasons": [],
        "exclusions": [
          {
            "complaint_id": "40a3fe8a-81b6-410a-9f81-50d4df92e319",
            "reason": "로트 미확인: 로트 기준 분자·비율에서 제외"
          },
          {
            "complaint_id": "9ec2be8a-d9d5-47a9-bbd5-e347ea6baf20",
            "reason": "검토자가 동일 사건으로 확정: 대표 건 10c1dd5c-b0c1-453f-adb5-804fe2d7d43b"
          }
        ],
        "groups": [
          {
            "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
            "lot_number": "COVID-TREND-cd60413e",
            "raw_receipts": 2,
            "incidents": 1,
            "shipment_quantity": 1000,
            "rate_per_1000": 1.0,
            "complaint_ids": [
              "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
              "9ec2be8a-d9d5-47a9-bbd5-e347ea6baf20"
            ]
          }
        ],
        "incident_lot_count": 1,
        "incident_ids": [
          "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b"
        ],
        "complaints": [
          {
            "id": "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
            "received_on": "2026-11-25",
            "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
            "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "problem_type": "missing_lot_label",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 26,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-COVID-DEMO",
                  "market": "KR",
                  "lot_number": "COVID-TREND-cd60413e",
                  "problem_type": "missing_lot_label",
                  "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.307304+00:00"
              }
            ]
          },
          {
            "id": "40a3fe8a-81b6-410a-9f81-50d4df92e319",
            "received_on": "2026-11-25",
            "lot_id": null,
            "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "problem_type": "missing_lot_label",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 28,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-COVID-DEMO",
                  "market": "KR",
                  "lot_number": null,
                  "problem_type": "missing_lot_label",
                  "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.329448+00:00"
              }
            ]
          },
          {
            "id": "9ec2be8a-d9d5-47a9-bbd5-e347ea6baf20",
            "received_on": "2026-11-25",
            "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
            "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "problem_type": "missing_lot_label",
            "duplicate_of": "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
            "duplicate_review_confirmed": true,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 27,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-COVID-DEMO",
                  "market": "KR",
                  "lot_number": "COVID-TREND-cd60413e",
                  "problem_type": "missing_lot_label",
                  "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T00:29:46.317979+00:00"
              },
              {
                "id": 29,
                "actor": "가상 품질 검토자",
                "action": "duplicate_confirmed",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "representative_id": "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
                  "reason": "동일 상자의 중복 접수 확인"
                },
                "created_at": "2026-11-25T00:29:46.337215+00:00"
              }
            ]
          }
        ],
        "shipments": [
          {
            "id": "318f5fff-d34f-497c-a33f-a207be8dae27",
            "revision_id": "8d6de676-7930-4ffd-8306-2e1b765bcbb4",
            "version": 2,
            "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
            "quantity": 1000,
            "shipped_on": "2026-11-25",
            "slip_no": "COVID-TREND-QTY-cd60413e",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "id": "318f5fff-d34f-497c-a33f-a207be8dae27",
              "product_id": "IVD-COVID-DEMO",
              "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
              "lot_number": "COVID-TREND-cd60413e",
              "market": "KR",
              "customer": "가상 추세 거래처",
              "shipped_on": "2026-11-25",
              "quantity": 1000,
              "slip_no": "COVID-TREND-QTY-cd60413e",
              "line_no": "1",
              "revision": 2,
              "reviewer": "가상 품질 검토자",
              "expected_version": 1,
              "reason": "합성 출고 원장 대조로 수량을 500에서 1,000으로 정정",
              "created_at": "2026-11-25T00:29:46.402708+00:00"
            }
          }
        ],
        "lots": [
          {
            "id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
            "number": "COVID-TREND-cd60413e",
            "product_revision_id": "3fa819e0-16d9-4e29-a421-db8a0836cb97",
            "package_id": "304d53ca-52f5-407d-b44d-4cbe1da0cc19"
          }
        ]
      },
      "legal_reporting": "자동 법정 보고 판정 아님: 근거 불만의 담당자 보고 검토 참조"
    },
    "review": null,
    "created_at": "2026-11-25T00:29:46.427089+00:00",
    "history": []
  }
]
```

## aggregation
```json
{
  "watermark": "가상 제품 · 검토용 예시",
  "query": {
    "product_id": "IVD-COVID-DEMO",
    "market": "KR",
    "lot_ids": [
      "e27bd7b6-f89e-435e-86a7-907e631428ef"
    ],
    "problem_type": "missing_lot_label",
    "complaint_start": "2026-11-25",
    "complaint_end": "2026-11-25",
    "shipment_start": "2026-11-25",
    "shipment_end": "2026-11-25",
    "min_shipments": 100,
    "min_incidents": 1
  },
  "raw_receipts": 3,
  "known_lot_receipts": 2,
  "unconfirmed_lot_receipts": 1,
  "all_incident_count": 2,
  "incident_count": 1,
  "shipment_quantity": 1000,
  "missing_lot_ids": [],
  "rate_per_1000": 1.0,
  "rate_label": "1.000건/1,000개",
  "judgment": "내부 규칙 평가 가능",
  "hold_reasons": [],
  "exclusions": [
    {
      "complaint_id": "40a3fe8a-81b6-410a-9f81-50d4df92e319",
      "reason": "로트 미확인: 로트 기준 분자·비율에서 제외"
    },
    {
      "complaint_id": "9ec2be8a-d9d5-47a9-bbd5-e347ea6baf20",
      "reason": "검토자가 동일 사건으로 확정: 대표 건 10c1dd5c-b0c1-453f-adb5-804fe2d7d43b"
    }
  ],
  "groups": [
    {
      "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
      "lot_number": "COVID-TREND-cd60413e",
      "raw_receipts": 2,
      "incidents": 1,
      "shipment_quantity": 1000,
      "rate_per_1000": 1.0,
      "complaint_ids": [
        "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
        "9ec2be8a-d9d5-47a9-bbd5-e347ea6baf20"
      ]
    }
  ],
  "incident_lot_count": 1,
  "incident_ids": [
    "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b"
  ],
  "complaints": [
    {
      "id": "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
      "received_on": "2026-11-25",
      "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
      "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
      "problem_type": "missing_lot_label",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 26,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-COVID-DEMO",
            "market": "KR",
            "lot_number": "COVID-TREND-cd60413e",
            "problem_type": "missing_lot_label",
            "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.307304+00:00"
        }
      ]
    },
    {
      "id": "40a3fe8a-81b6-410a-9f81-50d4df92e319",
      "received_on": "2026-11-25",
      "lot_id": null,
      "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
      "problem_type": "missing_lot_label",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 28,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-COVID-DEMO",
            "market": "KR",
            "lot_number": null,
            "problem_type": "missing_lot_label",
            "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.329448+00:00"
        }
      ]
    },
    {
      "id": "9ec2be8a-d9d5-47a9-bbd5-e347ea6baf20",
      "received_on": "2026-11-25",
      "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
      "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
      "problem_type": "missing_lot_label",
      "duplicate_of": "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
      "duplicate_review_confirmed": true,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 27,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-COVID-DEMO",
            "market": "KR",
            "lot_number": "COVID-TREND-cd60413e",
            "problem_type": "missing_lot_label",
            "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T00:29:46.317979+00:00"
        },
        {
          "id": 29,
          "actor": "가상 품질 검토자",
          "action": "duplicate_confirmed",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "representative_id": "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b",
            "reason": "동일 상자의 중복 접수 확인"
          },
          "created_at": "2026-11-25T00:29:46.337215+00:00"
        }
      ]
    }
  ],
  "shipments": [
    {
      "id": "318f5fff-d34f-497c-a33f-a207be8dae27",
      "revision_id": "8d6de676-7930-4ffd-8306-2e1b765bcbb4",
      "version": 2,
      "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
      "quantity": 1000,
      "shipped_on": "2026-11-25",
      "slip_no": "COVID-TREND-QTY-cd60413e",
      "line_no": "1",
      "customer": "가상 추세 거래처",
      "record": {
        "id": "318f5fff-d34f-497c-a33f-a207be8dae27",
        "product_id": "IVD-COVID-DEMO",
        "lot_id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
        "lot_number": "COVID-TREND-cd60413e",
        "market": "KR",
        "customer": "가상 추세 거래처",
        "shipped_on": "2026-11-25",
        "quantity": 1000,
        "slip_no": "COVID-TREND-QTY-cd60413e",
        "line_no": "1",
        "revision": 2,
        "reviewer": "가상 품질 검토자",
        "expected_version": 1,
        "reason": "합성 출고 원장 대조로 수량을 500에서 1,000으로 정정",
        "created_at": "2026-11-25T00:29:46.402708+00:00"
      }
    }
  ],
  "lots": [
    {
      "id": "e27bd7b6-f89e-435e-86a7-907e631428ef",
      "number": "COVID-TREND-cd60413e",
      "product_revision_id": "3fa819e0-16d9-4e29-a421-db8a0836cb97",
      "package_id": "304d53ca-52f5-407d-b44d-4cbe1da0cc19"
    }
  ]
}
```
