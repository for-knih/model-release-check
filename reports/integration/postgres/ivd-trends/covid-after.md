# IVD 불만 추세·품질 신호 기간 보고서
가상 제품 · 검토용 예시
보고서 eae2ce14-c73e-4344-9c58-96fb9ae5e954 / v2 / 확정 검토자 가상 보고서 검토자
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
| COVID-TREND-df4432a4 | 2 | 1 | 1000 | 1.0 |

## rule_evaluations
```json
[
  {
    "rule": {
      "id": "da751c4a-8224-41ec-8935-03dbc943521b",
      "code": "TREND-DEMO-DF4432A4",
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
      "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930"
    ]
  }
]
```

## signals
```json
[
  {
    "id": "3f12d1d8-7a30-4ecc-8d86-88eef6100211",
    "rule_id": "da751c4a-8224-41ec-8935-03dbc943521b",
    "product_id": "IVD-COVID-DEMO",
    "market": "KR",
    "status": "pending",
    "snapshot": {
      "automatic_detection": {
        "rule": {
          "id": "da751c4a-8224-41ec-8935-03dbc943521b",
          "code": "TREND-DEMO-DF4432A4",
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
          "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930"
        ]
      },
      "aggregation": {
        "watermark": "가상 제품 · 검토용 예시",
        "query": {
          "product_id": "IVD-COVID-DEMO",
          "market": "KR",
          "lot_ids": [
            "7dd8b319-a656-4e62-a8ee-fa4132027c33"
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
            "complaint_id": "2f168ca8-64bc-4e16-bfac-668ea52da3f0",
            "reason": "로트 미확인: 로트 기준 분자·비율에서 제외"
          },
          {
            "complaint_id": "8683a507-082d-40aa-8e3e-95f30d38ce91",
            "reason": "검토자가 동일 사건으로 확정: 대표 건 0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930"
          }
        ],
        "groups": [
          {
            "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
            "lot_number": "COVID-TREND-df4432a4",
            "raw_receipts": 2,
            "incidents": 1,
            "shipment_quantity": 1000,
            "rate_per_1000": 1.0,
            "complaint_ids": [
              "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
              "8683a507-082d-40aa-8e3e-95f30d38ce91"
            ]
          }
        ],
        "incident_lot_count": 1,
        "incident_ids": [
          "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930"
        ],
        "complaints": [
          {
            "id": "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
            "received_on": "2026-11-25",
            "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
            "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "problem_type": "missing_lot_label",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 16,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-COVID-DEMO",
                  "market": "KR",
                  "lot_number": "COVID-TREND-df4432a4",
                  "problem_type": "missing_lot_label",
                  "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:28.238579+00:00"
              }
            ]
          },
          {
            "id": "2f168ca8-64bc-4e16-bfac-668ea52da3f0",
            "received_on": "2026-11-25",
            "lot_id": null,
            "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "problem_type": "missing_lot_label",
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
                "created_at": "2026-11-25T05:17:28.269430+00:00"
              }
            ]
          },
          {
            "id": "8683a507-082d-40aa-8e3e-95f30d38ce91",
            "received_on": "2026-11-25",
            "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
            "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "problem_type": "missing_lot_label",
            "duplicate_of": "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
            "duplicate_review_confirmed": true,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 17,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-COVID-DEMO",
                  "market": "KR",
                  "lot_number": "COVID-TREND-df4432a4",
                  "problem_type": "missing_lot_label",
                  "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:28.255487+00:00"
              },
              {
                "id": 19,
                "actor": "가상 품질 검토자",
                "action": "duplicate_confirmed",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "representative_id": "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
                  "reason": "동일 상자의 중복 접수 확인"
                },
                "created_at": "2026-11-25T05:17:28.281065+00:00"
              }
            ]
          }
        ],
        "shipments": [
          {
            "id": "fff212bf-0cb4-4094-9d8a-91bc928a0fc4",
            "revision_id": "2e1db530-ab0a-4d22-be8d-7c0ff8c70132",
            "version": 2,
            "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
            "quantity": 1000,
            "shipped_on": "2026-11-25",
            "slip_no": "COVID-TREND-QTY-df4432a4",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "id": "fff212bf-0cb4-4094-9d8a-91bc928a0fc4",
              "product_id": "IVD-COVID-DEMO",
              "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
              "lot_number": "COVID-TREND-df4432a4",
              "market": "KR",
              "customer": "가상 추세 거래처",
              "shipped_on": "2026-11-25",
              "quantity": 1000,
              "slip_no": "COVID-TREND-QTY-df4432a4",
              "line_no": "1",
              "revision": 2,
              "reviewer": "가상 품질 검토자",
              "expected_version": 1,
              "reason": "합성 출고 원장 대조로 수량을 500에서 1,000으로 정정",
              "created_at": "2026-11-25T05:17:28.365977+00:00"
            }
          }
        ],
        "lots": [
          {
            "id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
            "number": "COVID-TREND-df4432a4",
            "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
            "package_id": "62905d83-4461-48d3-b499-f6f512928d14"
          }
        ]
      },
      "legal_reporting": "자동 법정 보고 판정 아님: 근거 불만의 담당자 보고 검토 참조"
    },
    "review": null,
    "created_at": "2026-11-25T05:17:28.392395+00:00",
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
      "7dd8b319-a656-4e62-a8ee-fa4132027c33"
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
      "complaint_id": "2f168ca8-64bc-4e16-bfac-668ea52da3f0",
      "reason": "로트 미확인: 로트 기준 분자·비율에서 제외"
    },
    {
      "complaint_id": "8683a507-082d-40aa-8e3e-95f30d38ce91",
      "reason": "검토자가 동일 사건으로 확정: 대표 건 0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930"
    }
  ],
  "groups": [
    {
      "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
      "lot_number": "COVID-TREND-df4432a4",
      "raw_receipts": 2,
      "incidents": 1,
      "shipment_quantity": 1000,
      "rate_per_1000": 1.0,
      "complaint_ids": [
        "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
        "8683a507-082d-40aa-8e3e-95f30d38ce91"
      ]
    }
  ],
  "incident_lot_count": 1,
  "incident_ids": [
    "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930"
  ],
  "complaints": [
    {
      "id": "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
      "received_on": "2026-11-25",
      "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
      "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
      "problem_type": "missing_lot_label",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 16,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-COVID-DEMO",
            "market": "KR",
            "lot_number": "COVID-TREND-df4432a4",
            "problem_type": "missing_lot_label",
            "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:28.238579+00:00"
        }
      ]
    },
    {
      "id": "2f168ca8-64bc-4e16-bfac-668ea52da3f0",
      "received_on": "2026-11-25",
      "lot_id": null,
      "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
      "problem_type": "missing_lot_label",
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
          "created_at": "2026-11-25T05:17:28.269430+00:00"
        }
      ]
    },
    {
      "id": "8683a507-082d-40aa-8e3e-95f30d38ce91",
      "received_on": "2026-11-25",
      "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
      "text": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
      "problem_type": "missing_lot_label",
      "duplicate_of": "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
      "duplicate_review_confirmed": true,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 17,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-COVID-DEMO",
            "market": "KR",
            "lot_number": "COVID-TREND-df4432a4",
            "problem_type": "missing_lot_label",
            "description": "가상 제품 · 검토용 예시: 외부 상자 로트 표기 누락",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:28.255487+00:00"
        },
        {
          "id": 19,
          "actor": "가상 품질 검토자",
          "action": "duplicate_confirmed",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "representative_id": "0c4d6fd0-0cc5-4cb1-9353-1d42b12e3930",
            "reason": "동일 상자의 중복 접수 확인"
          },
          "created_at": "2026-11-25T05:17:28.281065+00:00"
        }
      ]
    }
  ],
  "shipments": [
    {
      "id": "fff212bf-0cb4-4094-9d8a-91bc928a0fc4",
      "revision_id": "2e1db530-ab0a-4d22-be8d-7c0ff8c70132",
      "version": 2,
      "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
      "quantity": 1000,
      "shipped_on": "2026-11-25",
      "slip_no": "COVID-TREND-QTY-df4432a4",
      "line_no": "1",
      "customer": "가상 추세 거래처",
      "record": {
        "id": "fff212bf-0cb4-4094-9d8a-91bc928a0fc4",
        "product_id": "IVD-COVID-DEMO",
        "lot_id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
        "lot_number": "COVID-TREND-df4432a4",
        "market": "KR",
        "customer": "가상 추세 거래처",
        "shipped_on": "2026-11-25",
        "quantity": 1000,
        "slip_no": "COVID-TREND-QTY-df4432a4",
        "line_no": "1",
        "revision": 2,
        "reviewer": "가상 품질 검토자",
        "expected_version": 1,
        "reason": "합성 출고 원장 대조로 수량을 500에서 1,000으로 정정",
        "created_at": "2026-11-25T05:17:28.365977+00:00"
      }
    }
  ],
  "lots": [
    {
      "id": "7dd8b319-a656-4e62-a8ee-fa4132027c33",
      "number": "COVID-TREND-df4432a4",
      "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
      "package_id": "62905d83-4461-48d3-b499-f6f512928d14"
    }
  ]
}
```
