#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-13 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-13 08:20 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(기업 공지 인용 보도·연구기관 보고서)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 5건
- 풀무원(샵풀무원): 외부 공격자 시스템 불법 접근으로 고객 약 57만 명 정보 유출, 공동현관 비밀번호 약 5,800건 포함
- 행복ICT(세종로컬푸드 위탁 운영): 농가 대표자 정보·정산계좌 유출 실제 확인, 12-11 추가 공지로 공식화
- 기아(기아샵): NHN클라우드 침해 여파로 회원 약 90만 명 차량 식별·구매 정보 유출
- 힐링페이퍼(강남언니): 7월 상담 API 비정상 접근으로 국내외 172만 명 정보 유출, 9월 사고 조사 중 추가 확인
- Fenris Creations(EVE Online): 로그인 서비스 내부 자격증명 탈취로 플레이어 실명·캐릭터 연결 정보 노출

기존 항목 보강(후속 단계)
- 극동대학교: 12-10 18:00부터 보안 점검 과정에서 교내 인터넷·정보시스템 접속 장애
- HashiCorp: 12-11 HCP Terraform 무단 접근으로 일부 고객 영향 확인, 서비스 복구일 미정
- GitHub: 12-10 최종 조사 결과 초기 추산 약 3,800개 → 약 4,300개로 500개 증가

규칙대로 제외한 것
- Chaos 랜섬웨어 사이트 압수·4명 체포 — 수사·단속 결과로 침해사고·규제 처분이 아님
- 美 의원의 "FBI 해킹으로 판사·백악관 직원 신원조사 자료 유출" 주장 — 의회 질의 단계, 원문 근거 미확인
- 김수키 애니데스크 악용, NemesIIS·IIS2Bleed, Vite 제로데이, 크롬 확장 악성코드 — 취약점·공격 수법 분석
- 전자금융·온투업체 47건·60억 원, 개인정보 유출 신고 1,019건, 알뜰폰 모의해킹 — 집계·정책 기사
- 태국 인민당 대표 아이폰 파라곤 스파이웨어 감염(Citizen Lab 보고서·THN) — 연구기관 보고서 단독 근거라
  이 아카이브의 공식/언론 근거 구분에 맞지 않아 제외
- 지니언스 점유율, ESG 보고서 동향 — 제품·시장 기사
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

DS_PULMUONE = "https://www.dailysecu.com/news/articleView.html?idxno=210207"
BN_PULMUONE = "https://www.boannews.com/news/articleView.html?idxno=147962"
DS_HBICT = "https://www.dailysecu.com/news/articleView.html?idxno=210203"
BN_KIA = "https://www.boannews.com/news/articleView.html?idxno=147960"
BN_GNU = "https://www.boannews.com/news/articleView.html?idxno=147957"
BC_EVE = "https://www.bleepingcomputer.com/news/security/eve-online-data-breach-exposes-players-real-world-identities/"
DS_KEU = "https://www.dailysecu.com/news/articleView.html?idxno=210205"
THN_HASHI = "https://thehackernews.com/2026/12/hashicorp-confirms-hcp-terraform-breach.html"
DS_GH = "https://www.dailysecu.com/news/articleView.html?idxno=210209"

TODAY = "2026-12-13"


