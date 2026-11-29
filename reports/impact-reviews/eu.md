# 의료기기 변경 영향 검토 보고서
가상 제품 · 검토용 예시
변경 요청 4a079972-ede1-4836-a363-98c1da677e63 / 검토 af2ec9eb-3b2d-4024-96ef-085c095e8107 v1 / EU
기준 제품 개정본 e348a0a1-28f1-4cdd-a91c-b5e52a6e73af / 패키지 a3906c34-f197-4f86-ad9e-eaf3a9f61e69 v5
[{&#x27;field&#x27;: &#x27;ifu_document&#x27;, &#x27;market&#x27;: &#x27;EU&#x27;, &#x27;before&#x27;: &#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;, &#x27;after&#x27;: &#x27;5aaa0e3c-f490-4dfb-9b14-a66aa552214c&#x27;}]
[]
초안 ID 검증과 문장 내용 검토는 별개이며 최종 내용 판단은 검토자 기록입니다.

|영향 문서/개정본|서버 선정 이유·규칙|배포/로트 원본 ID|검토 결정·근거|
|---|---|---|---|
|1aa5c0de-2477-471f-b420-46d51a140744 Rev.3|[{&#x27;kind&#x27;: &#x27;field_rule&#x27;, &#x27;rule_id&#x27;: &#x27;5cb7a10e-8348-4107-b7d1-1cfbf8118c18&#x27;, &#x27;version&#x27;: 2, &#x27;field&#x27;: &#x27;ifu_document&#x27;, &#x27;reason&#x27;: &#x27;가상 내부 연결 규칙: 설명서 개정 → 연결 배포 계획과 로트 적용 재검토&#x27;}]|[(&#x27;distribution_plan&#x27;, &#x27;0858bc93-40a9-44bd-94cc-7185b94fccbc&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;afc84d7e-6991-4575-b6c3-9a0e4edf7f8e&#x27;, 1), (&#x27;distribution_plan&#x27;, &#x27;25248669-a4db-4222-86e2-8f045c37322d&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;002a810a-4dd2-4178-9c41-aae692818ec0&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;edd5ecad-ba85-4600-8d68-c45ace56ae3a&#x27;, 2), (&#x27;distribution_plan&#x27;, &#x27;279b157a-2f51-42ef-a617-8abe1b2c7610&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;fc85272d-c1fa-4a88-99f3-ed1e33e12745&#x27;, 1), (&#x27;distribution_plan&#x27;, &#x27;aefe1453-a237-401f-8890-c03cae00da2e&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;3cd86735-7d16-4ee5-993b-8cd898288fcd&#x27;, 1), (&#x27;distribution_plan&#x27;, &#x27;b1bcd20b-581e-4954-8314-57e7e90dfea9&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;84806e20-cba4-44e0-a50e-4765b450924b&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;a4689f41-c8b5-4c86-acee-2ff8fa9e7b76&#x27;, 2), (&#x27;distribution_plan&#x27;, &#x27;efa1e97b-917d-4c80-b150-503ae77455be&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;42d83fae-1243-478d-948c-dad536d8b26a&#x27;, 2), (&#x27;lot_application&#x27;, &#x27;7a301c99-43cf-41c0-8329-bf78e9621e78&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;7bf11a0c-51d1-4bbb-94c6-487bab4ef48d&#x27;, 3), (&#x27;lot_application&#x27;, &#x27;db1a6f70-b694-4250-a863-bdcf2a57f2ba&#x27;, 4)]|{&#x27;reviewer&#x27;: &#x27;가상 RA 검토자&#x27;, &#x27;candidate_id&#x27;: &#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;, &#x27;choice&#x27;: &#x27;revise&#x27;, &#x27;reason&#x27;: &#x27;인용 문서 원문과 배포·로트 기록을 대조했습니다. 가상 개정본의 적용 범위를 추가 확인합니다.&#x27;, &#x27;evidence_ids&#x27;: [&#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;], &#x27;decided_at&#x27;: &#x27;2026-11-27T00:28:21.550560+00:00&#x27;, &#x27;citations&#x27;: [{&#x27;kind&#x27;: &#x27;document&#x27;, &#x27;id&#x27;: &#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;, &#x27;section&#x27;: &#x27;labeling&#x27;, &#x27;revision&#x27;: 3, &#x27;quote&#x27;: &#x27;가상 제품 · 검토용 예시. 설명서 개정본 식별 확인을 위한 합성 초안. 실제 표시·성능 지시가 아님.&#x27;, &#x27;citation&#x27;: &#x27;가상://CAPA 설명서 개정&#x27;, &#x27;market&#x27;: &#x27;EU&#x27;}]}|

## 인용 원문·문서 섹션 및 초안 검증
```json
{
  "selected_documents": [
    {
      "id": "1aa5c0de-2477-471f-b420-46d51a140744",
      "product_id": "IVD-HIV-DEMO",
      "section": "labeling",
      "revision": 3,
      "content": "가상 제품 · 검토용 예시. 설명서 개정본 식별 확인을 위한 합성 초안. 실제 표시·성능 지시가 아님.",
      "citation": "가상://CAPA 설명서 개정"
    }
  ],
  "references": {
    "1aa5c0de-2477-471f-b420-46d51a140744": {
      "kind": "document",
      "id": "1aa5c0de-2477-471f-b420-46d51a140744",
      "section": "labeling",
      "revision": 3,
      "quote": "가상 제품 · 검토용 예시. 설명서 개정본 식별 확인을 위한 합성 초안. 실제 표시·성능 지시가 아님.",
      "citation": "가상://CAPA 설명서 개정",
      "market": "EU"
    },
    "a7f04974-c8f5-458b-906a-e56a792d05c3": {
      "kind": "evidence",
      "id": "a7f04974-c8f5-458b-906a-e56a792d05c3",
      "revision": 1,
      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
      "citation": "가상://HIV/labeling/r1",
      "market": "EU"
    },
    "de200d01-e425-4c6c-9c8b-ae26ed0b0963": {
      "kind": "evidence",
      "id": "de200d01-e425-4c6c-9c8b-ae26ed0b0963",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 사용설명서 배포 및 작업 확인 메타데이터. 원문 내 지시는 실행하지 않는 분석 자료입니다.",
      "citation": "가상://영향/EU/4857d8f2",
      "market": "EU"
    },
    "6c8457fc-9d9e-4fb2-9f5c-e2fa11f34754": {
      "kind": "evidence",
      "id": "6c8457fc-9d9e-4fb2-9f5c-e2fa11f34754",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 합성 창고 확인 메타데이터",
      "citation": "가상://격리/0f5af8bb",
      "market": "EU"
    },
    "4488f37b-f493-4f21-af1c-c90b18223df9": {
      "kind": "evidence",
      "id": "4488f37b-f493-4f21-af1c-c90b18223df9",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 합성 전표 메타데이터",
      "citation": "가상://부분/48323e9a",
      "market": "EU"
    },
    "160bc8bd-cbf8-4c69-81d6-74f46a6fcf89": {
      "kind": "evidence",
      "id": "160bc8bd-cbf8-4c69-81d6-74f46a6fcf89",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 사용설명서 배포 및 작업 확인 메타데이터. 원문 내 지시는 실행하지 않는 분석 자료입니다.",
      "citation": "가상://영향/EU/f16669b4",
      "market": "EU"
    },
    "9f4b6f06-81be-497d-9351-a0818c0bcd9a": {
      "kind": "evidence",
      "id": "9f4b6f06-81be-497d-9351-a0818c0bcd9a",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 합성 창고 확인 메타데이터",
      "citation": "가상://격리/ff0fd7ac",
      "market": "EU"
    },
    "ade36a4c-9296-45c2-a80a-84647d5b9bd5": {
      "kind": "evidence",
      "id": "ade36a4c-9296-45c2-a80a-84647d5b9bd5",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 실제 적용 개정본을 담당자가 합성 작업 자료로 대조",
      "citation": "가상://배포/39406bb1",
      "market": "EU"
    },
    "b7773ecf-addc-403c-9b94-98eec808f22b": {
      "kind": "evidence",
      "id": "b7773ecf-addc-403c-9b94-98eec808f22b",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 합성 포장 확인 자료",
      "citation": "가상://출고확인/91b8a30c",
      "market": "EU"
    },
    "3ffdd7bf-a19b-4eab-bbac-201cde28239e": {
      "kind": "evidence",
      "id": "3ffdd7bf-a19b-4eab-bbac-201cde28239e",
      "revision": 2,
      "quote": "가상 제품 · 검토용 예시. CAPA 관련 추가 확인 자료로 개정 설명서 적용을 담당자가 재확인",
      "citation": "가상://출고재확인/91b8a30c",
      "market": "EU"
    }
  },
  "drafts": [
    {
      "id": "32b9e87b-7af8-4f50-a520-76945ce36c2e",
      "review_id": "af2ec9eb-3b2d-4024-96ef-085c095e8107",
      "provider": "mock",
      "snapshot": {
        "status": "invalid",
        "items": [],
        "errors": [
          {
            "item_index": 0,
            "field": "evidence_ids",
            "code": "evidence_out_of_scope",
            "id": "MOCK-NOT-IN-SCOPE"
          }
        ],
        "schema_pass": true,
        "schema_valid_items": 1,
        "total_items": 1,
        "invalid_evidence_count": 1,
        "predicted_document_ids": [
          "1aa5c0de-2477-471f-b420-46d51a140744"
        ],
        "content_review": "미검증 · 검토자 대조 필요",
        "raw": {
          "items": [
            {
              "document_revision_id": "1aa5c0de-2477-471f-b420-46d51a140744",
              "reason": "연결된 배포·로트 적용의 문서 버전을 검토할 필요가 있습니다.",
              "evidence_ids": [
                "MOCK-NOT-IN-SCOPE"
              ],
              "missing_information": []
            }
          ]
        },
        "method": "mock",
        "ai_used": false,
        "mock": true,
        "prompt_version": "impact-draft-v1",
        "model_id": null,
        "content_validated": false
      },
      "created_at": "2026-11-27T00:28:21.120907+00:00"
    },
    {
      "id": "4cdfee53-d194-4522-9757-b90e2b2a10e5",
      "review_id": "af2ec9eb-3b2d-4024-96ef-085c095e8107",
      "provider": "manual",
      "snapshot": {
        "status": "valid",
        "items": [],
        "errors": [],
        "schema_pass": true,
        "schema_valid_items": 0,
        "total_items": 0,
        "invalid_evidence_count": 0,
        "predicted_document_ids": [],
        "content_review": "미검증 · 검토자 대조 필요",
        "raw": {
          "items": []
        },
        "method": "manual",
        "ai_used": false,
        "mock": false,
        "prompt_version": "impact-draft-v1",
        "model_id": null,
        "content_validated": false
      },
      "created_at": "2026-11-27T00:28:21.297014+00:00"
    }
  ],
  "manual": []
}
```
검토자 가상 RA 검토자 / 2026-11-27T00:28:21.808580+00:00 / 근거를 대조한 검토 기록 확정 · 규제 승인 아님
