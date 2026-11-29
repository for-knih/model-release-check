# QA 피드백 집계

가상 제품 · 검토용 예시

```json
{
  "filters": {
    "product_id": "IVD-HIV-DEMO",
    "market": "EU",
    "start": null,
    "end": null,
    "error_type": null
  },
  "overall": {
    "reviewed_item_count": 1,
    "modified_item_count": 1,
    "insufficient_item_count": 0,
    "modification_rate": 1.0,
    "status": "집계 완료"
  },
  "by_error_type": [
    {
      "error_type": "explanation_mismatch",
      "label": "근거와 설명 불일치",
      "reviewed_item_count": 1,
      "modified_item_count": 1,
      "insufficient_item_count": 0,
      "modification_rate": 1.0,
      "status": "집계 완료"
    },
    {
      "error_type": "missing_impact",
      "label": "영향 항목 누락",
      "reviewed_item_count": 1,
      "modified_item_count": 1,
      "insufficient_item_count": 0,
      "modification_rate": 1.0,
      "status": "집계 완료"
    }
  ],
  "by_product_market_day": [
    {
      "product_id": "IVD-HIV-DEMO",
      "market": "EU",
      "day_utc": "2026-11-27",
      "reviewed_item_count": 1,
      "modified_item_count": 1,
      "insufficient_item_count": 0,
      "modification_rate": 1.0,
      "status": "집계 완료"
    }
  ],
  "privacy": "집계에는 원문·수정문장·검토자 등 개인식별정보를 포함하지 않습니다",
  "timezone": "UTC",
  "human_review_status": "리뷰 미실시 · 합성 QA 기록만 있음"
}
```