def blk(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


NEW = [
    {
        "incident_id": "pulmuone-2026",
        "org": "풀무원 주식회사(샵풀무원)",
        "org_en": "Pulmuone Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "식품·이커머스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 회사가 2026-12-12 홈페이지 공지사항과 문자로 게시한 유출 사실 안내문을 인용한 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "샵풀무원 외부 침해로 고객 약 57만 명 정보 유출 — 공동현관 비밀번호 약 5,800건 포함",
        "summary": (
            "풀무원은 2026년 12월 9일 오후 8시 32분경 외부 공격자의 불법적인 시스템 접근에 따른 개인정보 무단 조회·유출 "
            "사실을 확인하고, 12월 12일 이우봉 대표이사 명의 사과문과 개인정보 유출 사실 안내문을 홈페이지에 게시했습니다. "
            "유출 규모는 약 57만 명으로 일반 회원 약 16만 2,000명, 선물하기 서비스 관련 고객 약 1만 4,000명, 휴면 회원 약 "
            "39만 3,000명이며 휴면 회원이 약 69%를 차지합니다. 유출 가능 항목은 아이디·암호화된 비밀번호·이름·전화번호·"
            "이메일·생년월일·성별·주소·공동현관 비밀번호 9개이며, 공동현관 비밀번호는 약 5,800건으로 파악됐습니다. 회사는 "
            "침입 경로 차단·증거 보전·시스템 보안 개선·신규 서버 구성 등 긴급 조치를 하고 개인정보보호위원회와 KISA에 "
            "신고했으나, 최초 침투 경로와 구체적 공격 수법, 비밀번호 암호화 방식은 공개하지 않았습니다."
        ),
        "vector": blk("외부 공격자의 시스템 불법 접근 — 2026-12-09 20:32경 무단 조회·유출 확인, 침투 경로 미공개",
                      DS_PULMUONE, "2026-12-13"),
        "cause": blk("최초 침투 경로·공격 수법 미공개. 침입 경로 차단과 증거 보전, 시스템 접근권한·보안체계 점검 중",
                     BN_PULMUONE, "2026-12-12"),
        "impact": blk("약 57만 명(일반 회원 16만 2,000·선물하기 1만 4,000·휴면 39만 3,000). 아이디·암호화 비밀번호·"
                      "이름·전화번호·이메일·생년월일·성별·주소·공동현관 비밀번호(약 5,800건)", DS_PULMUONE, "2026-12-13"),
        "remediation": blk("침입 경로 차단·증거 보전·시스템 보안 개선·신규 서버 구성, 개인정보보호위원회·KISA 신고, "
                           "공동현관 비밀번호 변경과 비밀번호 재사용 사이트 변경 권고", DS_PULMUONE, "2026-12-13"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-09",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-12",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_PULMUONE,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공지(대표이사 명의 사과문·유출 사실 안내문, 2026-12-12)를 인용한 데일리시큐·보안뉴스 "
                         "보도를 열람해 확인했습니다. 규제기관 처분 문서는 아직 없습니다.",
        "source_note": "데일리시큐(2026-12-13 02:52)와 보안뉴스(2026-12-12 15:41) 보도를 열람했습니다. 두 보도의 "
                       "유출 규모·항목·인지 시각이 일치합니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_PULMUONE,
        "penalties": [],
        "stages": [
            stage("detected", "외부 침해로 개인정보 무단 조회·유출 확인", "2026-12-09",
                  "오후 8시 32분경 외부 공격자의 시스템 불법 접근에 따른 개인정보 무단 조회·유출 확인, 침입 경로 차단·증거 보전 착수",
                  DS_PULMUONE),
            stage("notified", "대표이사 명의 사과문·유출 안내문 게시·관계기관 신고", "2026-12-12",
                  "이우봉 대표이사 명의 사과문과 유출 사실 안내문 게시, 개인정보보호위원회·KISA 신고, 공동현관 비밀번호 변경 권고",
                  BN_PULMUONE),
            stage("reported", "유출 규모·항목 언론 보도", "2026-12-13",
                  "약 57만 명·9개 항목·공동현관 비밀번호 약 5,800건 보도, 신규 서버 구성 등 긴급 조치 확인", DS_PULMUONE),
        ],
        "sources": [
            src("데일리시큐 — 풀무원 해킹, 57만 명 개인정보 유출…공동현관 비밀번호도 5,800건", DS_PULMUONE, "2026-12-13", "언론"),
            src("보안뉴스 — 풀무원, 고객 개인정보 유출... '공동현관 비밀번호'도", BN_PULMUONE, "2026-12-12", "언론"),
        ],
        "aliases": ["풀무원", "샵풀무원", "Pulmuone", "공동현관 비밀번호"],
    },
    {
        "incident_id": "haengbok-ict-localfood-2026",
        "org": "재단법인 행복ICT(세종로컬푸드 회원·생산자 관리시스템 위탁 운영)",
        "org_en": "Haengbok ICT Foundation",
        "region": "domestic",
        "country": "KR",
        "industry": "농산물 유통·IT 위탁운영",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 세종로컬푸드·행복ICT 공동 명의 홈페이지 공지(2026-12-07, 2026-12-11)를 확인한 보도로 확인했습니다.",
        "vector_type": "system",
        "headline": "세종로컬푸드 위탁 운영사 행복ICT 침해 — 농가 개인정보·정산계좌 유출 확인",
        "summary": (
            "세종로컬푸드의 회원·생산자 관리시스템을 위탁 운영하는 재단법인 행복ICT가 외부 침해를 받아 생산 농가의 "
            "개인정보와 판매대금 정산계좌 정보가 실제 유출된 것으로 확인됐습니다. 행복ICT는 외부 보안관제기관의 통보를 받고 "
            "시스템을 점검하는 과정에서 비인가 접근 사실을 파악했고, 2026년 12월 4일 발생한 유출 정황을 자체 분석해 12월 8일 "
            "오후 9시 실제 유출을 확인했습니다. 세종로컬푸드는 12월 7일 유출 가능성을 먼저 공지했고, 12월 11일 오후 4시경 "
            "행복ICT와 공동 명의의 추가 공지를 통해 생산자 정보 유출을 공식화했습니다. 유출 정보는 농가 대표자·담당자 이름, "
            "생년월일, 전화번호, 주소, 정산계좌 정보(은행명·계좌번호·예금주), 사업자번호입니다. 피해 농가 수와 전체 유출 건수, "
            "구체적 공격 경로는 공개되지 않았고, 일반 소비자 회원·시스템 관리자 정보의 유출 여부도 추가 확인이 필요합니다."
        ),
        "vector": blk("외부 보안관제기관 통보 후 점검에서 비인가 접근 확인 — 공격 경로·유출 건수 미공개", DS_HBICT, "2026-12-13"),
        "cause": blk("구체적 공격 경로 미공개. 긴급 차단과 보안 점검 진행 중", DS_HBICT, "2026-12-13"),
        "impact": blk("농가 대표자·담당자 이름·생년월일·전화번호·주소·사업자번호와 정산계좌 정보(은행명·계좌번호·예금주). "
                      "피해 농가 수·전체 건수 미공개", DS_HBICT, "2026-12-13"),
        "remediation": blk("긴급 차단·보안 점검, 관리자 계정 비밀번호 변경, 정산계좌 변경 요청 시 공식 전화번호로 확인, "
                           "금융기관·국세청 사칭 보이스피싱·스미싱 주의 안내", DS_HBICT, "2026-12-13"),
        "occurred_date": "2026-12-04",
        "occurred_precision": "day",
        "discovered_date": "2026-12-08",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_HBICT,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "세종로컬푸드·행복ICT 공동 명의 홈페이지 추가 공지(2026-12-11)를 직접 확인한 데일리시큐 보도를 "
                         "열람했습니다. 공지 원문 자체는 링크가 없어 보도 진술로 확인했습니다.",
        "source_note": "데일리시큐(2026-12-13 01:50) 보도를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_HBICT,
        "penalties": [],
        "stages": [
            stage("occurred", "개인정보 유출 정황 발생", "2026-12-04",
                  "위탁 운영 시스템에서 개인정보 유출 정황 발생", DS_HBICT),
            stage("notified", "유출 가능성 1차 공지", "2026-12-07",
                  "세종로컬푸드 홈페이지에 개인정보 유출 가능성 공지", DS_HBICT),
            stage("confirmed", "자체 분석으로 실제 유출 확인", "2026-12-08",
                  "오후 9시 생산자 정보 실제 유출 확인", DS_HBICT),
            stage("disclosed", "공동 명의 추가 공지로 공식화", "2026-12-11",
                  "오후 4시경 세종로컬푸드·행복ICT 공동 명의 추가 공지 게시, 정산계좌 변경 요청 주의 안내", DS_HBICT),
        ],
        "sources": [
            src("데일리시큐 — 행복ICT 해킹 피해 확대…세종로컬푸드 농가 개인정보·정산계좌 유출 등 공식 확인",
                DS_HBICT, "2026-12-13", "언론"),
        ],
        "aliases": ["행복ICT", "세종로컬푸드", "로컬푸드", "Haengbok ICT"],
    },
    {
        "incident_id": "kia-shop-nhn-2026",
        "org": "기아 주식회사(기아샵, NHN커머스 '샵바이 프리미엄'·NHN클라우드 경유)",
        "org_en": "Kia Corporation (Kia Shop)",
        "region": "domestic",
        "country": "KR",
        "industry": "자동차·이커머스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. NHN커머스가 기아에 통보하고 개인정보보호위원회에 신고한 내용을 인용한 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "기아샵 회원 약 90만 명 차량정보 유출 — NHN클라우드 침해 여파",
        "summary": (
            "NHN클라우드 광주 데이터센터 침해 사고의 여파가 기아의 공식 온라인 쇼핑몰 기아샵까지 확산됐습니다. NHN커머스에 "
            "따르면 2026년 12월 4일 오후 6시 54분부터 12월 5일 오후 7시 36분 사이 기아샵 서버에 대한 외부 침해가 발생해 약 "
            "90만 명의 회원 개인정보가 유출됐습니다. 기아샵은 2025년 2월 개편 때 NHN커머스의 쇼핑몰 구축 솔루션 '샵바이 "
            "프리미엄'을 도입했고, 해당 서비스가 올라간 NHN클라우드 인프라가 침해된 것이 원인입니다. 유출 항목은 이름·아이디, "
            "연계정보(CI), 회원·고객번호, 닉네임 수정 이력과 차대번호·차량번호·차량명·차종 모델코드·계약번호·출고일시 등 "
            "차량 식별·구매 정보이며, 로그인 비밀번호·주민등록번호·계좌·카드번호·휴대전화번호·거주지 주소는 유출되지 않은 "
            "것으로 파악됐습니다. NHN커머스는 12월 6일 밤 10시 9분 클라우드 측으로부터 침해를 통보받아 공격 IP 차단·서버 "
            "격리·인증정보 교체를 했고, 12월 7일 KISA에 신고한 뒤 12월 9일 오전 9시 15분 실제 유출을 최종 확인해 기아 통보와 "
            "개인정보보호위원회 신고를 마쳤습니다. 이용자 대상 유출 통지는 12월 11일 이뤄졌습니다."
        ),
        "vector": blk("NHN클라우드 광주 데이터센터 침해(엔비디아 GPU 드라이버 취약점 악용) 여파로 기아샵 서버 외부 침해 — "
                      "2026-12-04 18:54~12-05 19:36", BN_KIA, "2026-12-12"),
        "cause": blk("NHN커머스 '샵바이 프리미엄'이 올라간 NHN클라우드 인프라 침해. 클라우드 측 12-06 22:09 침해 통보",
                     BN_KIA, "2026-12-12"),
        "impact": blk("회원 약 90만 명. 이름·아이디·CI·회원/고객번호·닉네임 수정 이력, 차대번호·차량번호·차량명·차종 "
                      "모델코드·계약번호·출고일시. 비밀번호·주민등록번호·계좌/카드번호·휴대전화번호·주소는 미유출",
                      BN_KIA, "2026-12-12"),
        "remediation": blk("공격 IP 차단·서버 격리·인증정보 교체, KISA 침해사고 신고, 반출 데이터 분석 후 기아 통보·"
                           "개인정보보호위원회 신고, 12-11 이용자 통지, 차량정보 악용 피싱 주의 안내", BN_KIA, "2026-12-12"),
        "occurred_date": "2026-12-04",
        "occurred_precision": "day",
        "discovered_date": "2026-12-06",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_KIA,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "NHN커머스 설명과 기아 통보 내용을 인용한 보안뉴스 보도를 열람했습니다. 기업·기관 공지 원문은 "
                         "링크가 없어 보도 진술로 확인했습니다.",
        "source_note": "보안뉴스(2026-12-12 14:18) 보도를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BN_KIA,
        "penalties": [],
        "stages": [
            stage("occurred", "기아샵 서버 외부 침해", "2026-12-04",
                  "12-04 18:54~12-05 19:36 기아샵 서버 외부 침해, 회원 정보 유출", BN_KIA),
            stage("notified", "클라우드 침해 통보·차단·KISA 신고", "2026-12-06",
                  "22:09 침해 통보, 공격 IP 차단·서버 격리·인증정보 교체, 12-07 KISA 신고", BN_KIA),
            stage("confirmed", "반출 데이터 분석으로 유출 최종 확인·기관 신고", "2026-12-09",
                  "09:15 실제 개인정보 유출 최종 확인, 기아 통보·개인정보보호위원회 신고", BN_KIA),
            stage("notified", "이용자 대상 유출 통지", "2026-12-11",
                  "기아샵 이용자에게 유출 항목·주의사항 통지", BN_KIA),
        ],
        "sources": [
            src("보안뉴스 — 기아샵 고객 90만명 차량정보 유출... NHN클라우드 해킹 여파", BN_KIA, "2026-12-12", "언론"),
        ],
        "aliases": ["기아", "기아샵", "Kia", "NHN커머스", "샵바이", "NHN클라우드"],
    },
    {
        "incident_id": "gangnamunni-healingpaper-2026",
        "org": "힐링페이퍼(강남언니 운영사)",
        "org_en": "Healing Paper Inc. (Gangnam Unni)",
        "region": "domestic",
        "country": "KR",
        "industry": "의료·뷰티 플랫폼",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 힐링페이퍼가 개인정보보호위원회 9월 유출 사고 조사 과정에서 확인한 내용을 밝힌 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "강남언니 상담 API 비정상 접근으로 7월 이용자 172만 명 정보 유출 — 9월 사고 조사 중 추가 확인",
        "summary": (
            "미용·성형 정보 플랫폼 강남언니 운영사 힐링페이퍼는 2026년 12월 11일 개인정보보호위원회의 9월 유출 사고 조사 "
            "과정에서, 2026년 7월 2~6일 사이 상담 내역 조회용 연동 기능(API)에 대한 비정상 외부 접근으로 고객 정보가 유출된 "
            "사실을 확인했다고 밝혔습니다. 7월 사고 피해자는 국내 약 125만 명, 해외 약 47만 명 등 총 172만 명입니다. 앞서 "
            "회사는 2026년 9월 고객 21만 9,665명의 정보 유출을 인지하고 경찰 수사를 의뢰하며 KISA에 자진 신고한 바 있습니다. "
            "유출 항목은 이름·연락처·생년월일·성별·거주지, 소셜로그인 ID, 단말기 정보·앱 버전·접속 IP, 내원·상담·시술 여부, "
            "수술 예정일·희망 시술 정보, 상담 메모와 등록 사진(해외 고객 제외), 결제 상품·수단 정보, 결제자·방문자 성명·"
            "연락처 등이며, 로그인·결제 비밀번호와 카드번호는 유출되지 않았습니다. 회사는 9월 사고 이후 API 호출·로그인 전반에 "
            "다단계 인증을 적용하고 서버가 직접 권한을 검증하도록 로직을 재구축했으며, 일반 사용자 서비스에서 병원·관리자용 "
            "API로 접근하는 경로를 차단하고 실시간 이상 징후 탐지·차단 체계를 도입했습니다."
        ),
        "vector": blk("상담 내역 조회용 연동 API에 대한 비정상 외부 접근 — 2026-07-02~07-06", BN_GNU, "2026-12-12"),
        "cause": blk("API 인증·권한 검증 체계 미흡. 9월 사고 이후 다단계 인증·서버 측 권한 검증·경로 차단으로 재구축",
                     BN_GNU, "2026-12-12"),
        "impact": blk("7월 사고 172만 명(국내 약 125만·해외 약 47만). 이름·연락처·생년월일·성별·거주지, 소셜로그인 ID, "
                      "단말기 정보·앱 버전·접속 IP, 내원·상담·시술 여부, 수술 예정일·희망 시술, 상담 메모·등록 사진(해외 제외), "
                      "결제 상품·수단, 결제자·방문자 성명·연락처. 비밀번호·카드번호 미유출", BN_GNU, "2026-12-12"),
        "remediation": blk("API·로그인 다단계 인증 적용, 서버 측 권한 검증 로직 재구축, 병원·관리자용 API 접근 경로 차단, "
                           "실시간 이상 징후 탐지·차단, 경찰 수사 의뢰·KISA 신고", BN_GNU, "2026-12-12"),
        "occurred_date": "2026-07-02",
        "occurred_precision": "day",
        "discovered_date": "2026-12-11",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-11",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_GNU,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "힐링페이퍼 발표(2026-12-11)를 인용한 보안뉴스 보도를 열람했습니다. 7월 침해는 9월 신고 건과 별개로 "
                         "개인정보보호위원회 조사 중 확인된 사항입니다.",
        "source_note": "보안뉴스(2026-12-12 10:13) 보도를 열람했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": BN_GNU,
        "penalties": [],
        "stages": [
            stage("occurred", "상담 API 비정상 접근으로 172만 명 정보 유출", "2026-07-02",
                  "07-02~07-06 상담 내역 조회용 연동 API 비정상 외부 접근, 국내 125만·해외 47만 명 정보 유출", BN_GNU),
            stage("notified", "9월 유출 인지·경찰 수사 의뢰·KISA 신고", "2026-09-00",
                  "고객 21만 9,665명 유출 인지, 경찰 수사 의뢰, KISA 자진 신고", BN_GNU, date_label="2026-09"),
            stage("disclosed", "7월 유출 추가 확인·공개", "2026-12-11",
                  "개인정보보호위원회 9월 사고 조사 과정에서 7월 유출 확인, 대표 명의 사과와 함께 공개", BN_GNU),
        ],
        "sources": [
            src("보안뉴스 — 강남언니, 시술 내역·사진도 유출... 7월에도 172만명 피해", BN_GNU, "2026-12-12", "언론"),
        ],
        "aliases": ["강남언니", "힐링페이퍼", "Healing Paper", "Gangnam Unni"],
    },
    {
        "incident_id": "eve-online-fenris-2026",
        "org": "Fenris Creations(구 CCP Games, EVE Online 개발사)",
        "org_en": "Fenris Creations (formerly CCP Games)",
        "region": "overseas",
        "country": "IS",
        "industry": "게임",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 회사가 플레이어에게 보낸 유출 통지와 아이슬란드 개인정보보호청 신고 내용을 인용한 보도로 확인했습니다.",
        "vector_type": "credential",
        "headline": "EVE Online 로그인 서비스 내부 자격증명 탈취 — 플레이어 실명·캐릭터 연결 정보 노출",
        "summary": (
            "EVE Online 개발사 Fenris Creations(구 CCP Games)는 자사 웹사이트 중 한 곳에서 위협 행위자가 로그인 서비스의 내부 "
            "자격증명을 획득해 계정 정보를 수집한 침해 사고를 플레이어에게 통지했습니다. 회사는 2026년 12월 5일 자격증명이 "
            "획득된 뒤 12월 9일에 침해를 발견해 접근 권한을 회수하고 탈취된 자격증명을 교체했습니다. 노출된 정보는 플레이어의 "
            "이메일 주소, 계정 사용자명, 캐릭터 이름, 실명, 생년월일이며 비밀번호와 결제 정보는 포함되지 않았습니다. 다만 함께 "
            "빼낸 정보로 누가 어떤 캐릭터를 같은 계정으로 쓰는지, 그 뒤의 실제 인물이 누구인지 연결할 수 있다고 회사는 "
            "설명했습니다. 캐릭터·가상 자산·게임 내 화폐(ISK)에 접근한 흔적은 발견되지 않았고, 유출 규모와 자격증명 획득 경로는 "
            "공개하지 않았습니다. 회사는 추가 보호 조치를 적용하고 관련 계정·네트워크 주소를 차단했으며 아이슬란드 "
            "개인정보보호청에 신고했습니다."
        ),
        "vector": blk("자사 웹사이트 중 한 곳에서 로그인 서비스 내부 자격증명 획득 — 2026-12-05 획득, 12-09 발견",
                      BC_EVE, "2026-12-12"),
        "cause": blk("웹사이트에서 내부 자격증명이 어떻게 획득됐는지 미공개", BC_EVE, "2026-12-12"),
        "impact": blk("플레이어 이메일 주소·계정 사용자명·캐릭터 이름·실명·생년월일. 비밀번호·결제 정보 미노출. "
                      "캐릭터-실명 연결 가능. 전체 피해 규모 미공개", BC_EVE, "2026-12-12"),
        "remediation": blk("탈취 자격증명 교체·접근 권한 회수, 관련 계정·네트워크 주소 차단, 추가 보호 조치 적용, "
                           "시스템 점검, 아이슬란드 개인정보보호청 신고, 2단계 인증 권고", BC_EVE, "2026-12-12"),
        "occurred_date": "2026-12-05",
        "occurred_precision": "day",
        "discovered_date": "2026-12-09",
        "discovered_precision": "day",
        "disclosed_date": None,
        "disclosed_precision": "unknown",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BC_EVE,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사가 플레이어에게 보낸 유출 통지문을 인용한 BleepingComputer 보도를 열람했습니다. 통지 발송일과 "
                         "전체 피해 규모는 확인되지 않았습니다.",
        "source_note": "BleepingComputer(2026-12-12 12:50) 보도를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BC_EVE,
        "penalties": [],
        "stages": [
            stage("occurred", "로그인 서비스 내부 자격증명 획득·계정 정보 수집", "2026-12-05",
                  "자사 웹사이트 한 곳에서 내부 자격증명 획득, 계정 정보 수집", BC_EVE),
            stage("detected", "침해 발견·접근 회수·자격증명 교체", "2026-12-09",
                  "나흘 만에 침해 발견, 접근 권한 회수와 자격증명 교체", BC_EVE),
            stage("notified", "플레이어 통지·아이슬란드 개인정보보호청 신고", "2026-12-12",
                  "플레이어에게 유출 항목·2단계 인증 권고 통지, 개인정보보호청 신고", BC_EVE),
        ],
        "sources": [
            src("BleepingComputer — EVE Online data breach exposes players' real-world identities", BC_EVE,
                "2026-12-12", "언론"),
        ],
        "aliases": ["EVE Online", "이브 온라인", "Fenris Creations", "CCP Games"],
    },
]


def enrich(incidents):
    """기존 항목에 오늘 확인된 후속 단계·수치를 덧붙인다(중복 단계 방지)."""
    by_id = {i["incident_id"]: i for i in incidents}
    updated = []

    keu = by_id.get("far-east-univ-2026")
    if keu is not None:
        has = any((s.get("date") or "") == "2026-12-10" for s in keu.get("stages") or [])
        if not has:
            keu.setdefault("stages", []).append(
                stage("followup", "보안 점검 과정에서 교내 인터넷·정보시스템 접속 장애", "2026-12-10",
                      "18:00부터 교내 유·무선 인터넷과 일부 정보시스템 접속 장애, 12-11 09:57 홈페이지 공지. "
                      "장애 범위·정상화 시점 미공개", DS_KEU)
            )
            keu["incident_status"] = "대응 중"
            keu["incident_status_source_url"] = DS_KEU
            keu["incident_status_checked_on"] = TODAY
            updated.append("far-east-univ-2026: 12-10 접속 장애 단계 추가")

    hashi = by_id.get("hashicorp-github-2026")
    if hashi is not None:
        has = any((s.get("date") or "") == "2026-12-11" for s in hashi.get("stages") or [])
        if not has:
            hashi.setdefault("stages", []).append(
                stage("followup", "HCP Terraform 침해로 일부 고객 영향 확인·서비스 복구일 미정", "2026-12-11",
                      "HashiCorp 보안 공지 갱신 — 고객 일부 소수('small subset')가 영향받았고 직접 통지, HCP Terraform·"
                      "HCP Waypoint는 여전히 오프라인이며 복구 일정 미정", THN_HASHI)
            )
            hashi["incident_status"] = "대응 중"
            hashi["incident_status_source_url"] = THN_HASHI
            hashi["incident_status_checked_on"] = TODAY
            updated.append("hashicorp-github-2026: 12-11 고객 영향 확인 단계 추가")

    gh = by_id.get("github-teampcp-2026")
    if gh is not None:
        for s in gh.get("stages") or []:
            if (s.get("date") or "") == "2026-12-10" and "3,800" not in (s.get("detail") or ""):
                s["detail"] = (s.get("detail") or "") + " (초기 추산 약 3,800개에서 약 4,300개로 500개 증가)"
                updated.append("github-teampcp-2026: 초기 추산 대비 500개 증가 반영")
                break

    return updated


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

    updated = enrich(incidents)

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    reg = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    dom = sum(1 for i in incidents if i["region"] == "domestic")
    ovs = sum(1 for i in incidents if i["region"] == "overseas")
    total = len(incidents)
    data["meta"]["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건"
        "(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, reg, total, dom, ovs))
    data["meta"]["curated_checked_on"] = TODAY
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-13까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·정부 공지·기업 공지·보안 블로그·"
        "거래소 공시·의회 서한)과 교차 확인한 언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 "
        "비워 두고 '미확인'으로 표시하며, 공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 "
        "구분합니다. 규제·이전 위반 사례 %d건은 유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 "
        "표시합니다. 2026년에 조사가 시작돼 아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 "
        "비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))
    print("기존 항목 보강:", updated)


if __name__ == "__main__":
    main()
