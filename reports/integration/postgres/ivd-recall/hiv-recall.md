# IVD 로트 추적·회수 검토 보고서
가상 제품 · 검토용 예시

- 회수 건 ID: bf4a8fdc-2a23-4ae3-b9bb-153c0f033111 / 제품 IVD-HIV-DEMO
- 기준 개정본: v1 / f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5
- 상태: 내부 종결 / 불만 f86c861f-9994-4b88-a6a3-d152ad8ef58d / CAPA e26d3f59-28e1-4376-9c1b-db6650efdedd
- 사유: 이전 설명서가 동봉된 로트

| 시장 | 거래처 | 로트 | 대상 | 실물 회수 | 현장 처리 | 미해결 |
|---|---|---|---:|---:|---:|---:|
| EU | 가상 hiv 거래처 3 | LOT-23a0c63b | 20 | 0 | 20 | 0 |
| EU | 가상 hiv 거래처 2 | LOT-23a0c63b | 80 | 80 | 0 | 0 |
| EU | 가상 hiv 거래처 1 | LOT-23a0c63b | 100 | 70 | 20 | 10 |

- 합계·실물 회수율: {&#x27;target&#x27;: 200, &#x27;physical&#x27;: 150, &#x27;onsite&#x27;: 40, &#x27;unresolved&#x27;: 10, &#x27;physical_rate&#x27;: 0.75}
- 시장별 합계: {&#x27;EU&#x27;: {&#x27;target&#x27;: 200, &#x27;physical&#x27;: 150, &#x27;onsite&#x27;: 40, &#x27;unresolved&#x27;: 10}}
- 검토 결정: {&#x27;reviewer&#x27;: &#x27;가상 회수 검토자&#x27;, &#x27;confirmed&#x27;: True, &#x27;reason&#x27;: &#x27;거래처 회신·처리 원장·미회수 예외 근거를 확인하여 내부 종결&#x27;, &#x27;revision_id&#x27;: &#x27;f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5&#x27;, &#x27;decided_at&#x27;: &#x27;2026-11-25T05:17:26.446072+00:00&#x27;}
- 종결 제한: []

## 개정본·원본 출고·통보·회신·입고 정정·예외 검토·CAPA 근거

### revisions
```json
[
  {
    "id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
    "version": 1,
    "snapshot": {
      "shipments": [
        {
          "id": "0bf3e95d-20ec-43e5-9da3-23e1f5d9844d",
          "product_id": "IVD-HIV-DEMO",
          "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
          "lot_number": "LOT-23a0c63b",
          "market": "EU",
          "customer": "가상 hiv 거래처 2",
          "shipped_on": "2026-11-25",
          "quantity": 80,
          "slip_no": "hiv-12912620",
          "line_no": "2",
          "revision": 1,
          "shipment_revision_id": "d3b44565-476f-42d0-9c44-3eb666e2f763"
        },
        {
          "id": "17bd7901-9845-4d3f-bfb3-2679d443e23e",
          "product_id": "IVD-HIV-DEMO",
          "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
          "lot_number": "LOT-23a0c63b",
          "market": "EU",
          "customer": "가상 hiv 거래처 3",
          "shipped_on": "2026-11-25",
          "quantity": 20,
          "slip_no": "hiv-12912620",
          "line_no": "3",
          "revision": 1,
          "shipment_revision_id": "23d630ff-b7c3-4700-b25e-3d33f801423f"
        },
        {
          "id": "3303699f-4e6d-41e7-af8f-0745490eb808",
          "product_id": "IVD-HIV-DEMO",
          "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
          "lot_number": "LOT-23a0c63b",
          "market": "EU",
          "customer": "가상 hiv 거래처 1",
          "shipped_on": "2026-11-25",
          "quantity": 100,
          "slip_no": "hiv-12912620",
          "line_no": "1",
          "revision": 1,
          "shipment_revision_id": "5fa8c279-b55f-4f7e-b379-355e981b19bc"
        }
      ],
      "targets": [
        {
          "scope_key": "d7af107f1c2a11376aaa776a38421111a658c2d21bdb3a3f8fb060ada641bcd1",
          "market": "EU",
          "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
          "lot_number": "LOT-23a0c63b",
          "customer": "가상 hiv 거래처 2",
          "product_name": "HIV 항원·항체 검사 가상 제품",
          "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
          "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
          "target": 80
        },
        {
          "scope_key": "538c7b346e703cfb807062c47988def8c1484dc98fbd9d41b282882c088803dc",
          "market": "EU",
          "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
          "lot_number": "LOT-23a0c63b",
          "customer": "가상 hiv 거래처 3",
          "product_name": "HIV 항원·항체 검사 가상 제품",
          "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
          "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
          "target": 20
        },
        {
          "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
          "market": "EU",
          "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
          "lot_number": "LOT-23a0c63b",
          "customer": "가상 hiv 거래처 1",
          "product_name": "HIV 항원·항체 검사 가상 제품",
          "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
          "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
          "target": 100
        }
      ],
      "lots": [
        {
          "id": "55318928-56e8-497d-8750-7b55f32c6863",
          "product_id": "IVD-HIV-DEMO",
          "market": "EU",
          "number": "LOT-23a0c63b",
          "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
          "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
          "snapshot": {
            "id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
            "family_id": "f2190336-8c4c-4b53-bf87-0cdda8c3ded9",
            "product": {
              "id": "IVD-HIV-DEMO",
              "name": "HIV 항원·항체 검사 가상 제품",
              "fictional": true
            },
            "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
            "product_revision": 1,
            "work_for_change_id": null,
            "market": "EU",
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
                "EU-IVDR"
              ],
              "fictional_review": true,
              "sources": [
                {
                  "market": "EU",
                  "number": "Regulation (EU) 2017/746",
                  "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                  "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                  "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                  "version": "02017R0746-20250110; consolidated 2025-01-10",
                  "checked_on": "2026-11-24",
                  "verification": "verified",
                  "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                  "unverified": [
                    "제품별 분류 및 제출 경로",
                    "HIV/COVID 제품별 개별 적용성",
                    "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                  ]
                }
              ],
              "reviewed_at": "2026-11-25T05:17:23.015722+00:00"
            },
            "mappings": [
              {
                "key": "EU-OVERVIEW-001",
                "market": "EU",
                "mandatory": true,
                "section": "overview",
                "section_title": "제품 개요",
                "document": {
                  "id": "5c826812-6a8a-4bc4-930a-b6e6b6e6edd8",
                  "product_id": "IVD-HIV-DEMO",
                  "section": "overview",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 제품 개요 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 HIV/overview §1"
                },
                "evidence": [
                  {
                    "id": "5715ddb5-76d5-4b17-8e88-677c0cc63b9c",
                    "product_id": "IVD-HIV-DEMO",
                    "key": "overview",
                    "revision": 1,
                    "title": "제품 개요 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/overview/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "EU",
                  "number": "Regulation (EU) 2017/746",
                  "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                  "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                  "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                  "version": "02017R0746-20250110; consolidated 2025-01-10",
                  "checked_on": "2026-11-24",
                  "verification": "verified",
                  "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                  "unverified": [
                    "제품별 분류 및 제출 경로",
                    "HIV/COVID 제품별 개별 적용성",
                    "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                  ]
                },
                "clause": "Annex II 1.1(a)",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "EU-INTENDED_USE-001",
                "market": "EU",
                "mandatory": true,
                "section": "intended_use",
                "section_title": "사용 목적",
                "document": {
                  "id": "13c45abc-82c1-4a70-b975-8ad654980600",
                  "product_id": "IVD-HIV-DEMO",
                  "section": "intended_use",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 사용 목적 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 HIV/intended_use §1"
                },
                "evidence": [
                  {
                    "id": "b12ef5f3-4bf9-41eb-963c-7faf8022a958",
                    "product_id": "IVD-HIV-DEMO",
                    "key": "intended_use",
                    "revision": 1,
                    "title": "사용 목적 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/intended_use/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "EU",
                  "number": "Regulation (EU) 2017/746",
                  "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                  "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                  "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                  "version": "02017R0746-20250110; consolidated 2025-01-10",
                  "checked_on": "2026-11-24",
                  "verification": "verified",
                  "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                  "unverified": [
                    "제품별 분류 및 제출 경로",
                    "HIV/COVID 제품별 개별 적용성",
                    "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                  ]
                },
                "clause": "Annex II 1.1(c)",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "EU-PERFORMANCE-001",
                "market": "EU",
                "mandatory": true,
                "section": "performance",
                "section_title": "성능평가 요약",
                "document": {
                  "id": "e97714c2-9ab4-4c70-b16f-8f1220d294e0",
                  "product_id": "IVD-HIV-DEMO",
                  "section": "performance",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 성능평가 요약 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 HIV/performance §1"
                },
                "evidence": [
                  {
                    "id": "5715ddb5-76d5-4b17-8e88-677c0cc63b9c",
                    "product_id": "IVD-HIV-DEMO",
                    "key": "overview",
                    "revision": 1,
                    "title": "제품 개요 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/overview/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "EU",
                  "number": "Regulation (EU) 2017/746",
                  "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                  "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                  "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                  "version": "02017R0746-20250110; consolidated 2025-01-10",
                  "checked_on": "2026-11-24",
                  "verification": "verified",
                  "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                  "unverified": [
                    "제품별 분류 및 제출 경로",
                    "HIV/COVID 제품별 개별 적용성",
                    "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                  ]
                },
                "clause": "Annex II 6 / Annex XIII",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "EU-LABELING-001",
                "market": "EU",
                "mandatory": true,
                "section": "labeling",
                "section_title": "표시사항 초안",
                "document": {
                  "id": "59fa529b-1586-41a9-94f6-ba2cb095037c",
                  "product_id": "IVD-HIV-DEMO",
                  "section": "labeling",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 표시사항 초안 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 HIV/labeling §1"
                },
                "evidence": [
                  {
                    "id": "2bb09d71-8eb9-4ccf-a2b8-07e07d959624",
                    "product_id": "IVD-HIV-DEMO",
                    "key": "labeling",
                    "revision": 1,
                    "title": "표시사항 초안 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/labeling/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "EU",
                  "number": "Regulation (EU) 2017/746",
                  "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                  "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                  "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                  "version": "02017R0746-20250110; consolidated 2025-01-10",
                  "checked_on": "2026-11-24",
                  "verification": "verified",
                  "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                  "unverified": [
                    "제품별 분류 및 제출 경로",
                    "HIV/COVID 제품별 개별 적용성",
                    "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                  ]
                },
                "clause": "Annex I 20.2",
                "applicability": "applicable",
                "state": "satisfied",
                "state_label": "충족",
                "reviewer": "QA",
                "rationale": "합성 메타데이터 확인",
                "re_review": false
              },
              {
                "key": "EU-EVIDENCE_INDEX-001",
                "market": "EU",
                "mandatory": true,
                "section": "evidence_index",
                "section_title": "증빙 목록",
                "document": {
                  "id": "bcd452ba-2050-4466-9bb3-80dab1fc8698",
                  "product_id": "IVD-HIV-DEMO",
                  "section": "evidence_index",
                  "revision": 1,
                  "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 증빙 목록 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                  "citation": "가상 메타데이터 HIV/evidence_index §1"
                },
                "evidence": [
                  {
                    "id": "335b89a9-829e-477f-be04-f17fde294dc7",
                    "product_id": "IVD-HIV-DEMO",
                    "key": "evidence_index",
                    "revision": 1,
                    "title": "증빙 목록 가상 등록 자료",
                    "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                    "citation": "가상://HIV/evidence_index/r1",
                    "previous_id": null
                  }
                ],
                "source": {
                  "market": "EU",
                  "number": "Regulation (EU) 2017/746",
                  "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                  "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                  "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                  "version": "02017R0746-20250110; consolidated 2025-01-10",
                  "checked_on": "2026-11-24",
                  "verification": "verified",
                  "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                  "unverified": [
                    "제품별 분류 및 제출 경로",
                    "HIV/COVID 제품별 개별 적용성",
                    "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                  ]
                },
                "clause": "Annex II introductory statement",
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
                "id": "5715ddb5-76d5-4b17-8e88-677c0cc63b9c",
                "product_id": "IVD-HIV-DEMO",
                "key": "overview",
                "revision": 1,
                "title": "제품 개요 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/overview/r1",
                "previous_id": null
              },
              {
                "id": "b12ef5f3-4bf9-41eb-963c-7faf8022a958",
                "product_id": "IVD-HIV-DEMO",
                "key": "intended_use",
                "revision": 1,
                "title": "사용 목적 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/intended_use/r1",
                "previous_id": null
              },
              {
                "id": "2bb09d71-8eb9-4ccf-a2b8-07e07d959624",
                "product_id": "IVD-HIV-DEMO",
                "key": "labeling",
                "revision": 1,
                "title": "표시사항 초안 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/labeling/r1",
                "previous_id": null
              },
              {
                "id": "335b89a9-829e-477f-be04-f17fde294dc7",
                "product_id": "IVD-HIV-DEMO",
                "key": "evidence_index",
                "revision": 1,
                "title": "증빙 목록 가상 등록 자료",
                "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                "citation": "가상://HIV/evidence_index/r1",
                "previous_id": null
              }
            ],
            "requests": [],
            "can_complete": true,
            "unresolved": [],
            "unverified_sources": [],
            "history": [
              {
                "id": 1,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "system",
                "action": "package_created",
                "payload": {
                  "basis": "official"
                },
                "created_at": "2026-11-25T05:17:22.947458+00:00"
              },
              {
                "id": 2,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "QA",
                "action": "regulatory_review",
                "payload": {
                  "reviewer": "QA",
                  "classification": "가상 분류",
                  "submission_route": "가상 경로",
                  "rationale": "합성 자료의 내부 시연",
                  "source_ids": [
                    "EU-IVDR"
                  ],
                  "fictional_review": true,
                  "sources": [
                    {
                      "market": "EU",
                      "number": "Regulation (EU) 2017/746",
                      "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                      "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                      "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                      "version": "02017R0746-20250110; consolidated 2025-01-10",
                      "checked_on": "2026-11-24",
                      "verification": "verified",
                      "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                      "unverified": [
                        "제품별 분류 및 제출 경로",
                        "HIV/COVID 제품별 개별 적용성",
                        "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                      ]
                    }
                  ],
                  "reviewed_at": "2026-11-25T05:17:23.015722+00:00"
                },
                "created_at": "2026-11-25T05:17:23.015722+00:00"
              },
              {
                "id": 3,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "EU-OVERVIEW-001",
                  "document_id": "5c826812-6a8a-4bc4-930a-b6e6b6e6edd8",
                  "evidence_ids": [
                    "5715ddb5-76d5-4b17-8e88-677c0cc63b9c"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:23.039957+00:00"
              },
              {
                "id": 4,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "EU-INTENDED_USE-001",
                  "document_id": "13c45abc-82c1-4a70-b975-8ad654980600",
                  "evidence_ids": [
                    "b12ef5f3-4bf9-41eb-963c-7faf8022a958"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:23.085711+00:00"
              },
              {
                "id": 5,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "EU-PERFORMANCE-001",
                  "document_id": "e97714c2-9ab4-4c70-b16f-8f1220d294e0",
                  "evidence_ids": [
                    "5715ddb5-76d5-4b17-8e88-677c0cc63b9c"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:23.123793+00:00"
              },
              {
                "id": 6,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "EU-LABELING-001",
                  "document_id": "59fa529b-1586-41a9-94f6-ba2cb095037c",
                  "evidence_ids": [
                    "2bb09d71-8eb9-4ccf-a2b8-07e07d959624"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:23.140149+00:00"
              },
              {
                "id": 7,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "QA",
                "action": "mapping_review",
                "payload": {
                  "requirement_key": "EU-EVIDENCE_INDEX-001",
                  "document_id": "bcd452ba-2050-4466-9bb3-80dab1fc8698",
                  "evidence_ids": [
                    "335b89a9-829e-477f-be04-f17fde294dc7"
                  ],
                  "applicability": "applicable",
                  "state": "satisfied",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인"
                },
                "created_at": "2026-11-25T05:17:23.176388+00:00"
              },
              {
                "id": 8,
                "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                "actor": "QA",
                "action": "internal_complete",
                "payload": {
                  "note": "규제기관 허가·인증을 의미하지 않음"
                },
                "created_at": "2026-11-25T05:17:23.204707+00:00"
              }
            ]
          },
          "registered_by": "QA",
          "created_at": "2026-11-25T05:17:23.255597+00:00"
        }
      ]
    },
    "reviewer": "가상 회수 검토자",
    "reason": "합성 출고 전표·로트·시장 확인",
    "created_at": "2026-11-25T05:17:25.733345+00:00"
  }
]
```

### revision_differences
```json
[]
```

### shipping_changes
```json
[]
```

### partners
```json
[
  {
    "id": "c092763c-9279-4b96-8a0a-16bfe1c8a9e8",
    "market": "EU",
    "customer": "가상 hiv 거래처 3",
    "notification": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "notified_on": "2026-11-25",
      "response_due": "2026-11-25",
      "owner": "가상 통보 담당자",
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "recorded_at": "2026-11-25T05:17:25.916955+00:00"
    },
    "response": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "responded_on": "2026-11-25",
      "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
      "owner": "가상 거래처 담당자",
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "unresolved": [],
      "recorded_at": "2026-11-25T05:17:26.146242+00:00"
    }
  },
  {
    "id": "ba728012-b30b-4f29-b325-ecd8214380f3",
    "market": "EU",
    "customer": "가상 hiv 거래처 1",
    "notification": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "notified_on": "2026-11-25",
      "response_due": "2026-11-25",
      "owner": "가상 통보 담당자",
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "recorded_at": "2026-11-25T05:17:25.995885+00:00"
    },
    "response": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "responded_on": "2026-11-25",
      "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
      "owner": "가상 거래처 담당자",
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "unresolved": [
        {
          "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
          "quantity": 10,
          "reason": "가상 사용 완료분",
          "evidence_ids": [
            "ddc1c2e1-a4bf-488e-9f90-355369419acd"
          ]
        }
      ],
      "recorded_at": "2026-11-25T05:17:26.198631+00:00"
    }
  },
  {
    "id": "561041c0-fc37-468c-8d3a-8ca2bef13d8d",
    "market": "EU",
    "customer": "가상 hiv 거래처 2",
    "notification": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "notified_on": "2026-11-25",
      "response_due": "2026-11-25",
      "owner": "가상 통보 담당자",
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "recorded_at": "2026-11-25T05:17:26.048175+00:00"
    },
    "response": {
      "reviewer": "가상 회수 검토자",
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "responded_on": "2026-11-25",
      "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
      "owner": "가상 거래처 담당자",
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "unresolved": [],
      "recorded_at": "2026-11-25T05:17:26.245218+00:00"
    }
  }
]
```

### receipts
```json
[
  {
    "id": "9952639d-1081-4be4-a5b1-1eb10f917d65",
    "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
    "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
    "previous_id": null,
    "physical": 40,
    "onsite": 0,
    "evidence_ids": [
      "ddc1c2e1-a4bf-488e-9f90-355369419acd"
    ],
    "reason": "합성 부분 회수·현장 처리 확인",
    "reviewer": "가상 회수 검토자",
    "created_at": "2026-11-25T05:17:25.820937+00:00"
  },
  {
    "id": "bbe48394-315a-4f7a-920a-be26ac46e371",
    "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
    "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
    "previous_id": null,
    "physical": 35,
    "onsite": 0,
    "evidence_ids": [
      "ddc1c2e1-a4bf-488e-9f90-355369419acd"
    ],
    "reason": "합성 부분 회수·현장 처리 확인",
    "reviewer": "가상 회수 검토자",
    "created_at": "2026-11-25T05:17:25.838214+00:00"
  },
  {
    "id": "301c93bc-2264-4c62-b1d9-b0757aa8788b",
    "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
    "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
    "previous_id": "bbe48394-315a-4f7a-920a-be26ac46e371",
    "physical": 30,
    "onsite": 0,
    "evidence_ids": [
      "ddc1c2e1-a4bf-488e-9f90-355369419acd"
    ],
    "reason": "원본 입고 수량 대조 정정",
    "reviewer": "가상 회수 검토자",
    "created_at": "2026-11-25T05:17:25.859401+00:00"
  },
  {
    "id": "b9de204f-e2df-4c6c-b7bb-6b1584c476db",
    "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
    "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
    "previous_id": null,
    "physical": 0,
    "onsite": 20,
    "evidence_ids": [
      "ddc1c2e1-a4bf-488e-9f90-355369419acd"
    ],
    "reason": "합성 부분 회수·현장 처리 확인",
    "reviewer": "가상 회수 검토자",
    "created_at": "2026-11-25T05:17:25.870514+00:00"
  },
  {
    "id": "c95b0a3b-8190-4ad6-9aa1-83afe16fce75",
    "account_id": "7b5ecfdc-c856-470e-bec8-27b648b14750",
    "scope_key": "d7af107f1c2a11376aaa776a38421111a658c2d21bdb3a3f8fb060ada641bcd1",
    "previous_id": null,
    "physical": 80,
    "onsite": 0,
    "evidence_ids": [
      "ddc1c2e1-a4bf-488e-9f90-355369419acd"
    ],
    "reason": "합성 부분 회수·현장 처리 확인",
    "reviewer": "가상 회수 검토자",
    "created_at": "2026-11-25T05:17:25.882605+00:00"
  },
  {
    "id": "5b6f89ed-9371-4c38-af1b-66ac0e7e835f",
    "account_id": "f9cc1167-711b-4c96-898f-ce4b2f8efd80",
    "scope_key": "538c7b346e703cfb807062c47988def8c1484dc98fbd9d41b282882c088803dc",
    "previous_id": null,
    "physical": 0,
    "onsite": 20,
    "evidence_ids": [
      "ddc1c2e1-a4bf-488e-9f90-355369419acd"
    ],
    "reason": "합성 부분 회수·현장 처리 확인",
    "reviewer": "가상 회수 검토자",
    "created_at": "2026-11-25T05:17:25.901206+00:00"
  }
]
```

### accounts
```json
[
  {
    "scope_key": "538c7b346e703cfb807062c47988def8c1484dc98fbd9d41b282882c088803dc",
    "market": "EU",
    "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
    "lot_number": "LOT-23a0c63b",
    "customer": "가상 hiv 거래처 3",
    "product_name": "HIV 항원·항체 검사 가상 제품",
    "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
    "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
    "target": 20,
    "id": "f9cc1167-711b-4c96-898f-ce4b2f8efd80",
    "physical": 0,
    "onsite": 20,
    "unresolved": 0,
    "exception": null
  },
  {
    "scope_key": "d7af107f1c2a11376aaa776a38421111a658c2d21bdb3a3f8fb060ada641bcd1",
    "market": "EU",
    "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
    "lot_number": "LOT-23a0c63b",
    "customer": "가상 hiv 거래처 2",
    "product_name": "HIV 항원·항체 검사 가상 제품",
    "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
    "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
    "target": 80,
    "id": "7b5ecfdc-c856-470e-bec8-27b648b14750",
    "physical": 80,
    "onsite": 0,
    "unresolved": 0,
    "exception": null
  },
  {
    "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
    "market": "EU",
    "lot_id": "55318928-56e8-497d-8750-7b55f32c6863",
    "lot_number": "LOT-23a0c63b",
    "customer": "가상 hiv 거래처 1",
    "product_name": "HIV 항원·항체 검사 가상 제품",
    "product_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
    "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
    "target": 100,
    "id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
    "physical": 70,
    "onsite": 20,
    "unresolved": 10,
    "exception": {
      "id": "394d8b97-7084-4796-b0a3-c68751d53c41",
      "quantity": 10,
      "reason": "합성 사용 완료 증빙 검토에 따른 미회수 예외 결정",
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "reviewer": "가상 회수 검토자",
      "decided_at": "2026-11-25T05:17:26.299224+00:00"
    }
  }
]
```

### capa_evidence
```json
{
  "id": "e26d3f59-28e1-4376-9c1b-db6650efdedd",
  "status": "closed",
  "evaluations": [
    {
      "id": "922e785b-aa09-4156-b8a9-392e5b68e2ed",
      "plan_id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf",
      "status": "waiting",
      "snapshot": {
        "metric": "유통 1,000개당 동일 유형 사건 수",
        "status": "waiting",
        "status_label": "평가 대기",
        "plan": {
          "id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf",
          "version": 1,
          "definition": {
            "metric": "same_type_incidents_per_1000",
            "before_start": "2026-11-15",
            "before_end": "2026-11-24",
            "after_start": "2026-11-25",
            "after_end": "2026-12-05",
            "before_lot_numbers": [
              "LOT-23a0c63b"
            ],
            "after_lot_numbers": [
              "LOT-23a0c63b"
            ],
            "data_source": "가상 제품 · 검토용 예시 합성 원장",
            "max_after_rate": 0.5
          },
          "registered_by": "QA",
          "registered_at": "2026-11-25T05:17:23.542383+00:00",
          "covered_action_ids": [
            "9080d0d4-e0f0-4bba-9233-b1db48163584",
            "f04d9b3d-46eb-4fdd-817c-d5b3cb6f04c1"
          ]
        },
        "cohorts": {
          "before": {
            "raw_receipts": 1,
            "incidents": 1,
            "incident_ids": [
              "f86c861f-9994-4b88-a6a3-d152ad8ef58d"
            ],
            "receipt_ids": [
              "f86c861f-9994-4b88-a6a3-d152ad8ef58d"
            ],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-23a0c63b"
            ],
            "period_start": "2026-11-15",
            "period_end": "2026-11-24",
            "quantity": null,
            "rate_per_1000": null,
            "distribution": null
          },
          "after": {
            "raw_receipts": 0,
            "incidents": 0,
            "incident_ids": [],
            "receipt_ids": [],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-23a0c63b"
            ],
            "period_start": "2026-11-25",
            "period_end": "2026-12-05",
            "quantity": null,
            "rate_per_1000": null,
            "distribution": null
          }
        },
        "action_execution_snapshot": [
          {
            "id": "9080d0d4-e0f0-4bba-9233-b1db48163584",
            "mandatory": true,
            "execution": {
              "reviewer": "QA",
              "evidence_ids": [
                "540aed7e-6218-4cdb-9af1-4905f4df9b6f"
              ],
              "note": "가상 실행 확인",
              "completed_at": "2026-11-25T05:17:23.551350+00:00",
              "plan_id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf"
            }
          },
          {
            "id": "f04d9b3d-46eb-4fdd-817c-d5b3cb6f04c1",
            "mandatory": true,
            "execution": {
              "reviewer": "QA",
              "evidence_ids": [
                "540aed7e-6218-4cdb-9af1-4905f4df9b6f"
              ],
              "note": "가상 실행 확인",
              "completed_at": "2026-11-25T05:17:23.565709+00:00",
              "plan_id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf"
            }
          }
        ],
        "result_evidence_ids": [
          "540aed7e-6218-4cdb-9af1-4905f4df9b6f"
        ],
        "waiting_reasons": [
          "before: 유통 수량 누락 또는 0",
          "after: 유통 수량 누락 또는 0",
          "after: 관찰 기간 미종료",
          "연결 변경 요청 미완료: 54f17a16-b458-4f7d-936c-7391d6b903bc"
        ],
        "as_of": "2026-11-25",
        "synthetic": true,
        "reviewer": "QA",
        "evaluated_at": "2026-11-25T05:17:23.706782+00:00"
      },
      "created_at": "2026-11-25T05:17:23.706782+00:00"
    },
    {
      "id": "e1253213-6efb-436f-a644-66a898aa36b7",
      "plan_id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf",
      "status": "passed",
      "snapshot": {
        "metric": "유통 1,000개당 동일 유형 사건 수",
        "status": "passed",
        "status_label": "통과",
        "plan": {
          "id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf",
          "version": 1,
          "definition": {
            "metric": "same_type_incidents_per_1000",
            "before_start": "2026-11-15",
            "before_end": "2026-11-24",
            "after_start": "2026-11-25",
            "after_end": "2026-12-05",
            "before_lot_numbers": [
              "LOT-23a0c63b"
            ],
            "after_lot_numbers": [
              "LOT-23a0c63b"
            ],
            "data_source": "가상 제품 · 검토용 예시 합성 원장",
            "max_after_rate": 0.5
          },
          "registered_by": "QA",
          "registered_at": "2026-11-25T05:17:23.542383+00:00",
          "covered_action_ids": [
            "9080d0d4-e0f0-4bba-9233-b1db48163584",
            "f04d9b3d-46eb-4fdd-817c-d5b3cb6f04c1"
          ]
        },
        "cohorts": {
          "before": {
            "raw_receipts": 1,
            "incidents": 1,
            "incident_ids": [
              "f86c861f-9994-4b88-a6a3-d152ad8ef58d"
            ],
            "receipt_ids": [
              "f86c861f-9994-4b88-a6a3-d152ad8ef58d"
            ],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-23a0c63b"
            ],
            "period_start": "2026-11-15",
            "period_end": "2026-11-24",
            "quantity": 1000,
            "rate_per_1000": 1.0,
            "distribution": {
              "id": "56a3d8d8-24e3-4766-82d6-a2ea6e7c6048",
              "source": "합성 유통 원장",
              "evidence_ids": [
                "e03b462c-6d89-4d28-bd26-c815d3584fdc"
              ],
              "registered_by": "QA",
              "registered_at": "2026-11-25T05:17:23.896820+00:00"
            }
          },
          "after": {
            "raw_receipts": 0,
            "incidents": 0,
            "incident_ids": [],
            "receipt_ids": [],
            "unconfirmed_lot_ids": [],
            "lot_numbers": [
              "LOT-23a0c63b"
            ],
            "period_start": "2026-11-25",
            "period_end": "2026-12-05",
            "quantity": 1000,
            "rate_per_1000": 0.0,
            "distribution": {
              "id": "6e2c5cc0-7862-488e-97e6-ee584e9eab2e",
              "source": "합성 유통 원장",
              "evidence_ids": [
                "e03b462c-6d89-4d28-bd26-c815d3584fdc"
              ],
              "registered_by": "QA",
              "registered_at": "2026-11-25T05:17:23.906754+00:00"
            }
          }
        },
        "action_execution_snapshot": [
          {
            "id": "9080d0d4-e0f0-4bba-9233-b1db48163584",
            "mandatory": true,
            "execution": {
              "reviewer": "QA",
              "evidence_ids": [
                "540aed7e-6218-4cdb-9af1-4905f4df9b6f"
              ],
              "note": "가상 실행 확인",
              "completed_at": "2026-11-25T05:17:23.551350+00:00",
              "plan_id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf"
            }
          },
          {
            "id": "f04d9b3d-46eb-4fdd-817c-d5b3cb6f04c1",
            "mandatory": true,
            "execution": {
              "reviewer": "QA",
              "evidence_ids": [
                "540aed7e-6218-4cdb-9af1-4905f4df9b6f"
              ],
              "note": "가상 실행 확인",
              "completed_at": "2026-11-25T05:17:23.565709+00:00",
              "plan_id": "f8ae3e71-78de-4820-85b2-5f6b8ce30ddf"
            }
          }
        ],
        "result_evidence_ids": [
          "e03b462c-6d89-4d28-bd26-c815d3584fdc"
        ],
        "waiting_reasons": [],
        "as_of": "2026-12-05",
        "synthetic": true,
        "reviewer": "QA",
        "evaluated_at": "2026-11-25T05:17:23.928038+00:00"
      },
      "created_at": "2026-11-25T05:17:23.928038+00:00"
    }
  ],
  "changes": [
    {
      "id": "54f17a16-b458-4f7d-936c-7391d6b903bc",
      "status": "internal_complete",
      "base_revision_id": "c30dd3d3-dada-4a0b-b9c1-26bfadee8a1f",
      "result": {
        "change_id": "54f17a16-b458-4f7d-936c-7391d6b903bc",
        "product_revision_id": "66cf40ad-4ae5-46ba-a56f-140eef111496",
        "product_revision": 2,
        "product_data": {
          "name": "HIV 항원·항체 검사 가상 제품",
          "metadata": {
            "origin": "기존 IVD 데이터가 없어 시연용 최소 메타데이터를 신규 작성",
            "performance_values": null,
            "regulatory_class": null,
            "submission_route": null,
            "labeling_revision_note": "가상 설명서 확인 기록 8e346d"
          },
          "fictional": true
        },
        "packages": {
          "EU": {
            "id": "ca75f18c-ea9b-4f9a-9151-c59cc1dfde6a",
            "version": 2,
            "baseline_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
            "product_revision_id": "66cf40ad-4ae5-46ba-a56f-140eef111496",
            "snapshot": {
              "id": "ca75f18c-ea9b-4f9a-9151-c59cc1dfde6a",
              "family_id": "f2190336-8c4c-4b53-bf87-0cdda8c3ded9",
              "product": {
                "id": "IVD-HIV-DEMO",
                "name": "HIV 항원·항체 검사 가상 제품",
                "fictional": true
              },
              "product_revision_id": "66cf40ad-4ae5-46ba-a56f-140eef111496",
              "product_revision": 2,
              "work_for_change_id": null,
              "market": "EU",
              "version": 2,
              "parent_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
              "status": "internal_complete",
              "watermark": "가상 제품 · 검토용 예시",
              "regulatory_status": "규제 검토 필요",
              "regulatory_review": {
                "reviewer": "QA",
                "classification": "가상 분류",
                "submission_route": "가상 경로",
                "rationale": "합성 자료의 내부 시연",
                "source_ids": [
                  "EU-IVDR"
                ],
                "fictional_review": true,
                "sources": [
                  {
                    "market": "EU",
                    "number": "Regulation (EU) 2017/746",
                    "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                    "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                    "version": "02017R0746-20250110; consolidated 2025-01-10",
                    "checked_on": "2026-11-24",
                    "verification": "verified",
                    "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                    "unverified": [
                      "제품별 분류 및 제출 경로",
                      "HIV/COVID 제품별 개별 적용성",
                      "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                    ]
                  }
                ],
                "reviewed_at": "2026-11-25T05:17:23.015722+00:00",
                "change_review": {
                  "reviewer": "QA",
                  "reason": "가상 내부 검토",
                  "source_ids": [
                    "EU-IVDR"
                  ],
                  "legal_procedure": "실제 규제 절차는 검토 필요",
                  "submission_required": null,
                  "fictional_review": true,
                  "sources": [
                    {
                      "market": "EU",
                      "number": "Regulation (EU) 2017/746",
                      "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                      "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                      "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                      "version": "02017R0746-20250110; consolidated 2025-01-10",
                      "checked_on": "2026-11-24",
                      "verification": "verified",
                      "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                      "unverified": [
                        "제품별 분류 및 제출 경로",
                        "HIV/COVID 제품별 개별 적용성",
                        "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                      ]
                    }
                  ],
                  "decided_at": "2026-11-25T05:17:23.785142+00:00",
                  "regulatory_status": "규제 검토 필요 · 가상 판단만 기록"
                }
              },
              "mappings": [
                {
                  "key": "EU-OVERVIEW-001",
                  "market": "EU",
                  "mandatory": true,
                  "section": "overview",
                  "section_title": "제품 개요",
                  "document": {
                    "id": "5c826812-6a8a-4bc4-930a-b6e6b6e6edd8",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "overview",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 제품 개요 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/overview §1"
                  },
                  "evidence": [
                    {
                      "id": "5715ddb5-76d5-4b17-8e88-677c0cc63b9c",
                      "product_id": "IVD-HIV-DEMO",
                      "key": "overview",
                      "revision": 1,
                      "title": "제품 개요 가상 등록 자료",
                      "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/overview/r1",
                      "previous_id": null
                    }
                  ],
                  "source": {
                    "market": "EU",
                    "number": "Regulation (EU) 2017/746",
                    "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                    "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                    "version": "02017R0746-20250110; consolidated 2025-01-10",
                    "checked_on": "2026-11-24",
                    "verification": "verified",
                    "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                    "unverified": [
                      "제품별 분류 및 제출 경로",
                      "HIV/COVID 제품별 개별 적용성",
                      "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                    ]
                  },
                  "clause": "Annex II 1.1(a)",
                  "applicability": "applicable",
                  "state": "satisfied",
                  "state_label": "충족",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인",
                  "re_review": false
                },
                {
                  "key": "EU-INTENDED_USE-001",
                  "market": "EU",
                  "mandatory": true,
                  "section": "intended_use",
                  "section_title": "사용 목적",
                  "document": {
                    "id": "13c45abc-82c1-4a70-b975-8ad654980600",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "intended_use",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 사용 목적 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/intended_use §1"
                  },
                  "evidence": [
                    {
                      "id": "b12ef5f3-4bf9-41eb-963c-7faf8022a958",
                      "product_id": "IVD-HIV-DEMO",
                      "key": "intended_use",
                      "revision": 1,
                      "title": "사용 목적 가상 등록 자료",
                      "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/intended_use/r1",
                      "previous_id": null
                    }
                  ],
                  "source": {
                    "market": "EU",
                    "number": "Regulation (EU) 2017/746",
                    "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                    "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                    "version": "02017R0746-20250110; consolidated 2025-01-10",
                    "checked_on": "2026-11-24",
                    "verification": "verified",
                    "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                    "unverified": [
                      "제품별 분류 및 제출 경로",
                      "HIV/COVID 제품별 개별 적용성",
                      "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                    ]
                  },
                  "clause": "Annex II 1.1(c)",
                  "applicability": "applicable",
                  "state": "satisfied",
                  "state_label": "충족",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인",
                  "re_review": false
                },
                {
                  "key": "EU-PERFORMANCE-001",
                  "market": "EU",
                  "mandatory": true,
                  "section": "performance",
                  "section_title": "성능평가 요약",
                  "document": {
                    "id": "e97714c2-9ab4-4c70-b16f-8f1220d294e0",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "performance",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 성능평가 요약 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/performance §1"
                  },
                  "evidence": [
                    {
                      "id": "5715ddb5-76d5-4b17-8e88-677c0cc63b9c",
                      "product_id": "IVD-HIV-DEMO",
                      "key": "overview",
                      "revision": 1,
                      "title": "제품 개요 가상 등록 자료",
                      "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/overview/r1",
                      "previous_id": null
                    }
                  ],
                  "source": {
                    "market": "EU",
                    "number": "Regulation (EU) 2017/746",
                    "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                    "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                    "version": "02017R0746-20250110; consolidated 2025-01-10",
                    "checked_on": "2026-11-24",
                    "verification": "verified",
                    "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                    "unverified": [
                      "제품별 분류 및 제출 경로",
                      "HIV/COVID 제품별 개별 적용성",
                      "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                    ]
                  },
                  "clause": "Annex II 6 / Annex XIII",
                  "applicability": "applicable",
                  "state": "satisfied",
                  "state_label": "충족",
                  "reviewer": "QA",
                  "rationale": "합성 메타데이터 확인",
                  "re_review": false
                },
                {
                  "key": "EU-LABELING-001",
                  "market": "EU",
                  "mandatory": true,
                  "section": "labeling",
                  "section_title": "표시사항 초안",
                  "document": {
                    "id": "2ff3ee0a-0bb9-4714-ba15-a306fa9b6884",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "labeling",
                    "revision": 2,
                    "content": "가상 제품 · 검토용 예시. 설명서 개정본 식별 확인을 위한 합성 초안. 실제 표시·성능 지시가 아님.",
                    "citation": "가상://CAPA 설명서 개정"
                  },
                  "evidence": [
                    {
                      "id": "2bb09d71-8eb9-4ccf-a2b8-07e07d959624",
                      "product_id": "IVD-HIV-DEMO",
                      "key": "labeling",
                      "revision": 1,
                      "title": "표시사항 초안 가상 등록 자료",
                      "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/labeling/r1",
                      "previous_id": null
                    }
                  ],
                  "source": {
                    "market": "EU",
                    "number": "Regulation (EU) 2017/746",
                    "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                    "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                    "version": "02017R0746-20250110; consolidated 2025-01-10",
                    "checked_on": "2026-11-24",
                    "verification": "verified",
                    "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                    "unverified": [
                      "제품별 분류 및 제출 경로",
                      "HIV/COVID 제품별 개별 적용성",
                      "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                    ]
                  },
                  "clause": "Annex I 20.2",
                  "applicability": "applicable",
                  "state": "satisfied",
                  "state_label": "충족",
                  "reviewer": "QA",
                  "rationale": "포장 개정본 식별 기록 반영",
                  "re_review": false
                },
                {
                  "key": "EU-EVIDENCE_INDEX-001",
                  "market": "EU",
                  "mandatory": true,
                  "section": "evidence_index",
                  "section_title": "증빙 목록",
                  "document": {
                    "id": "bcd452ba-2050-4466-9bb3-80dab1fc8698",
                    "product_id": "IVD-HIV-DEMO",
                    "section": "evidence_index",
                    "revision": 1,
                    "content": "가상 제품 · 검토용 예시. HIV 항원·항체 검사 가상 제품의 증빙 목록 메타데이터 초안. 실제 기술·성능 자료 및 수치는 미제공.",
                    "citation": "가상 메타데이터 HIV/evidence_index §1"
                  },
                  "evidence": [
                    {
                      "id": "335b89a9-829e-477f-be04-f17fde294dc7",
                      "product_id": "IVD-HIV-DEMO",
                      "key": "evidence_index",
                      "revision": 1,
                      "title": "증빙 목록 가상 등록 자료",
                      "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                      "citation": "가상://HIV/evidence_index/r1",
                      "previous_id": null
                    }
                  ],
                  "source": {
                    "market": "EU",
                    "number": "Regulation (EU) 2017/746",
                    "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                    "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                    "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                    "version": "02017R0746-20250110; consolidated 2025-01-10",
                    "checked_on": "2026-11-24",
                    "verification": "verified",
                    "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                    "unverified": [
                      "제품별 분류 및 제출 경로",
                      "HIV/COVID 제품별 개별 적용성",
                      "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                    ]
                  },
                  "clause": "Annex II introductory statement",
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
                  "id": "5715ddb5-76d5-4b17-8e88-677c0cc63b9c",
                  "product_id": "IVD-HIV-DEMO",
                  "key": "overview",
                  "revision": 1,
                  "title": "제품 개요 가상 등록 자료",
                  "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                  "citation": "가상://HIV/overview/r1",
                  "previous_id": null
                },
                {
                  "id": "b12ef5f3-4bf9-41eb-963c-7faf8022a958",
                  "product_id": "IVD-HIV-DEMO",
                  "key": "intended_use",
                  "revision": 1,
                  "title": "사용 목적 가상 등록 자료",
                  "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                  "citation": "가상://HIV/intended_use/r1",
                  "previous_id": null
                },
                {
                  "id": "2bb09d71-8eb9-4ccf-a2b8-07e07d959624",
                  "product_id": "IVD-HIV-DEMO",
                  "key": "labeling",
                  "revision": 1,
                  "title": "표시사항 초안 가상 등록 자료",
                  "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                  "citation": "가상://HIV/labeling/r1",
                  "previous_id": null
                },
                {
                  "id": "335b89a9-829e-477f-be04-f17fde294dc7",
                  "product_id": "IVD-HIV-DEMO",
                  "key": "evidence_index",
                  "revision": 1,
                  "title": "증빙 목록 가상 등록 자료",
                  "summary": "가상 문서 메타데이터만 등록. 제품 성능에 관한 사실·수치 없음.",
                  "citation": "가상://HIV/evidence_index/r1",
                  "previous_id": null
                }
              ],
              "requests": [],
              "can_complete": true,
              "unresolved": [],
              "unverified_sources": [],
              "history": [
                {
                  "id": 1,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "system",
                  "action": "package_created",
                  "payload": {
                    "basis": "official"
                  },
                  "created_at": "2026-11-25T05:17:22.947458+00:00"
                },
                {
                  "id": 2,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "QA",
                  "action": "regulatory_review",
                  "payload": {
                    "reviewer": "QA",
                    "classification": "가상 분류",
                    "submission_route": "가상 경로",
                    "rationale": "합성 자료의 내부 시연",
                    "source_ids": [
                      "EU-IVDR"
                    ],
                    "fictional_review": true,
                    "sources": [
                      {
                        "market": "EU",
                        "number": "Regulation (EU) 2017/746",
                        "title": "Regulation (EU) 2017/746 of the European Parliament and of the Council of 5 April 2017 on in vitro diagnostic medical devices and repealing Directive 98/79/EC and Commission Decision 2010/227/EU",
                        "url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:02017R0746-20250110",
                        "original_url": "https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32017R0746",
                        "version": "02017R0746-20250110; consolidated 2025-01-10",
                        "checked_on": "2026-11-24",
                        "verification": "verified",
                        "verified_scope": "법령 번호·제목 대조, Annex II 제품 설명·사용 목적·기술문서, Annex I 20.2 표시사항, Article 47 및 Annex VIII 참조 확인. 제품별 적용·등급·경로는 미확정",
                        "unverified": [
                          "제품별 분류 및 제출 경로",
                          "HIV/COVID 제품별 개별 적용성",
                          "원문 조회 이후 추가 개정·특별규정의 포괄적 조사"
                        ]
                      }
                    ],
                    "reviewed_at": "2026-11-25T05:17:23.015722+00:00"
                  },
                  "created_at": "2026-11-25T05:17:23.015722+00:00"
                },
                {
                  "id": 3,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "QA",
                  "action": "mapping_review",
                  "payload": {
                    "requirement_key": "EU-OVERVIEW-001",
                    "document_id": "5c826812-6a8a-4bc4-930a-b6e6b6e6edd8",
                    "evidence_ids": [
                      "5715ddb5-76d5-4b17-8e88-677c0cc63b9c"
                    ],
                    "applicability": "applicable",
                    "state": "satisfied",
                    "reviewer": "QA",
                    "rationale": "합성 메타데이터 확인"
                  },
                  "created_at": "2026-11-25T05:17:23.039957+00:00"
                },
                {
                  "id": 4,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "QA",
                  "action": "mapping_review",
                  "payload": {
                    "requirement_key": "EU-INTENDED_USE-001",
                    "document_id": "13c45abc-82c1-4a70-b975-8ad654980600",
                    "evidence_ids": [
                      "b12ef5f3-4bf9-41eb-963c-7faf8022a958"
                    ],
                    "applicability": "applicable",
                    "state": "satisfied",
                    "reviewer": "QA",
                    "rationale": "합성 메타데이터 확인"
                  },
                  "created_at": "2026-11-25T05:17:23.085711+00:00"
                },
                {
                  "id": 5,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "QA",
                  "action": "mapping_review",
                  "payload": {
                    "requirement_key": "EU-PERFORMANCE-001",
                    "document_id": "e97714c2-9ab4-4c70-b16f-8f1220d294e0",
                    "evidence_ids": [
                      "5715ddb5-76d5-4b17-8e88-677c0cc63b9c"
                    ],
                    "applicability": "applicable",
                    "state": "satisfied",
                    "reviewer": "QA",
                    "rationale": "합성 메타데이터 확인"
                  },
                  "created_at": "2026-11-25T05:17:23.123793+00:00"
                },
                {
                  "id": 6,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "QA",
                  "action": "mapping_review",
                  "payload": {
                    "requirement_key": "EU-LABELING-001",
                    "document_id": "59fa529b-1586-41a9-94f6-ba2cb095037c",
                    "evidence_ids": [
                      "2bb09d71-8eb9-4ccf-a2b8-07e07d959624"
                    ],
                    "applicability": "applicable",
                    "state": "satisfied",
                    "reviewer": "QA",
                    "rationale": "합성 메타데이터 확인"
                  },
                  "created_at": "2026-11-25T05:17:23.140149+00:00"
                },
                {
                  "id": 7,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "QA",
                  "action": "mapping_review",
                  "payload": {
                    "requirement_key": "EU-EVIDENCE_INDEX-001",
                    "document_id": "bcd452ba-2050-4466-9bb3-80dab1fc8698",
                    "evidence_ids": [
                      "335b89a9-829e-477f-be04-f17fde294dc7"
                    ],
                    "applicability": "applicable",
                    "state": "satisfied",
                    "reviewer": "QA",
                    "rationale": "합성 메타데이터 확인"
                  },
                  "created_at": "2026-11-25T05:17:23.176388+00:00"
                },
                {
                  "id": 8,
                  "package_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                  "actor": "QA",
                  "action": "internal_complete",
                  "payload": {
                    "note": "규제기관 허가·인증을 의미하지 않음"
                  },
                  "created_at": "2026-11-25T05:17:23.204707+00:00"
                },
                {
                  "id": 9,
                  "package_id": "ca75f18c-ea9b-4f9a-9151-c59cc1dfde6a",
                  "actor": "QA",
                  "action": "version_created",
                  "payload": {
                    "parent_id": "e23ad54a-f3c8-4c06-a115-d8de2f25a74e",
                    "reviewer": "QA",
                    "evidence_replacements": {},
                    "documents": {
                      "labeling": "2ff3ee0a-0bb9-4714-ba15-a306fa9b6884"
                    }
                  },
                  "created_at": "2026-11-25T05:17:23.847212+00:00"
                },
                {
                  "id": 10,
                  "package_id": "ca75f18c-ea9b-4f9a-9151-c59cc1dfde6a",
                  "actor": "QA",
                  "action": "product_change_approved",
                  "payload": {
                    "change_id": "54f17a16-b458-4f7d-936c-7391d6b903bc",
                    "product_revision_id": "66cf40ad-4ae5-46ba-a56f-140eef111496"
                  },
                  "created_at": "2026-11-25T05:17:23.856958+00:00"
                }
              ]
            }
          }
        },
        "reviewer": "QA",
        "completed_at": "2026-11-25T05:17:23.879030+00:00"
      }
    }
  ],
  "note": "회수 종결과 CAPA 효과성 판정은 각각 기록"
}
```

### history
```json
[
  {
    "id": 1,
    "actor": "가상 회수 검토자",
    "action": "created",
    "payload": {
      "reviewer": "가상 회수 검토자",
      "product_id": "IVD-HIV-DEMO",
      "complaint_id": "f86c861f-9994-4b88-a6a3-d152ad8ef58d",
      "capa_id": "e26d3f59-28e1-4376-9c1b-db6650efdedd",
      "lot_ids": [
        "55318928-56e8-497d-8750-7b55f32c6863"
      ],
      "markets": [
        "EU"
      ],
      "reason": "이전 설명서가 동봉된 로트",
      "contact": "가상 담당자 / demo@example.invalid / 000-0000",
      "owner": "가상 회수 담당자"
    },
    "created_at": "2026-11-25T05:17:25.663133+00:00"
  },
  {
    "id": 2,
    "actor": "가상 회수 검토자",
    "action": "targets_confirmed",
    "payload": {
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "version": 1,
      "changes": [
        {
          "scope_key": "538c7b346e703cfb807062c47988def8c1484dc98fbd9d41b282882c088803dc",
          "market": "EU",
          "customer": "가상 hiv 거래처 3",
          "before": 0,
          "after": 20,
          "delta": 20
        },
        {
          "scope_key": "d7af107f1c2a11376aaa776a38421111a658c2d21bdb3a3f8fb060ada641bcd1",
          "market": "EU",
          "customer": "가상 hiv 거래처 2",
          "before": 0,
          "after": 80,
          "delta": 80
        },
        {
          "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
          "market": "EU",
          "customer": "가상 hiv 거래처 1",
          "before": 0,
          "after": 100,
          "delta": 100
        }
      ],
      "reason": "합성 출고 전표·로트·시장 확인"
    },
    "created_at": "2026-11-25T05:17:25.750554+00:00"
  },
  {
    "id": 3,
    "actor": "가상 회수 검토자",
    "action": "receipt_recorded",
    "payload": {
      "id": "9952639d-1081-4be4-a5b1-1eb10f917d65",
      "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
      "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
      "previous_id": null,
      "physical": 40,
      "onsite": 0,
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "reason": "합성 부분 회수·현장 처리 확인",
      "reviewer": "가상 회수 검토자",
      "created_at": "2026-11-25T05:17:25.820937+00:00"
    },
    "created_at": "2026-11-25T05:17:25.820937+00:00"
  },
  {
    "id": 4,
    "actor": "가상 회수 검토자",
    "action": "receipt_recorded",
    "payload": {
      "id": "bbe48394-315a-4f7a-920a-be26ac46e371",
      "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
      "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
      "previous_id": null,
      "physical": 35,
      "onsite": 0,
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "reason": "합성 부분 회수·현장 처리 확인",
      "reviewer": "가상 회수 검토자",
      "created_at": "2026-11-25T05:17:25.838214+00:00"
    },
    "created_at": "2026-11-25T05:17:25.838214+00:00"
  },
  {
    "id": 5,
    "actor": "가상 회수 검토자",
    "action": "receipt_recorded",
    "payload": {
      "id": "301c93bc-2264-4c62-b1d9-b0757aa8788b",
      "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
      "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
      "previous_id": "bbe48394-315a-4f7a-920a-be26ac46e371",
      "physical": 30,
      "onsite": 0,
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "reason": "원본 입고 수량 대조 정정",
      "reviewer": "가상 회수 검토자",
      "created_at": "2026-11-25T05:17:25.859401+00:00"
    },
    "created_at": "2026-11-25T05:17:25.859401+00:00"
  },
  {
    "id": 6,
    "actor": "가상 회수 검토자",
    "action": "receipt_recorded",
    "payload": {
      "id": "b9de204f-e2df-4c6c-b7bb-6b1584c476db",
      "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
      "scope_key": "dccfffd6c07b10b2ef8a0c244c26133919389580508e38bf39f7e695eb314f71",
      "previous_id": null,
      "physical": 0,
      "onsite": 20,
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "reason": "합성 부분 회수·현장 처리 확인",
      "reviewer": "가상 회수 검토자",
      "created_at": "2026-11-25T05:17:25.870514+00:00"
    },
    "created_at": "2026-11-25T05:17:25.870514+00:00"
  },
  {
    "id": 7,
    "actor": "가상 회수 검토자",
    "action": "receipt_recorded",
    "payload": {
      "id": "c95b0a3b-8190-4ad6-9aa1-83afe16fce75",
      "account_id": "7b5ecfdc-c856-470e-bec8-27b648b14750",
      "scope_key": "d7af107f1c2a11376aaa776a38421111a658c2d21bdb3a3f8fb060ada641bcd1",
      "previous_id": null,
      "physical": 80,
      "onsite": 0,
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "reason": "합성 부분 회수·현장 처리 확인",
      "reviewer": "가상 회수 검토자",
      "created_at": "2026-11-25T05:17:25.882605+00:00"
    },
    "created_at": "2026-11-25T05:17:25.882605+00:00"
  },
  {
    "id": 8,
    "actor": "가상 회수 검토자",
    "action": "receipt_recorded",
    "payload": {
      "id": "5b6f89ed-9371-4c38-af1b-66ac0e7e835f",
      "account_id": "f9cc1167-711b-4c96-898f-ce4b2f8efd80",
      "scope_key": "538c7b346e703cfb807062c47988def8c1484dc98fbd9d41b282882c088803dc",
      "previous_id": null,
      "physical": 0,
      "onsite": 20,
      "evidence_ids": [
        "ddc1c2e1-a4bf-488e-9f90-355369419acd"
      ],
      "reason": "합성 부분 회수·현장 처리 확인",
      "reviewer": "가상 회수 검토자",
      "created_at": "2026-11-25T05:17:25.901206+00:00"
    },
    "created_at": "2026-11-25T05:17:25.901206+00:00"
  },
  {
    "id": 9,
    "actor": "가상 회수 검토자",
    "action": "notification_recorded",
    "payload": {
      "partner_id": "c092763c-9279-4b96-8a0a-16bfe1c8a9e8",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
        "notified_on": "2026-11-25",
        "response_due": "2026-11-25",
        "owner": "가상 통보 담당자",
        "evidence_ids": [
          "ddc1c2e1-a4bf-488e-9f90-355369419acd"
        ]
      }
    },
    "created_at": "2026-11-25T05:17:25.916955+00:00"
  },
  {
    "id": 10,
    "actor": "가상 회수 검토자",
    "action": "notification_recorded",
    "payload": {
      "partner_id": "ba728012-b30b-4f29-b325-ecd8214380f3",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
        "notified_on": "2026-11-25",
        "response_due": "2026-11-25",
        "owner": "가상 통보 담당자",
        "evidence_ids": [
          "ddc1c2e1-a4bf-488e-9f90-355369419acd"
        ]
      }
    },
    "created_at": "2026-11-25T05:17:25.995885+00:00"
  },
  {
    "id": 11,
    "actor": "가상 회수 검토자",
    "action": "notification_recorded",
    "payload": {
      "partner_id": "561041c0-fc37-468c-8d3a-8ca2bef13d8d",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
        "notified_on": "2026-11-25",
        "response_due": "2026-11-25",
        "owner": "가상 통보 담당자",
        "evidence_ids": [
          "ddc1c2e1-a4bf-488e-9f90-355369419acd"
        ]
      }
    },
    "created_at": "2026-11-25T05:17:26.048175+00:00"
  },
  {
    "id": 12,
    "actor": "가상 회수 검토자",
    "action": "response_recorded",
    "payload": {
      "partner_id": "c092763c-9279-4b96-8a0a-16bfe1c8a9e8",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
        "responded_on": "2026-11-25",
        "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
        "owner": "가상 거래처 담당자",
        "evidence_ids": [
          "ddc1c2e1-a4bf-488e-9f90-355369419acd"
        ],
        "unresolved": []
      }
    },
    "created_at": "2026-11-25T05:17:26.146242+00:00"
  },
  {
    "id": 13,
    "actor": "가상 회수 검토자",
    "action": "response_recorded",
    "payload": {
      "partner_id": "ba728012-b30b-4f29-b325-ecd8214380f3",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
        "responded_on": "2026-11-25",
        "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
        "owner": "가상 거래처 담당자",
        "evidence_ids": [
          "ddc1c2e1-a4bf-488e-9f90-355369419acd"
        ],
        "unresolved": [
          {
            "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
            "quantity": 10,
            "reason": "가상 사용 완료분",
            "evidence_ids": [
              "ddc1c2e1-a4bf-488e-9f90-355369419acd"
            ]
          }
        ]
      }
    },
    "created_at": "2026-11-25T05:17:26.198631+00:00"
  },
  {
    "id": 14,
    "actor": "가상 회수 검토자",
    "action": "response_recorded",
    "payload": {
      "partner_id": "561041c0-fc37-468c-8d3a-8ca2bef13d8d",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
        "responded_on": "2026-11-25",
        "content": "합성 사진·원장 확인. 미해결분은 사용 완료 또는 소재 미확인으로 보고",
        "owner": "가상 거래처 담당자",
        "evidence_ids": [
          "ddc1c2e1-a4bf-488e-9f90-355369419acd"
        ],
        "unresolved": []
      }
    },
    "created_at": "2026-11-25T05:17:26.245218+00:00"
  },
  {
    "id": 15,
    "actor": "가상 회수 검토자",
    "action": "exception_reviewed",
    "payload": {
      "account_id": "7074134f-7c4c-400a-84f5-dd13456d28d0",
      "before": null,
      "record": {
        "reviewer": "가상 회수 검토자",
        "quantity": 10,
        "reason": "합성 사용 완료 증빙 검토에 따른 미회수 예외 결정",
        "evidence_ids": [
          "ddc1c2e1-a4bf-488e-9f90-355369419acd"
        ],
        "decided_at": "2026-11-25T05:17:26.299224+00:00"
      }
    },
    "created_at": "2026-11-25T05:17:26.299224+00:00"
  },
  {
    "id": 16,
    "actor": "가상 회수 검토자",
    "action": "closure_review_started",
    "payload": {},
    "created_at": "2026-11-25T05:17:26.364684+00:00"
  },
  {
    "id": 17,
    "actor": "가상 회수 검토자",
    "action": "internally_closed",
    "payload": {
      "reviewer": "가상 회수 검토자",
      "confirmed": true,
      "reason": "거래처 회신·처리 원장·미회수 예외 근거를 확인하여 내부 종결",
      "revision_id": "f9f98f29-b5f8-444d-8adb-dc5d7e8d1eb5",
      "decided_at": "2026-11-25T05:17:26.446072+00:00"
    },
    "created_at": "2026-11-25T05:17:26.446072+00:00"
  }
]
```
