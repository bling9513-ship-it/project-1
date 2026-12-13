#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-14 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-14 08:20 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(기업·기관 공지, 교차 보도)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 3건
- 주식회사 보이저엑스(온글잎): DB 접근 설정 결함으로 비로그인 외부의 자동화 수집 — 글꼴 제작자
  이름·이메일·전화번호·생년월일·현금영수증 발급정보 유출(10-31~11-29 접근, 12-10·12-12 공지, 개인정보위 신고)
- 나이스정보통신: 머니플러스·단말기 출고관리 시스템(SAPERP) 비정상 접근 — 가맹점·본사·대리점
  임직원 개인정보 45,980건(ID·비밀번호 포함) 유출, 12-09 23:28 접근·12-10 06:59 확인·12-12 공지
- 그린피스(재단법인): 위탁업체 메타엠 상담시스템 해킹 여파 — 후원자 15명 휴대전화번호 유출,
  12-11 공지(위탁 종료 2년 뒤 상담 이력 미파기 확인)

기존 항목 보강
- 굿닥(goodoc-2026): 12-12 다크웹 포럼에 관련 주장 580만 건 DB 무료 배포 게시물 등장 — 진위 미확인 단계로만 기록

규칙대로 제외한 것
- Chaos 랜섬웨어 사이트 압수·4명 체포 — 수사·단속 결과로 침해사고·규제 처분이 아님
- 미 의원의 "FBI 해킹으로 판사·백악관 직원 신원조사 자료 유출" 주장 — 의회 질의 단계, 원문 근거 미확인
- 아르텍스(ARTEX) AI 해킹 도구 탐지, NemesIIS 악용, Vite 제로데이, 크롬 확장 악성코드,
  김수키 애니데스크 악용, 네팔-티베트 유인 슬리버 피싱 — 취약점·공격 수법·캠페인 분석
- 전자금융·온투업체 47건·60억 원, 개인정보 유출 신고 1,019건, 알뜰폰 모의해킹 — 집계·정책 기사
- LG CNS·LG에너지솔루션·LG전자 민관합동조사단 — 기존 3건 항목의 후속 절차로 이미 수록
- 태국 인민당 대표 아이폰 스파이웨어 감염 — 연구기관 보고서 단독 근거
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

OWNGLYPH = "https://www.ownglyph.com/notice/privacy-incident"
DS_VOYAGER = "https://www.dailysecu.com/news/articleView.html?idxno=210211"
NICE_NOTICE = "https://www.nicevan.co.kr/about/notice?content=NORMAL&id=501"
DS_NICE = "https://www.dailysecu.com/news/articleView.html?idxno=210213"
DT_NICE = "https://www.digitaltoday.co.kr/en/view/138610/nice-information-telecommunication-data-breach-45980"
ET_NICE = "https://www.etnews.com/20261212000034"
DS_GREENPEACE = "https://www.dailysecu.com/news/articleView.html?idxno=210214"
DS_GOODOC_DW = "https://www.dailysecu.com/news/articleView.html?idxno=210202"

TODAY = "2026-12-14"


