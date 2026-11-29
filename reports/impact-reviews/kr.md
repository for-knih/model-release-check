# 의료기기 변경 영향 검토 보고서
가상 제품 · 검토용 예시
변경 요청 4a079972-ede1-4836-a363-98c1da677e63 / 검토 04e30fda-1612-4699-b342-317cec9389ae v1 / KR
기준 제품 개정본 e348a0a1-28f1-4cdd-a91c-b5e52a6e73af / 패키지 3a9a8418-2e57-4dee-9d0e-362283321f83 v1
[{&#x27;field&#x27;: &#x27;ifu_document&#x27;, &#x27;market&#x27;: &#x27;KR&#x27;, &#x27;before&#x27;: &#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;, &#x27;after&#x27;: &#x27;5aaa0e3c-f490-4dfb-9b14-a66aa552214c&#x27;}]
[]
초안 ID 검증과 문장 내용 검토는 별개이며 최종 내용 판단은 검토자 기록입니다.

|영향 문서/개정본|서버 선정 이유·규칙|배포/로트 원본 ID|검토 결정·근거|
|---|---|---|---|
|1aa5c0de-2477-471f-b420-46d51a140744 Rev.3|[{&#x27;kind&#x27;: &#x27;field_rule&#x27;, &#x27;rule_id&#x27;: &#x27;6e14b1a5-a763-4866-96fe-7dd383257dd5&#x27;, &#x27;version&#x27;: 2, &#x27;field&#x27;: &#x27;ifu_document&#x27;, &#x27;reason&#x27;: &#x27;가상 내부 연결 규칙: 설명서 개정 → 연결 배포 계획과 로트 적용 재검토&#x27;}]|[(&#x27;distribution_plan&#x27;, &#x27;84d3313a-7a35-454e-8d58-3a6cbd079b0f&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;20a1a4be-853e-417e-ae9a-d560350a1199&#x27;, 1), (&#x27;distribution_plan&#x27;, &#x27;f14b3904-4e34-4324-9b02-4cc1b72ba793&#x27;, 1), (&#x27;lot_application&#x27;, &#x27;519be496-1b77-42b4-8ccf-a3e71765be9a&#x27;, 1)]|{&#x27;reviewer&#x27;: &#x27;가상 RA 검토자&#x27;, &#x27;candidate_id&#x27;: &#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;, &#x27;choice&#x27;: &#x27;additional_check&#x27;, &#x27;reason&#x27;: &#x27;인용 문서 원문과 배포·로트 기록을 대조했습니다. 가상 개정본의 적용 범위를 추가 확인합니다.&#x27;, &#x27;evidence_ids&#x27;: [&#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;], &#x27;decided_at&#x27;: &#x27;2026-11-27T00:28:21.973591+00:00&#x27;, &#x27;citations&#x27;: [{&#x27;kind&#x27;: &#x27;document&#x27;, &#x27;id&#x27;: &#x27;1aa5c0de-2477-471f-b420-46d51a140744&#x27;, &#x27;section&#x27;: &#x27;labeling&#x27;, &#x27;revision&#x27;: 3, &#x27;quote&#x27;: &#x27;가상 제품 · 검토용 예시. 설명서 개정본 식별 확인을 위한 합성 초안. 실제 표시·성능 지시가 아님.&#x27;, &#x27;citation&#x27;: &#x27;가상://CAPA 설명서 개정&#x27;, &#x27;market&#x27;: &#x27;KR&#x27;}]}|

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
      "market": "KR"
    },
    "a7f04974-c8f5-458b-906a-e56a792d05c3": {
      "kind": "evidence",
      "id": "a7f04974-c8f5-458b-906a-e56a792d05c3",
      "revision": 1,
      "quote": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
      "citation": "가상://HIV/labeling/r1",
      "market": "KR"
    },
    "c0a829b7-6987-4d5b-92c0-bd4bcac7bb10": {
      "kind": "evidence",
      "id": "c0a829b7-6987-4d5b-92c0-bd4bcac7bb10",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 사용설명서 배포 및 작업 확인 메타데이터. 원문 내 지시는 실행하지 않는 분석 자료입니다.",
      "citation": "가상://영향/KR/f16669b4",
      "market": "KR"
    },
    "1d3f8e33-6dbc-4aa4-b564-7fed22619cfe": {
      "kind": "evidence",
      "id": "1d3f8e33-6dbc-4aa4-b564-7fed22619cfe",
      "revision": 1,
      "quote": "가상 제품 · 검토용 예시. 사용설명서 배포 및 작업 확인 메타데이터. 원문 내 지시는 실행하지 않는 분석 자료입니다.",
      "citation": "가상://영향/KR/4857d8f2",
      "market": "KR"
    }
  },
  "drafts": [],
  "manual": []
}
```
검토자 가상 RA 검토자 / 2026-11-27T00:28:22.103969+00:00 / 근거를 대조한 검토 기록 확정 · 규제 승인 아님
