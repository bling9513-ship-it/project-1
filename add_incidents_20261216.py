#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-16 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-16 08:16 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(회사·기관 공지 원문, 교차 보도)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 6건
- 아트박스 온라인몰 '품(POOM)': 12-09 01시경 웹방화벽(WAF) 보안 필터 우회 공격 — 회원 약 4만 6,000명
  이름·로그인 아이디·휴대전화번호·이메일·단방향 해시 처리 비밀번호 5개 항목 유출(12-15 보도)
- 인천국제공항보안: 12-10 22시경 더존비즈온 클라우드센터 위탁 운영 ERP 서버 랜섬웨어 감염 —
  전·현직 임직원 성명·주민등록번호·연락처·주소·인사·급여·퇴직금·가족관계·건강정보 유출 가능(12-15 보도)
- 레드시스(Redsys, 스페인): 11-30 탐지된 이커머스 결제 게이트웨이 침해 — 카드번호·유효기간·CVV
  약 50만 장 유출 가능, GDPR 34(3)(b)에 따라 개별 통지 유예(12-14~15 회사 발표 보도)
- 반스앤노블(Barnes & Noble): 리뷰·평점 서비스사 Yotpo 침해 통보 — 이름·이메일·일부 전화번호·
  주문 내역 노출, 결제 정보는 미포함, B&N Press 사이트 접속 중단(12-15 고객 통지 보도)
- 트렌드마이크로(Trend Micro): NemesIIS(CVE-2026-142748) 악용으로 일본 리소스 서버 1대 침해 —
  파트너 포털 성명·회사명·이메일·사용자명·포털 비밀번호 유출, 비밀번호 전량 재설정(12-15 회사 공지 원문 확인)
- 일본 국민민주당: 12-03~05 사흘간 당원 관리 시스템 종합 접수 양식 무단 접근 — 924명(확인 879·의심 45)
  회원번호·이름·생년월일·주소·연락처·이메일·등록 정보 유출, 카드·마이넘버·비밀번호는 미포함(12-14 보도)

기존 항목 보강
- woolworths-2026: 12-15 ASX 공지 — 두 번째 사건(12-08 시작)으로 12-13까지 그룹 매출 약 1억 8,000만
  호주달러 감소(Australian Food 약 1억 4,000만), KrimCo가 Exploit 포럼에서 90GB 데이터 판매 주장(미확인 주장)

규칙대로 제외한 것
- 나이트스파이어의 CGN코리아홀딩스 해킹 주장(353GB) — 해킹 그룹 주장만 있고 확인된 침해사고가 아님
- '스캠' 추정 랜섬웨어의 한싹·KCC 인포 공격 주장, 메타인크립터가 지목한 다우오피스 3곳 — 해킹 그룹 주장 단계
- 금감원 '디지털금융보안국' 신설 추진 — 조직 개편 계획 기사로 침해사고·규제 처분이 아님
- EU 이란 혁명수비대 사이버부대 제재, 영국 FSB 16센터 제재 — 국가 대 국가 제재 조치로 아카이브의
  규제 처분(기관·기업 과징금 등) 범위에 해당하지 않음
- NHN클라우드 판교 리전 SSL VPN 교체(12-22 예정) — 기존 항목의 복구 일정 보도로 새 사건이 아님
- 더존비즈온 클라우드 '도마 위' 분석·소프트시들 등 — 기존 항목·캠페인 분석 기사
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

DS_ARTBOX = "https://www.dailysecu.com/news/articleView.html?idxno=210262"
DS_ICA = "https://www.dailysecu.com/news/articleView.html?idxno=210265"
BC_REDSYS = "https://www.bleepingcomputer.com/news/security/hackers-breach-redsys-payment-gateway-500-000-credit-cards-exposed/"
EP_REDSYS = "https://elpais.com/economia/2026-12-14/redsys-reconoce-un-ciberataque-que-habria-comprometido-los-datos-de-hasta-tres-millones-de-tarjetas-bancarias.html"
EUP_REDSYS = "https://www.europapress.es/economia/finanzas-00340/noticia-redsys-detecta-ciberataque-black-friday-salda-robo-datos-500000-tarjeta-20261214224053.html"
BC_BN = "https://www.bleepingcomputer.com/news/security/barnes-and-noble-discloses-data-breach-exposing-customer-info/"
TM_NOTICE = "https://www.trendmicro.com/ja_jp/about/announce/announces-20261215-01.html"
BC_TM = "https://www.bleepingcomputer.com/news/security/trend-micro-discloses-data-breach-after-nemesiis-attacks/"
BN_DPP = "https://www.boannews.com/news/articleView.html?idxno=147897"
BC_WOOL_180M = "https://www.bleepingcomputer.com/news/security/woolworths-reports-180-million-sales-loss-after-cyberattacks/"

