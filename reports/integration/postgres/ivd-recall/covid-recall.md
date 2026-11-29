# IVD 로트 추적·회수 검토 보고서
가상 제품 · 검토용 예시

- 회수 건 ID: b7da1cd2-5482-427c-bb2e-25e2e4348257 / 제품 IVD-COVID-DEMO
- 기준 개정본: v2 / 7b0c4304-7e4c-46ab-bd7a-075d18284081
- 상태: 종결 검토 / 불만 38e68991-04cc-4dcf-a103-8887b247afef / CAPA ad7ebdc7-f3c7-44ce-9097-eba73a77b678
- 사유: 외부 상자 로트 표기 누락

| 시장 | 거래처 | 로트 | 대상 | 실물 회수 | 현장 처리 | 미해결 |
|---|---|---|---:|---:|---:|---:|
| KR | 가상 covid 거래처 2 | LOT-35bcbe44 | 40 | 0 | 0 | 40 |
| KR | 가상 covid 거래처 1 | LOT-35bcbe44 | 80 | 0 | 0 | 80 |

- 합계·실물 회수율: {&#x27;target&#x27;: 120, &#x27;physical&#x27;: 0, &#x27;onsite&#x27;: 0, &#x27;unresolved&#x27;: 120, &#x27;physical_rate&#x27;: 0.0}
- 시장별 합계: {&#x27;KR&#x27;: {&#x27;target&#x27;: 120, &#x27;physical&#x27;: 0, &#x27;onsite&#x27;: 0, &#x27;unresolved&#x27;: 120}}
- 검토 결정: None
- 종결 제한: [{&#x27;id&#x27;: &#x27;15356e1a-fce8-4e33-9f0c-b3cda9fb03f6&#x27;, &#x27;reason&#x27;: &#x27;현재 개정본 실제 통보 이력 없음&#x27;}, {&#x27;id&#x27;: &#x27;15356e1a-fce8-4e33-9f0c-b3cda9fb03f6&#x27;, &#x27;reason&#x27;: &#x27;거래처 미회신&#x27;}, {&#x27;id&#x27;: &#x27;cedeed1d-f199-46c3-8b8d-e8107385e1f8&#x27;, &#x27;reason&#x27;: &#x27;미해결 40개: 예외 검토 수량·근거·결정 필요&#x27;}, {&#x27;id&#x27;: &#x27;a1890b34-5ee9-43d9-b9ef-d558d0c67984&#x27;, &#x27;reason&#x27;: &#x27;미해결 80개: 예외 검토 수량·근거·결정 필요&#x27;}]

## 개정본·원본 출고·통보·회신·입고 정정·예외 검토·CAPA 근거

### revisions
```json
[
  {
    "id": "6893d143-e3dd-417f-a60e-69854c95006d",
    "version": 1,
    "snapshot": {
      "shipments": [
        {
          "id": "b017faa1-9fb6-4683-b829-439e39e09533",
          "product_id": "IVD-COVID-DEMO",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "market": "KR",
          "customer": "가상 covid 거래처 2",
          "shipped_on": "2026-11-25",
          "quantity": 40,
          "slip_no": "covid-12912620",
          "line_no": "2",
          "revision": 1,
          "shipment_revision_id": "fadb9227-ec77-41a2-8491-be7fcc082012"
        },
        {
          "id": "bf66b025-64af-474e-8798-a0622565513c",
          "product_id": "IVD-COVID-DEMO",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "market": "KR",
          "customer": "가상 covid 거래처 1",
          "shipped_on": "2026-11-25",
          "quantity": 60,
          "slip_no": "covid-12912620",
          "line_no": "1",
          "revision": 1,
          "shipment_revision_id": "8b1818b1-5929-47df-9b43-34356d996d3c"
        }
      ],
      "targets": [
        {
          "scope_key": "0ea5e1e441ee78b63e71317b6f34c4d3f1e509318a9f6680c6ae33a28432dff8",
          "market": "KR",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "customer": "가상 covid 거래처 2",
          "product_name": "COVID-19 항원 검사 가상 제품",
          "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
          "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
          "target": 40
        },
        {
          "scope_key": "f53acab98e4d3884540ecf6240282695b30f37d46d174b38608a4d29509eac60",
          "market": "KR",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "customer": "가상 covid 거래처 1",
          "product_name": "COVID-19 항원 검사 가상 제품",
          "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
          "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
          "target": 60
        }
      ],
      "lots": [
        {
          "id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "product_id": "IVD-COVID-DEMO",
          "market": "KR",
          "number": "LOT-35bcbe44",
          "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
          "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
          "snapshot": {
            "id": "62905d83-4461-48d3-b499-f6f512928d14",
            "family_id": "053819dd-9cad-4f69-833f-2d7189e85346",
            "product": {
              "id": "IVD-COVID-DEMO",
              "name": "COVID-19 항원 검사 가상 제품",
              "fictional": true
            },
            "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
            "product_revision": 1,
            "work_for_change_id": null,
            "market": "KR",
            "version": 1,
            "parent_id": null,
            "status": "internal_complete",
            "watermark": "가상 제품 · 검토용 예시",
            "regulatory_status": "규제 검토 필요",
            "regulatory_review": {
              "reviewer": "QA",
              "classification": "가상 분류",
              "submission_route": "가상 경로",
              "rationale": "합성 자료의 내부 시연",
              "source_ids": [
                "KR-MFDS"
              ],
              "fictional_review": true,
              "sources": [
                {
                  "market": "KR",
                  "number": "식품의약품안전처고시 제2026-58호",
                  "title": "체외진단의료기기 허가ㆍ신고ㆍ심사 등에 관한 규정",
                  "url": "https://www.law.go.kr/admRulLsInfoP.do?admRulSeq=2100000283814",
                  "publisher_url": "https://www.mfds.go.kr/law/board/boardDetail.do?brdId=data0008&menuKey=28&seq=15186",
                  "version": "제2026-58호; 시행 2026-08-10",
                  "checked_on": "2026-11-24",
                  "verification": "partial",
                  "verified_scope": "국가법령정보센터의 제목·고시번호·시행일 및 식약처 개정 공고 확인. 공고의 제25~27조 변경 설명 확인",
                  "unverified": [
                    "첨부 전문의 조항별 원문·별표 대조",
                    "제품별 국내 품목·등급·제출 경로",
                    "개별 제출자료 면제 및 적용성"
                  ]
                }
              ],
              "reviewed_at": "2026-11-25T05:17:24.105652+00:00"
            },
            "mappings": [
              {
                "key": "KR-OVERVIEW-001",
                "market": "KR",
                "mandatory": true,
                "section": "overview",
                "section_title": "제품 개요",
                "document": {
                  "id": "01530cd0-162d-4a88-a6fe-69a7ad8cbc6a",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "overview",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 제품 개요 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/overview §1"
                },
                "evidence": [
                  {
                    "id": "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "overview",
                    "revision": 1,
                    "title": "제품 개요 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/overview/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/overview",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-INTENDED_USE-001",
                "market": "KR",
                "mandatory": true,
                "section": "intended_use",
                "section_title": "사용 목적",
                "document": {
                  "id": "ac50a311-c568-4356-a698-85cbc2db1058",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "intended_use",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 사용 목적 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/intended_use §1"
                },
                "evidence": [
                  {
                    "id": "eb547374-5a3c-4b67-aa9c-5345d60dd4f5",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "intended_use",
                    "revision": 1,
                    "title": "사용 목적 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/intended_use/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/intended_use",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-PERFORMANCE-001",
                "market": "KR",
                "mandatory": true,
                "section": "performance",
                "section_title": "성능평가 요약",
                "document": {
                  "id": "4d6f25ca-0821-4bfb-9acd-66b28625d862",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "performance",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 성능평가 요약 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/performance §1"
                },
                "evidence": [
                  {
                    "id": "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "overview",
                    "revision": 1,
                    "title": "제품 개요 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/overview/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/performance",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-LABELING-001",
                "market": "KR",
                "mandatory": true,
                "section": "labeling",
                "section_title": "표시사항 초안",
                "document": {
                  "id": "9e1a047d-c78f-46eb-8d93-1860bb0d089a",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "labeling",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/labeling §1"
                },
                "evidence": [
                  {
                    "id": "0cd55f4d-f1ba-4b53-97c5-ff7d5e3d7919",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "labeling",
                    "revision": 1,
                    "title": "표시사항 초안 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/labeling/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/labeling",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-EVIDENCE_INDEX-001",
                "market": "KR",
                "mandatory": true,
                "section": "evidence_index",
                "section_title": "증빙 목록",
                "document": {
                  "id": "4a9694e6-e30a-4fc7-aaf8-c53274e80465",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "evidence_index",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 증빙 목록 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/evidence_index §1"
                },
                "evidence": [
                  {
                    "id": "b2fb6d77-4866-4ace-bc2e-88e999a8fb46",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "evidence_index",
                    "revision": 1,
                    "title": "증빙 목록 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/evidence_index/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/evidence_index",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              }
            ],
            "evidence_list": [
              {
                "id": "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5",
                "product_id": "IVD-COVID-DEMO",
                "key": "overview",
                "revision": 1,
                "title": "제품 개요 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/overview/r1",
                "previous_id": null
              },
              {
                "id": "eb547374-5a3c-4b67-aa9c-5345d60dd4f5",
                "product_id": "IVD-COVID-DEMO",
                "key": "intended_use",
                "revision": 1,
                "title": "사용 목적 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/intended_use/r1",
                "previous_id": null
              },
              {
                "id": "0cd55f4d-f1ba-4b53-97c5-ff7d5e3d7919",
                "product_id": "IVD-COVID-DEMO",
                "key": "labeling",
                "revision": 1,
                "title": "표시사항 초안 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/labeling/r1",
                "previous_id": null
              },
              {
                "id": "b2fb6d77-4866-4ace-bc2e-88e999a8fb46",
                "product_id": "IVD-COVID-DEMO",
                "key": "evidence_index",
                "revision": 1,
                "title": "증빙 목록 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/evidence_index/r1",
                "previous_id": null
              }
            ],
            "requests": [],
            "can_complete": true,
            "unresolved": [],
            "unverified_sources": [
              {
                "requirement_key": "KR-OVERVIEW-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-INTENDED_USE-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-PERFORMANCE-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-LABELING-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-EVIDENCE_INDEX-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              }
            ],
            "history": [
              {
                "id": 11,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "system",
                "action": "package_created",
                "payload": {
                  "basis": "fictional"
                },
                "created_at": "2026-11-25T05:17:24.068307+00:00"
              },
              {
                "id": 12,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "regulatory_review",
                "payload": {
                  "reviewer": "QA",
                  "classification": "가상 분류",
                  "submission_route": "가상 경로",
                  "rationale": "합성 자료의 내부 시연",
                  "source_ids": [
                    "KR-MFDS"
                  ],
                  "fictional_review": true,
                  "sources": [
                    {
                      "market": "KR",
                      "number": "식품의약품안전처고시 제2026-58호",
                      "title": "체외진단의료기기 허가ㆍ신고ㆍ심사 등에 관한 규정",
                      "url": "https://www.law.go.kr/admRulLsInfoP.do?admRulSeq=2100000283814",
                      "publisher_url": "https://www.mfds.go.kr/law/board/boardDetail.do?brdId=data0008&menuKey=28&seq=15186",
                      "version": "제2026-58호; 시행 2026-08-10",
                      "checked_on": "2026-11-24",
                      "verification": "partial",
                      "verified_scope": "국가법령정보센터의 제목·고시번호·시행일 및 식약처 개정 공고 확인. 공고의 제25~27조 변경 설명 확인",
                      "unverified": [
                        "첨부 전문의 조항별 원문·별표 대조",
                        "제품별 국내 품목·등급·제출 경로",
                        "개별 제출자료 면제 및 적용성"
                      ]
                    }
                  ],
                  "reviewed_at": "2026-11-25T05:17:24.105652+00:00"
                },
                "created_at": "2026-11-25T05:17:24.105652+00:00"
              },
              {
                "id": 13,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-OVERVIEW-001",
                  "document_id": "01530cd0-162d-4a88-a6fe-69a7ad8cbc6a",
                  "evidence_ids": [
                    "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.135766+00:00"
              },
              {
                "id": 14,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-INTENDED_USE-001",
                  "document_id": "ac50a311-c568-4356-a698-85cbc2db1058",
                  "evidence_ids": [
                    "eb547374-5a3c-4b67-aa9c-5345d60dd4f5"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.155682+00:00"
              },
              {
                "id": 15,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-PERFORMANCE-001",
                  "document_id": "4d6f25ca-0821-4bfb-9acd-66b28625d862",
                  "evidence_ids": [
                    "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.185641+00:00"
              },
              {
                "id": 16,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-LABELING-001",
                  "document_id": "9e1a047d-c78f-46eb-8d93-1860bb0d089a",
                  "evidence_ids": [
                    "0cd55f4d-f1ba-4b53-97c5-ff7d5e3d7919"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.209303+00:00"
              },
              {
                "id": 17,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-EVIDENCE_INDEX-001",
                  "document_id": "4a9694e6-e30a-4fc7-aaf8-c53274e80465",
                  "evidence_ids": [
                    "b2fb6d77-4866-4ace-bc2e-88e999a8fb46"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.236801+00:00"
              },
              {
                "id": 18,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "internal_complete",
                "payload": {
                  "note": "규제기관 허가·인증을 의미하지 않음"
                },
                "created_at": "2026-11-25T05:17:24.264038+00:00"
              }
            ]
          },
          "registered_by": "QA",
          "created_at": "2026-11-25T05:17:24.320362+00:00"
        }
      ]
    },
    "reviewer": "가상 회수 검토자",
    "reason": "합성 출고 전표·로트·시장 확인",
    "created_at": "2026-11-25T05:17:26.698775+00:00"
  },
  {
    "id": "7b0c4304-7e4c-46ab-bd7a-075d18284081",
    "version": 2,
    "snapshot": {
      "shipments": [
        {
          "id": "b017faa1-9fb6-4683-b829-439e39e09533",
          "product_id": "IVD-COVID-DEMO",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "market": "KR",
          "customer": "가상 covid 거래처 2",
          "shipped_on": "2026-11-25",
          "quantity": 40,
          "slip_no": "covid-12912620",
          "line_no": "2",
          "revision": 1,
          "shipment_revision_id": "fadb9227-ec77-41a2-8491-be7fcc082012"
        },
        {
          "id": "bf66b025-64af-474e-8798-a0622565513c",
          "product_id": "IVD-COVID-DEMO",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "market": "KR",
          "customer": "가상 covid 거래처 1",
          "shipped_on": "2026-11-25",
          "quantity": 80,
          "slip_no": "covid-12912620",
          "line_no": "1",
          "revision": 2,
          "shipment_revision_id": "ade16390-b2c0-4b36-abce-2587bd22df8d"
        }
      ],
      "targets": [
        {
          "scope_key": "0ea5e1e441ee78b63e71317b6f34c4d3f1e509318a9f6680c6ae33a28432dff8",
          "market": "KR",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "customer": "가상 covid 거래처 2",
          "product_name": "COVID-19 항원 검사 가상 제품",
          "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
          "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
          "target": 40
        },
        {
          "scope_key": "f53acab98e4d3884540ecf6240282695b30f37d46d174b38608a4d29509eac60",
          "market": "KR",
          "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "lot_number": "LOT-35bcbe44",
          "customer": "가상 covid 거래처 1",
          "product_name": "COVID-19 항원 검사 가상 제품",
          "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
          "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
          "target": 80
        }
      ],
      "lots": [
        {
          "id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
          "product_id": "IVD-COVID-DEMO",
          "market": "KR",
          "number": "LOT-35bcbe44",
          "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
          "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
          "snapshot": {
            "id": "62905d83-4461-48d3-b499-f6f512928d14",
            "family_id": "053819dd-9cad-4f69-833f-2d7189e85346",
            "product": {
              "id": "IVD-COVID-DEMO",
              "name": "COVID-19 항원 검사 가상 제품",
              "fictional": true
            },
            "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
            "product_revision": 1,
            "work_for_change_id": null,
            "market": "KR",
            "version": 1,
            "parent_id": null,
            "status": "internal_complete",
            "watermark": "가상 제품 · 검토용 예시",
            "regulatory_status": "규제 검토 필요",
            "regulatory_review": {
              "reviewer": "QA",
              "classification": "가상 분류",
              "submission_route": "가상 경로",
              "rationale": "합성 자료의 내부 시연",
              "source_ids": [
                "KR-MFDS"
              ],
              "fictional_review": true,
              "sources": [
                {
                  "market": "KR",
                  "number": "식품의약품안전처고시 제2026-58호",
                  "title": "체외진단의료기기 허가ㆍ신고ㆍ심사 등에 관한 규정",
                  "url": "https://www.law.go.kr/admRulLsInfoP.do?admRulSeq=2100000283814",
                  "publisher_url": "https://www.mfds.go.kr/law/board/boardDetail.do?brdId=data0008&menuKey=28&seq=15186",
                  "version": "제2026-58호; 시행 2026-08-10",
                  "checked_on": "2026-11-24",
                  "verification": "partial",
                  "verified_scope": "국가법령정보센터의 제목·고시번호·시행일 및 식약처 개정 공고 확인. 공고의 제25~27조 변경 설명 확인",
                  "unverified": [
                    "첨부 전문의 조항별 원문·별표 대조",
                    "제품별 국내 품목·등급·제출 경로",
                    "개별 제출자료 면제 및 적용성"
                  ]
                }
              ],
              "reviewed_at": "2026-11-25T05:17:24.105652+00:00"
            },
            "mappings": [
              {
                "key": "KR-OVERVIEW-001",
                "market": "KR",
                "mandatory": true,
                "section": "overview",
                "section_title": "제품 개요",
                "document": {
                  "id": "01530cd0-162d-4a88-a6fe-69a7ad8cbc6a",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "overview",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 제품 개요 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/overview §1"
                },
                "evidence": [
                  {
                    "id": "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "overview",
                    "revision": 1,
                    "title": "제품 개요 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/overview/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/overview",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-INTENDED_USE-001",
                "market": "KR",
                "mandatory": true,
                "section": "intended_use",
                "section_title": "사용 목적",
                "document": {
                  "id": "ac50a311-c568-4356-a698-85cbc2db1058",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "intended_use",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 사용 목적 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/intended_use §1"
                },
                "evidence": [
                  {
                    "id": "eb547374-5a3c-4b67-aa9c-5345d60dd4f5",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "intended_use",
                    "revision": 1,
                    "title": "사용 목적 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/intended_use/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/intended_use",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-PERFORMANCE-001",
                "market": "KR",
                "mandatory": true,
                "section": "performance",
                "section_title": "성능평가 요약",
                "document": {
                  "id": "4d6f25ca-0821-4bfb-9acd-66b28625d862",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "performance",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 성능평가 요약 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/performance §1"
                },
                "evidence": [
                  {
                    "id": "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "overview",
                    "revision": 1,
                    "title": "제품 개요 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/overview/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/performance",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-LABELING-001",
                "market": "KR",
                "mandatory": true,
                "section": "labeling",
                "section_title": "표시사항 초안",
                "document": {
                  "id": "9e1a047d-c78f-46eb-8d93-1860bb0d089a",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "labeling",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/labeling §1"
                },
                "evidence": [
                  {
                    "id": "0cd55f4d-f1ba-4b53-97c5-ff7d5e3d7919",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "labeling",
                    "revision": 1,
                    "title": "표시사항 초안 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/labeling/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/labeling",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "KR-EVIDENCE_INDEX-001",
                "market": "KR",
                "mandatory": true,
                "section": "evidence_index",
                "section_title": "증빙 목록",
                "document": {
                  "id": "4a9694e6-e30a-4fc7-aaf8-c53274e80465",
                  "product_id": "IVD-COVID-DEMO",
                  "section": "evidence_index",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. COVID-19 항원 검사 가상 제품의 증빙 목록 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 COVID/evidence_index §1"
                },
                "evidence": [
                  {
                    "id": "b2fb6d77-4866-4ace-bc2e-88e999a8fb46",
                    "product_id": "IVD-COVID-DEMO",
                    "key": "evidence_index",
                    "revision": 1,
                    "title": "증빙 목록 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://COVID/evidence_index/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                },
                "clause": "가상-DEMO/evidence_index",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              }
            ],
            "evidence_list": [
              {
                "id": "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5",
                "product_id": "IVD-COVID-DEMO",
                "key": "overview",
                "revision": 1,
                "title": "제품 개요 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/overview/r1",
                "previous_id": null
              },
              {
                "id": "eb547374-5a3c-4b67-aa9c-5345d60dd4f5",
                "product_id": "IVD-COVID-DEMO",
                "key": "intended_use",
                "revision": 1,
                "title": "사용 목적 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/intended_use/r1",
                "previous_id": null
              },
              {
                "id": "0cd55f4d-f1ba-4b53-97c5-ff7d5e3d7919",
                "product_id": "IVD-COVID-DEMO",
                "key": "labeling",
                "revision": 1,
                "title": "표시사항 초안 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/labeling/r1",
                "previous_id": null
              },
              {
                "id": "b2fb6d77-4866-4ace-bc2e-88e999a8fb46",
                "product_id": "IVD-COVID-DEMO",
                "key": "evidence_index",
                "revision": 1,
                "title": "증빙 목록 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://COVID/evidence_index/r1",
                "previous_id": null
              }
            ],
            "requests": [],
            "can_complete": true,
            "unresolved": [],
            "unverified_sources": [
              {
                "requirement_key": "KR-OVERVIEW-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-INTENDED_USE-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-PERFORMANCE-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-LABELING-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              },
              {
                "requirement_key": "KR-EVIDENCE_INDEX-001",
                "source": {
                  "market": "KR",
                  "number": "VIRTUAL-KR-001",
                  "title": "가상 검토 기준 · 국내 패키지 시연용",
                  "url": null,
                  "version": "demo-v1",
                  "checked_on": "2026-11-24",
                  "verification": "fictional",
                  "verified_scope": "법적 근거가 아닌 가상 제품·검토 절차 예시",
                  "official_candidate": "KR-MFDS",
                  "unverified": [
                    "실제 규제 적합성 전부"
                  ]
                }
              }
            ],
            "history": [
              {
                "id": 11,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "system",
                "action": "package_created",
                "payload": {
                  "basis": "fictional"
                },
                "created_at": "2026-11-25T05:17:24.068307+00:00"
              },
              {
                "id": 12,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "regulatory_review",
                "payload": {
                  "reviewer": "QA",
                  "classification": "가상 분류",
                  "submission_route": "가상 경로",
                  "rationale": "합성 자료의 내부 시연",
                  "source_ids": [
                    "KR-MFDS"
                  ],
                  "fictional_review": true,
                  "sources": [
                    {
                      "market": "KR",
                      "number": "식품의약품안전처고시 제2026-58호",
                      "title": "체외진단의료기기 허가ㆍ신고ㆍ심사 등에 관한 규정",
                      "url": "https://www.law.go.kr/admRulLsInfoP.do?admRulSeq=2100000283814",
                      "publisher_url": "https://www.mfds.go.kr/law/board/boardDetail.do?brdId=data0008&menuKey=28&seq=15186",
                      "version": "제2026-58호; 시행 2026-08-10",
                      "checked_on": "2026-11-24",
                      "verification": "partial",
                      "verified_scope": "국가법령정보센터의 제목·고시번호·시행일 및 식약처 개정 공고 확인. 공고의 제25~27조 변경 설명 확인",
                      "unverified": [
                        "첨부 전문의 조항별 원문·별표 대조",
                        "제품별 국내 품목·등급·제출 경로",
                        "개별 제출자료 면제 및 적용성"
                      ]
                    }
                  ],
                  "reviewed_at": "2026-11-25T05:17:24.105652+00:00"
                },
                "created_at": "2026-11-25T05:17:24.105652+00:00"
              },
              {
                "id": 13,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-OVERVIEW-001",
                  "document_id": "01530cd0-162d-4a88-a6fe-69a7ad8cbc6a",
                  "evidence_ids": [
                    "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.135766+00:00"
              },
              {
                "id": 14,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-INTENDED_USE-001",
                  "document_id": "ac50a311-c568-4356-a698-85cbc2db1058",
                  "evidence_ids": [
                    "eb547374-5a3c-4b67-aa9c-5345d60dd4f5"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.155682+00:00"
              },
              {
                "id": 15,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-PERFORMANCE-001",
                  "document_id": "4d6f25ca-0821-4bfb-9acd-66b28625d862",
                  "evidence_ids": [
                    "906e5681-bbbf-4d7a-adbf-3d5a34e7fec5"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.185641+00:00"
              },
              {
                "id": 16,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-LABELING-001",
                  "document_id": "9e1a047d-c78f-46eb-8d93-1860bb0d089a",
                  "evidence_ids": [
                    "0cd55f4d-f1ba-4b53-97c5-ff7d5e3d7919"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.209303+00:00"
              },
              {
                "id": 17,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "KR-EVIDENCE_INDEX-001",
                  "document_id": "4a9694e6-e30a-4fc7-aaf8-c53274e80465",
                  "evidence_ids": [
                    "b2fb6d77-4866-4ace-bc2e-88e999a8fb46"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:24.236801+00:00"
              },
              {
                "id": 18,
                "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
                "actor": "QA",
                "action": "internal_complete",
                "payload": {
                  "note": "규제기관 허가·인증을 의미하지 않음"
                },
                "created_at": "2026-11-25T05:17:24.264038+00:00"
              }
            ]
          },
          "registered_by": "QA",
          "created_at": "2026-11-25T05:17:24.320362+00:00"
        }
      ]
    },
    "reviewer": "가상 회수 검토자",
    "reason": "정정된 거래처 출고 수량 +20개 확인",
    "created_at": "2026-11-25T05:17:26.820325+00:00"
  }
]
```

### revision_differences
```json
[
  {
    "from_version": 1,
    "to_version": 2,
    "changes": [
      {
        "scope_key": "f53acab98e4d3884540ecf6240282695b30f37d46d174b38608a4d29509eac60",
        "market": "KR",
        "customer": "가상 covid 거래처 1",
        "before": 60,
        "after": 80,
        "delta": 20
      }
    ]
  }
]
```

### shipping_changes
```json
[]
```

### partners
```json
[
  {
    "id": "cb5eee1a-f736-4a60-afa3-e91070bf966a",
    "market": "KR",
    "customer": "가상 covid 거래처 1",
    "notification": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "7b0c4304-7e4c-46ab-bd7a-075d18284081",
      "notified_on": "2026-11-25",
      "response_due": "2026-11-25",
      "owner": "가상 통보 담당자",
      "evidence_ids": [
        "e7deeddb-8d78-4aaa-b339-77d24b5d1365"
      ],
      "recorded_at": "2026-11-25T05:17:26.878594+00:00"
    },
    "response": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "7b0c4304-7e4c-46ab-bd7a-075d18284081",
      "responded_on": "2026-11-25",
      "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
      "owner": "가상 거래처 담당자",
      "evidence_ids": [
        "e7deeddb-8d78-4aaa-b339-77d24b5d1365"
      ],
      "unresolved": [],
      "recorded_at": "2026-11-25T05:17:26.921339+00:00"
    }
  },
  {
    "id": "15356e1a-fce8-4e33-9f0c-b3cda9fb03f6",
    "market": "KR",
    "customer": "가상 covid 거래처 2",
    "notification": null,
    "response": null
  }
]
```

### receipts
```json
[]
```

### accounts
```json
[
  {
    "scope_key": "0ea5e1e441ee78b63e71317b6f34c4d3f1e509318a9f6680c6ae33a28432dff8",
    "market": "KR",
    "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
    "lot_number": "LOT-35bcbe44",
    "customer": "가상 covid 거래처 2",
    "product_name": "COVID-19 항원 검사 가상 제품",
    "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
    "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
    "target": 40,
    "id": "cedeed1d-f199-46c3-8b8d-e8107385e1f8",
    "physical": 0,
    "onsite": 0,
    "unresolved": 40,
    "exception": null
  },
  {
    "scope_key": "f53acab98e4d3884540ecf6240282695b30f37d46d174b38608a4d29509eac60",
    "market": "KR",
    "lot_id": "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f",
    "lot_number": "LOT-35bcbe44",
    "customer": "가상 covid 거래처 1",
    "product_name": "COVID-19 항원 검사 가상 제품",
    "product_revision_id": "f9816334-e627-4ef7-b99e-de38d1949e6d",
    "package_id": "62905d83-4461-48d3-b499-f6f512928d14",
    "target": 80,
    "id": "a1890b34-5ee9-43d9-b9ef-d558d0c67984",
    "physical": 0,
    "onsite": 0,
    "unresolved": 80,
    "exception": null
  }
]
```

### capa_evidence
```json
{
  "id": "ad7ebdc7-f3c7-44ce-9097-eba73a77b678",
  "status": "closed",
  "evaluations": [
    {
      "id": "6459d897-8c70-4e82-9415-bc9559155936",
      "plan_id": "7e2b3a97-d1f4-40c7-9971-3a80ba38a0dd",
      "status": "failed",
      "snapshot": {
        "metric": "유통 1,000개당 동일 유형 사건 수",
        "status": "failed",
        "status_label": "기준 미달",
        "plan": {
          "id": "7e2b3a97-d1f4-40c7-9971-3a80ba38a0dd",
          "version": 1,
          "definition": {
            "metric": "same_type_incidents_per_1000",
            "before_start": "2026-11-15",
            "before_end": "2026-11-24",
            "after_start": "2026-11-25",
            "after_end": "2026-12-05",
            "before_lot_numbers": [
              "LOT-35bcbe44"
            ],
            "after_lot_numbers": [
              "LOT-35bcbe44"
            ],
            "data_source": "가상 제품 · 검토용 예시 합성 원장",
            "max_after_rate": 0.5
          },
          "registered_by": "QA",
          "registered_at": "2026-11-25T05:17:24.418006+00:00",
          "covered_action_ids": [
            "62fe7664-1757-465f-83d3-eb6057bd1942"
          ]
        },
        "cohorts": {
          "before": {
            "raw_receipts": 2,
            "incidents": 1,
            "incident_ids": [
              "38e68991-04cc-4dcf-a103-8887b247afef"
            ],
            "receipt_ids": [
              "38e68991-04cc-4dcf-a103-8887b247afef",
              "07c30c2f-55c2-4499-9276-13a0122bb51a"
            ],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-35bcbe44"
            ],
            "period_start": "2026-11-15",
            "period_end": "2026-11-24",
            "quantity": 1000,
            "rate_per_1000": 1.0,
            "distribution": {
              "id": "8a2c874d-888b-460a-92a3-8990924b8116",
              "source": "합성 유통 원장",
              "evidence_ids": [
                "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
              ],
              "registered_by": "QA",
              "registered_at": "2026-11-25T05:17:24.455557+00:00"
            }
          },
          "after": {
            "raw_receipts": 1,
            "incidents": 1,
            "incident_ids": [
              "87e5fe41-d3fb-4e81-903d-be23d19a5c36"
            ],
            "receipt_ids": [
              "87e5fe41-d3fb-4e81-903d-be23d19a5c36"
            ],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-35bcbe44"
            ],
            "period_start": "2026-11-25",
            "period_end": "2026-12-05",
            "quantity": 1000,
            "rate_per_1000": 1.0,
            "distribution": {
              "id": "1a48d17e-d4d9-4518-99c8-d2d956964807",
              "source": "합성 유통 원장",
              "evidence_ids": [
                "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
              ],
              "registered_by": "QA",
              "registered_at": "2026-11-25T05:17:24.463844+00:00"
            }
          }
        },
        "action_execution_snapshot": [
          {
            "id": "62fe7664-1757-465f-83d3-eb6057bd1942",
            "mandatory": true,
            "execution": {
              "reviewer": "QA",
              "evidence_ids": [
                "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
              ],
              "note": "가상 실행 확인",
              "completed_at": "2026-11-25T05:17:24.426625+00:00",
              "plan_id": "7e2b3a97-d1f4-40c7-9971-3a80ba38a0dd"
            }
          }
        ],
        "result_evidence_ids": [
          "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
        ],
        "waiting_reasons": [],
        "as_of": "2026-12-05",
        "synthetic": true,
        "reviewer": "QA",
        "evaluated_at": "2026-11-25T05:17:24.485894+00:00"
      },
      "created_at": "2026-11-25T05:17:24.485894+00:00"
    },
    {
      "id": "9833d056-671a-4d8e-9a45-2a2e9fa53b75",
      "plan_id": "adc0762b-2eaa-4c0c-8cdc-f1a6e59c74f0",
      "status": "passed",
      "snapshot": {
        "metric": "유통 1,000개당 동일 유형 사건 수",
        "status": "passed",
        "status_label": "통과",
        "plan": {
          "id": "adc0762b-2eaa-4c0c-8cdc-f1a6e59c74f0",
          "version": 2,
          "definition": {
            "metric": "same_type_incidents_per_1000",
            "before_start": "2026-11-15",
            "before_end": "2026-11-24",
            "after_start": "2026-12-06",
            "after_end": "2026-12-16",
            "before_lot_numbers": [
              "LOT-35bcbe44"
            ],
            "after_lot_numbers": [
              "LOT-35bcbe44"
            ],
            "data_source": "가상 제품 · 검토용 예시 합성 원장",
            "max_after_rate": 0.5
          },
          "registered_by": "QA",
          "registered_at": "2026-11-25T05:17:24.510123+00:00",
          "covered_action_ids": [
            "a72e06ef-f9cc-4651-b98f-b8adf8a6497f"
          ]
        },
        "cohorts": {
          "before": {
            "raw_receipts": 2,
            "incidents": 1,
            "incident_ids": [
              "38e68991-04cc-4dcf-a103-8887b247afef"
            ],
            "receipt_ids": [
              "38e68991-04cc-4dcf-a103-8887b247afef",
              "07c30c2f-55c2-4499-9276-13a0122bb51a"
            ],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-35bcbe44"
            ],
            "period_start": "2026-11-15",
            "period_end": "2026-11-24",
            "quantity": 1000,
            "rate_per_1000": 1.0,
            "distribution": {
              "id": "2d4cfef9-9aa1-46eb-811b-9549c99bd5f5",
              "source": "합성 유통 원장",
              "evidence_ids": [
                "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
              ],
              "registered_by": "QA",
              "registered_at": "2026-11-25T05:17:24.542961+00:00"
            }
          },
          "after": {
            "raw_receipts": 0,
            "incidents": 0,
            "incident_ids": [],
            "receipt_ids": [],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-35bcbe44"
            ],
            "period_start": "2026-12-06",
            "period_end": "2026-12-16",
            "quantity": 1000,
            "rate_per_1000": 0.0,
            "distribution": {
              "id": "001f4a64-f637-4db7-bc17-ae1db70c3430",
              "source": "합성 유통 원장",
              "evidence_ids": [
                "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
              ],
              "registered_by": "QA",
              "registered_at": "2026-11-25T05:17:24.553825+00:00"
            }
          }
        },
        "action_execution_snapshot": [
          {
            "id": "62fe7664-1757-465f-83d3-eb6057bd1942",
            "mandatory": true,
            "execution": {
              "reviewer": "QA",
              "evidence_ids": [
                "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
              ],
              "note": "가상 실행 확인",
              "completed_at": "2026-11-25T05:17:24.426625+00:00",
              "plan_id": "7e2b3a97-d1f4-40c7-9971-3a80ba38a0dd"
            }
          },
          {
            "id": "a72e06ef-f9cc-4651-b98f-b8adf8a6497f",
            "mandatory": true,
            "execution": {
              "reviewer": "QA",
              "evidence_ids": [
                "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
              ],
              "note": "가상 실행 확인",
              "completed_at": "2026-11-25T05:17:24.519559+00:00",
              "plan_id": "adc0762b-2eaa-4c0c-8cdc-f1a6e59c74f0"
            }
          }
        ],
        "result_evidence_ids": [
          "40a34fd7-769c-4bef-9111-1d92c04cd7a5"
        ],
        "waiting_reasons": [],
        "as_of": "2026-12-16",
        "synthetic": true,
        "reviewer": "QA",
        "evaluated_at": "2026-11-25T05:17:24.565443+00:00"
      },
      "created_at": "2026-11-25T05:17:24.565443+00:00"
    }
  ],
  "changes": [],
  "note": "회수 종결과 CAPA 효과성 판정은 각각 기록"
}
```

### history
```json
[
  {
    "id": 18,
    "actor": "가상 회수 검토자",
    "action": "created",
    "payload": {
      "reviewer": "가상 회수 검토자",
      "product_id": "IVD-COVID-DEMO",
      "complaint_id": "38e68991-04cc-4dcf-a103-8887b247afef",
      "capa_id": "ad7ebdc7-f3c7-44ce-9097-eba73a77b678",
      "lot_ids": [
        "cc20ba4a-c3a3-41b1-b0cd-6e825ccabe9f"
      ],
      "markets": [
        "KR"
      ],
      "reason": "외부 상자 로트 표기 누락",
      "contact": "가상 담당자 / demo@example.invalid / 000-0000",
      "owner": "가상 회수 담당자"
    },
    "created_at": "2026-11-25T05:17:26.656921+00:00"
  },
  {
    "id": 19,
    "actor": "가상 회수 검토자",
    "action": "targets_confirmed",
    "payload": {
      "revision_id": "6893d143-e3dd-417f-a60e-69854c95006d",
      "version": 1,
      "changes": [
        {
          "scope_key": "0ea5e1e441ee78b63e71317b6f34c4d3f1e509318a9f6680c6ae33a28432dff8",
          "market": "KR",
          "customer": "가상 covid 거래처 2",
          "before": 0,
          "after": 40,
          "delta": 40
        },
        {
          "scope_key": "f53acab98e4d3884540ecf6240282695b30f37d46d174b38608a4d29509eac60",
          "market": "KR",
          "customer": "가상 covid 거래처 1",
          "before": 0,
          "after": 60,
          "delta": 60
        }
      ],
      "reason": "합성 출고 전표·로트·시장 확인"
    },
    "created_at": "2026-11-25T05:17:26.705533+00:00"
  },
  {
    "id": 20,
    "actor": "가상 회수 검토자",
    "action": "targets_confirmed",
    "payload": {
      "revision_id": "7b0c4304-7e4c-46ab-bd7a-075d18284081",
      "version": 2,
      "changes": [
        {
          "scope_key": "f53acab98e4d3884540ecf6240282695b30f37d46d174b38608a4d29509eac60",
          "market": "KR",
          "customer": "가상 covid 거래처 1",
          "before": 60,
          "after": 80,
          "delta": 20
        }
      ],
      "reason": "정정된 거래처 출고 수량 +20개 확인"
    },
    "created_at": "2026-11-25T05:17:26.826741+00:00"
  },
  {
    "id": 21,
    "actor": "가상 회수 검토자",
    "action": "notification_recorded",
    "payload": {
      "partner_id": "cb5eee1a-f736-4a60-afa3-e91070bf966a",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "7b0c4304-7e4c-46ab-bd7a-075d18284081",
        "notified_on": "2026-11-25",
        "response_due": "2026-11-25",
        "owner": "가상 통보 담당자",
        "evidence_ids": [
          "e7deeddb-8d78-4aaa-b339-77d24b5d1365"
        ]
      }
    },
    "created_at": "2026-11-25T05:17:26.878594+00:00"
  },
  {
    "id": 22,
    "actor": "가상 회수 검토자",
    "action": "response_recorded",
    "payload": {
      "partner_id": "cb5eee1a-f736-4a60-afa3-e91070bf966a",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "7b0c4304-7e4c-46ab-bd7a-075d18284081",
        "responded_on": "2026-11-25",
        "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
        "owner": "가상 거래처 담당자",
        "evidence_ids": [
          "e7deeddb-8d78-4aaa-b339-77d24b5d1365"
        ],
        "unresolved": []
      }
    },
    "created_at": "2026-11-25T05:17:26.920171+00:00"
  },
  {
    "id": 23,
    "actor": "가상 회수 검토자",
    "action": "closure_review_started",
    "payload": {},
    "created_at": "2026-11-25T05:17:26.964466+00:00"
  }
]
```
