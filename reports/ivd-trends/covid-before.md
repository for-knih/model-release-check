# IVD 불만 추세·품질 신호 기간 보고서
가상 제품 · 검토용 예시
보고서 80881031-073d-4cd8-9a3b-980905e941cc / v1 / 확정 검토자 가상 보고서 검토자
제품 IVD-COVID-DEMO / 시장 KR / 유형 missing_lot_label
불만 관찰 2026-11-25 ~ 2026-11-25
출고 기간 2026-11-25 ~ 2026-11-25
접수 3 / 전체 사건 2 / 비율 분자 사건 1 / 로트 미확인 1
분모 출고 None / 출고 1,000개당 산출 불가 / 판정 보류
- 보류 사유: [&#x27;출고 수량 누락 로트: e27bd7b6-f89e-435e-86a7-907e631428ef&#x27;, &#x27;출고 수량 누락 또는 0: 비율 산출 불가&#x27;]
- 확정 사유: 분모 누락과 중복·미확인 제외를 명시한 보류 보고 확정

## 로트별 추적
| 로트 | 접수 | 사건 | 출고 | 1,000개당 |
|---|---:|---:|---:|---:|
| COVID-TREND-cd60413e | 2 | 1 | None | None |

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
    "status": "held",
    "observed": null,
    "threshold": 0.5,
    "hold_reasons": [
      "출고 수량 누락 로트: e27bd7b6-f89e-435e-86a7-907e631428ef",
      "출고 수량 누락 또는 0: 비율 산출 불가",
      "규칙 최소 출고 100개 미달"
    ],
    "incident_ids": [
      "10c1dd5c-b0c1-453f-adb5-804fe2d7d43b"
    ]
  }
]
```

## signals
```json
[]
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
  "shipment_quantity": null,
  "missing_lot_ids": [
    "e27bd7b6-f89e-435e-86a7-907e631428ef"
  ],
  "rate_per_1000": null,
  "rate_label": "산출 불가",
  "judgment": "판정 보류",
  "hold_reasons": [
    "출고 수량 누락 로트: e27bd7b6-f89e-435e-86a7-907e631428ef",
    "출고 수량 누락 또는 0: 비율 산출 불가"
  ],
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
      "shipment_quantity": null,
      "rate_per_1000": null,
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
  "shipments": [],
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