TODAY = "2026-12-16"


def blk(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


ARTBOX = {
    "incident_id": "artbox-poom-2026",
    "org": "아트박스(온라인몰 '품(POOM)')",
    "org_en": "Artbox Co., Ltd. (online mall POOM)",
    "region": "domestic",
    "country": "KR",
    "industry": "문구·소매 이커머스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 아트박스의 사고 조치 내용을 전한 데일리시큐 보도(2026-12-15 15:10)로 확인했습니다.",
    "vector_type": "web",
    "headline": "웹방화벽(WAF) 보안 필터 우회 공격으로 회원 약 4만 6,000명 개인정보 유출 — 이름·아이디·휴대전화·이메일·해시 처리 비밀번호 5개 항목",
    "summary": "아트박스가 운영하는 온라인 쇼핑몰 '품(POOM)'이 외부 해킹 공격을 받아 회원 약 4만 6,000명의 개인정보가 유출됐습니다. 2026년 12월 9일 오전 1시경 외부 공격자가 웹방화벽(WAF)의 보안 필터를 우회해 회원 개인정보에 접근한 것으로 확인됐습니다. 유출된 개인정보는 이름, 로그인 아이디, 휴대전화번호, 이메일 주소, 단방향 해시(Hash) 처리된 비밀번호 등 총 5개 항목입니다. 아트박스는 사고 인지 이후 침해 경로를 차단하고 접속 인증 절차를 강화하는 등 긴급 보안 조치를 실시했고, 개인정보보호위원회와 한국인터넷진흥원(KISA)에 사고를 신고한 뒤 정확한 침해 경위와 추가 개인정보 유출 여부를 조사하고 있습니다. 품 홈페이지에서 회원이 자신의 유출 여부를 직접 확인할 수 있게 안내하고 있으며, 공식 홈페이지·앱을 통한 비밀번호 변경과 다른 사이트 동일 비밀번호 변경, 아트박스를 사칭한 피싱 메일·스미싱 문자 주의를 권고했습니다. WAF 보안 필터를 우회한 구체적 공격 기법, 비밀번호에 적용된 해시 알고리즘과 솔트(Salt) 적용 여부는 공개되지 않았습니다.",
    "vector": {
        "label": "외부 공격자의 웹방화벽(WAF) 보안 필터 우회로 회원 개인정보 접근(2026-12-09 01시경)",
        "source_url": DS_ARTBOX,
        "source_date": "2026-12-15"},
    "cause": {
        "label": "웹방화벽(WAF) 보안 필터 우회. 우회에 쓰인 구체적 공격 기법은 공개되지 않음",
        "source_url": DS_ARTBOX,
        "source_date": "2026-12-15"},
    "impact": {
        "label": "회원 약 4만 6,000명 — 이름·로그인 아이디·휴대전화번호·이메일 주소·단방향 해시 처리된 비밀번호 등 5개 항목. 추가 유출 여부 조사 중",
        "source_url": DS_ARTBOX,
        "source_date": "2026-12-15"},
    "remediation": {
        "label": "침해 경로 차단, 접속 인증 절차 강화, 개인정보보호위원회·KISA 신고, 침해 경위·추가 유출 여부 조사, 홈페이지에서 회원별 유출 여부 확인 안내, 비밀번호 변경·피싱·스미싱 주의 권고",
        "source_url": DS_ARTBOX,
        "source_date": "2026-12-15"},
    "occurred_date": "2026-12-09",
    "occurred_precision": "day",
    "discovered_date": "2026-12-15",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_ARTBOX,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "아트박스의 사고 조치 내용을 전한 데일리시큐 보도(2026-12-15 15:10)를 직접 열람했습니다. 회사 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도가 전한 회사 조치 내용만 근거로 삼았습니다. WAF 우회 기법·해시 알고리즘·솔트 적용 여부는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_ARTBOX,
    "penalties": [],
    "stages": [
        stage("occurred", "WAF 보안 필터 우회로 회원 개인정보 접근", "2026-12-09",
              "오전 1시경 외부 공격자가 웹방화벽(WAF)의 보안 필터를 우회해 회원 개인정보에 접근",
              DS_ARTBOX),
        stage("notified", "침해 경로 차단·인증 강화·개인정보위·KISA 신고", "2026-12-15",
              "사고 인지 후 침해 경로 차단·접속 인증 강화, 개인정보보호위원회·KISA 신고, 회원별 유출 여부 확인 안내와 비밀번호 변경·피싱·스미싱 주의 권고",
              DS_ARTBOX),
    ],
    "sources": [
        src("데일리시큐 — 아트박스 온라인몰 '품(POOM)' 해킹…회원 약 4만6천명 개인정보 유출",
            DS_ARTBOX, "2026-12-15", "언론"),
    ],
    "aliases": ["아트박스", "품", "POOM", "아트박스 품 해킹"],
}

ICA_SECURITY = {
    "incident_id": "incheon-airport-security-2026",
    "org": "인천국제공항보안",
    "org_en": "Incheon International Airport Security Co., Ltd.",
    "region": "domestic",
    "country": "KR",
    "industry": "공항 보안 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 인천국제공항보안의 신고·안내 내용을 전한 데일리시큐 보도(2026-12-15 22:39)로 확인했습니다.",
    "vector_type": "ransomware",
    "headline": "더존비즈온 클라우드센터 위탁 운영 ERP 서버 랜섬웨어 감염 — 전·현직 임직원 주민등록번호·급여·건강정보 등 유출 가능",
    "summary": "인천국제공항공사 자회사 인천국제공항보안이 랜섬웨어 공격을 받아 전·현직 임직원의 개인정보가 유출됐을 가능성이 제기됐습니다. 2026년 12월 10일 오후 10시경 더존비즈온 클라우드센터에서 위탁 운영 중인 인천국제공항보안의 전사적자원관리(ERP) 애플리케이션 서버가 랜섬웨어에 감염됐습니다. 유출 가능성이 있는 정보는 전·현직 임직원의 성명, 주민등록번호, 연락처, 주소, 인사정보, 급여, 퇴직금, 가족관계, 건강정보 등입니다. 실제 개인정보 유출 여부와 피해 규모는 확인되지 않았습니다. 인천국제공항보안은 감염 서버를 격리하고 외부 통신을 차단했으며 한국인터넷진흥원(KISA) 등에 사고 사실을 신고했고, 12월 12일에는 임직원들에게 개인정보 유출 가능성을 안내했습니다. 인천공항공사의 또 다른 자회사 인천공항시설관리가 11월 20일 더존비즈온 APO 백업서비스 침해사고에 따른 개인정보 유출 가능성을 공지했고, 한국공항공사 자회사 KAC공항서비스도 11월 6일 같은 백업서비스 침해사고로 유출 가능성을 안내한 바 있습니다. 기존 더존비즈온 백업서비스 침해사고와 이번 ERP 서버 랜섬웨어 감염 사이의 연관성은 확인되지 않았습니다.",
    "vector": {
        "label": "더존비즈온 클라우드센터 위탁 운영 ERP 애플리케이션 서버 랜섬웨어 감염(2026-12-10 22시경)",
        "source_url": DS_ICA,
        "source_date": "2026-12-15"},
    "cause": {
        "label": "랜섬웨어 감염. 감염 경로와 랜섬웨어 종류는 공개되지 않음",
        "source_url": DS_ICA,
        "source_date": "2026-12-15"},
    "impact": {
        "label": "전·현직 임직원 — 성명·주민등록번호·연락처·주소·인사정보·급여·퇴직금·가족관계·건강정보 등 유출 가능. 실제 유출 여부·피해 규모 미확인",
        "source_url": DS_ICA,
        "source_date": "2026-12-15"},
    "remediation": {
        "label": "감염 서버 격리, 외부 통신 차단, KISA 등 사고 신고, 12-12 임직원 대상 개인정보 유출 가능성 안내",
        "source_url": DS_ICA,
        "source_date": "2026-12-15"},
    "occurred_date": "2026-12-10",
    "occurred_precision": "day",
    "discovered_date": "2026-12-10",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": DS_ICA,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "인천국제공항보안의 신고·안내 내용을 전한 데일리시큐 보도(2026-12-15 22:39)를 직접 열람했습니다. 회사 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도가 전한 회사 신고·안내 내용만 근거로 삼았습니다. 실제 유출 여부·피해 규모는 확인되지 않아 '유출 가능'으로 표기했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": DS_ICA,
    "penalties": [],
    "stages": [
        stage("occurred", "위탁 운영 ERP 서버 랜섬웨어 감염", "2026-12-10",
              "오후 10시경 더존비즈온 클라우드센터에서 위탁 운영 중인 ERP 애플리케이션 서버가 랜섬웨어에 감염",
              DS_ICA),
        stage("notified", "감염 서버 격리·외부 통신 차단·KISA 신고", "2026-12-12",
              "감염 서버 격리와 외부 통신 차단, KISA 등에 사고 신고, 임직원 대상 개인정보 유출 가능성 안내",
              DS_ICA),
    ],
    "sources": [
        src("데일리시큐 — 인천공항 자회사 잇단 해킹 피해…더존비즈온 클라우드 보안 도마 위",
            DS_ICA, "2026-12-15", "언론"),
    ],
    "aliases": ["인천국제공항보안", "인천공항보안", "인천공항 자회사 해킹"],
}

REDSYS = {
    "incident_id": "redsys-2026",
    "org": "레드시스(Redsys)",
    "org_en": "Sociedad de Procedimientos de Pago S.L. (Redsys)",
    "region": "overseas",
    "country": "ES",
    "industry": "결제 처리",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 레드시스 발표를 전한 BleepingComputer 보도와 스페인 언론(El País·EuropaPress) 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "이커머스 결제 게이트웨이 침해 — 카드번호·유효기간·CVV 약 50만 장 유출 가능, GDPR에 따라 개별 통지 유예",
    "summary": "스페인 최대 전자결제 처리사 레드시스(Redsys)는 자사 이커머스 결제 게이트웨이 일부가 침해돼 약 50만 장의 결제 카드 데이터가 노출됐을 수 있다고 밝혔습니다. 회사는 2026년 11월 30일 사고를 탐지했고 침해는 이미 무력화됐으며, 유사 사고 예방을 위해 모니터링·탐지 체계를 보강했다고 설명했습니다. 레드시스는 은행·가맹점·카드소지자를 잇는 후단부 인프라를 제공하며 160만 개 가맹점과 연간 약 215억 건 거래를 처리합니다. 스페인 언론은 침해된 카드가 50만 장에 이를 수 있다고 보도했고, 초기 보도(은행 내부 소스 인용 300만 장)에 대해 레드시스는 EuropaPress에 약 50만 장·운영 결제수단의 0.34%라고 정리했습니다. 노출된 데이터는 결제 카드번호, 유효기간, CVV 보안코드이고 카드소지자 이름 포함 여부는 보도 간 상충이 있습니다. 사고는 카드 정보를 직접 입력한 온라인 구매자에게만 영향을 미쳤고 실매장·전화 단말·Bizum 이체·저장 카드 결제는 영향받지 않았다고 회사 대변인이 설명했습니다. 부정 사용 기록은 없으며 금융기관·개인정보·사이버보안 당국에 통보했고, GDPR 34조 3항 b호에 따라 완화 조치로 지속적 고위험이 unlikely해진 경우 개별 통지를 면제한다는 근거로 공개를 늦췄다고 밝혔습니다.",
    "vector": {
        "label": "이커머스 결제 게이트웨이 일부 침해 — 카드 정보를 직접 입력한 온라인 결제에 영향(2026-11-30 탐지)",
        "source_url": BC_REDSYS,
        "source_date": "2026-12-15"},
    "cause": {
        "label": "결제 게이트웨이 침해. 침투 경로·공격자는 미공개",
        "source_url": BC_REDSYS,
        "source_date": "2026-12-15"},
    "impact": {
        "label": "약 50만 장 결제 카드(운영 결제수단의 0.34%) — 카드번호·유효기간·CVV. 초기 보도 300만 장은 회사가 50만 장으로 정리. 카드소지자 이름 포함 여부는 보도 간 상충. 부정 사용 기록 없음",
        "source_url": EUP_REDSYS,
        "source_date": "2026-12-14"},
    "remediation": {
        "label": "침해 무력화, 모니터링·탐지 체계 보강, 금융기관·개인정보·사이버보안 당국 통보, GDPR 34(3)(b)에 따른 개별 통지 유예",
        "source_url": BC_REDSYS,
        "source_date": "2026-12-15"},
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-11-30",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_REDSYS,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "레드시스 발표 내용을 전한 BleepingComputer 보도(2026-12-15)와 El País·EuropaPress 보도를 직접 열람했습니다. 회사 발표 원문(X 게시물·홈페이지 공지)은 직접 열람하지 못했습니다.",
    "source_note": "초기 보도 300만 장과 회사 정리 50만 장을 구분해 적었습니다. 카드소지자 이름 포함 여부는 보도 간 상충이 있어 미확정으로 남겼습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_REDSYS,
    "penalties": [],
    "stages": [
        stage("occurred", "11월 말 이커머스 결제 게이트웨이 침해", "2026-11-30",
              "침해는 11월 말에 시작된 것으로 보도됐고 회사는 2026-11-30 사고를 탐지",
              BC_REDSYS),
        stage("disclosed", "침해 공개 — 약 50만 장 카드 데이터 노출 가능", "2026-12-15",
              "당국 통보와 GDPR 34(3)(b)에 따른 개별 통지 유예를 밝히며 공개. BleepingComputer 보도(12-15), El País·EuropaPress 보도(12-14)",
              BC_REDSYS),
    ],
    "sources": [
        src("BleepingComputer — Hackers breach Redsys payment gateway, 500,000 credit cards exposed",
            BC_REDSYS, "2026-12-15", "언론"),
        src("El País — Redsys reconoce un ciberataque que habría comprometido los datos de hasta tres millones de tarjetas",
            EP_REDSYS, "2026-12-14", "언론"),
        src("EuropaPress — Redsys detecta un ciberataque 'Black Friday' que salda con robo de datos de 500.000 tarjetas",
            EUP_REDSYS, "2026-12-14", "언론"),
    ],
    "aliases": ["레드시스", "Redsys", "스페인 결제 게이트웨이 해킹"],
}

BARNES_NOBLE = {
    "incident_id": "barnes-noble-yotpo-2026",
    "org": "반스앤노블(Barnes & Noble)",
    "org_en": "Barnes & Noble Education-related retail: Barnes & Noble, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "서적 소매",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 반스앤노블 고객 통지서를 전한 BleepingComputer 보도(2026-12-15)로 확인했습니다.",
    "vector_type": "system",
    "headline": "서비스사 Yotpo 침해로 고객 이름·이메일·일부 전화번호·주문 내역 노출 — 결제 정보는 미포함",
    "summary": "미국 최대 서적 소매체인 반스앤노블(Barnes & Noble)은 고객에게 해커가 자사 서비스 제공업체 중 하나를 침해해 고객 데이터가 노출됐다고 통지했습니다. bn.com과 papersource.com의 리뷰·평점을 담당하던 서비스사 Yotpo가 데이터 침해를 겪었다고 회사에 알려왔습니다. 반스앤노블은 이 서비스사에 성·이름, 이메일 주소, 일부 경우 전화번호만 공유한다며 결제 데이터는 포함되지 않았다고 설명했습니다. 이름·연락처·주문 내역이 침해 데이터에 포함돼 주문을 언급하는 피싱 메일·문자를 받을 수 있다며, 링크·첨부파일을 열거나 답장하지 말라고 당부했습니다. 회사는 이번 공격에 대응해 반스앤노블 프레스(Barnes & Noble Press) 웹사이트를 내려 로그인·프로젝트 관리가 불가하게 했습니다. 침해로 영향받은 인원수, 공격자의 접근 방식, 특정 위협 그룹의 소행 여부는 아직 공개되지 않았고 공개 시점 기준 몸값 요구·랜섬웨어 조직의 소행 주장도 없었습니다. 반스앤노블은 2020년 10월에도 기업 시스템 침해로 고객 이메일·청구지·배송지·구매 이력이 노출된 사이버공격을 공개한 바 있습니다.",
    "vector": {
        "label": "서비스사 Yotpo(리뷰·평점 플랫폼) 침해를 통한 고객 데이터 노출(2026-12-15 고객 통지)",
        "source_url": BC_BN,
        "source_date": "2026-12-15"},
    "cause": {
        "label": "서비스 제공업체 Yotpo의 데이터 침해. Yotpo 침해 경로·시점은 미공개",
        "source_url": BC_BN,
        "source_date": "2026-12-15"},
    "impact": {
        "label": "고객 이름(성·이름)·이메일 주소·일부 전화번호·주문 내역 노출. 결제 데이터 미포함. 영향 인원수 미공개",
        "source_url": BC_BN,
        "source_date": "2026-12-15"},
    "remediation": {
        "label": "Barnes & Noble Press 웹사이트 접속 중단, 고객 통지, 주문 언급 피싱 메일·문자 주의 당부(비밀번호·결제 정보를 메일·문자로 요구하지 않음)",
        "source_url": BC_BN,
        "source_date": "2026-12-15"},
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-15",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BC_BN,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "반스앤노블 고객 통지서 내용을 인용한 BleepingComputer 보도(2026-12-15)를 직접 열람했습니다. 고객 통지서 원문 이미지는 열람하지 못했습니다.",
    "source_note": "회사 고객 통지 내용만 근거로 삼았습니다. 영향 인원수·침해 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BC_BN,
    "penalties": [],
    "stages": [
        stage("disclosed", "서비스사 Yotpo 침해 통보와 고객 통지", "2026-12-15",
              "월요일 고객 통지서에서 Yotpo 침해 사실과 노출 항목(이름·이메일·일부 전화번호·주문 내역), 결제 정보 미포함을 안내하고 피싱 주의 당부",
              BC_BN),
    ],
    "sources": [
        src("BleepingComputer — Barnes & Noble discloses data breach exposing customer info",
            BC_BN, "2026-12-15", "언론"),
    ],
    "aliases": ["반스앤노블", "Barnes & Noble", "Yotpo", "BN.com"],
}

TREND_MICRO = {
    "incident_id": "trend-micro-nemesiis-2026",
    "org": "트렌드마이크로(Trend Micro)",
    "org_en": "Trend Micro Incorporated",
    "region": "overseas",
    "country": "JP",
    "industry": "보안 소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 트렌드마이크로 일본 웹사이트 공지 원문(2026-12-15)을 직접 열람해 확인했습니다.",
    "vector_type": "web",
    "headline": "NemesIIS(CVE-2026-142748) 악용으로 일본 리소스 서버 1대 침해 — 파트너 포털 이름·회사명·이메일·사용자명·포털 비밀번호 유출",
    "summary": "보안 소프트웨어 기업 트렌드마이크로는 12월 8일 공개돼 전 세계적으로 악용 중인 마이크로소프트 IIS 취약점 'NemesIIS'의 공격을 받아 고객 정보 일부가 유출됐다고 밝혔습니다. 회사는 공개된 공격 기법의 영향을 받을 수 있는 자산을 그룹 전체에서 5만 대를 넘게 식별하고 즉시 방어 조치를 취했으며, 공격 시도를 초기 단계에서 탐지해 봉쇄했지만 영향받은 IIS 서버 1대에서 정보가 유출돼 일부 고객에게 영향이 미쳤다고 설명했습니다. 유출된 정보는 파트너 포털 관련 성명(성·이름), 회사명, 이메일 주소, 사용자명, 파트너 포털 로그인용 비밀번호입니다. 영향받은 비밀번호는 회사가 전량 재설정했고 현재까지 유출 정보를 이용한 무단 로그인은 확인되지 않았습니다. 제품·서비스 및 계약에 미치는 영향은 없으며 대상 고객에게는 개별 통지를 마쳤고 관계기관 보고 등 법령에 따른 대응을 진행 중입니다. 다른 서비스에서 동일 비밀번호를 쓰는 경우 변경과 트렌드마이크로를 사칭한 수상한 메일 주의를 요청했습니다. BleepingComputer는 침해 서버가 일본 전용 리소스 서버였고 NemesIIS 패치·완화 과정에서 발견됐다고 회사 대변인을 인용해 보도했습니다. 침해 시점, 영향 고객 수, 비밀번호의 해시·평문 저장 여부는 공개되지 않았습니다.",
    "vector": {
        "label": "NemesIIS(CVE-2026-142748) 악용으로 일본 전용 리소스 서버(IIS) 1대 침해 — 고객 정보 유출",
        "source_url": TM_NOTICE,
        "source_date": "2026-12-15"},
    "cause": {
        "label": "마이크로소프트 IIS·ASP.NET 원격 코드 실행 취약점 NemesIIS(CVE-2026-142748, CVSS 9.8) 악용",
        "source_url": TM_NOTICE,
        "source_date": "2026-12-15"},
    "impact": {
        "label": "파트너 포털 고객 — 성명(성·이름)·회사명·이메일 주소·사용자명·파트너 포털 로그인 비밀번호. 영향 고객 수·침해 시점 미공개, 무단 로그인 미확인",
        "source_url": TM_NOTICE,
        "source_date": "2026-12-15"},
    "remediation": {
        "label": "그룹 5만+ 자산 식별 후 방어 조치, 공격 시도 조기 탐지·봉쇄, 유출 비밀번호 전량 재설정, 대상 고객 개별 통지, 관계기관 보고, 동일 비밀번호 변경·사칭 메일 주의 당부",
        "source_url": TM_NOTICE,
        "source_date": "2026-12-15"},
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-15",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-15",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": TM_NOTICE,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "트렌드마이크로 일본 웹사이트 공지 원문(2026-12-15 16:50 업데이트 포함)을 직접 열람했습니다. 침해 서버가 일본 전용 리소스 서버라는 세부는 BleepingComputer가 전한 회사 대변인 논평으로 보강했습니다.",
    "source_note": "회사 공지 원문에 있는 사실만 담았습니다. 침해 시점·영향 고객 수·비밀번호 저장 형태는 원문에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": TM_NOTICE,
    "penalties": [],
    "stages": [
        stage("detected", "그룹 5만+ 자산 점검·방어, 공격 시도 조기 봉쇄", "2026-12-08",
              "NemesIIS 공개 직후 영향받을 수 있는 자산 5만 대 이상 식별, 즉시 방어 조치와 공격 시도 탐지·봉쇄",
              TM_NOTICE),
        stage("disclosed", "일본 리소스 서버 1대 침해·고객 정보 유출 공개", "2026-12-15",
              "영향받은 IIS 서버 1대에서 파트너 포털 정보 유출 확인, 비밀번호 전량 재설정·개별 통지·관계기관 보고를 공지(16:50 업데이트)",
              TM_NOTICE),
    ],
    "sources": [
        src("Trend Micro — 【重要】お客さま情報の漏洩に関するお知らせ (회사 공지 원문)",
            TM_NOTICE, "2026-12-15", "공식"),
        src("BleepingComputer — Trend Micro discloses data breach after NemesIIS attacks",
            BC_TM, "2026-12-15", "언론"),
    ],
    "aliases": ["트렌드마이크로", "Trend Micro", "NemesIIS", "CVE-2026-142748"],
}

DPP_JAPAN = {
    "incident_id": "dpp-japan-2026",
    "org": "일본 국민민주당",
    "org_en": "Democratic Party for the People (DPP, Japan)",
    "region": "overseas",
    "country": "JP",
    "industry": "정당",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 국민민주당 공개 내용을 전한 보안뉴스 보도(2026-12-14, The Record 인용 포함)로 확인했습니다.",
    "vector_type": "web",
    "headline": "당원 관리 시스템 종합 접수 양식 무단 접근 — 924명(확인 879·의심 45) 회원번호·이름·생년월일·주소·연락처 등 유출",
    "summary": "일본 야당 국민민주당은 사이버 공격으로 924명의 개인정보가 유출됐거나 유출 가능성이 있다고 밝혔습니다. 당원·서포터 관리 시스템의 종합 접수 양식이 뚫렸고, 공격은 12월 3일부터 5일까지 사흘간 이어졌습니다. 공격자는 공식 홈페이지와 지방선거 후보 모집 사이트, 자원봉사자 모집 사이트, 관리 시스템 '당사포 마이페이지'의 로그인 화면·신규 가입 양식·종합 접수 양식을 두루 노렸고, 당은 종합 접수 양식에서 무단 접근 흔적을 찾아 이 양식으로 개인정보 일부가 빠져나간 사실을 확인했습니다. 조사 과정에서 시스템 설계 결함도 드러났습니다. 유출이 확인된 사람은 879명, 유출 가능성이 있는 사람은 45명입니다. 빠져나간 정보는 회원 번호, 이름, 생년월일, 성별, 건물명과 호수가 포함된 주소, 휴대전화·유선전화·팩스 번호, 이메일 주소와 우편물 수신 여부, 당원 자격, 소속 조직, 납부처, 만료일 같은 등록 정보입니다. 신용카드와 마이넘버 카드 정보, 마이페이지 비밀번호는 포함되지 않았습니다. 당은 12월 4일 지역 지부의 가짜 자원봉사자 모집 공고 신고로 공격을 처음 알았고, 12월 5일 새벽 문제 양식과 관련 기능을 막았으며 12월 4일 오후 7시 20분 이후 새 무단 접근·유출은 확인되지 않았습니다. 당은 개인정보 보호 당국에 신고하고, 사칭 사기 주의와 탈퇴 시 당비·서포터 회비 환불을 안내했으며, 관계 기관·외부 전문가와 원인과 피해 범위를 조사하고 있습니다. 공격자 신원과 정보 악용 사례는 아직 확인되지 않았습니다.",
    "vector": {
        "label": "당원·서포터 관리 시스템의 종합 접수 양식 무단 접근(2026-12-03~05 사흘간)",
        "source_url": BN_DPP,
        "source_date": "2026-12-14"},
    "cause": {
        "label": "종합 접수 양식 무단 접근. 조사 과정에서 시스템 설계 결함 확인. 구체적 침투 기법은 미공개",
        "source_url": BN_DPP,
        "source_date": "2026-12-14"},
    "impact": {
        "label": "924명(유출 확인 879명·유출 가능성 45명) — 회원번호·이름·생년월일·성별·주소(건물명·호수 포함)·휴대전화·유선전화·팩스·이메일·우편물 수신 여부·당원 자격·소속 조직·납부처·만료일. 신용카드·마이넘버·마이페이지 비밀번호는 미포함",
        "source_url": BN_DPP,
        "source_date": "2026-12-14"},
    "remediation": {
        "label": "12-05 새벽 문제 양식·관련 기능 차단, 시스템 감시 강화·관련 기능 점검, 개인정보 보호 당국 신고, 피해자 개별 이메일 안내, 사칭 사기 주의, 탈퇴 시 당비·회비 환불, 관계 기관·외부 전문가와 원인·피해 범위 조사",
        "source_url": BN_DPP,
        "source_date": "2026-12-14"},
    "occurred_date": "2026-12-03",
    "occurred_precision": "day",
    "discovered_date": "2026-12-04",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-14",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": BN_DPP,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "국민민주당 공개 내용을 전한 보안뉴스 보도(2026-12-14 09:10, The Record 보도 인용 포함)를 직접 열람했습니다. 당 공지 원문 자체는 열람하지 못했습니다.",
    "source_note": "보도가 전한 당 공개 내용만 근거로 삼았습니다. 공격자 신원은 당이 공개하지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": BN_DPP,
    "penalties": [],
    "stages": [
        stage("occurred", "사흘간 공격 — 종합 접수 양식 무단 접근", "2026-12-03",
              "12-03~05 공식 홈페이지·모집 사이트·마이페이지 로그인·가입·종합 접수 양식을 노린 공격, 종합 접수 양식에서 무단 접근 흔적과 유출 확인",
              BN_DPP),
        stage("detected", "가짜 자원봉사 모집 공고 신고로 공격 인지", "2026-12-04",
              "지역 지부가 당 관리 웹사이트에 올라온 가짜 자원봉사자 모집 공고를 신고, 회원 포털 신규 이행 직후였음. 19:20 이후 새 무단 접근·유출 없음",
              BN_DPP),
        stage("notified", "문제 양식 차단·당국 신고·피해자 안내", "2026-12-05",
              "새벽 문제 양식과 관련 기능 차단. 이후 개인정보 보호 당국 신고, 피해자 이메일 개별 안내, 사기 주의·환불 안내",
              BN_DPP),
    ],
    "sources": [
        src("보안뉴스 — 사흘간 이어진 공격에 접수 양식 뚫려... 일본 국민민주당, 최대 924명 개인정보 유출",
            BN_DPP, "2026-12-14", "언론"),
    ],
    "aliases": ["국민민주당", "일본 국민민주당", "Democratic Party for the People", "당사포"],
}

NEW_INCIDENTS = [ARTBOX, ICA_SECURITY, REDSYS, BARNES_NOBLE, TREND_MICRO, DPP_JAPAN]


def enrich(incidents):
    """기존 항목 보강: 울워스 12-15 ASX 매출 피해·판매 주장."""
    by_id = {i["incident_id"]: i for i in incidents}
    updated = []

    wh = by_id.get("woolworths-2026")
    if wh is not None:
        has = any((s.get("date") or "") == "2026-12-15" for s in wh.get("stages") or [])
        if not has:
            wh.setdefault("stages", []).append(
                stage("followup", "12-15 ASX 공지 — 두 번째 사건 매출 피해 약 1억 8,000만 호주달러", "2026-12-15",
                      "12-08 시작된 두 번째 사건으로 12-13까지 그룹 매출이 약 1억 8,000만 호주달러(약 1억 1,500만 달러) 감소, "
                      "이 중 Australian Food 약 1억 4,000만 달러. 전자상거래·시스템 복구 전까지 추가 매출·실적 영향 예상. "
                      "사이버범죄자 KrimCo가 Exploit 포럼에서 울워스 데이터 90GB 아카이브(1,000만 명 이상 이름·이메일·전화번호·생년월일·주소 주장)를 "
                      "10만~20만 달러에 판매하겠다고 주장했으나 이는 미확인 주장",
                      BC_WOOL_180M)
            )
            if not any(s.get("url") == BC_WOOL_180M for s in wh.get("sources") or []):
                wh["sources"].append(src(
                    "BleepingComputer — Woolworths reports $180 million sales loss after cyberattacks",
                    BC_WOOL_180M, "2026-12-15", "언론"))
            wh["incident_status"] = "대응 중"
            wh["incident_status_source_url"] = BC_WOOL_180M
            wh["incident_status_checked_on"] = TODAY
            updated.append("woolworths-2026: 12-15 ASX 매출 피해(1억 8,000만 AUD)·KrimCo 판매 주장 단계 추가")

    return updated


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    ids = {i["incident_id"] for i in incidents}
    added = 0
    for inc in NEW_INCIDENTS:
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
        "수록 %d건은 2026-12-16까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·정부 공지·기업 공지·보안 블로그·"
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
