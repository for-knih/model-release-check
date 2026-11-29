# IVD 불만 추세·품질 신호 기간 보고서
가상 제품 · 검토용 예시
보고서 eb24b155-1adb-44c7-9e6e-f20d85b816c3 / v1 / 확정 검토자 가상 보고서 검토자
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
| HIV-TREND-B-df4432a4 | 3 | 3 | 500 | 6.0 |
| HIV-TREND-A-df4432a4 | 4 | 3 | 500 | 6.0 |

## rule_evaluations
```json
[
  {
    "rule": {
      "id": "6cb2b78d-b0c0-40a7-b18a-6e1c6338035f",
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
      "9080f3bd-1c2e-4d87-be73-657915f87a4d",
      "9544128a-e32f-490f-9d73-0f0684e7abcb",
      "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
      "d39f2c81-83aa-447f-813d-2a562c48b3ee",
      "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
      "f8a82c50-807e-4fea-8e67-08df37de8e74"
    ]
  },
  {
    "rule": {
      "id": "7d62a040-1851-45fd-a2c9-cfe62488f80c",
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
      "9080f3bd-1c2e-4d87-be73-657915f87a4d",
      "9544128a-e32f-490f-9d73-0f0684e7abcb",
      "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
      "d39f2c81-83aa-447f-813d-2a562c48b3ee",
      "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
      "f8a82c50-807e-4fea-8e67-08df37de8e74"
    ]
  }
]
```