def blk(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


VOYAGER = {
    "incident_id": "voyagerx-ownglyph-2026",
    "org": "주식회사 보이저엑스(온글잎)",
    "org_en": "Voyager X, Inc. (Ownglyph)",
    "region": "domestic",
    "country": "KR",
    "industry": "AI·글꼴 제작 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 보이저엑스가 온글잎 공지사항에 게시한 유출 안내문(2026-12-10)과 추가 안내문(2026-12-12)을 직접 열람해 확인했습니다.",
    "vector_type": "web",
    "headline": "온글잎 DB 접근 설정 결함으로 글꼴 제작자 개인정보 유출 — 현금영수증 발급정보까지 노출",
    "summary": "AI 기업 보이저엑스가 운영하는 손글씨 글꼴 제작 서비스 온글잎에서, 글꼴 목록과 글꼴 정보를 보관하던 데이터베이스의 접근 설정 결함으로 로그인하지 않은 외부에서도 글꼴 정보를 읽을 수 있는 상태가 됐습니다. 회사는 2026년 10월 31일부터 11월 29일 사이 신원을 알 수 없는 외부가 자동화 프로그램으로 저장소의 글꼴 목록과 파일을 여러 차례 내려받았고, 이 과정에서 글꼴 정보에 함께 저장돼 있던 개인정보가 유출됐다고 밝혔습니다. 유출 항목은 이름, 이메일 주소, 전화번호, 생년월일과 유료 결제 시 현금영수증 발급을 위해 입력한 휴대전화번호 또는 사업자등록번호이며, 이용자가 실제로 입력한 항목에 따라 대상 범위가 다릅니다. 온글잎 홈페이지 이용자뿐 아니라 2023년 갤럭시 S23 출시 행사와 와디즈 펀딩으로 글꼴을 제작한 일부 이용자도 포함됩니다. 회사는 외부인의 접근 목적이 개인정보 탈취보다 글꼴 파일 수집에 있었던 것으로 추정했고, 전체 피해 인원은 공개하지 않았습니다. 데이터베이스 외부 접근을 차단하고 글꼴 정보에 함께 있던 연락처·생년월일을 외부에서 읽을 수 없는 별도 공간으로 옮겼으며, 글꼴 다운로드를 제외한 온글잎 웹사이트 기능 접근을 막고 개인정보보호위원회에 신고했습니다.",
    "vector": blk("데이터베이스 접근 설정 결함 — 비로그인 외부의 자동화 다운로드로 글꼴 정보와 개인정보 함께 유출(2026-10-31~11-29)", OWNGLYPH, "2026-12-10"),
    "cause": blk("글꼴 목록·글꼴 정보 보관 DB의 접근 설정 결함. 글꼴을 제작자와의 공동 저작물로 취급해 저작권자 정보와 현금영수증 발급정보를 글꼴 정보와 함께 보관", OWNGLYPH, "2026-12-10"),
    "impact": blk("피해 인원 미공개. 이름·이메일 주소·전화번호·생년월일·현금영수증 발급정보(휴대전화번호 또는 사업자등록번호) — 이용자가 입력한 항목에 따라 다름. 온글잎 홈페이지·2023 갤럭시 S23 행사·와디즈 펀딩 이용자 일부", OWNGLYPH, "2026-12-12"),
    "remediation": blk("DB 접근 설정 변경으로 외부 접근 차단, 연락처·생년월일을 외부에서 읽을 수 없는 별도 공간으로 이전, 글꼴 다운로드 외 웹사이트 기능 접근 차단, 개인정보보호위원회 신고, 유출 확인 회원 개별 통지", OWNGLYPH, "2026-12-12"),
    "occurred_date": "2026-10-31",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-10",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": OWNGLYPH,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "보이저엑스 온글잎 공지사항의 '온글잎 회원 개인정보 유출 사실 안내'(2026-12-10)와 '추가 안내'(2026-12-12)를 직접 열람했습니다. 데일리시큐 보도(2026-12-13)와 내용이 일치합니다.",
    "source_note": "온글잎 공식 공지 2건을 열람했고 데일리시큐 보도로 교차 확인했습니다. 전체 피해 인원과 유출 확인 시점은 회사가 공개하지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": OWNGLYPH,
    "penalties": [],
    "stages": [
        stage("occurred", "DB 접근 설정 결함으로 외부 자동화 수집", "2026-10-31",
              "10-31~11-29 사이 신원 미상 외부가 자동화 프로그램으로 글꼴 목록·파일을 여러 차례 다운로드, 글꼴 정보에 포함된 개인정보 함께 유출", OWNGLYPH),
        stage("notified", "유출 사실 안내문 게시", "2026-12-10",
              "개인정보 보호법 제34조에 따른 유출 항목·경위·대응 조치·피해 구제 절차 안내, 개인정보보호위원회 신고 예정 명시", OWNGLYPH),
        stage("followup", "추가 안내문 — 현금영수증 발급정보 유출 확인·기존 공지 정정", "2026-12-12",
              "2023 갤럭시 S23 행사·와디즈 펀딩 이용자 일부 포함 확인, 현금영수증 발급정보(휴대전화번호·사업자등록번호) 유출 확인, 글꼴 파일 자체에는 연락처·생년월일·현금영수증 정보가 없다며 이전 공지 정정, 개인정보보호위원회 신고 완료", OWNGLYPH),
    ],
    "sources": [
        src("온글잎 — 온글잎 개인정보 유출 관련 추가 안내(2026-12-12) 및 회원 개인정보 유출 사실 안내(2026-12-10)", OWNGLYPH, "2026-12-10", "공식"),
        src("데일리시큐 — 보이저엑스, 12일 개인정보 유출 추가 공지…현금영수증 발급정보까지 유출", DS_VOYAGER, "2026-12-13", "언론"),
    ],
    "aliases": ["보이저엑스", "Voyager X", "온글잎", "Ownglyph"],
}

NICE = {
    "incident_id": "nice-info-comm-2026",
    "org": "나이스정보통신 주식회사(NICE정보통신)",
    "org_en": "NICE Information Telecommunication Co., Ltd.",
    "region": "domestic",
    "country": "KR",
    "industry": "결제 인프라(VAN·PG)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. NICE정보통신이 홈페이지 공지사항에 게시한 '개인정보 유출 안내 및 사과문'을 직접 열람해 확인했습니다.",
    "vector_type": "system",
    "headline": "머니플러스·단말기 출고관리 시스템 침해 — 가맹점·임직원 개인정보 4만5,980건 유출(ID·비밀번호 포함)",
    "summary": "결제 인프라(VAN·PG) 사업자 나이스정보통신은 2026년 12월 9일 23시 28분경부터 권한 없는 자가 가맹점 부가서비스 머니플러스와 단말기 출고관리 시스템(SAPERP)에 비정상적으로 접근해, 12월 10일 06시 59분에 이를 처음 확인하고 공격 IP 차단과 계정 잠금 조치를 했으나 일부 정보가 유출된 사실을 확인했습니다. 유출 규모는 총 45,980건으로 본사·대리점 임직원 520건, 가맹점 임직원 45,460건이며 이 가운데 성명만 유출된 건수는 9,899건입니다. 머니플러스에서는 가맹점 임직원의 이름·휴대전화번호·전화번호·이메일이, 단말기 출고관리 시스템에서는 본사·대리점 임직원의 아이디·비밀번호·이름·사번·휴대전화번호·이메일·전화번호가 유출됐습니다. 카드번호·계좌번호·주민등록번호 등 금융거래 관련 정보는 포함되지 않았습니다. 회사는 비정상 계정 삭제와 침해 접속 차단, 취약점 긴급 패치, 개인정보보호위원회·금융위원회·금융감독원 신고, 외부 보안전문업체 포렌식과 웹 취약점 정밀 조사, 서비스 접근 모니터링 강화를 진행했고, 12월 12일부터 휴대전화번호·이메일이 있는 대상자에게 개별 통지하며 희망자에게 1년짜리 피싱·해킹 금융사기 보상보험 가입을 무상 지원합니다. 침투 경로와 악용된 취약점, 비밀번호 암호화 여부는 공개하지 않았습니다.",
    "vector": blk("권한 없는 외부인의 머니플러스·SAPERP 비정상 접근(2026-12-09 23:28~) — 침투 경로·취약점 미공개", NICE_NOTICE, "2026-12-12"),
    "cause": blk("비정상 접근 경위·악용 취약점 미공개. 회사는 취약점 긴급 패치와 취약 기능 수정, 외부 업체 웹 취약점 정밀 조사를 진행", NICE_NOTICE, "2026-12-12"),
    "impact": blk("45,980건(본사·대리점 임직원 520건, 가맹점 임직원 45,460건 / 성명만 유출 9,899건). 이름·휴대전화번호·전화번호·이메일, 임직원 아이디·비밀번호·사번. 카드·계좌·주민등록번호는 미포함", NICE_NOTICE, "2026-12-12"),
    "remediation": blk("비정상 계정 삭제·침해 접속 차단, 취약점 긴급 패치·취약 기능 수정, 개인정보보호위·금융위·금감원 신고, 외부 업체 포렌식·웹 취약점 정밀 조사, 모니터링 강화, 12-12부터 개별 통지·피싱·해킹 보상보험 1년 무상 지원", NICE_NOTICE, "2026-12-12"),
    "occurred_date": "2026-12-09",
    "occurred_precision": "day",
    "discovered_date": "2026-12-10",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-12",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": NICE_NOTICE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "NICE정보통신 홈페이지 공지사항의 '개인정보 유출 안내 및 사과문'을 직접 열람했습니다. 데일리시큐(2026-12-13), 디지털투데이(2026-12-13) 보도와 유출 규모·시각이 일치합니다.",
    "source_note": "회사 공지를 열람했고 데일리시큐·디지털투데이 보도로 교차 확인했습니다. 12-12 전자신문 단독 보도는 2차 유출 정황과 일부 서비스 임시 차단을 전했으나, 회사 공지에 없는 내용이라 단계 설명에 보도 기준으로만 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": NICE_NOTICE,
    "penalties": [],
    "stages": [
        stage("occurred", "머니플러스·SAPERP 비정상 접근", "2026-12-09",
              "23시 28분경부터 권한 없는 자가 가맹점 부가서비스 머니플러스와 단말기 출고관리 시스템에 비정상 접근", NICE_NOTICE),
        stage("detected", "침해 최초 확인·공격 IP 차단·계정 잠금", "2026-12-10",
              "06시 59분 최초 확인, 즉시 공격 IP 차단·계정 잠금 조치. 이후 일부 정보 유출 확인", NICE_NOTICE),
        stage("followup", "추가 공격 방어 중 2차 유출 정황 보도", "2026-12-11",
              "전자신문 단독 — 11일 추가 공격을 방어하는 과정에서 2차 정보 유출 정황 발견, 로그 분석 중이며 머니플러스·API·단말기 출고관리·병원 매입정산 등 일부 서비스 외부 접속 임시 차단", ET_NICE),
        stage("notified", "유출 안내 및 사과문 게시·관계기관 신고", "2026-12-12",
              "유출 경위·항목·규모(45,980건) 공개, 개인정보보호위원회·금융위원회·금융감독원 신고, 12-12부터 개별 통지, 피싱·해킹 보상보험 1년 무상 지원", NICE_NOTICE),
        stage("reported", "공식 발표 언론 보도", "2026-12-13",
              "유출 규모 45,980건과 가맹점·임직원 정보 항목, 포렌식·취약점 조사 진행이 보도됨", DS_NICE),
    ],
    "sources": [
        src("NICE정보통신 — 개인정보 유출 안내 및 사과문(공지사항)", NICE_NOTICE, "2026-12-12", "공식"),
        src("데일리시큐 — 나이스정보통신, 해킹으로 개인정보 4만5,980건 유출…임직원 ID·비밀번호까지", DS_NICE, "2026-12-13", "언론"),
        src("디지털투데이 — NICE Information Telecommunication suffers leak of 45,980 personal data records", DT_NICE, "2026-12-13", "언론"),
        src("전자신문 — [단독]나이스정보통신 정보 유출…대형 PG사 또 해킹", ET_NICE, "2026-12-12", "언론"),
    ],
    "aliases": ["나이스정보통신", "NICE정보통신", "NICE I&T", "머니플러스", "SAPERP"],
}

GREENPEACE = {
    "incident_id": "greenpeace-meta-m-2026",
    "org": "재단법인 그린피스(Greenpeace)",
    "org_en": "Greenpeace",
    "region": "domestic",
    "country": "KR",
    "industry": "비영리단체(환경)",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 그린피스가 2026-12-11 홈페이지에 게시한 개인정보 유출 안내 공지를 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "위탁업체 메타엠 해킹 여파로 후원자 15명 휴대전화번호 유출 — 위탁 종료 2년 뒤까지 남은 상담 이력",
    "summary": "국제환경단체 그린피스는 과거 후원 증액 안내 전화 업무를 위탁했던 메타엠의 상담 시스템이 해킹되면서 후원자 15명의 휴대전화번호가 유출됐다고 2026년 12월 11일 공지했습니다. 그린피스는 2024년 7월 1일부터 10월 30일까지 메타엠에 해당 업무를 위탁했고, 메타엠은 11월 12일 자사 상담 시스템에 대한 외부 해킹 사실을 인지한 뒤 12월 8일 그린피스 후원자 상담 이력이 외부에 노출된 사실을 확인해 12월 9일 오전 10시 27분 그린피스에 통보했습니다. 메타엠은 위탁업무 종료 후 개인정보 파기 절차를 진행했으나 시스템에 저장된 상담 이력은 파기되지 않은 상태였다고 설명했습니다. 현재까지 확인된 유출 항목은 후원자 15명의 휴대전화번호이며, 다른 항목의 유출 여부는 추가 확인 중입니다. 그린피스는 연락이 닿지 않은 1명에게 알리기 위해 홈페이지에 공지했고, 메타엠에 유출 범위·파기 현황·재발 방지 대책을 서면 제출하도록 요구했으며 상세 조사 결과가 나오면 KISA에 추가 신고할 예정입니다. 메타엠은 11월 13일 KISA에 유출 사실을 신고했습니다.",
    "vector": blk("위탁업체 메타엠 상담 시스템 해킹 — 메타엠 2026-11-12 인지, 12-08 그린피스 상담 이력 노출 확인", DS_GREENPEACE, "2026-12-13"),
    "cause": blk("위탁업무 종료 후 개인정보 파기 절차는 진행됐으나 시스템에 남아 있던 상담 이력이 파기되지 않아 해킹 피해에 포함", DS_GREENPEACE, "2026-12-13"),
    "impact": blk("후원자 15명의 휴대전화번호 — 다른 항목 유출 여부는 추가 확인 중", DS_GREENPEACE, "2026-12-13"),
    "remediation": blk("12-11 홈페이지 공지, 메타엠에 유출 범위·파기 현황·재발 방지 대책 서면 제출 요구, 조사 결과 확인 후 KISA 추가 신고 예정, 위탁업체 관리·감독 체계 재점검", DS_GREENPEACE, "2026-12-13"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-08",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-11",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_GREENPEACE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "그린피스가 2026-12-11 홈페이지에 게시한 유출 안내 공지를 인용한 데일리시큐 보도(2026-12-13)를 열람해 확인했습니다. 그린피스 공지 원문 자체는 직접 열람하지 못했습니다.",
    "source_note": "데일리시큐 보도에 인용된 그린피스 공지 내용을 근거로 했습니다. 메타엠 침해 본체는 coinone-meta-m-2026 항목에 수록돼 있어, 이 항목은 위탁 고객사 피해로 따로 기록합니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_GREENPEACE,
    "penalties": [],
    "stages": [
        stage("detected", "메타엠, 상담 시스템 외부 해킹 인지", "2026-11-12",
              "메타엠이 자사 상담 시스템에 대한 외부 해킹 사실을 인지, 11-13 KISA에 유출 신고", DS_GREENPEACE),
        stage("detected", "그린피스 후원자 상담 이력 노출 확인·통보", "2026-12-08",
              "메타엠이 12-08 그린피스 후원자 상담 이력 노출 확인, 12-09 10:27 그린피스에 통보", DS_GREENPEACE),
        stage("notified", "개인정보 유출 안내 공지", "2026-12-11",
              "후원자 15명 휴대전화번호 유출 공지, 연락 닿지 않는 1명 위해 홈페이지 게시, 위탁업체 관리·감독 재점검", DS_GREENPEACE),
    ],
    "sources": [
        src("데일리시큐 — 그린피스도 메타엠 해킹 피해…위탁업무 종료 2년 지나도록 상담 이력 남아 있었다", DS_GREENPEACE, "2026-12-13", "언론"),
    ],
    "aliases": ["그린피스", "Greenpeace", "메타엠"],
}


def enrich(incidents):
    updated = []
    by_id = {i["incident_id"]: i for i in incidents}

    gd = by_id.get("goodoc-2026")
    if gd is not None:
        has = any((s.get("date") or "") == "2026-12-12" and "다크웹" in (s.get("label") or "")
                  for s in gd.get("stages") or [])
        if not has:
            gd.setdefault("stages", []).append(
                stage("followup", "다크웹 포럼에 관련 주장 580만 건 DB 무료 배포 게시물 등장(진위 미확인)", "2026-12-12",
                      "12일 다크웹 해킹 포럼에 'exfs' 계정이 의료기관 64곳 예약정보·개인정보 동의 기록·일부 주민등록번호 등 약 580만 건을 "
                      "무료 배포한다고 주장하는 게시물 등장. 게시자가 밝힌 내역은 리뷰 정보 668,135건·의료기관 관리자 20,459건·"
                      "병원 예약정보 771,347건·접수정보 94,388건·개인정보 동의 기록 4,272,107건 등이며, 중복 기록이 포함됐을 수 있어 "
                      "피해자 수와 같지 않음. 굿닥·개인정보위·KISA는 진위와 실제 유포 범위를 조사해야 하는 단계로, 기존 공지 범위를 "
                      "넘는지 확인되지 않음", DS_GOODOC_DW)
            )
            gd["incident_status"] = "대응 중"
            gd["incident_status_source_url"] = DS_GOODOC_DW
            gd["incident_status_checked_on"] = TODAY
            updated.append("goodoc-2026: 12-12 다크웹 배포 주장 단계 추가(진위 미확인)")

    return updated


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    ids = {i["incident_id"] for i in incidents}
    added = 0
    for inc in (VOYAGER, NICE, GREENPEACE):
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
        "수록 %d건은 2026-12-14까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·정부 공지·기업 공지·보안 블로그·"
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
