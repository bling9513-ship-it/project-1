#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-08 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-08 실행에서 새로 잡은 보도·공시 중 incidents_data.json 에
없던 사건을 원문(데일리시큐·보안뉴스·BleepingComputer·SEC 8-K·DART)을 직접 열람해 확인한
사실만 넣는다.

- LG에너지솔루션: DART 전자공시 '생산중단' 원문(2026-12-07 접수) 직접 열람 → 공식 근거
- AGCO: SEC EDGAR 8-K Item 1.05 원문(2026-12-07 제출) 직접 열람 → 공식 근거
- 페이소프트·한국산업은행·LF몰·부산시설공단·레고랜드 코리아·DHL코리아·109시네마즈: 회사·기관 공지를
  인용한 언론 보도만 열람 → 언론 보도 단계
- LG CNS: 회사 설명을 인용한 보도만 열람 → 언론 보도 단계
- HashiCorp: BleepingComputer 보도와 Aikido 연구 보고서(공격자 측 근거)만 열람, 회사 공식 입장 없음
  → 언론 보도 단계

이미 수록된 사건의 후속·교차 보도라 새 항목을 만들지 않은 것:
굿닥(11-30)·에프앤가이드(11-30)·평강제일교회(11-28)·프리텔레콤(12-05)·웅진씽크빅(12-04)·
B-EN-G(12-03)·Monash IVF(12-04)·Mixpanel(12-04)·Principal Financial(12-06)·Liberty Mutual(12-06)·
도어대시(12-03, 274만 이메일 주장은 후속 보도)·효성에프엠에스(12-04).
규칙대로 제외한 것: 과기정통부 합동조사단 구성·금감원 점검 주문·정부 예산·KISA 원장 해임처분 소송 같은
정책·기관 동향 기사, FBI AI 해킹 경보·Patchwork 캠페인 같은 취약점·위협 경보, Apereo CAS 침해
(CrowdStrike 보고서의 피해 3개사 모두 사명 비공개).
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

PAYSOFT_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210058"
KDB_BN = "https://www.boannews.com/news/articleView.html?idxno=147818"
LFMALL_BN = "https://www.boannews.com/news/articleView.html?idxno=147825"
BUSAN_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210046"
LEGO_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210047"
DHL_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210048"
LGCNS_BN = "https://www.boannews.com/news/articleView.html?idxno=147815"
LGE_DART = "https://dart.fss.or.kr/dsaf001/main.do?rcpNo=20261207800244"
LGE_BC = "https://www.bleepingcomputer.com/news/security/lg-energy-solution-cyberattack-disrupts-global-production/"
HASHI_BC = "https://www.bleepingcomputer.com/news/security/hashicorp-github-breach-exposes-keys-used-to-publish-software/"
HASHI_AIKIDO = "https://www.aikido.dev/blog/stolen-hashicorp-release-keys-users-at-risk"
AGCO_8K = "https://www.sec.gov/Archives/edgar/data/0000880266/000110465926135257/agco-20261206x8k.htm"
CINEMA_DS = "https://www.dailysecu.com/news/articleView.html?idxno=210054"

TODAY = "2026-12-08"


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


