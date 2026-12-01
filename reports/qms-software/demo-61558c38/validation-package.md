# QMS 소프트웨어 변경 검증 · 가상 제품 · 내부 검증 예시

가상 제품 · 검토용 예시

```json
{
  "reviewer": "qms-qa",
  "decided_at": "2026-11-30T06:01:32.415464+00:00",
  "choice": "approve",
  "reason": "요구사항·실행 증빙 확인",
  "gate": {
    "can_approve": true,
    "blockers": [],
    "review_token": "9e83a9870f4816c5362d49a26ea6877ed9ad1984ffd50f2b87fb606c34d830a1",
    "setting": {
      "id": "c431bb35-5446-4538-9921-d9d0fd39845b",
      "product_id": "IVD-HIV-DEMO",
      "market": "KR",
      "active_change_id": null,
      "epoch": 0
    }
  },
  "change": {
    "id": "36d0617f-1c4e-4ece-bea7-720ae1ddab02",
    "product_id": "IVD-HIV-DEMO",
    "market": "KR",
    "family_id": "d9a1eeb8-3fcf-49bd-9e5e-a626670fc2bb",
    "revision": 2,
    "parent_id": "d9a1eeb8-3fcf-49bd-9e5e-a626670fc2bb",
    "baseline_id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
    "candidate_id": "ab89127a-a2d8-48ce-9ebc-2d001b34f4ec",
    "effective_from": "2026-11-24",
    "creator": "qms-author",
    "snapshot": {
      "request": {
        "reviewer": "qms-author",
        "product_id": "IVD-HIV-DEMO",
        "market": "KR",
        "baseline_rule_id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
        "candidate_rule_id": "ab89127a-a2d8-48ce-9ebc-2d001b34f4ec",
        "effective_from": "2026-11-24",
        "reason": "적용 시작일 경계 오류 수정: 후보 개정본 3",
        "feature": "reporting_initial_deadline",
        "requirement_ids": [
          "REQ-SW-DUE-001",
          "REQ-SW-DUE-002",
          "REQ-SW-DUE-003"
        ],
        "preservation_case_ids": [
          "a3736382-0adc-405b-97ec-24d5dac07a5b"
        ]
      },
      "requirements": [
        {
          "id": "5071b12d-dcef-4eb6-bf13-15f924deda93",
          "identifier": "REQ-SW-DUE-001",
          "version": 1,
          "title": "신규 건 적용 시작일 경계",
          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
          "mandatory": true
        },
        {
          "id": "6c221200-b640-4e2e-95c1-024d1c3a938b",
          "identifier": "REQ-SW-DUE-002",
          "version": 1,
          "title": "기존 확정 기한 보존",
          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
          "mandatory": true
        },
        {
          "id": "67289e33-24f6-4d80-b704-cbe1056f27c0",
          "identifier": "REQ-SW-DUE-003",
          "version": 1,
          "title": "기산 정보 누락 시 미확정",
          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
          "mandatory": true
        }
      ],
      "preservation_cases": [
        {
          "case_id": "a3736382-0adc-405b-97ec-24d5dac07a5b",
          "deadline_id": "21401d99-3d2e-4fbd-af05-dfe24588a796",
          "deadline_version": 1,
          "snapshot": {
            "status": "confirmed",
            "label": "검토 승인 기준으로 산정",
            "missing": [],
            "basis_at": "2026-11-23T10:00:00+09:00",
            "basis_source": "awareness",
            "basis_overridden": false,
            "due_at": "2026-11-24T10:00:00+09:00",
            "due_at_utc": "2026-11-24T01:00:00+00:00",
            "time_inputs": {
              "received_on": "2026-11-23",
              "awareness_at": "2026-11-23T01:00:00+00:00"
            },
            "rule": {
              "id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
              "definition": {
                "reviewer": "fixture-qa",
                "code": "QMS-RULE-KR",
                "version": 1,
                "market": "KR",
                "basis_id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
                "effective_from": "2020-01-01",
                "effective_until": "2035-12-31",
                "anchor": "awareness",
                "period_days": 1,
                "day_kind": "business",
                "timezone": "Asia/Seoul",
                "calendar_id": "b5f9931e-523b-48d7-9e96-fac674937457",
                "approval_reason": "가상 제품 · 내부 검증 예시",
                "fictional": true
              },
              "basis": {
                "id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
                "definition": {
                  "reviewer": "QA",
                  "code": "BASIS-KR",
                  "version": 1,
                  "market": "KR",
                  "source_id": "KR-MFDS",
                  "clause_or_page": "가상 내부 검토 기준 §1",
                  "application_reason": "가상 제품 내부 검토 예시",
                  "checked_on": "2026-11-30",
                  "reporting_scope_verified": false,
                  "fictional": true
                },
                "source": {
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
                },
                "label": "가상 내부 근거 · 실제 규제 판단 아님",
                "registered_at": "2026-11-30T06:01:23.911544+00:00"
              },
              "calendar": {
                "id": "b5f9931e-523b-48d7-9e96-fac674937457",
                "definition": {
                  "reviewer": "fixture-qa",
                  "code": "QMS-HOLIDAYS",
                  "version": 1,
                  "market": "KR",
                  "timezone": "Asia/Seoul",
                  "coverage_from": "2020-01-01",
                  "coverage_until": "2035-12-31",
                  "holidays": [
                    "2026-11-30"
                  ],
                  "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                  "fictional": true
                },
                "label": "가상 휴일 달력",
                "registered_at": "2026-11-30T06:01:23.920010+00:00"
              },
              "label": "가상 내부 규칙",
              "registered_at": "2026-11-30T06:01:23.930483+00:00"
            },
            "reviewer": "fixture-qa",
            "change_reason": "기존 확정 근거 보존",
            "approved_at": "2026-11-30T06:01:23.999960+00:00"
          }
        }
      ],
      "configuration": {
        "baseline": {
          "id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
          "code": "QMS-RULE-KR",
          "version": 1,
          "market": "KR",
          "snapshot": {
            "definition": {
              "reviewer": "fixture-qa",
              "code": "QMS-RULE-KR",
              "version": 1,
              "market": "KR",
              "basis_id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "effective_from": "2020-01-01",
              "effective_until": "2035-12-31",
              "anchor": "awareness",
              "period_days": 1,
              "day_kind": "business",
              "timezone": "Asia/Seoul",
              "calendar_id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "approval_reason": "가상 제품 · 내부 검증 예시",
              "fictional": true
            },
            "basis": {
              "id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "definition": {
                "reviewer": "QA",
                "code": "BASIS-KR",
                "version": 1,
                "market": "KR",
                "source_id": "KR-MFDS",
                "clause_or_page": "가상 내부 검토 기준 §1",
                "application_reason": "가상 제품 내부 검토 예시",
                "checked_on": "2026-11-30",
                "reporting_scope_verified": false,
                "fictional": true
              },
              "source": {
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
              },
              "label": "가상 내부 근거 · 실제 규제 판단 아님",
              "registered_at": "2026-11-30T06:01:23.911544+00:00"
            },
            "calendar": {
              "id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "definition": {
                "reviewer": "fixture-qa",
                "code": "QMS-HOLIDAYS",
                "version": 1,
                "market": "KR",
                "timezone": "Asia/Seoul",
                "coverage_from": "2020-01-01",
                "coverage_until": "2035-12-31",
                "holidays": [
                  "2026-11-30"
                ],
                "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                "fictional": true
              },
              "label": "가상 휴일 달력",
              "registered_at": "2026-11-30T06:01:23.920010+00:00"
            },
            "label": "가상 내부 규칙",
            "registered_at": "2026-11-30T06:01:23.930483+00:00"
          }
        },
        "candidate": {
          "id": "ab89127a-a2d8-48ce-9ebc-2d001b34f4ec",
          "code": "QMS-RULE-KR",
          "version": 3,
          "market": "KR",
          "snapshot": {
            "definition": {
              "reviewer": "fixture-qa",
              "code": "QMS-RULE-KR",
              "version": 3,
              "market": "KR",
              "basis_id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "effective_from": "2026-11-24",
              "effective_until": "2035-12-31",
              "anchor": "awareness",
              "period_days": 2,
              "day_kind": "business",
              "timezone": "Asia/Seoul",
              "calendar_id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "approval_reason": "가상 제품 · 내부 검증 예시",
              "fictional": true
            },
            "basis": {
              "id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "definition": {
                "reviewer": "QA",
                "code": "BASIS-KR",
                "version": 1,
                "market": "KR",
                "source_id": "KR-MFDS",
                "clause_or_page": "가상 내부 검토 기준 §1",
                "application_reason": "가상 제품 내부 검토 예시",
                "checked_on": "2026-11-30",
                "reporting_scope_verified": false,
                "fictional": true
              },
              "source": {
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
              },
              "label": "가상 내부 근거 · 실제 규제 판단 아님",
              "registered_at": "2026-11-30T06:01:23.911544+00:00"
            },
            "calendar": {
              "id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "definition": {
                "reviewer": "fixture-qa",
                "code": "QMS-HOLIDAYS",
                "version": 1,
                "market": "KR",
                "timezone": "Asia/Seoul",
                "coverage_from": "2020-01-01",
                "coverage_until": "2035-12-31",
                "holidays": [
                  "2026-11-30"
                ],
                "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                "fictional": true
              },
              "label": "가상 휴일 달력",
              "registered_at": "2026-11-30T06:01:23.920010+00:00"
            },
            "label": "가상 내부 규칙",
            "registered_at": "2026-11-30T06:01:23.945813+00:00"
          }
        },
        "effective_from": "2026-11-24"
      },
      "watermark": "가상 제품 · 내부 검증 예시"
    },
    "created_at": "2026-11-30T06:01:26.247627+00:00"
  },
  "run": {
    "id": "e630d508-4fd1-46ad-a139-7982fb58305f",
    "change_id": "36d0617f-1c4e-4ece-bea7-720ae1ddab02",
    "request_key": "all-run",
    "request_hash": "212cc31162e45c5e60b044b443a060565c2debc5c774dfcc0cb7af5bb34222ac",
    "snapshot": {
      "change_id": "36d0617f-1c4e-4ece-bea7-720ae1ddab02",
      "configuration": {
        "baseline": {
          "id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
          "code": "QMS-RULE-KR",
          "version": 1,
          "market": "KR",
          "snapshot": {
            "definition": {
              "reviewer": "fixture-qa",
              "code": "QMS-RULE-KR",
              "version": 1,
              "market": "KR",
              "basis_id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "effective_from": "2020-01-01",
              "effective_until": "2035-12-31",
              "anchor": "awareness",
              "period_days": 1,
              "day_kind": "business",
              "timezone": "Asia/Seoul",
              "calendar_id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "approval_reason": "가상 제품 · 내부 검증 예시",
              "fictional": true
            },
            "basis": {
              "id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "definition": {
                "reviewer": "QA",
                "code": "BASIS-KR",
                "version": 1,
                "market": "KR",
                "source_id": "KR-MFDS",
                "clause_or_page": "가상 내부 검토 기준 §1",
                "application_reason": "가상 제품 내부 검토 예시",
                "checked_on": "2026-11-30",
                "reporting_scope_verified": false,
                "fictional": true
              },
              "source": {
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
              },
              "label": "가상 내부 근거 · 실제 규제 판단 아님",
              "registered_at": "2026-11-30T06:01:23.911544+00:00"
            },
            "calendar": {
              "id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "definition": {
                "reviewer": "fixture-qa",
                "code": "QMS-HOLIDAYS",
                "version": 1,
                "market": "KR",
                "timezone": "Asia/Seoul",
                "coverage_from": "2020-01-01",
                "coverage_until": "2035-12-31",
                "holidays": [
                  "2026-11-30"
                ],
                "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                "fictional": true
              },
              "label": "가상 휴일 달력",
              "registered_at": "2026-11-30T06:01:23.920010+00:00"
            },
            "label": "가상 내부 규칙",
            "registered_at": "2026-11-30T06:01:23.930483+00:00"
          }
        },
        "candidate": {
          "id": "ab89127a-a2d8-48ce-9ebc-2d001b34f4ec",
          "code": "QMS-RULE-KR",
          "version": 3,
          "market": "KR",
          "snapshot": {
            "definition": {
              "reviewer": "fixture-qa",
              "code": "QMS-RULE-KR",
              "version": 3,
              "market": "KR",
              "basis_id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "effective_from": "2026-11-24",
              "effective_until": "2035-12-31",
              "anchor": "awareness",
              "period_days": 2,
              "day_kind": "business",
              "timezone": "Asia/Seoul",
              "calendar_id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "approval_reason": "가상 제품 · 내부 검증 예시",
              "fictional": true
            },
            "basis": {
              "id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
              "definition": {
                "reviewer": "QA",
                "code": "BASIS-KR",
                "version": 1,
                "market": "KR",
                "source_id": "KR-MFDS",
                "clause_or_page": "가상 내부 검토 기준 §1",
                "application_reason": "가상 제품 내부 검토 예시",
                "checked_on": "2026-11-30",
                "reporting_scope_verified": false,
                "fictional": true
              },
              "source": {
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
              },
              "label": "가상 내부 근거 · 실제 규제 판단 아님",
              "registered_at": "2026-11-30T06:01:23.911544+00:00"
            },
            "calendar": {
              "id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "definition": {
                "reviewer": "fixture-qa",
                "code": "QMS-HOLIDAYS",
                "version": 1,
                "market": "KR",
                "timezone": "Asia/Seoul",
                "coverage_from": "2020-01-01",
                "coverage_until": "2035-12-31",
                "holidays": [
                  "2026-11-30"
                ],
                "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                "fictional": true
              },
              "label": "가상 휴일 달력",
              "registered_at": "2026-11-30T06:01:23.920010+00:00"
            },
            "label": "가상 내부 규칙",
            "registered_at": "2026-11-30T06:01:23.945813+00:00"
          }
        },
        "effective_from": "2026-11-24"
      },
      "requirements": [
        {
          "id": "5071b12d-dcef-4eb6-bf13-15f924deda93",
          "identifier": "REQ-SW-DUE-001",
          "version": 1,
          "title": "신규 건 적용 시작일 경계",
          "condition": "적용 시작일 직전 신규 건은 기준 규칙, 당일부터 신규 건은 후보 규칙을 사용한다.",
          "mandatory": true
        },
        {
          "id": "6c221200-b640-4e2e-95c1-024d1c3a938b",
          "identifier": "REQ-SW-DUE-002",
          "version": 1,
          "title": "기존 확정 기한 보존",
          "condition": "기존 확정 건의 기한 ID·개정본·산정 근거 스냅샷을 보존한다.",
          "mandatory": true
        },
        {
          "id": "67289e33-24f6-4d80-b704-cbe1056f27c0",
          "identifier": "REQ-SW-DUE-003",
          "version": 1,
          "title": "기산 정보 누락 시 미확정",
          "condition": "규칙 또는 인지 기산 일시가 없으면 기한 미확정이며 due_at은 null이다.",
          "mandatory": true
        }
      ],
      "results": [
        {
          "case_id": "CUTOVER-BEFORE",
          "requirement_id": "REQ-SW-DUE-001",
          "input": {
            "created_at": "2026-11-23T00:00:00+09:00",
            "awareness_at": "2026-11-23T10:00:00+09:00"
          },
          "expected": {
            "selected_rule_id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
            "due_at": "2026-11-24T10:00:00+09:00"
          },
          "actual": {
            "selected_rule_id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
            "due_at": "2026-11-24T10:00:00+09:00"
          },
          "passed": true,
          "failure_reason": null
        },
        {
          "case_id": "CUTOVER-ON",
          "requirement_id": "REQ-SW-DUE-001",
          "input": {
            "created_at": "2026-11-24T00:00:00+09:00",
            "awareness_at": "2026-11-24T10:00:00+09:00"
          },
          "expected": {
            "selected_rule_id": "ab89127a-a2d8-48ce-9ebc-2d001b34f4ec",
            "due_at": "2026-11-26T10:00:00+09:00"
          },
          "actual": {
            "selected_rule_id": "ab89127a-a2d8-48ce-9ebc-2d001b34f4ec",
            "due_at": "2026-11-26T10:00:00+09:00"
          },
          "passed": true,
          "failure_reason": null
        },
        {
          "case_id": "WEEKEND-HOLIDAY",
          "requirement_id": "REQ-SW-DUE-001",
          "input": {
            "created_at": "2026-11-27T00:00:00+09:00",
            "awareness_at": "2026-11-27T10:00:00+09:00",
            "calendar": {
              "id": "b5f9931e-523b-48d7-9e96-fac674937457",
              "definition": {
                "reviewer": "fixture-qa",
                "code": "QMS-HOLIDAYS",
                "version": 1,
                "market": "KR",
                "timezone": "Asia/Seoul",
                "coverage_from": "2020-01-01",
                "coverage_until": "2035-12-31",
                "holidays": [
                  "2026-11-30"
                ],
                "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                "fictional": true
              },
              "label": "가상 휴일 달력",
              "registered_at": "2026-11-30T06:01:23.920010+00:00"
            }
          },
          "expected": {
            "due_at": "2026-12-02T10:00:00+09:00",
            "status": "confirmed"
          },
          "actual": {
            "due_at": "2026-12-02T10:00:00+09:00",
            "status": "confirmed"
          },
          "passed": true,
          "failure_reason": null
        },
        {
          "case_id": "PRESERVE-CONFIRMED",
          "requirement_id": "REQ-SW-DUE-002",
          "input": {
            "case_id": "a3736382-0adc-405b-97ec-24d5dac07a5b",
            "deadline_id": "21401d99-3d2e-4fbd-af05-dfe24588a796"
          },
          "expected": {
            "id": "21401d99-3d2e-4fbd-af05-dfe24588a796",
            "version": 1,
            "snapshot": {
              "status": "confirmed",
              "label": "검토 승인 기준으로 산정",
              "missing": [],
              "basis_at": "2026-11-23T10:00:00+09:00",
              "basis_source": "awareness",
              "basis_overridden": false,
              "due_at": "2026-11-24T10:00:00+09:00",
              "due_at_utc": "2026-11-24T01:00:00+00:00",
              "time_inputs": {
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T01:00:00+00:00"
              },
              "rule": {
                "id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
                "definition": {
                  "reviewer": "fixture-qa",
                  "code": "QMS-RULE-KR",
                  "version": 1,
                  "market": "KR",
                  "basis_id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
                  "effective_from": "2020-01-01",
                  "effective_until": "2035-12-31",
                  "anchor": "awareness",
                  "period_days": 1,
                  "day_kind": "business",
                  "timezone": "Asia/Seoul",
                  "calendar_id": "b5f9931e-523b-48d7-9e96-fac674937457",
                  "approval_reason": "가상 제품 · 내부 검증 예시",
                  "fictional": true
                },
                "basis": {
                  "id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
                  "definition": {
                    "reviewer": "QA",
                    "code": "BASIS-KR",
                    "version": 1,
                    "market": "KR",
                    "source_id": "KR-MFDS",
                    "clause_or_page": "가상 내부 검토 기준 §1",
                    "application_reason": "가상 제품 내부 검토 예시",
                    "checked_on": "2026-11-30",
                    "reporting_scope_verified": false,
                    "fictional": true
                  },
                  "source": {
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
                  },
                  "label": "가상 내부 근거 · 실제 규제 판단 아님",
                  "registered_at": "2026-11-30T06:01:23.911544+00:00"
                },
                "calendar": {
                  "id": "b5f9931e-523b-48d7-9e96-fac674937457",
                  "definition": {
                    "reviewer": "fixture-qa",
                    "code": "QMS-HOLIDAYS",
                    "version": 1,
                    "market": "KR",
                    "timezone": "Asia/Seoul",
                    "coverage_from": "2020-01-01",
                    "coverage_until": "2035-12-31",
                    "holidays": [
                      "2026-11-30"
                    ],
                    "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                    "fictional": true
                  },
                  "label": "가상 휴일 달력",
                  "registered_at": "2026-11-30T06:01:23.920010+00:00"
                },
                "label": "가상 내부 규칙",
                "registered_at": "2026-11-30T06:01:23.930483+00:00"
              },
              "reviewer": "fixture-qa",
              "change_reason": "기존 확정 근거 보존",
              "approved_at": "2026-11-30T06:01:23.999960+00:00"
            }
          },
          "actual": {
            "id": "21401d99-3d2e-4fbd-af05-dfe24588a796",
            "version": 1,
            "snapshot": {
              "status": "confirmed",
              "label": "검토 승인 기준으로 산정",
              "missing": [],
              "basis_at": "2026-11-23T10:00:00+09:00",
              "basis_source": "awareness",
              "basis_overridden": false,
              "due_at": "2026-11-24T10:00:00+09:00",
              "due_at_utc": "2026-11-24T01:00:00+00:00",
              "time_inputs": {
                "received_on": "2026-11-23",
                "awareness_at": "2026-11-23T01:00:00+00:00"
              },
              "rule": {
                "id": "05f26b10-945a-41ed-a6d2-ca2a2959f840",
                "definition": {
                  "reviewer": "fixture-qa",
                  "code": "QMS-RULE-KR",
                  "version": 1,
                  "market": "KR",
                  "basis_id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
                  "effective_from": "2020-01-01",
                  "effective_until": "2035-12-31",
                  "anchor": "awareness",
                  "period_days": 1,
                  "day_kind": "business",
                  "timezone": "Asia/Seoul",
                  "calendar_id": "b5f9931e-523b-48d7-9e96-fac674937457",
                  "approval_reason": "가상 제품 · 내부 검증 예시",
                  "fictional": true
                },
                "basis": {
                  "id": "d941d6d5-643b-4c93-bc12-4a41a49a0a5b",
                  "definition": {
                    "reviewer": "QA",
                    "code": "BASIS-KR",
                    "version": 1,
                    "market": "KR",
                    "source_id": "KR-MFDS",
                    "clause_or_page": "가상 내부 검토 기준 §1",
                    "application_reason": "가상 제품 내부 검토 예시",
                    "checked_on": "2026-11-30",
                    "reporting_scope_verified": false,
                    "fictional": true
                  },
                  "source": {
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
                  },
                  "label": "가상 내부 근거 · 실제 규제 판단 아님",
                  "registered_at": "2026-11-30T06:01:23.911544+00:00"
                },
                "calendar": {
                  "id": "b5f9931e-523b-48d7-9e96-fac674937457",
                  "definition": {
                    "reviewer": "fixture-qa",
                    "code": "QMS-HOLIDAYS",
                    "version": 1,
                    "market": "KR",
                    "timezone": "Asia/Seoul",
                    "coverage_from": "2020-01-01",
                    "coverage_until": "2035-12-31",
                    "holidays": [
                      "2026-11-30"
                    ],
                    "reason": "가상 제품 · 내부 검증 예시: 월요일 가상 휴일",
                    "fictional": true
                  },
                  "label": "가상 휴일 달력",
                  "registered_at": "2026-11-30T06:01:23.920010+00:00"
                },
                "label": "가상 내부 규칙",
                "registered_at": "2026-11-30T06:01:23.930483+00:00"
              },
              "reviewer": "fixture-qa",
              "change_reason": "기존 확정 근거 보존",
              "approved_at": "2026-11-30T06:01:23.999960+00:00"
            }
          },
          "passed": true,
          "failure_reason": null
        },
        {
          "case_id": "MISSING-RULE",
          "requirement_id": "REQ-SW-DUE-003",
          "input": {
            "rule": null
          },
          "expected": {
            "status": "unconfirmed",
            "due_at": null
          },
          "actual": {
            "status": "unconfirmed",
            "due_at": null
          },
          "passed": true,
          "failure_reason": null
        },
        {
          "case_id": "MISSING-ANCHOR",
          "requirement_id": "REQ-SW-DUE-003",
          "input": {
            "awareness_at": null
          },
          "expected": {
            "status": "unconfirmed",
            "due_at": null
          },
          "actual": {
            "status": "unconfirmed",
            "due_at": null
          },
          "passed": true,
          "failure_reason": null
        }
      ],
      "provenance": {
        "commit_sha": "8c535cb53982bf8ca2b65ecd8516b26904163dc1",
        "code_sha256": "314765be420106a91bc37d6001591dca63eca77e81f9a06c0addf1f48a7c4f6c",
        "working_tree_note": "검증된 작업 파일의 해시를 함께 저장합니다. 미커밋 변경 포함.",
        "executor": "server-contract-tests-v1",
        "watermark": "가상 제품 · 내부 검증 예시"
      },
      "executed_at": "2026-11-30T06:01:30.157494+00:00",
      "executor_account": "qms-author",
      "watermark": "가상 제품 · 내부 검증 예시"
    },
    "created_at": "2026-11-30T06:01:30.157494+00:00"
  },
  "unresolved": [],
  "watermark": "가상 제품 · 내부 검증 예시"
}
```