## signals
```json
[
  {
    "id": "9301f572-d7ba-49ac-a587-54faf84ec05d",
    "rule_id": "6cb2b78d-b0c0-40a7-b18a-6e1c6338035f",
    "product_id": "IVD-HIV-DEMO",
    "market": "EU",
    "status": "pending",
    "snapshot": {
      "automatic_detection": {
        "rule": {
          "id": "6cb2b78d-b0c0-40a7-b18a-6e1c6338035f",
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
          "9080f3bd-1c2e-4d87-be73-657915f87a4d",
          "9544128a-e32f-490f-9d73-0f0684e7abcb",
          "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
          "d39f2c81-83aa-447f-813d-2a562c48b3ee",
          "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
          "f8a82c50-807e-4fea-8e67-08df37de8e74"
        ]
      },
      "aggregation": {
        "watermark": "가상 제품 · 검토용 예시",
        "query": {
          "product_id": "IVD-HIV-DEMO",
          "market": "EU",
          "lot_ids": [
            "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "30b28508-e412-477d-9a89-bbba6b8f8008"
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
            "complaint_id": "ab246246-df5c-4a76-875d-941dfdf3516c",
            "reason": "검토자가 동일 사건으로 확정: 대표 건 f4aa11cf-7a80-44fc-bba5-d337bfa1b350"
          }
        ],
        "groups": [
          {
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "lot_number": "HIV-TREND-B-df4432a4",
            "raw_receipts": 3,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "9544128a-e32f-490f-9d73-0f0684e7abcb",
              "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
              "f8a82c50-807e-4fea-8e67-08df37de8e74"
            ]
          },
          {
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "lot_number": "HIV-TREND-A-df4432a4",
            "raw_receipts": 4,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "9080f3bd-1c2e-4d87-be73-657915f87a4d",
              "ab246246-df5c-4a76-875d-941dfdf3516c",
              "d39f2c81-83aa-447f-813d-2a562c48b3ee",
              "f4aa11cf-7a80-44fc-bba5-d337bfa1b350"
            ]
          }
        ],
        "incident_lot_count": 2,
        "incident_ids": [
          "9080f3bd-1c2e-4d87-be73-657915f87a4d",
          "9544128a-e32f-490f-9d73-0f0684e7abcb",
          "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
          "d39f2c81-83aa-447f-813d-2a562c48b3ee",
          "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
          "f8a82c50-807e-4fea-8e67-08df37de8e74"
        ],
        "complaints": [
          {
            "id": "9080f3bd-1c2e-4d87-be73-657915f87a4d",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 9,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.885441+00:00"
              }
            ]
          },
          {
            "id": "9544128a-e32f-490f-9d73-0f0684e7abcb",
            "received_on": "2026-11-25",
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 13,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.974405+00:00"
              }
            ]
          },
          {
            "id": "ab246246-df5c-4a76-875d-941dfdf3516c",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
            "duplicate_review_confirmed": true,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 14,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.987394+00:00"
              },
              {
                "id": 15,
                "actor": "가상 품질 검토자",
                "action": "duplicate_confirmed",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "representative_id": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
                  "reason": "같은 사진·같은 사건으로 검토 확정"
                },
                "created_at": "2026-11-25T05:17:28.002365+00:00"
              }
            ]
          },
          {
            "id": "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
            "received_on": "2026-11-25",
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 11,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.940398+00:00"
              }
            ]
          },
          {
            "id": "d39f2c81-83aa-447f-813d-2a562c48b3ee",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 10,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.899429+00:00"
              }
            ]
          },
          {
            "id": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 8,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.872383+00:00"
              }
            ]
          },
          {
            "id": "f8a82c50-807e-4fea-8e67-08df37de8e74",
            "received_on": "2026-11-25",
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 12,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.957392+00:00"
              }
            ]
          }
        ],
        "shipments": [
          {
            "id": "d0b1805b-c55a-4659-8ea1-6355617af061",
            "revision_id": "de494e9c-7764-47bc-b32a-f02fe66f8ed5",
            "version": 1,
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-B-df4432a4-df4432a4",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-B-df4432a4",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-B-df4432a4-df4432a4",
              "line_no": "1",
              "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T05:17:27.930407+00:00"
            }
          },
          {
            "id": "eedcc1b6-507d-4a35-9a62-b6d0c981065d",
            "revision_id": "f6266b8d-be53-4da8-bb49-fdbe936c7f2d",
            "version": 1,
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-A-df4432a4-df4432a4",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-A-df4432a4",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-A-df4432a4-df4432a4",
              "line_no": "1",
              "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T05:17:27.864403+00:00"
            }
          }
        ],
        "lots": [
          {
            "id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "number": "HIV-TREND-B-df4432a4",
            "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
            "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e"
          },
          {
            "id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "number": "HIV-TREND-A-df4432a4",
            "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
            "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e"
          }
        ]
      },
      "legal_reporting": "자동 법정 보고 판정 아님: 근거 불만의 담당자 보고 검토 참조"
    },
    "review": null,
    "created_at": "2026-11-25T05:17:28.039858+00:00",
    "history": []
  },
  {
    "id": "f97e0eee-1007-41f9-a0ea-284f4287227a",
    "rule_id": "7d62a040-1851-45fd-a2c9-cfe62488f80c",
    "product_id": "IVD-HIV-DEMO",
    "market": "EU",
    "status": "action_linked",
    "snapshot": {
      "automatic_detection": {
        "rule": {
          "id": "7d62a040-1851-45fd-a2c9-cfe62488f80c",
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
          "9080f3bd-1c2e-4d87-be73-657915f87a4d",
          "9544128a-e32f-490f-9d73-0f0684e7abcb",
          "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
          "d39f2c81-83aa-447f-813d-2a562c48b3ee",
          "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
          "f8a82c50-807e-4fea-8e67-08df37de8e74"
        ]
      },
      "aggregation": {
        "watermark": "가상 제품 · 검토용 예시",
        "query": {
          "product_id": "IVD-HIV-DEMO",
          "market": "EU",
          "lot_ids": [
            "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "30b28508-e412-477d-9a89-bbba6b8f8008"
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
            "complaint_id": "ab246246-df5c-4a76-875d-941dfdf3516c",
            "reason": "검토자가 동일 사건으로 확정: 대표 건 f4aa11cf-7a80-44fc-bba5-d337bfa1b350"
          }
        ],
        "groups": [
          {
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "lot_number": "HIV-TREND-B-df4432a4",
            "raw_receipts": 3,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "9544128a-e32f-490f-9d73-0f0684e7abcb",
              "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
              "f8a82c50-807e-4fea-8e67-08df37de8e74"
            ]
          },
          {
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "lot_number": "HIV-TREND-A-df4432a4",
            "raw_receipts": 4,
            "incidents": 3,
            "shipment_quantity": 500,
            "rate_per_1000": 6.0,
            "complaint_ids": [
              "9080f3bd-1c2e-4d87-be73-657915f87a4d",
              "ab246246-df5c-4a76-875d-941dfdf3516c",
              "d39f2c81-83aa-447f-813d-2a562c48b3ee",
              "f4aa11cf-7a80-44fc-bba5-d337bfa1b350"
            ]
          }
        ],
        "incident_lot_count": 2,
        "incident_ids": [
          "9080f3bd-1c2e-4d87-be73-657915f87a4d",
          "9544128a-e32f-490f-9d73-0f0684e7abcb",
          "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
          "d39f2c81-83aa-447f-813d-2a562c48b3ee",
          "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
          "f8a82c50-807e-4fea-8e67-08df37de8e74"
        ],
        "complaints": [
          {
            "id": "9080f3bd-1c2e-4d87-be73-657915f87a4d",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 9,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.885441+00:00"
              }
            ]
          },
          {
            "id": "9544128a-e32f-490f-9d73-0f0684e7abcb",
            "received_on": "2026-11-25",
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 13,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.974405+00:00"
              }
            ]
          },
          {
            "id": "ab246246-df5c-4a76-875d-941dfdf3516c",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
            "duplicate_review_confirmed": true,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 14,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.987394+00:00"
              },
              {
                "id": 15,
                "actor": "가상 품질 검토자",
                "action": "duplicate_confirmed",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "representative_id": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
                  "reason": "같은 사진·같은 사건으로 검토 확정"
                },
                "created_at": "2026-11-25T05:17:28.002365+00:00"
              }
            ]
          },
          {
            "id": "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
            "received_on": "2026-11-25",
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 11,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.940398+00:00"
              }
            ]
          },
          {
            "id": "d39f2c81-83aa-447f-813d-2a562c48b3ee",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 10,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.899429+00:00"
              }
            ]
          },
          {
            "id": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
            "received_on": "2026-11-25",
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 8,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-A-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.872383+00:00"
              }
            ]
          },
          {
            "id": "f8a82c50-807e-4fea-8e67-08df37de8e74",
            "received_on": "2026-11-25",
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "problem_type": "outdated_ifu",
            "duplicate_of": null,
            "duplicate_review_confirmed": false,
            "evidence_ids": [],
            "aggregation_history": [
              {
                "id": 12,
                "actor": "가상 품질 검토자",
                "action": "received",
                "payload": {
                  "reviewer": "가상 품질 검토자",
                  "received_on": "2026-11-25",
                  "product_id": "IVD-HIV-DEMO",
                  "market": "EU",
                  "lot_number": "HIV-TREND-B-df4432a4",
                  "problem_type": "outdated_ifu",
                  "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
                  "observed_facts": "합성 사진 메타데이터",
                  "evidence_ids": [],
                  "owner": "가상 품질 담당자",
                  "due_date": "2026-11-25",
                  "synthetic": true
                },
                "created_at": "2026-11-25T05:17:27.957392+00:00"
              }
            ]
          }
        ],
        "shipments": [
          {
            "id": "d0b1805b-c55a-4659-8ea1-6355617af061",
            "revision_id": "de494e9c-7764-47bc-b32a-f02fe66f8ed5",
            "version": 1,
            "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-B-df4432a4-df4432a4",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-B-df4432a4",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-B-df4432a4-df4432a4",
              "line_no": "1",
              "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T05:17:27.930407+00:00"
            }
          },
          {
            "id": "eedcc1b6-507d-4a35-9a62-b6d0c981065d",
            "revision_id": "f6266b8d-be53-4da8-bb49-fdbe936c7f2d",
            "version": 1,
            "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "quantity": 500,
            "shipped_on": "2026-11-25",
            "slip_no": "HIV-TREND-A-df4432a4-df4432a4",
            "line_no": "1",
            "customer": "가상 추세 거래처",
            "record": {
              "product_id": "IVD-HIV-DEMO",
              "lot_number": "HIV-TREND-A-df4432a4",
              "customer": "가상 추세 거래처",
              "market": "EU",
              "shipped_on": "2026-11-25",
              "quantity": 500,
              "slip_no": "HIV-TREND-A-df4432a4-df4432a4",
              "line_no": "1",
              "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
              "reviewer": "가상 출고 담당자",
              "reason": "CSV 최초 등록",
              "created_at": "2026-11-25T05:17:27.864403+00:00"
            }
          }
        ],
        "lots": [
          {
            "id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
            "number": "HIV-TREND-B-df4432a4",
            "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
            "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e"
          },
          {
            "id": "30b28508-e412-477d-9a89-bbba6b8f8008",
            "number": "HIV-TREND-A-df4432a4",
            "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
            "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e"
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
      "capa_id": "e26d3f59-28e1-4376-9c1b-db6650efdedd",
      "recall_id": null,
      "links": {
        "capa": {
          "id": "e26d3f59-28e1-4376-9c1b-db6650efdedd",
          "complaint_ids": [
            "f86c861f-9994-4b88-a6a3-d152ad8ef58d"
          ]
        }
      },
      "decided_at": "2026-11-25T05:17:28.114419+00:00"
    },
    "created_at": "2026-11-25T05:17:28.051151+00:00",
    "history": [
      {
        "reviewer": "가상 품질 검토자",
        "status": "investigating",
        "reason": "같은 유형이 두 로트에 반복되어 등록 근거 조사",
        "complaint_id": null,
        "capa_id": null,
        "recall_id": null,
        "links": {},
        "decided_at": "2026-11-25T05:17:28.094553+00:00"
      },
      {
        "reviewer": "가상 품질 검토자",
        "status": "action_linked",
        "reason": "기존 설명서 개정 CAPA의 조사·효과성 자료로 연결",
        "complaint_id": null,
        "capa_id": "e26d3f59-28e1-4376-9c1b-db6650efdedd",
        "recall_id": null,
        "links": {
          "capa": {
            "id": "e26d3f59-28e1-4376-9c1b-db6650efdedd",
            "complaint_ids": [
              "f86c861f-9994-4b88-a6a3-d152ad8ef58d"
            ]
          }
        },
        "decided_at": "2026-11-25T05:17:28.114419+00:00"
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
      "25d25537-d209-4a15-9b6c-d3995d8b997e",
      "30b28508-e412-477d-9a89-bbba6b8f8008"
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
      "complaint_id": "ab246246-df5c-4a76-875d-941dfdf3516c",
      "reason": "검토자가 동일 사건으로 확정: 대표 건 f4aa11cf-7a80-44fc-bba5-d337bfa1b350"
    }
  ],
  "groups": [
    {
      "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
      "lot_number": "HIV-TREND-B-df4432a4",
      "raw_receipts": 3,
      "incidents": 3,
      "shipment_quantity": 500,
      "rate_per_1000": 6.0,
      "complaint_ids": [
        "9544128a-e32f-490f-9d73-0f0684e7abcb",
        "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
        "f8a82c50-807e-4fea-8e67-08df37de8e74"
      ]
    },
    {
      "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
      "lot_number": "HIV-TREND-A-df4432a4",
      "raw_receipts": 4,
      "incidents": 3,
      "shipment_quantity": 500,
      "rate_per_1000": 6.0,
      "complaint_ids": [
        "9080f3bd-1c2e-4d87-be73-657915f87a4d",
        "ab246246-df5c-4a76-875d-941dfdf3516c",
        "d39f2c81-83aa-447f-813d-2a562c48b3ee",
        "f4aa11cf-7a80-44fc-bba5-d337bfa1b350"
      ]
    }
  ],
  "incident_lot_count": 2,
  "incident_ids": [
    "9080f3bd-1c2e-4d87-be73-657915f87a4d",
    "9544128a-e32f-490f-9d73-0f0684e7abcb",
    "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
    "d39f2c81-83aa-447f-813d-2a562c48b3ee",
    "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
    "f8a82c50-807e-4fea-8e67-08df37de8e74"
  ],
  "complaints": [
    {
      "id": "9080f3bd-1c2e-4d87-be73-657915f87a4d",
      "received_on": "2026-11-25",
      "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 9,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-df4432a4",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:27.885441+00:00"
        }
      ]
    },
    {
      "id": "9544128a-e32f-490f-9d73-0f0684e7abcb",
      "received_on": "2026-11-25",
      "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 13,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-B-df4432a4",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:27.974405+00:00"
        }
      ]
    },
    {
      "id": "ab246246-df5c-4a76-875d-941dfdf3516c",
      "received_on": "2026-11-25",
      "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
      "duplicate_review_confirmed": true,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 14,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-df4432a4",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:27.987394+00:00"
        },
        {
          "id": 15,
          "actor": "가상 품질 검토자",
          "action": "duplicate_confirmed",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "representative_id": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
            "reason": "같은 사진·같은 사건으로 검토 확정"
          },
          "created_at": "2026-11-25T05:17:28.002365+00:00"
        }
      ]
    },
    {
      "id": "cbdb6d44-8fb3-427d-8717-8521cd17b8fb",
      "received_on": "2026-11-25",
      "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 11,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-B-df4432a4",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:27.940398+00:00"
        }
      ]
    },
    {
      "id": "d39f2c81-83aa-447f-813d-2a562c48b3ee",
      "received_on": "2026-11-25",
      "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 10,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-df4432a4",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:27.899429+00:00"
        }
      ]
    },
    {
      "id": "f4aa11cf-7a80-44fc-bba5-d337bfa1b350",
      "received_on": "2026-11-25",
      "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 8,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-A-df4432a4",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:27.872383+00:00"
        }
      ]
    },
    {
      "id": "f8a82c50-807e-4fea-8e67-08df37de8e74",
      "received_on": "2026-11-25",
      "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
      "text": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
      "problem_type": "outdated_ifu",
      "duplicate_of": null,
      "duplicate_review_confirmed": false,
      "evidence_ids": [],
      "aggregation_history": [
        {
          "id": 12,
          "actor": "가상 품질 검토자",
          "action": "received",
          "payload": {
            "reviewer": "가상 품질 검토자",
            "received_on": "2026-11-25",
            "product_id": "IVD-HIV-DEMO",
            "market": "EU",
            "lot_number": "HIV-TREND-B-df4432a4",
            "problem_type": "outdated_ifu",
            "description": "가상 제품 · 검토용 예시: 이전 설명서 동봉",
            "observed_facts": "합성 사진 메타데이터",
            "evidence_ids": [],
            "owner": "가상 품질 담당자",
            "due_date": "2026-11-25",
            "synthetic": true
          },
          "created_at": "2026-11-25T05:17:27.957392+00:00"
        }
      ]
    }
  ],
  "shipments": [
    {
      "id": "d0b1805b-c55a-4659-8ea1-6355617af061",
      "revision_id": "de494e9c-7764-47bc-b32a-f02fe66f8ed5",
      "version": 1,
      "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
      "quantity": 500,
      "shipped_on": "2026-11-25",
      "slip_no": "HIV-TREND-B-df4432a4-df4432a4",
      "line_no": "1",
      "customer": "가상 추세 거래처",
      "record": {
        "product_id": "IVD-HIV-DEMO",
        "lot_number": "HIV-TREND-B-df4432a4",
        "customer": "가상 추세 거래처",
        "market": "EU",
        "shipped_on": "2026-11-25",
        "quantity": 500,
        "slip_no": "HIV-TREND-B-df4432a4-df4432a4",
        "line_no": "1",
        "lot_id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
        "reviewer": "가상 출고 담당자",
        "reason": "CSV 최초 등록",
        "created_at": "2026-11-25T05:17:27.930407+00:00"
      }
    },
    {
      "id": "eedcc1b6-507d-4a35-9a62-b6d0c981065d",
      "revision_id": "f6266b8d-be53-4da8-bb49-fdbe936c7f2d",
      "version": 1,
      "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
      "quantity": 500,
      "shipped_on": "2026-11-25",
      "slip_no": "HIV-TREND-A-df4432a4-df4432a4",
      "line_no": "1",
      "customer": "가상 추세 거래처",
      "record": {
        "product_id": "IVD-HIV-DEMO",
        "lot_number": "HIV-TREND-A-df4432a4",
        "customer": "가상 추세 거래처",
        "market": "EU",
        "shipped_on": "2026-11-25",
        "quantity": 500,
        "slip_no": "HIV-TREND-A-df4432a4-df4432a4",
        "line_no": "1",
        "lot_id": "30b28508-e412-477d-9a89-bbba6b8f8008",
        "reviewer": "가상 출고 담당자",
        "reason": "CSV 최초 등록",
        "created_at": "2026-11-25T05:17:27.864403+00:00"
      }
    }
  ],
  "lots": [
    {
      "id": "25d25537-d209-4a15-9b6c-d3995d8b997e",
      "number": "HIV-TREND-B-df4432a4",
      "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
      "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e"
    },
    {
      "id": "30b28508-e412-477d-9a89-bbba6b8f8008",
      "number": "HIV-TREND-A-df4432a4",
      "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
      "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e"
    }
  ]
}
```