NEW = [
    {
        "incident_id": "paysoft-2026",
        "org": "페이소프트",
        "org_en": "PaySoft Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "결제·고객관리 솔루션(SaaS)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공지(2026-12-01 게시·12-03 최종 수정)를 인용한 데일리시큐 보도로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "계정 재설정 취약점으로 정기결제 동의서 이미지 유출 — 납부자 6,694명, 카드번호·유효기간 포함",
        "summary": "정기결제·고객관리 솔루션 기업 페이소프트가 외부 해킹으로 납부자 6,694명의 개인정보가 유출됐다고 2026년 12월 1일 홈페이지에 공지했습니다(12월 3일 최종 수정). 침해는 11월 28일부터 29일 새벽 사이 발생했고, 회사는 11월 30일 오후 8시 45분경 외부 공격자가 정기결제 동의서 이미지 파일에 접근한 사실을 확인했습니다. 공격자는 계정 찾기·비밀번호 재설정 과정의 취약점을 악용해 일부 계정에 접근한 뒤 접근권한 관리가 미흡했던 동의서 이미지 파일을 취득한 것으로 분석됐습니다. 유출 자료에는 성명·생년월일·연락처와 함께 카드번호·유효기간이 담긴 동의서 이미지가 포함돼 부정결제 우려가 제기됐습니다. 회사는 카드 보안코드(CVC)와 결제 비밀번호는 포함되지 않았다고 밝혔습니다. 피해는 NGO·후원단체로 확산됐고 이용기관별 최대 555명이 영향을 받았습니다. 전체 피해 가맹점·후원단체 수, 유출 이미지 총량, 부정결제 발생 여부, 보상 방안은 공개되지 않았습니다.",
        "vector": block("계정 찾기·비밀번호 재설정 취약점으로 계정 접근 후 접근통제가 미흡한 정기결제 동의서 이미지 파일 취득 — 침해 2026-11-28~29, 11-30 20:45 유출 확인", PAYSOFT_DS, "2026-12-08"),
        "cause": block("계정 인증(계정 찾기·비밀번호 재설정) 취약점과 동의서 이미지 파일 접근권한 관리 미흡. 결제정보를 DB에 저장하지 않으면서 같은 정보가 담긴 이미지를 별도 보관", PAYSOFT_DS, "2026-12-08"),
        "impact": block("납부자 6,694명(이용기관별 최대 555명) — 성명·생년월일·연락처, 카드번호·유효기간이 담긴 동의서 이미지. CVC·결제 비밀번호는 미포함. 효성에프엠에스 연동 후원 결제 서비스 경유 피해 사례 확인, 전체 가맹점·후원단체 수와 중복 피해 여부는 미확인", PAYSOFT_DS, "2026-12-08"),
        "remediation": block("침입 경로 차단, 접근통제·암호화 강화, 전체 이용기관 2차 인증 적용, 동의서 이미지는 결제기관 전송 후 자체 시스템에서 삭제하는 방식으로 보관 체계 변경, 12-01 KISA·개인정보보호위원회 신고, 12-02 이용기관 안내, 12-03 피해 납부자 전원 개별 문자 통지", PAYSOFT_DS, "2026-12-08"),
        "occurred_date": "2026-11-28",
        "occurred_precision": "day",
        "discovered_date": "2026-11-30",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-01",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": PAYSOFT_DS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 공지(2026-12-01 게시·12-03 최종 수정)의 존재와 내용은 보도를 통해서만 확인했고 공지 원문을 직접 열람하지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-08 08:23 입력·08:27 갱신)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": PAYSOFT_DS,
        "penalties": [],
        "stages": [
            {"key": "intrusion", "label": "침해 발생", "date": "2026-11-28", "date_label": "2026-11-28",
             "detail": "11월 28일~29일 새벽 사이 외부 공격자 접근", "source_url": PAYSOFT_DS},
            {"key": "detected", "label": "유출 확인", "date": "2026-11-30", "date_label": "2026-11-30",
             "detail": "오후 8시 45분경 동의서 이미지 파일 접근 확인", "source_url": PAYSOFT_DS},
            {"key": "disclosed", "label": "공지·신고", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "홈페이지 공지, KISA·개인정보보호위원회 신고", "source_url": PAYSOFT_DS},
            {"key": "notified", "label": "이용기관·피해자 통지", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "이용기관 안내(12-02) 후 피해 납부자 전원 개별 문자 발송", "source_url": PAYSOFT_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 페이소프트 해킹으로 6,694명 개인정보 유출…후원단체·가맹점으로 피해 확산",
             "url": PAYSOFT_DS, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["PaySoft", "페이소프트", "도네이션박스", "Donationbox"],
    },
    {
        "incident_id": "kdb-retirement-hack-2026",
        "org": "한국산업은행",
        "org_en": "Korea Development Bank",
        "region": "domestic",
        "country": "KR",
        "industry": "은행(국책은행)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 은행 홈페이지 '개인신용정보 유출 안내문'(2026-12-07)을 인용한 보안뉴스 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "퇴직연금·뱅킹 사이트 해킹 — 고객 200여명 개인신용정보 13개 항목 유출",
        "summary": "한국산업은행이 2026년 12월 7일 홈페이지 '개인신용정보 유출 안내문'을 통해 12월 3일 오후 1시경 퇴직연금·뱅킹 사이트 해킹으로 고객 개인신용정보가 유출된 사실을 공지했습니다. 유출 항목은 성명·나이·주민등록번호·은행고객번호·휴대전화번호·주소·이메일주소 등 기본 인적사항과 계좌번호·퇴직연금 계약번호·거래명·계약일자·직장주소·직장연락처까지 13개입니다. 금융당국에 보고된 유출 대상은 200여명 규모로 알려졌습니다. 은행은 유출 사실을 인지한 즉시 문제의 IP와 불법접속 경로를 차단하고 관련 시스템 취약점을 해소했다고 밝혔으나, 전체 피해 규모와 최초 침입 시점, 구체적 취약점 유형은 공개하지 않았습니다. 금융권에 따르면 은행은 4일 비정상 외부 접근 정황을 확인하고 조사에 착수했고, 금융감독원은 5일 현장점검에 들어갔습니다.",
        "vector": block("퇴직연금·뱅킹 사이트 불법접속 — 2026-12-03 13:00경 침해, 12-04 비정상 외부 접근 정황 확인", KDB_BN, "2026-12-07"),
        "cause": block("외부 해킹에 의한 비인가 접근. 은행은 구체적 취약점 유형을 공개하지 않았고, 일부 정보에 접근할 수 있는 비정상 경로가 있었던 것으로 파악됐다고만 밝힘", KDB_BN, "2026-12-07"),
        "impact": block("고객 200여명(금융당국 보고 기준) — 주민등록번호·계좌번호·퇴직연금 계약번호·거래명·계약일자·직장주소·직장연락처 등 13개 항목. 전체 피해 규모는 미공개", KDB_BN, "2026-12-07"),
        "remediation": block("유출 인지 즉시 문제 IP·불법접속 경로 차단 및 시스템 취약점 해소, 등록된 휴대전화로 피해 고객 개별 통지 완료, 명의도용 방지 서비스 안내, 금융감독원 12-05 현장점검", KDB_BN, "2026-12-07"),
        "occurred_date": "2026-12-03",
        "occurred_precision": "day",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": KDB_BN,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "은행 공지 원문을 직접 열람하지 못해, 공지를 인용한 보안뉴스 보도로 확인한 언론 보도 단계로 구분했습니다.",
        "source_note": "보안뉴스 보도(2026-12-07 14:06)를 열람했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": KDB_BN,
        "penalties": [],
        "stages": [
            {"key": "intrusion", "label": "침해 발생", "date": "2026-12-03", "date_label": "2026-12-03",
             "detail": "오후 1시경 퇴직연금·뱅킹 사이트 해킹", "source_url": KDB_BN},
            {"key": "detected", "label": "비정상 접근 확인·조사 착수", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "비정상 외부 접근 정황 확인, 유출 가능성 조사", "source_url": KDB_BN},
            {"key": "supervision", "label": "금융감독원 현장점검", "date": "2026-12-05", "date_label": "2026-12-05",
             "detail": "금감원 현장점검 착수", "source_url": KDB_BN},
            {"key": "disclosed", "label": "공지·개별 통지", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "홈페이지 개인신용정보 유출 안내문 게시, 피해 고객 개별 통지 완료", "source_url": KDB_BN},
        ],
        "sources": [
            {"label": "보안뉴스 — 한국산업은행, 퇴직연금·뱅킹 해킹 확인... 고객 정보 13종 유출",
             "url": KDB_BN, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["KDB", "산업은행", "한국산업은행"],
    },
    {
        "incident_id": "lfmall-2026",
        "org": "LF몰",
        "org_en": "LF Mall",
        "region": "domestic",
        "country": "KR",
        "industry": "패션·이커머스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공지(2026-12-07)를 인용한 보안뉴스 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "개인정보 처리 시스템 비인가 접근 — 회원 약 15만 3천명 정보 유출",
        "summary": "온라인 쇼핑몰 LF몰이 2026년 12월 4일 오후 2시경 외부 비인가자가 개인정보 처리 시스템에 접근한 것을 확인하고 12월 7일 공지했습니다. 유출된 항목은 아이디, 암호화된 비밀번호, 이름, 생년월일, 휴대폰 번호, 성별, 이메일 주소이며 약 15만 3,000명의 정보가 유출된 것으로 알려졌습니다. 회사는 비밀번호가 암호화돼 있어 외부인이 바로 이용할 수는 없다고 밝히면서도 고객 계정 보호를 위해 비밀번호 재설정과 다른 서비스의 동일 비밀번호 변경을 권고했습니다. 침해 경로와 구체적 취약점, 유출 규모의 확정치는 공개되지 않았습니다.",
        "vector": block("개인정보 처리 시스템에 외부 비인가자 접근 — 2026-12-04 14:00경", LFMALL_BN, "2026-12-07"),
        "cause": block("외부 비인가 접근. 침해 경로와 구체적 취약점 유형은 회사가 공개하지 않음", LFMALL_BN, "2026-12-07"),
        "impact": block("회원 약 15만 3,000명(보도 기준) — 아이디·암호화된 비밀번호·이름·생년월일·휴대폰번호·성별·이메일 주소. 결제정보 유출 여부는 보도에서 확인되지 않음", LFMALL_BN, "2026-12-07"),
        "remediation": block("비인가 접근 경로 즉시 차단, 개인정보보호위원회·KISA 등 관계 당국 신고, 전담 대응 조직 구성 및 전체 시스템 긴급 점검, 비밀번호 재설정 권고, 피해 구제 창구(개인정보분쟁조정위원회·개인정보침해신고센터·CX팀) 안내", LFMALL_BN, "2026-12-07"),
        "occurred_date": "2026-12-04",
        "occurred_precision": "day",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": LFMALL_BN,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공지 원문을 직접 열람하지 못해 공지를 인용한 보도로 확인한 언론 보도 단계로 구분했습니다.",
        "source_note": "보안뉴스 보도(2026-12-07 17:03)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": LFMALL_BN,
        "penalties": [],
        "stages": [
            {"key": "intrusion", "label": "비인가 접근", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "오후 2시경 개인정보 처리 시스템 비인가 접근", "source_url": LFMALL_BN},
            {"key": "disclosed", "label": "공지·신고", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "홈페이지 공지, 개인정보보호위원회·KISA 신고, 긴급 보안조치", "source_url": LFMALL_BN},
        ],
        "sources": [
            {"label": "보안뉴스 — LF몰, 외부 비인가 접근으로 개인정보 유출",
             "url": LFMALL_BN, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["LF Mall", "LF몰", "엘에프몰"],
    },
    {
        "incident_id": "busan-facility-parking-2026",
        "org": "부산시설공단",
        "org_en": "Busan Facilities Corporation",
        "region": "domestic",
        "country": "KR",
        "industry": "공공시설(공영주차장)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 공단 홈페이지 안내문(2026-12-07)을 인용한 데일리시큐 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "구형 주차정보시스템 악성코드 감염 — 이용객 이름·차량번호·일부 카드번호 유출 가능성",
        "summary": "부산시설공단이 운영하는 공영주차장의 구형 주차정보시스템에서 악성코드에 의한 개인정보 유출 의심 정황이 확인됐다고 2026년 12월 7일 홈페이지 안내문으로 공지했습니다. 정황은 12월 4일경 확인됐으며, 유출 가능 항목은 이름·차량번호·휴대전화번호·일부 신용카드 번호입니다. 공단은 개인정보가 유출된 정보주체를 특정하기 어려운 상황이라며 해당 시스템 이용 고객에게 유출 가능성을 통지했습니다. 사고 인지 즉시 긴급 보안점검과 네트워크 격리를 했고, 원인과 실제 유출 여부, 피해 범위를 조사하고 있습니다. 전체 피해 인원, 데이터 외부 반출 규모, 악성코드 종류와 최초 침투 경로는 공개되지 않았습니다.",
        "vector": block("구형 주차정보시스템 악성코드 감염 — 2026-12-04경 유출 의심 정황 확인", BUSAN_DS, "2026-12-07"),
        "cause": block("구형 주차정보시스템의 악성코드 감염. 최초 침투 경로와 악성코드 종류는 미공개", BUSAN_DS, "2026-12-07"),
        "impact": block("이름·차량번호·휴대전화번호·일부 신용카드 번호의 유출 가능성. 피해 정보주체와 전체 규모는 미확인", BUSAN_DS, "2026-12-07"),
        "remediation": block("긴급 보안점검, 네트워크 격리, 원인·유출 여부 조사, 피해 대상 특정 시 개별 통지 예정, 2차 피해 예방 안내", BUSAN_DS, "2026-12-07"),
        "occurred_date": "2026-12-04",
        "occurred_precision": "day",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BUSAN_DS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "공단 안내문 원문을 직접 열람하지 못해 안내문을 인용한 보도로 확인한 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-07 22:51 입력·22:52 갱신)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BUSAN_DS,
        "penalties": [],
        "stages": [
            {"key": "detected", "label": "유출 의심 정황 확인", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "구형 주차정보시스템 악성코드 감염 정황 확인, 긴급 점검·네트워크 격리", "source_url": BUSAN_DS},
            {"key": "disclosed", "label": "안내문 공개·이용객 통지", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "홈페이지 유출 가능성 안내문 게시, 이용 고객 통지", "source_url": BUSAN_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 부산시설공단 해킹…공영주차장 이용객 차량번호·신용카드 번호 유출 우려",
             "url": BUSAN_DS, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["부산시설공단", "부산 공영주차장"],
    },
    {
        "incident_id": "legoland-korea-accesso-2026",
        "org": "레고랜드 코리아 리조트",
        "org_en": "Legoland Korea Resort",
        "region": "domestic",
        "country": "KR",
        "industry": "테마파크·레저",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 추가 공지(2026-12-07)를 인용한 데일리시큐 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "예약시스템 운영사 침해에 이어 11월 22일 추가 비인가 접근 — 입장권 바코드까지 노출",
        "summary": "레고랜드 코리아 리조트가 2026년 12월 7일 홈페이지에 개인정보 유출 관련 추가 공지를 게시했습니다. 입장객 예약 시스템 운영사 액세소(Accesso)는 12월 3일, 11월 22일 외부의 비인가 접근으로 일부 고객정보가 노출됐다는 사실을 회사에 통보했습니다. 영향 항목은 고객 성명, 국가·행정구역·도시 등 주소 관련 정보, 입장권 바코드 번호이며 이메일·전화번호는 일부가 가려진 상태로 조회 가능했습니다. 앞서 회사는 11월 14일 액세소의 보안 침해 통보를 받고 11월 16일 공지했으며, 당시 연간이용권 고객의 성명·암호화된 생년월일·주소·이메일·전화번호·연간이용권 바코드 등 6개 항목이 조회된 것으로 파악됐습니다. 액세소가 취약 엔드포인트 제거와 공격 소스 차단을 마쳤다고 했음에도 8일 뒤 추가 접근이 확인됐습니다. 회사는 결제정보 노출 증거는 발견되지 않았다고 밝혔고, 전체 피해 고객 수와 노출 입장권 규모는 공개되지 않았습니다.",
        "vector": block("입장객 예약 시스템 운영사(액세소)를 통한 외부 비인가 접근 — 11-14 최초 통보, 11-22 추가 접근", LEGO_DS, "2026-12-07"),
        "cause": block("예약 시스템 운영사 액세소의 취약 엔드포인트를 통한 외부 접근. 최초 차단 조치 이후에도 추가 접근이 발생한 원인은 조사 중", LEGO_DS, "2026-12-07"),
        "impact": block("성명·주소 관련 정보·입장권 바코드 번호 노출(이메일·전화 일부 마스킹), 일부 바코드는 유효기간 경과 가능성. 연간이용권 고객 6개 항목은 11월 사고분. 전체 피해 고객 수·노출 입장권 규모·결제정보 노출 여부는 미확인", LEGO_DS, "2026-12-07"),
        "remediation": block("취약 엔드포인트 제거·공격 소스 주소 차단·보안 규칙 강화(11월), 관계기관 신고, 12-06 피해 정황 고객 개별 이메일 발송, 바코드 상태 확인·무단 사용 대비 고객 보호 조치 검토", LEGO_DS, "2026-12-07"),
        "occurred_date": "2026-11-14",
        "occurred_precision": "day",
        "discovered_date": "2026-11-14",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-16",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": LEGO_DS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 공지 원문을 직접 열람하지 못해 공지를 인용한 보도로 확인한 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-07 23:02 입력·23:03 갱신)를 열람했습니다. 11월 최초 사고와 12월 추가 접근을 한 건으로 묶어 기록했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": LEGO_DS,
        "penalties": [],
        "stages": [
            {"key": "intrusion", "label": "최초 침해 통보", "date": "2026-11-14", "date_label": "2026-11-14",
             "detail": "운영사 액세소 침해 사실 통보, 연간이용권 고객 6개 항목 조회", "source_url": LEGO_DS},
            {"key": "disclosed", "label": "최초 공지", "date": "2026-11-16", "date_label": "2026-11-16",
             "detail": "홈페이지 공지, 취약 엔드포인트 제거·공격 소스 차단", "source_url": LEGO_DS},
            {"key": "reintrusion", "label": "추가 비인가 접근", "date": "2026-11-22", "date_label": "2026-11-22",
             "detail": "티켓팅 시스템을 통한 추가 접근, 입장권 바코드 노출", "source_url": LEGO_DS},
            {"key": "notified", "label": "피해 고객 통지", "date": "2026-12-06", "date_label": "2026-12-06",
             "detail": "피해 정황 고객 개별 이메일 발송", "source_url": LEGO_DS},
            {"key": "disclosed_again", "label": "추가 공지", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "홈페이지 추가 공지 게시", "source_url": LEGO_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 레고랜드 코리아, 추가 해킹 피해 확인…입장권 바코드 노출에 무단 사용 우려",
             "url": LEGO_DS, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["Legoland Korea", "레고랜드", "액세소", "Accesso"],
    },
    {
        "incident_id": "dhl-korea-2026",
        "org": "DHL코리아",
        "org_en": "DHL Korea",
        "region": "domestic",
        "country": "KR",
        "industry": "물류·택배",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 개인정보보호위원회 신고 사실을 전한 데일리시큐 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "만족도 조사 위탁업체·교육관리 시스템 연이어 침해 — 임직원 최소 1,031명 정보 유출",
        "summary": "DHL코리아가 두 차례 해킹 피해를 입어 임직원 개인정보가 유출된 것으로 파악됐습니다. 첫 번째 침해는 2026년 8월 29일부터 10월 8일 사이 임직원 만족도 조사를 담당하는 외부 위탁업체에서 발생했고, 두 번째는 11월 6일과 9~10일 임직원 교육관리 시스템인 CIS 포털이 침해되면서 임직원 1,031명의 정보가 유출됐습니다. 유출 항목은 성명, 사번, 사용자 아이디, 업무용 이메일, 직급, 소속 조직 및 근무지입니다. 회사는 11월 7일과 25일 개인정보보호위원회에 신고한 것으로 파악됐습니다. 첫 번째 사고의 피해 규모는 보도에서 확인되지 않았습니다.",
        "vector": block("외부 위탁 만족도 조사 업체(8-29~10-08)와 임직원 교육관리 시스템 CIS 포털(11-06·11-09~10) 침해", DHL_DS, "2026-12-07"),
        "cause": block("외부 위탁업체와 업무지원 시스템의 침해. 구체적 취약점·침투 경로는 미공개", DHL_DS, "2026-12-07"),
        "impact": block("임직원 1,031명(2차 CIS 포털 사고) — 성명·사번·아이디·업무용 이메일·직급·소속 조직·근무지. 1차 위탁업체 사고 규모는 미확인", DHL_DS, "2026-12-07"),
        "remediation": block("개인정보보호위원회 신고(11-07·11-25). 재발방지·피해자 통지 내역은 보도에서 확인되지 않음", DHL_DS, "2026-12-07"),
        "occurred_date": "2026-08-29",
        "occurred_precision": "day",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DHL_DS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공지·신고 원문을 열람하지 못하고 보도로만 확인해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-07 23:29 입력·23:30 갱신)를 열람했습니다. 두 차례 침해를 같은 항목에 묶어 기록했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DHL_DS,
        "penalties": [],
        "stages": [
            {"key": "first", "label": "1차 위탁업체 침해", "date": "2026-08-29", "date_label": "2026-08-29",
             "detail": "임직원 만족도 조사 위탁업체 침해(10-08까지)", "source_url": DHL_DS},
            {"key": "second", "label": "2차 시스템 침해", "date": "2026-11-06", "date_label": "2026-11-06",
             "detail": "CIS 포털 침해(11-06·11-09~10), 임직원 1,031명 유출", "source_url": DHL_DS},
            {"key": "reported", "label": "개인정보위 신고", "date": "2026-11-25", "date_label": "2026-11-25",
             "detail": "1차 11-07·2차 11-25 개인정보보호위원회 신고", "source_url": DHL_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — DHL코리아, 두 차례 해킹 피해…임직원 최소 1,031명 개인정보 유출",
             "url": DHL_DS, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["DHL Korea", "DHL코리아", "CIS 포털"],
    },
    {
        "incident_id": "lg-cns-vdi-2026",
        "org": "LG CNS",
        "org_en": "LG CNS Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "IT서비스·클라우드",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 설명(2026-12-07)을 인용한 보안뉴스 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "일부 LG 계열사 VDI 환경 침해 의심 정황 — 클라우드 PC 접속 일시 중단",
        "summary": "LG CNS가 2026년 12월 7일 자사가 운영하는 일부 LG 계열사 가상 데스크톱 인프라(VDI) 환경에서 사이버 침해 의심 정황이 확인됐다고 밝혔습니다. 회사는 추가 피해를 막기 위한 예방적 조치로 해당 시스템을 즉시 차단하고 계열사 임직원의 클라우드 PC 접속을 일시 중단했습니다. 침해 정황 인지 즉시 KISA 등 관계기관에 신고하고 비상대응체계를 가동해 원인과 영향 범위를 파악 중이며, 개인정보 및 고객 정보 유출은 확인되지 않았다고 밝혔습니다. 같은 날 LG에너지솔루션에서 사이버 공격이 발생한 만큼 연계성 여부도 주목되지만 회사는 '확인 중'이라며 공개하지 않았습니다. 침해 경로와 영향 범위는 아직 확인되지 않았습니다.",
        "vector": block("일부 LG 계열사 VDI(가상 데스크톱) 환경 침해 의심 정황 — 2026-12-07 확인, 예방적 차단", LGCNS_BN, "2026-12-07"),
        "cause": block("침해 의심 정황만 확인된 단계로 침해 경로·취약점은 미확인. LG에너지솔루션 사고와 연계성도 확인 중", LGCNS_BN, "2026-12-07"),
        "impact": block("VDI·클라우드 PC 접속 일시 중단으로 계열사 업무 차질. 개인정보·고객 정보 유출은 확인되지 않음. 침해 범위는 미확인", LGCNS_BN, "2026-12-07"),
        "remediation": block("해당 시스템 즉시 차단, KISA 등 관계기관 신고, 비상대응체계 가동, 원인·영향 범위 조사, 일부 계열사 시스템 복구·운영 재개", LGCNS_BN, "2026-12-07"),
        "occurred_date": "2026-12-07",
        "occurred_precision": "day",
        "discovered_date": "2026-12-07",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": LGCNS_BN,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 보도에 전한 설명만 확인했고 회사 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "보안뉴스 보도(2026-12-07 13:38)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": LGCNS_BN,
        "penalties": [],
        "stages": [
            {"key": "detected", "label": "침해 의심 정황 확인", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "일부 LG 계열사 VDI 환경 침해 의심 정황, 시스템 차단·접속 중단", "source_url": LGCNS_BN},
            {"key": "reported", "label": "관계기관 신고", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "KISA 등 신고, 비상대응체계 가동", "source_url": LGCNS_BN},
        ],
        "sources": [
            {"label": "보안뉴스 — LG CNS, VDI 환경 해킹 정황... 어떤 업무에 VDI 썼는지 관건",
             "url": LGCNS_BN, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["LG CNS", "엘지씨엔에스", "VDI"],
    },
    {
        "incident_id": "lg-energy-solution-2026",
        "org": "LG에너지솔루션",
        "org_en": "LG Energy Solution",
        "region": "domestic",
        "country": "KR",
        "industry": "이차전지 제조",
        "incident_category": "breach",
        "case_number": "20261207800244",
        "case_number_note": "DART 전자공시 접수번호(20261207800244, 생산중단 공시)입니다.",
        "vector_type": "system",
        "headline": "사이버 공격 탐지로 전 생산기지 네트워크 선제 차단 — 오창 1·2공장 기준 매출 32.4% 영향",
        "summary": "LG에너지솔루션이 2026년 12월 6일 새벽 외부로부터의 사이버 공격을 확인한 뒤 추가 피해 확산을 막기 위해 선제적으로 네트워크 시스템을 차단하면서 국내외 전 생산시설의 생산활동이 중단됐습니다. 12월 7일 DART 전자공시(생산중단)에 따르면 생산중단 분야 매출액은 7조 6,615억 원으로 최근 매출액(23조 6,717억 원) 대비 32.4%이며, 이는 오창 1·2공장 생산·판매분을 포함한 2025년 국내 법인 기준으로 글로벌 전체 생산사업장 매출액을 뜻하지 않습니다. 생산중단일자는 12월 6일이고 생산재개 시점은 공시일 현재 정해지지 않았습니다. 회사는 사이버 침해 대응 솔루션 확보와 시스템 전반 적용을 완료하고 생산시설별 안전성 점검을 거쳐 순차 재개를 준비한다고 밝혔습니다. 데이터 암호화·유출 여부, 침해 시스템, 최초 침투 경로는 확인되지 않았고, 랜섬웨어 조직의 피해 주장도 없었습니다. KISA 신고 사실이 보도됐습니다.",
        "vector": block("2026-12-06 새벽 외부 사이버 공격 확인 후 선제적 네트워크 시스템 차단 — 전 글로벌 생산시설 생산 중단", LGE_DART, "2026-12-07"),
        "cause": block("외부 사이버 공격. 침해 시스템·최초 침투 경로·데이터 암호화 여부는 미확인", LGE_BC, "2026-12-07"),
        "impact": block("국내외 전 생산시설 생산활동 중단(12-06). 생산중단 분야 매출액 7조 6,615억 원·최근 매출액 대비 32.4%(국내 법인 기준). 12-07 22:00 기준 15개 생산기지 중 10개 시스템 복구·생산 재개. 고객·회사 데이터 유출 여부 미확인", LGE_DART, "2026-12-07"),
        "remediation": block("추가 확산 방지를 위한 선제적 네트워크 차단, 사이버 침해 대응 솔루션 확보·전 시스템 적용, 전 시스템 보안 검증 후 법인별 순차 생산 재개, 24시간 비상대응, KISA 신고·관계기관 협조", LGE_DART, "2026-12-07"),
        "occurred_date": "2026-12-06",
        "occurred_precision": "day",
        "discovered_date": "2026-12-06",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": LGE_DART,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "DART 전자공시 '생산중단' 원문(2026-12-07 접수)을 직접 열람해 공식 근거로 구분했습니다. 복구 현황은 회사가 BleepingComputer에 전한 성명을 인용했습니다.",
        "source_note": "DART 공시(rcpNo=20261207800244)와 BleepingComputer 보도(2026-12-07 15:30)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": LGE_DART,
        "penalties": [],
        "stages": [
            {"key": "intrusion", "label": "사이버 공격 확인·생산 중단", "date": "2026-12-06", "date_label": "2026-12-06",
             "detail": "새벽 외부 사이버 공격 확인, 선제적 네트워크 차단으로 전 생산시설 생산 중단", "source_url": LGE_DART},
            {"key": "disclosed", "label": "DART 생산중단 공시", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "생산중단 공시 접수, 생산재개 시점 미정", "source_url": LGE_DART},
            {"key": "recovery", "label": "일부 생산기지 재개", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "22:00 기준 15개 생산기지 중 10개 시스템 복구·생산 재개, 나머지는 안전성 점검 후 순차 재개", "source_url": LGE_BC},
        ],
        "sources": [
            {"label": "DART 전자공시 — LG에너지솔루션 생산중단 (접수번호 20261207800244)",
             "url": LGE_DART, "date": "2026-12-07", "kind": "공식"},
            {"label": "BleepingComputer — LG Energy Solution cyberattack disrupts global production",
             "url": LGE_BC, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["LG Energy Solution", "LG엔솔", "엘지에너지솔루션"],
    },
    {
        "incident_id": "hashicorp-github-2026",
        "org": "HashiCorp(IBM)",
        "org_en": "HashiCorp, an IBM company",
        "region": "overseas",
        "country": "US",
        "industry": "클라우드 인프라·보안 소프트웨어",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 보안업체 Aikido 보고서와 BleepingComputer 보도로 확인했고 회사 공식 발표는 없습니다.",
        "vector_type": "credential",
        "headline": "봇 계정 2개 탈취로 12개 저장소에 악성 워크플로 주입 — 릴리스 서명 키·클라우드 토큰 유출",
        "summary": "HashiCorp의 GitHub 봇 계정 2개(hc-github-team-secure-vault-core, hashibot-web)가 탈취돼 2026년 12월 5일 12개 저장소에 CI/CD 비밀과 클라우드 자격증명을 빼내는 GitHub Actions 워크플로와 Go 테스트가 푸시된 것으로 보안업체 Aikido가 12월 7일 보고했습니다. 최소 6개 저장소(HashiCorp Vault, Packer, Terraform AWS·Google·Azure 프로바이더, 개발자 포털)에서 자격증명이 유출됐고, 공격자는 운영·스테이징 릴리스 키, 서명 서비스 자격증명, Artifactory 토큰, Terraform Registry 동기화 토큰, 다수의 GitHub 토큰, Vercel API 토큰을 탈취한 것으로 분석됐습니다. 공격자는 임시 브랜치와 풀 리퀘스트로 테스트 작업에서 악성 코드를 실행시킨 뒤 브랜치를 삭제하고 PR을 닫았으며, 공개 작업 로그에 비밀을 Base64·16진수로 인코딩해 내보내 GitHub의 비밀 마스킹을 우회했습니다. Aikido는 기본 브랜치·릴리스 브랜치·공개 릴리스·운영 개발자 웹사이트로 악성 코드가 배포된 증거는 찾지 못했다고 밝혔습니다. 릴리스 서명 자격증명이 유출된 만큼 앞으로의 정상 서명 릴리스도 자동으로 신뢰해서는 안 된다고 권고했습니다. HashiCorp와 IBM은 이 시각 공개 입장을 내지 않았습니다.",
        "vector": block("HashiCorp GitHub 봇 계정 2개 탈취 후 12개 저장소에 자격증명 탈취 GitHub Actions 워크플로·Go 테스트 푸시 — 2026-12-05", HASHI_BC, "2026-12-07"),
        "cause": block("GitHub 봇 계정 2개(hc-github-team-secure-vault-core, hashibot-web) 탈취. 최초 계정 침해 경로는 미확인", HASHI_BC, "2026-12-07"),
        "impact": block("최소 6개 저장소 자격증명 유출(Vault·Packer·Terraform AWS/Google/Azure 프로바이더·개발자 포털) — 릴리스·서명 키, Artifactory 토큰, Terraform Registry 동기화 토큰, GitHub 토큰, Vercel API 토큰. 공식 릴리스·기본 브랜치 악성 코드 배포 증거는 현재까지 없음", HASHI_BC, "2026-12-07"),
        "remediation": block("Aikido 권고 — 기존 버전 고정(pin), 자동 업그레이드 중단, Terraform lock 파일 보존, HashiCorp가 노출 자격증명 교체·사고 완료를 확인할 때까지 신규 릴리스 설치 회피. 회사 공식 조치 발표는 없음", HASHI_AIKIDO, "2026-12-07"),
        "occurred_date": "2026-12-05",
        "occurred_precision": "day",
        "discovered_date": "2026-12-05",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": HASHI_BC,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "피해 기업(HashiCorp·IBM) 공식 발표가 없어 보안업체 Aikido 보고서와 이를 인용한 BleepingComputer 보도만으로 확인한 언론 보도 단계입니다.",
        "source_note": "BleepingComputer 보도(2026-12-07 13:25)와 Aikido 보고서(2026-12-07)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": HASHI_BC,
        "penalties": [],
        "stages": [
            {"key": "intrusion", "label": "봇 계정 탈취·악성 워크플로 푸시", "date": "2026-12-05", "date_label": "2026-12-05",
             "detail": "봇 계정 2개로 12개 저장소에 자격증명 탈취 워크플로·테스트 푸시, 임시 브랜치·PR로 실행 후 삭제", "source_url": HASHI_BC},
            {"key": "research", "label": "외부 연구 보고서 공개", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "Aikido, 최소 6개 저장소 자격증명 유출 분석 발표", "source_url": HASHI_AIKIDO},
            {"key": "no_statement", "label": "회사 입장 없음", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "HashiCorp·IBM 공개 입장 미발표, BleepingComputer 문의 답변 없음", "source_url": HASHI_BC},
        ],
        "sources": [
            {"label": "BleepingComputer — HashiCorp GitHub breach exposes keys used to publish software",
             "url": HASHI_BC, "date": "2026-12-07", "kind": "언론"},
            {"label": "Aikido — Stolen HashiCorp release keys: users at risk",
             "url": HASHI_AIKIDO, "date": "2026-12-07", "kind": "언론"},
        ],
        "aliases": ["HashiCorp", "해시코프", "IBM", "Terraform", "Vault"],
    },
    {
        "incident_id": "agco-ptx-2026",
        "org": "AGCO(PTx 사업)",
        "org_en": "AGCO Corporation",
        "region": "overseas",
        "country": "US",
        "industry": "농기계·정밀농업 기술",
        "incident_category": "breach",
        "case_number": "0001104659-26-135257",
        "case_number_note": "SEC EDGAR 8-K 접수번호(0001104659-26-135257)입니다.",
        "vector_type": "system",
        "headline": "PTx 사업·제조 시스템 무단 접근 — 주문 이행 차질로 4분기 실적 중대 영향 가능",
        "summary": "AGCO가 2026년 12월 7일 SEC에 제출한 8-K(Item 1.05 중대 사이버 사고)에서 11월 15일 제3자가 자사의 정밀농업 기술 사업 PTx의 일부 업무·제조 시스템에 무단 접근한 사실을 탐지했다고 공시했습니다. 회사는 사고대응·업무연속성 절차를 가동해 외부 자문과 함께 조사 중이며 수사기관과 보험사에 통보했습니다. 일부 PTx 시설 운영이 일시 중단되고 일부 주문 이행이 차질을 빚었으며, 회사는 이 사고가 2026년 4분기와 연간 실적에 중대한 영향을 미칠 가능성이 있다고 판단했습니다. 시장에 유통 중인 PTx 제품의 품질·안전에는 영향이 없다고 보고, 위협을 PTx 내로 격리했으며 AGCO 전사 환경으로 확산된 증거는 확인되지 않았다고 밝혔습니다. 사고의 전체 범위·성격·영향은 아직 확인되지 않았습니다.",
        "vector": block("제3자가 PTx의 업무·제조 시스템에 무단 접근 — 2026-11-15 탐지", AGCO_8K, "2026-12-07"),
        "cause": block("외부 제3자의 무단 접근. 침투 경로·취약점은 조사 중으로 미확인", AGCO_8K, "2026-12-07"),
        "impact": block("일부 PTx 시설 운영 일시 중단, 일부 PTx 주문 이행 차질, 2026년 4분기·연간 실적에 중대한 영향 가능성. 제품 품질·안전 영향 증거 없음, AGCO 전사 환경 확산 증거 미확인", AGCO_8K, "2026-12-07"),
        "remediation": block("사고대응·업무연속성 절차 가동, 외부 자문과 조사, 수사기관·보험사 통보, PTx 내 위협 격리, 운영 재개·잔여 백로그 축소 추진", AGCO_8K, "2026-12-07"),
        "occurred_date": "2026-11-15",
        "occurred_precision": "day",
        "discovered_date": "2026-11-15",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-07",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": AGCO_8K,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "evidence_note": "SEC EDGAR 8-K 원문(2026-12-07 제출)을 직접 열람해 공식 근거로 구분했습니다.",
        "source_note": "SEC EDGAR 8-K(agco-20261206x8k.htm)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": AGCO_8K,
        "penalties": [],
        "stages": [
            {"key": "intrusion", "label": "무단 접근 탐지", "date": "2026-11-15", "date_label": "2026-11-15",
             "detail": "PTx 업무·제조 시스템 무단 접근 탐지, 사고대응 가동", "source_url": AGCO_8K},
            {"key": "disclosed", "label": "8-K 공시", "date": "2026-12-07", "date_label": "2026-12-07",
             "detail": "Item 1.05 중대 사이버 사고 공시, 실적 영향 가능성 밝힘", "source_url": AGCO_8K},
        ],
        "sources": [
            {"label": "SEC EDGAR 8-K — AGCO Corporation, Item 1.05 Material Cybersecurity Incidents",
             "url": AGCO_8K, "date": "2026-12-07", "kind": "공식"},
        ],
        "aliases": ["AGCO", "PTx", "정밀농업"],
    },
    {
        "incident_id": "109cinemas-2026",
        "org": "109시네마즈(도큐레크리에이션)",
        "org_en": "109 Cinemas (Tokyu Recreation)",
        "region": "overseas",
        "country": "JP",
        "industry": "영화관·레저",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 운영사 2차 조사 결과 발표(2026-12-05)를 인용한 데일리시큐 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "공식 웹사이트 침해 조사 중 포인트 회원 기록 약 170만 건 추가 유출 가능성 — 전 극장 휴관 연장",
        "summary": "일본 영화관 체인 109시네마즈 운영사 도큐레크리에이션이 공식 웹사이트 침해 사고를 조사하던 중 시네마포인트 회원 기록 약 170만 건이 외부로 유출됐을 가능성이 높다고 2026년 12월 5일 2차 조사 결과로 밝혔습니다. 12월 1일 새벽 공식 웹사이트에서 제3자의 무단 접근을 탐지해 티켓 판매 페이지를 비롯한 모든 웹서비스를 중단했고, 조사 과정에서 회원 정보가 추가로 확인됐습니다. 유출 가능 항목은 회원번호, 로그인 ID, 이름, 생년월일, 성별, 주소, 전화번호, 이메일, 비밀번호이며 신용카드 등 결제정보는 포함되지 않았다고 밝혔습니다. 약 170만 건은 이번에 추가로 파악한 규모로 12월 2일 최초 공지 건수는 포함하지 않습니다. 온라인 예매 중단으로 오프라인 영업 차질이 이어져 전 극장 휴관을 12월 9일까지 연장했고, 10일 이후 상영분 티켓 판매도 보류했습니다.",
        "vector": block("공식 웹사이트 제3자 무단 접근 — 2026-12-01 새벽 탐지, 전 웹서비스 중단", CINEMA_DS, "2026-12-08"),
        "cause": block("공식 웹사이트 무단 접근. 침입 원인은 외부 전문기관과 조사 중", CINEMA_DS, "2026-12-08"),
        "impact": block("시네마포인트 회원 기록 약 170만 건(추가 파악분) — 회원번호·로그인ID·이름·생년월일·성별·주소·전화번호·이메일·비밀번호. 결제정보 미포함. 12-02 최초 공지 건수 별도", CINEMA_DS, "2026-12-08"),
        "remediation": block("전 웹서비스·티켓 판매 중단, 외부 전문기관과 원인 조사, 일본 개인정보보호위원회·경찰 등 보고·상담, 전 극장 휴관 12-09까지 연장, 비밀번호 변경 권고", CINEMA_DS, "2026-12-08"),
        "occurred_date": "2026-12-01",
        "occurred_precision": "day",
        "discovered_date": "2026-12-01",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-02",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": CINEMA_DS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "운영사 공지 원문을 직접 열람하지 못해 2차 조사 결과를 인용한 보도로 확인한 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-08 00:33)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": CINEMA_DS,
        "penalties": [],
        "stages": [
            {"key": "detected", "label": "무단 접근 탐지·웹서비스 중단", "date": "2026-12-01", "date_label": "2026-12-01",
             "detail": "새벽 웹사이트 무단 접근 탐지, 티켓 판매 등 전 웹서비스 중단", "source_url": CINEMA_DS},
            {"key": "disclosed", "label": "최초 공지", "date": "2026-12-02", "date_label": "2026-12-02",
             "detail": "최초 유출 건수 공지", "source_url": CINEMA_DS},
            {"key": "second_report", "label": "2차 조사 결과·휴관 연장", "date": "2026-12-05", "date_label": "2026-12-05",
             "detail": "회원 기록 약 170만 건 추가 유출 가능성 발표, 전 극장 휴관 12-09까지 연장", "source_url": CINEMA_DS},
        ],
        "sources": [
            {"label": "데일리시큐 — 일본 109시네마즈, 회원 기록 170만 건 추가 유출 우려…전 극장 휴관 연장",
             "url": CINEMA_DS, "date": "2026-12-08", "kind": "언론"},
        ],
        "aliases": ["109 Cinemas", "109시네마즈", "도큐레크리에이션", "Tokyu Recreation"],
    },
]


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    ids = {i["incident_id"] for i in incidents}
    added = 0
    for inc in NEW:
        if inc["incident_id"] in ids:
            continue
        incidents.append(inc)
        added += 1

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = "2026-12-08"
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-08까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지·거래소 공시)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
