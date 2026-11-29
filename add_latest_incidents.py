# -*- coding: utf-8 -*-
"""최신·주요 보안사고 12건을 incidents_data.json에 추가한다(2026-11-29).

수록 원칙
  - 2026-11-29에 원문(기업·기관 공지, 보도자료, 규제기관 문서, 언론 보도)을 직접 열람해
    확인한 사실만 담는다. 기사 문장을 옮기지 않고 확인된 사실만 자체 문장으로 정리한다.
  - 기업·기관 공지가 있는 사건은 공식 링크를 1차 근거로, 없으면 교차 확인한 언론 보도를
    '언론' 근거로 단다. 원문에 없는 날짜·규모는 비우고 '미확인'으로 둔다.
  - 아직 처분 전인 사건은 regulatory_status '미확인'(공식 조사 착수가 확인된 건은 '조사'),
    penalties 는 빈 목록으로 둔다.

이 스크립트는 한 번만 실행한다(이미 있는 incident_id는 건너뛴다).
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE_DIR, "incidents_data.json")
CHECKED = "2026-11-29"


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def stage(key, label, date, date_label, detail, url):
    return {"key": key, "label": label, "date": date, "date_label": date_label,
            "detail": detail, "source_url": url}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


# ---------------------------------------------------------------- 근거 링크
KOREA_POST = ("https://www.koreapost.go.kr/user/extra/kpost/99/1205/bbs/pressRelease/"
              "pressReleaseView/jsp/ExtraUser.do?bbsDataIdx=100102754")
YNA_POST = "https://www.yna.co.kr/view/AKR20261128000900017"
DS_POST = "https://www.dailysecu.com/news/articleView.html?idxno=209796"

YNA_SAMSUNG = "https://www.yna.co.kr/view/AKR20261123060751008"
DS_SAMSUNG = "https://www.dailysecu.com/news/articleView.html?idxno=209799"

DS_DANAWA = "https://www.dailysecu.com/news/articleView.html?idxno=209832"
ET_DANAWA = "https://www.etnews.com/20261128000028"
ZD_DANAWA = "https://zdnet.co.kr/view/?no=20261128050855"

DOUZONE = "https://www.douzone.com/media/media_room_read.jsp?id=3514"
BN_DOUZONE = "https://www.boannews.com/news/articleView.html?idxno=147607"
DS_DOUZONE = "https://www.dailysecu.com/news/articleView.html?idxno=209050"

SEMA = ("https://www.sema.or.kr/sema/bbs/B0000022/view.do?nttId=150080"
        "&menuNo=200017&optn1=S&pageIndex=1")
DS_SEMA = "https://www.dailysecu.com/news/articleView.html?idxno=209788"

PYUNGKANG = "https://www.pyungkang.com/news_01/195463"
DS_PYUNGKANG = "https://www.dailysecu.com/news/articleView.html?idxno=209828"

BC_PCLOUD = ("https://www.bleepingcomputer.com/news/security/"
             "pcloud-confirms-password-manager-hack-after-suspicious-login-alerts/")
THN_PCLOUD = "https://thehackernews.com/2026/11/pcloud-password-manager-hit-by-cyber.html"

COLLEGE_BOARD = "https://www.collegeboard.org/securityupdate"
BC_COLLEGE = ("https://www.bleepingcomputer.com/news/security/"
              "college-board-confirms-data-breach-after-unauthorized-password-changes/")

ASEC_QDIR = "https://asec.ahnlab.com/en/96827/"
BC_QDIR = ("https://www.bleepingcomputer.com/news/security/"
           "q-dir-and-desktopok-windows-utilities-compromised-to-push-python-rat/")

BC_USAF = ("https://www.bleepingcomputer.com/news/security/"
           "us-air-force-cloud-platform-reportedly-hacked-in-latest-federal-breach/")

BACS = "https://www.bacs.admin.ch/en/26-ki-agenten-1-en"
THN_CH = "https://thehackernews.com/2026/11/switzerland-confirms-ai-assisted.html"

ONEPASSWORD = "https://1password.com/blog/update-on-nov-2026-security-incident"
THN_1P = "https://thehackernews.com/2026/11/1password-hacked-customer-data-and.html"


NEW = [
    # ------------------------------------------------------------ 국내
    {
        "incident_id": "koreapost-internet-2026",
        "org": "과학기술정보통신부 우정사업본부(인터넷우체국)",
        "org_en": "Korea Post (Ministry of Science and ICT)",
        "region": "domestic",
        "country": "KR",
        "industry": "공공·우편",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(우정사업본부 보도자료 2026-11-27).",
        "vector_type": "web",
        "headline": "인터넷우체국 배달장소 변경서비스 해킹 — 하루치 11만3,855명 정보 유출",
        "summary": "우정사업본부는 2026년 11월 27일 해외 IP를 이용한 외부 해킹으로 등기우편 고객의 개인정보가 포함된 우편물 접수 정보가 유출된 사실을 확인했다고 밝혔습니다. 공격자는 모바일 인터넷우체국의 수취인 배달장소 변경서비스에 접근해 11월 17일부터 24일까지 배달 중이던 등기우편물 고객의 성명·주소·전화번호를 조회했고, 그 기간 중 하루치를 분석한 결과 법인 포함 11만3,855명의 정보가 유출된 것으로 확인됐습니다. 우정사업본부는 11월 25일 오전 10시 30분경 유출 정황을 인지해 개인정보보호위원회에 신고하고 경찰에 수사를 의뢰했으며, 해당 서비스와 비회원 로그인을 임시 중단하고 우체국 모바일 웹에 대한 해외 IP 접근을 차단했습니다. 전체 유출 규모와 침해 경로는 아직 확인되지 않았습니다.",
        "vector": block("모바일 인터넷우체국 수취인 배달장소 변경서비스에 해외 IP로 비인가 접근해 등기우편 고객 정보 조회",
                        KOREA_POST, "2026-11-27"),
        "cause": block("공격 기법과 악용된 취약점, 본인확인·조회권한 검증의 문제 여부는 조사 중(미확인)",
                       YNA_POST, "2026-11-28"),
        "impact": block("등기우편 고객 성명·주소·전화번호. 분석을 마친 하루치만 11만3,855명(법인 포함)이고 전체 규모는 미확인",
                        KOREA_POST, "2026-11-27"),
        "remediation": block("배달장소 변경·비회원 로그인 서비스 임시 중단, 해외 IP 전면 차단, 개인정보위 신고·경찰 수사의뢰, 이상 징후 상시 모니터링 강화",
                             KOREA_POST, "2026-11-27"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-11-25",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-27",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": KOREA_POST,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": YNA_POST,
        "penalties": [],
        "stages": [
            stage("occurred", "비인가 접근·정보 조회", "2026-11-17", "2026-11-17",
                  "11월 17~24일 배달 중이던 등기우편물 고객 정보를 조회(하루치 11만3,855명 확인)", KOREA_POST),
            stage("discovered", "유출 정황 인지·신고", "2026-11-25", "2026-11-25",
                  "오전 10시 30분경 인지, 개인정보위 신고·경찰 수사의뢰, 서비스 임시 중단·해외 IP 차단", KOREA_POST),
            stage("disclosed", "보도자료 발표", "2026-11-27", "2026-11-27",
                  "유출 사실과 잠정 피해 규모(하루치 11만3,855명) 공개", KOREA_POST),
        ],
        "sources": [
            src("우정사업본부 보도자료 — 인터넷우체국, 외부 해킹 공격에 개인정보 유출 사실 확인", KOREA_POST, "2026-11-27", "공식"),
            src("연합뉴스 — 인터넷우체국 해킹으로 개인정보 유출…하루치만 11만3천여명", YNA_POST, "2026-11-28", "언론"),
            src("데일리시큐 — 인터넷우체국 대규모 해킹…하루치만 11만명 넘어", DS_POST, "2026-11-28", "언론"),
        ],
        "aliases": ["인터넷우체국", "우정사업본부", "우체국 해킹", "Korea Post"],
        "incident_category": "breach",
    },
    {
        "incident_id": "samsung-securities-2026",
        "org": "삼성증권",
        "org_en": "Samsung Securities",
        "region": "domestic",
        "country": "KR",
        "industry": "금융·증권",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(삼성증권 홈페이지 공지 2026-11-23·11-27).",
        "vector_type": "web",
        "headline": "고객의 소리(VOC) 첨부파일 유출 — 피해 8,241명에서 1만2,168명으로 확대",
        "summary": "삼성증권은 2026년 11월 21일 오후 외부 비인가자가 홈페이지 고객의 소리(VOC) 접수 서비스에 비정상적인 방법으로 접근한 흔적을 발견하고, 고객이 접수하며 올린 첨부파일 일부가 유출된 사실을 확인했습니다. 11월 23일 공지에서 유출 고객을 8,241명으로 밝혔고, 기존 유출 파일을 정밀 재검증한 결과 11월 27일 3,927명이 추가로 확인돼 피해 고객이 1만2,168명으로 늘었습니다. 유출 항목은 이름·계좌번호·주소·연락처·운전면허번호 등 13개로 고객마다 다릅니다. 회사는 침입에 쓰인 IP와 방화벽을 차단하고 VOC 서비스를 중단했으며 금융감독원과 KISA에 신고했습니다. 침입 경로와 악용된 취약점은 공개되지 않았습니다.",
        "vector": block("홈페이지 고객의 소리(VOC) 접수 서비스에 외부 비인가 접근, 고객 첨부파일 일부 유출",
                        YNA_SAMSUNG, "2026-11-23"),
        "cause": block("최초 침투 경로와 악용된 취약점, 시스템 침해 기간은 공개되지 않음(미확인)",
                       DS_SAMSUNG, "2026-11-28"),
        "impact": block("고객 1만2,168명(1차 8,241명 + 재검증 3,927명). 이름·계좌번호·주소·연락처·운전면허번호 등 13개 항목, 고객별 유출 항목 상이",
                        DS_SAMSUNG, "2026-11-28"),
        "remediation": block("침입 IP·방화벽 차단, VOC 서비스 중단, 금융감독원·KISA 신고, 전 시스템 보안점검, 유출 조회 창구·개별 통지·전담상담센터 운영",
                             YNA_SAMSUNG, "2026-11-23"),
        "occurred_date": "2026-11-21",
        "occurred_precision": "day",
        "discovered_date": "2026-11-21",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-23",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_SAMSUNG,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": YNA_SAMSUNG,
        "penalties": [],
        "stages": [
            stage("occurred", "VOC 서비스 비인가 접근", "2026-11-21", "2026-11-21",
                  "오후 외부 비인가자가 VOC 접수 서비스에 접근, 첨부파일 일부 유출", YNA_SAMSUNG),
            stage("disclosed", "1차 공지(8,241명)", "2026-11-23", "2026-11-23",
                  "대표이사 명의 사과문과 유출 조회·구제 절차 안내, 금감원·KISA 신고", YNA_SAMSUNG),
            stage("decision", "2차 정밀검증·피해 확대 확인", "2026-11-27", "2026-11-27",
                  "기존 유출 파일 재검증으로 3,927명 추가 확인, 총 1만2,168명으로 집계", DS_SAMSUNG),
        ],
        "sources": [
            src("연합뉴스 — 삼성증권 '고객의 소리' 해킹 피해…8천여명 개인정보 유출", YNA_SAMSUNG, "2026-11-23", "언론"),
            src("데일리시큐 — 삼성증권 해킹 피해 확대…총 1만2,168명 개인정보 유출", DS_SAMSUNG, "2026-11-28", "언론"),
        ],
        "aliases": ["삼성증권", "VOC 해킹", "Samsung Securities"],
        "incident_category": "breach",
    },
    {
        "incident_id": "danawa-2026",
        "org": "다나와(㈜커넥트웨이브)",
        "org_en": "Danawa (ConnectWave)",
        "region": "domestic",
        "country": "KR",
        "industry": "이커머스·가격비교",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(다나와 사과문 2026-11-28).",
        "vector_type": "system",
        "headline": "다나와 시스템 침해로 회원 이름·아이디·전화번호 유출 — 서비스 사흘째 중단",
        "summary": "다나와 운영사 커넥트웨이브는 2026년 11월 25일 외부에서 자사 시스템에 불법 접근한 사실을 확인하고 접근을 차단한 뒤 관계기관에 신고했습니다. 11월 26일 오전 2시부터 서비스를 전면 중단하고 긴급 보안점검에 들어갔고, 11월 28일 사과문에서 일부 회원의 이름·아이디·휴대전화번호·전화번호가 유출된 사실을 공개했습니다. 회사는 비밀번호와 결제정보는 유출되지 않은 것으로 파악하고 있으며 유출 회원 규모는 공개하지 않았습니다. 주문내역·결제금액, 일부 서비스의 주소·상담 내용, 협력사 정산 계좌와 암호화된 신분증 사본의 유출 가능성도 조사 중입니다. 11월 29일 PC 웹 가격비교 기능부터 순차 재개됐습니다.",
        "vector": block("외부에서 시스템에 불법 접근해 회원 정보 조회, 접근 차단 후 서비스 전면 중단",
                        ET_DANAWA, "2026-11-28"),
        "cause": block("공격 유형(랜섬웨어 여부 포함)과 침입 경로는 아직 공개되지 않음(미확인)",
                       ZD_DANAWA, "2026-11-28"),
        "impact": block("일부 회원의 이름·아이디·휴대전화번호·전화번호 유출. 비밀번호·결제정보는 미유출로 파악, 피해 회원 수 미공개",
                        DS_DANAWA, "2026-11-29"),
        "remediation": block("비정상 접근 차단·관계기관 신고, 11월 26일부터 서비스 전면 중단·긴급 보안점검, 유출 회원 개별 안내, 보안 확인된 기능부터 순차 재개",
                             DS_DANAWA, "2026-11-29"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-11-25",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-28",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_DANAWA,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": ET_DANAWA,
        "penalties": [],
        "stages": [
            stage("discovered", "시스템 침해 확인·차단", "2026-11-25", "2026-11-25",
                  "외부 불법 접근 확인, 접근 차단 후 관계기관 신고", ET_DANAWA),
            stage("response", "서비스 전면 중단", "2026-11-26", "2026-11-26",
                  "오전 2시부터 시스템 격리·긴급 보안점검, 서비스 전면 중단", DS_DANAWA),
            stage("disclosed", "개인정보 유출 공개·사과", "2026-11-28", "2026-11-28",
                  "일부 회원 이름·아이디·휴대전화·전화번호 유출 확인, 개별 안내", DS_DANAWA),
            stage("recovered", "서비스 순차 재개", "2026-11-29", "2026-11-29",
                  "PC 웹 가격비교 목록·제품 정보 조회부터 재개, 전체 정상화 일정 미정", DS_DANAWA),
        ],
        "sources": [
            src("데일리시큐 — 다나와 해킹, 일부 회원 이름·아이디·전화번호 유출 확인", DS_DANAWA, "2026-11-29", "언론"),
            src("전자신문 — 다나와 해킹으로 개인정보 유출…사흘째 서비스 중단", ET_DANAWA, "2026-11-28", "언론"),
            src("ZDNet Korea — 다나와 \"회원정보 일부 유출 확인\"", ZD_DANAWA, "2026-11-28", "언론"),
        ],
        "aliases": ["다나와", "커넥트웨이브", "Danawa"],
        "incident_category": "breach",
    },
    {
        "incident_id": "douzone-apo-2026",
        "org": "㈜더존비즈온",
        "org_en": "Douzone Bizon",
        "region": "domestic",
        "country": "KR",
        "industry": "소프트웨어·클라우드 백업",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(더존비즈온 보도자료 2026-10-26).",
        "vector_type": "web",
        "headline": "백업 솔루션 제로데이로 고객사 백업데이터 반출 — 50여 개 기관으로 공지 확산",
        "summary": "더존비즈온은 2026년 10월 26일 자사 개발 서버에서 외부의 불법 접근으로 인한 침해사고가 발생한 사실을 확인하고 관계기관에 신고했다고 밝혔습니다. 회사는 APO 백업서버 점검 중 이상징후를 포착해 백업 솔루션 제공사에 문의했고, 백업 서버의 취약점을 악용한 제로데이 사고 가능성을 확인해 함께 신고했습니다. 사고 확인 후 외부 접근 경로를 차단하고 관련 계정을 보호했으며 KISA와 개인정보보호위원회에 신고했습니다. 과학기술정보통신부는 10월 25일 민관합동조사단을 구성해 조사에 착수하겠다고 밝혔습니다. 보안뉴스가 11월 28일까지 집계한 유출 가능성 공지 기관은 50여 곳이며, 백업서버 데이터는 암호화 상태였고 암호화 키 유출 정황은 확인되지 않았습니다.",
        "vector": block("백업 솔루션(APO) 취약점을 악용한 백업서버 침해, 암호화된 데이터 외부 반출 정황",
                        DOUZONE, "2026-10-26"),
        "cause": block("백업 솔루션 취약점을 이용한 제로데이 사고로 확인. 침입 주체·경로는 조사 중(미확인)",
                       DOUZONE, "2026-10-26"),
        "impact": block("고객사 백업데이터 일부 외부 반출 정황. 11월 28일까지 50여 개 기관이 유출 가능성 공지, 확정된 유출 범위는 미확인",
                        BN_DOUZONE, "2026-11-28"),
        "remediation": block("외부 접근 경로 차단·계정 보호, KISA·개인정보위 신고, 민관합동조사단 조사 협조, 전담 상담창구·정밀조사",
                             DOUZONE, "2026-10-26"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-10-26",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_DOUZONE,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "조사",
        "regulatory_status_source_url": DOUZONE,
        "penalties": [],
        "stages": [
            stage("disclosed", "1차 공지(Smart A 10)", "2026-10-18", "2026-10-18",
                  "Smart A 10 관련 1차 공지를 게시, 이후 백업서버 사고와의 관련성은 확인 중", DS_DOUZONE),
            stage("decision", "민관합동조사단 구성 발표", "2026-10-25", "2026-10-25",
                  "과학기술정보통신부가 민관합동조사단 구성과 조사 착수 계획을 발표", DOUZONE),
            stage("disclosed", "보도자료·고객사 공지", "2026-10-26", "2026-10-26",
                  "개발 서버 침해와 백업서버 제로데이 사고 확인, KISA·개인정보위 신고", DOUZONE),
            stage("disclosed", "유출 가능성 기관 50여 곳", "2026-11-28", "2026-11-28",
                  "공공·민간 고객사들이 잇따라 유출 가능성을 공지(보안뉴스 집계)", BN_DOUZONE),
        ],
        "sources": [
            src("더존비즈온 보도자료 — 서버 불법 접근 확인·관계기관 신고", DOUZONE, "2026-10-26", "공식"),
            src("보안뉴스 — [더존비즈온 사태] 11월28일 현황", BN_DOUZONE, "2026-11-28", "언론"),
            src("데일리시큐 — 더존비즈온, APO 백업서버 해킹 공지", DS_DOUZONE, "2026-10-25", "언론"),
        ],
        "aliases": ["더존비즈온", "더존", "APO 백업", "Douzone"],
        "incident_category": "breach",
    },
    {
        "incident_id": "sema-2026",
        "org": "과학기술인공제회(SEMA)",
        "org_en": "Science and Engineering Mutual Aid Association (SEMA)",
        "region": "domestic",
        "country": "KR",
        "industry": "공제·금융",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(공제회 공지 2026-11-26).",
        "vector_type": "web",
        "headline": "서버 취약점 악용 해킹으로 회원정보 약 21만 건 유출 — 17일 만에 유출 확인",
        "summary": "과학기술인공제회는 2026년 11월 8일 오전 4시 10분경 외부 공격자가 서버의 보안 취약점을 악용해 비인가 접근한 뒤 저장된 회원 개인정보를 조회한 사실을 확인했습니다. 침해 인지는 같은 날 오후 9시 32분경으로 약 17시간 뒤였고, 11월 18일 1차 안내문을 게시한 뒤 11월 25일 유출 사실을 확인해 11월 26일 추가 안내와 사과문을 올렸습니다. 유출 규모는 회원정보 약 21만 건이며 회원번호·성명·암호화된 주민등록번호와 비밀번호·휴대전화·이메일·자택주소·직장명·부서·직급 등 16종이 포함됐습니다. 탈퇴 회원 정보도 포함됐고, 공제회는 악성코드 제거·비인가 접근 차단·서버 복구·관계기관 신고를 진행했습니다.",
        "vector": block("외부 공격자가 서버의 보안 취약점을 악용해 비인가 접근, 회원 개인정보 조회",
                        SEMA, "2026-11-26"),
        "cause": block("악용된 구체적 취약점과 공격자 신원은 공개되지 않음(미확인)",
                       DS_SEMA, "2026-11-27"),
        "impact": block("회원정보 약 21만 건(정보 건수 기준, 중복 제외 인원 미확인). 성명·암호화 주민등록번호·비밀번호·연락처·자택주소·직장명·부서·직급 등 16종",
                        SEMA, "2026-11-26"),
        "remediation": block("악성코드 제거·비인가 접근 차단·서버 복구·취약점 보완, 관계기관 신고, 외부 전문기관 정밀조사, 비밀번호 변경 안내",
                             SEMA, "2026-11-26"),
        "occurred_date": "2026-11-08",
        "occurred_precision": "day",
        "discovered_date": "2026-11-08",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-26",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": SEMA,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": SEMA,
        "penalties": [],
        "stages": [
            stage("occurred", "서버 취약점 악용 비인가 접근", "2026-11-08", "2026-11-08",
                  "오전 4시 10분경 침입, 회원 개인정보 조회", SEMA),
            stage("discovered", "침해 인지·긴급 대응", "2026-11-08", "2026-11-08",
                  "오후 9시 32분경 인지(약 17시간 뒤), 악성코드 제거·접근 차단·서버 복구", SEMA),
            stage("disclosed", "1차 안내문", "2026-11-18", "2026-11-18",
                  "사이버 침해사고 관련 1차 안내 게시", SEMA),
            stage("disclosed", "유출 확인·사과문", "2026-11-26", "2026-11-26",
                  "11월 25일 유출 확인 후 11월 26일 오후 7시 4분 추가 안내·사과문 게시", SEMA),
        ],
        "sources": [
            src("과학기술인공제회 공지 — 사이버 침해 사고 관련 추가 안내 및 사과 말씀", SEMA, "2026-11-26", "공식"),
            src("데일리시큐 — 과학기술인공제회 해킹…회원정보 21만건 유출", DS_SEMA, "2026-11-27", "언론"),
        ],
        "aliases": ["과학기술인공제회", "SEMA", "공제회 해킹"],
        "incident_category": "breach",
    },
    {
        "incident_id": "pyungkang-church-2026",
        "org": "평강제일교회",
        "org_en": "Pyungkang Cheil Presbyterian Church",
        "region": "domestic",
        "country": "KR",
        "industry": "종교·비영리",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(교회 공지 2026-11-28).",
        "vector_type": "web",
        "headline": "서버 관리 프로그램 취약점으로 교인·교직원 정보 유출 — 신앙·건강 민감정보 포함",
        "summary": "평강제일교회는 2026년 11월 28일 개인정보 유출 안내문을 게시하고, 11월 11일 새벽 외부 공격자가 서버 관리 프로그램의 보안 취약점을 이용해 내부 서버에 침입했다고 밝혔습니다. 공격자는 같은 날 오후 5시 51분부터 9시 7분까지 교인 정보 서버와 말씀자료실 서버의 자료를 외부로 전송했고, 11월 17~24일 추가 반출 시도는 모두 실패했습니다. 교회는 11월 11일 침입 후 14일이 지난 11월 25일 침해를 확인하고 11월 26일 KISA와 개인정보보호위원회에 신고했습니다. 교회가 11월 29일 추가 안내에서 밝힌 유출 대상은 교인 정보 시스템 4,566명(교인 4,455명·교직원 111명), 온라인 말씀자료실 534명, 홈페이지 2명과 교회 출입 차량 등록 정보입니다. 교인 정보에는 주민등록번호가 없었고, 교직원의 병가 사유·생리휴가 등 건강 관련 민감정보와 세례·신앙 관련 정보가 포함됐습니다.",
        "vector": block("서버 관리 프로그램의 보안 취약점을 악용해 내부 서버 침입, 교인정보·말씀자료실 데이터 외부 전송",
                        PYUNGKANG, "2026-11-28"),
        "cause": block("악용된 제품명·버전과 취약점, 공격자 신원은 공개되지 않음(미확인)",
                       DS_PYUNGKANG, "2026-11-29"),
        "impact": block("교인정보 4,566명(교인 4,455·교직원 111), 말씀자료실 534명, 홈페이지 2명, 출입 차량 등록 정보. 신앙·건강 관련 민감정보 포함",
                        PYUNGKANG, "2026-11-28"),
        "remediation": block("서버 관리 프로그램 재설치·인터넷 차단, 공격자 계정·백도어 제거, 방화벽 정책 변경·비밀번호 교체, KISA·개인정보위 신고, 말씀자료실 운영 중단",
                             PYUNGKANG, "2026-11-28"),
        "occurred_date": "2026-11-11",
        "occurred_precision": "day",
        "discovered_date": "2026-11-25",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-28",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": PYUNGKANG,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": PYUNGKANG,
        "penalties": [],
        "stages": [
            stage("occurred", "서버 침입·데이터 외부 전송", "2026-11-11", "2026-11-11",
                  "새벽 취약점 악용 침입, 오후 5시 51분~9시 7분 교인정보·말씀자료실 서버 자료 전송", PYUNGKANG),
            stage("occurred", "추가 반출 시도(실패)", "2026-11-17", "2026-11-17",
                  "11월 17~24일 추가 데이터 반출 시도는 모두 실패", PYUNGKANG),
            stage("discovered", "침해 확인·신고", "2026-11-25", "2026-11-25",
                  "최초 침입 14일 뒤 침해 확인, 11월 26일 KISA·개인정보위 신고", PYUNGKANG),
            stage("disclosed", "개인정보 유출 안내", "2026-11-28", "2026-11-28",
                  "홈페이지에 유출 항목·조치·피해 예방 안내 게시", PYUNGKANG),
        ],
        "sources": [
            src("평강제일교회 공지 — [중요] 개인정보 유출 안내", PYUNGKANG, "2026-11-28", "공식"),
            src("데일리시큐 — 평강제일교회 해킹…개인정보·신앙·건강 민감정보까지 유출", DS_PYUNGKANG, "2026-11-29", "언론"),
        ],
        "aliases": ["평강제일교회", "교회 해킹", "Pyungkang"],
        "incident_category": "breach",
    },
    # ------------------------------------------------------------ 해외
    {
        "incident_id": "pcloud-pass-2026",
        "org": "pCloud(pCloud Pass)",
        "org_en": "pCloud AG",
        "region": "overseas",
        "country": "CH",
        "industry": "클라우드·비밀번호 관리",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(pCloud 성명 2026-11-27).",
        "vector_type": "credential",
        "headline": "pCloud Pass 사이버 공격 — 이용자 이메일 주소 노출·로그인 시도",
        "summary": "pCloud는 2026년 11월 27일 자사 비밀번호 관리 서비스 pCloud Pass를 겨냥한 사이버 공격이 있었고 신속히 차단했다고 밝혔습니다. 일부 이용자의 이메일 주소가 노출되고 해당 주소로 로그인 시도가 있었으며, 시스템이 자동으로 당사자에게 알림을 보냈습니다. 회사는 저장된 비밀번호·메모 등은 마스터 비밀번호로 암호화돼 있어 유출되지 않았다고 설명했고, 공격은 pCloud Pass에 한정되며 클라우드 스토리지 서비스는 영향을 받지 않았다고 밝혔습니다. 다만 로그인 시도가 성공했는지, 암호화된 볼트가 접근·유출됐는지, 침입 경로와 시점은 공개되지 않았습니다. 이용자들은 마스터 비밀번호나 복구 문구를 요구하는 피싱에 주의하도록 안내받았습니다.",
        "vector": block("pCloud Pass 계정을 대상으로 한 사이버 공격, 일부 이메일 주소 노출과 로그인 시도",
                        BC_PCLOUD, "2026-11-27"),
        "cause": block("침입 경로·취약점·공격 주체는 공개되지 않음(미확인)",
                       THN_PCLOUD, "2026-11-28"),
        "impact": block("소수 pCloud Pass 이용자 이메일 주소 노출, 해당 주소로 로그인 시도. 비밀번호·메모·볼트 유출 여부는 미확인",
                        BC_PCLOUD, "2026-11-27"),
        "remediation": block("공격 신속 차단, 영향 주소에 자동 알림, 마스터 비밀번호 변경 안내, 피싱 주의 당부",
                             BC_PCLOUD, "2026-11-27"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-27",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BC_PCLOUD,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BC_PCLOUD,
        "penalties": [],
        "stages": [
            stage("disclosed", "공격 확인·성명 발표", "2026-11-27", "2026-11-27",
                  "이용자 신고 잇따른 뒤 pCloud가 공격 사실과 차단을 확인", BC_PCLOUD),
        ],
        "sources": [
            src("BleepingComputer — pCloud confirms password manager hack after suspicious login alerts", BC_PCLOUD, "2026-11-27", "언론"),
            src("The Hacker News — pCloud Password Manager Hit by Cyber Attack", THN_PCLOUD, "2026-11-28", "언론"),
        ],
        "aliases": ["pCloud", "pCloud Pass", "피클라우드"],
        "incident_category": "breach",
    },
    {
        "incident_id": "college-board-2026",
        "org": "College Board",
        "org_en": "College Board",
        "region": "overseas",
        "country": "US",
        "industry": "교육·입시",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(College Board 보안 사고 업데이트 2026-11-27).",
        "vector_type": "web",
        "headline": "AI 도구로 가입 페이지 취약점 악용 — 계정 정보 접근·비밀번호 재설정",
        "summary": "College Board는 2026년 11월 27일 보안 사고 업데이트를 통해 일부 사용자 계정과 제품에 비인가 활동이 있었다고 확인했습니다. 기관은 정교한 AI 도구가 동원된 것으로 잠정 평가했으며, 학생과 전문가가 계정을 만들고 재정지원 신청(CSS Profile)을 제출하는 시스템에 접근이 이뤄졌다고 밝혔습니다. 이로써 일부 사용자의 기본 계정 정보(이름·이메일 등)가 노출되고 비밀번호 재설정이 이뤄졌습니다. 시험 점수와 문제 저장소에는 부적절한 접근 증거가 없다고 밝혔고, 신규 계정 생성과 CSS Profile 서비스를 일시 중단했습니다. BleepingComputer는 공격자가 전문가 계정 가입 페이지의 취약점을 AI 도구로 찾아 악용했다고 전했습니다.",
        "vector": block("전문가 계정 가입 페이지의 취약점을 AI 도구로 찾아 악용, 계정·재정지원 신청 시스템 접근",
                        COLLEGE_BOARD, "2026-11-27"),
        "cause": block("가입 페이지 취약점 악용으로 추정, 구체 취약점과 공격 주체는 미확인",
                       BC_COLLEGE, "2026-11-28"),
        "impact": block("일부 사용자 기본 계정 정보(이름·이메일 등) 노출, 비밀번호 재설정. 시험 점수·문제 저장소는 미접근으로 확인, 전체 규모는 조사 중",
                        COLLEGE_BOARD, "2026-11-27"),
        "remediation": block("비인가 활동 탐지 후 보안조치 강화, 신규 가입·CSS Profile 일시 중단, 제3자 보안업체 조사, 영향 사용자 비밀번호 재설정 예정",
                             COLLEGE_BOARD, "2026-11-27"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-27",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": COLLEGE_BOARD,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": COLLEGE_BOARD,
        "penalties": [],
        "stages": [
            stage("occurred", "학생 비밀번호 무단 변경 신고", "2026-11-26", "2026-11-26",
                  "추수감사절 당일 학생들이 자신이 하지 않은 비밀번호 변경 알림을 신고", BC_COLLEGE),
            stage("disclosed", "보안 사고 업데이트", "2026-11-27", "2026-11-27",
                  "계정·CSS Profile 시스템 접근 확인, 시험 자료 미접근, 서비스 일시 중단", COLLEGE_BOARD),
        ],
        "sources": [
            src("College Board — Security Incident Updates", COLLEGE_BOARD, "2026-11-27", "공식"),
            src("BleepingComputer — College Board confirms data breach after unauthorized password changes", BC_COLLEGE, "2026-11-28", "언론"),
        ],
        "aliases": ["College Board", "컬리지보드", "CSS Profile", "SAT"],
        "incident_category": "breach",
    },
    {
        "incident_id": "softwareok-qdir-2026",
        "org": "SoftwareOK(Q-Dir·DesktopOK 배포사)",
        "org_en": "SoftwareOK",
        "region": "overseas",
        "country": "DE",
        "industry": "소프트웨어 배포",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(AhnLab ASEC 보고서 2026-11-26).",
        "vector_type": "system",
        "headline": "공식 배포 사이트 설치파일 변조 — Q-Dir·DesktopOK에 Python RAT 삽입",
        "summary": "안랩 시큐리티 인텔리전스 센터(ASEC)는 2026년 11월 26일 SoftwareOK 공식 사이트에서 배포되는 Q-Dir과 DesktopOK 설치파일 일부가 악성 파일로 변조된 사실을 확인했다고 밝혔습니다. 변조 파일은 정상 프로그램을 실행하면서 외부 서버에서 Python 기반 원격제어 악성코드(RAT)를 내려받아 설치했고, 공식 다운로드 페이지의 직접 내려받기뿐 아니라 이미 설치된 정품의 업데이트 과정에서도 생성됐습니다. ASEC는 영향 버전으로 Q-Dir 12.83·12.84·12.85, DesktopOK 12.82·12.85를 제시하면서 모든 버전이 감염된 것은 아니라고 했습니다. RAT는 예약 작업으로 지속성을 확보하고 명령 실행·파일 전송·화면 캡처·보안제품 목록 수집(1,206개 프로세스) 기능을 가집니다. 설치파일이 바뀐 경로와 유포 기간은 확인되지 않았습니다.",
        "vector": block("공식 배포 사이트의 설치파일 변조(소프트웨어 공급망 공격), 업데이트 과정에서도 악성 파일 생성",
                        ASEC_QDIR, "2026-11-26"),
        "cause": block("설치파일이 어떻게 교체됐는지, 유포 기간은 확인되지 않음(미확인)",
                       ASEC_QDIR, "2026-11-26"),
        "impact": block("Q-Dir 12.83·12.84·12.85, DesktopOK 12.82·12.85 설치·업데이트 파일 변조. 감염 규모는 미확인",
                        ASEC_QDIR, "2026-11-26"),
        "remediation": block("공식 페이지 SHA-256 해시와 대조, 의심 시스템의 Python 실행 환경·예약 작업·외부 통신 점검, RAT 흔적 제거",
                             ASEC_QDIR, "2026-11-26"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-26",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": ASEC_QDIR,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": ASEC_QDIR,
        "penalties": [],
        "stages": [
            stage("discovered", "이용자 불편 제기·분석", "2026-11", "2026년 11월 중순경",
                  "약 2주 전부터 이용자 불편이 이어져 ASEC가 변조 사실 확인", BC_QDIR),
            stage("disclosed", "ASEC 분석 보고서 공개", "2026-11-26", "2026-11-26",
                  "변조된 설치파일과 Python RAT 기능, 영향 버전, 대응 권고 공개", ASEC_QDIR),
        ],
        "sources": [
            src("AhnLab ASEC — Software Supply Chain Attack via the Official SoftwareOK Website", ASEC_QDIR, "2026-11-26", "공식"),
            src("BleepingComputer — Q-Dir and DesktopOK Windows utilities compromised to push Python RAT", BC_QDIR, "2026-11-28", "언론"),
        ],
        "aliases": ["Q-Dir", "DesktopOK", "SoftwareOK", "큐디르"],
        "incident_category": "breach",
    },
    {
        "incident_id": "usaf-cloud-one-2026",
        "org": "미국 공군 Cloud One 플랫폼",
        "org_en": "U.S. Air Force Cloud One",
        "region": "overseas",
        "country": "US",
        "industry": "국방·정부",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(보도 기준, 미 공군은 논평 거부).",
        "vector_type": "system",
        "headline": "미 공군 Cloud One 플랫폼 침해 보도 — 사이버사령부 영향 평가 착수",
        "summary": "2026년 11월 27일 언론 보도에 따르면 해커가 미 공군의 클라우드 컴퓨팅 플랫폼 Cloud One을 침해했습니다. 보도는 지난 한 달 안에 플랫폼 업그레이드 과정에서 침입이 발견돼 애플리케이션 이전과 소프트웨어 업데이트가 차질을 빚었다고 전했습니다. 소식통은 해커가 확인되지 않은 소프트웨어 취약점을 악용해 플랫폼에 접근했고 군사 작전·병력 관리·물류 관련 민감 정보가 노출될 가능성이 있다고 밝혔습니다. 미 사이버사령부가 영향 평가에 나섰고 공격 주체와 피해 범위, 데이터 유출 여부는 아직 확인되지 않았습니다. 미 공군은 해당 시스템의 보안·운영 상태에 대해 논평을 거부했습니다. 이 사건은 FBI·CIA·재무부 등 연방기관 침해 보도가 잇따른 가운데 나왔습니다.",
        "vector": block("확인되지 않은 소프트웨어 취약점을 악용해 Cloud One 플랫폼 접근(보도 기준)",
                        BC_USAF, "2026-11-27"),
        "cause": block("공격 주체·악용 취약점·침입 경로는 확인되지 않음(미확인)",
                       BC_USAF, "2026-11-27"),
        "impact": block("군사 작전·병력 관리·물류 정보 노출 가능성. 피해 범위와 데이터 유출 여부는 미확인",
                        BC_USAF, "2026-11-27"),
        "remediation": block("미 사이버사령부 영향 평가 착수. 미 공군은 시스템 보안·운영 상태 논평 거부",
                             BC_USAF, "2026-11-27"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-27",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "미확인",
        "incident_status_source_url": BC_USAF,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BC_USAF,
        "penalties": [],
        "stages": [
            stage("occurred", "플랫폼 업그레이드 중 침입 발견", "2026-11", "2026년 11월",
                  "지난 한 달 안에 업그레이드 과정에서 침입 발견, 애플리케이션 이전·업데이트 차질", BC_USAF),
            stage("disclosed", "언론 보도", "2026-11-27", "2026-11-27",
                  "Cloud One 침해 보도, 미 사이버사령부 영향 평가 착수", BC_USAF),
        ],
        "sources": [
            src("BleepingComputer — US Air Force cloud platform reportedly hacked in latest federal breach", BC_USAF, "2026-11-27", "언론"),
        ],
        "aliases": ["Cloud One", "미 공군", "US Air Force"],
        "incident_category": "breach",
    },
    {
        "incident_id": "switzerland-agentic-2026",
        "org": "스위스 국가사이버보안센터(NCSC) 확인 피해 기관",
        "org_en": "Swiss National Cyber Security Centre (NCSC) reported victims",
        "region": "overseas",
        "country": "CH",
        "industry": "핵심기반시설(전력·수도·통신 등)",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(NCSC 권고 2026-11-24).",
        "vector_type": "system",
        "headline": "AI 에이전트 공격으로 스위스 핵심기반시설 침해 — 첫 공식 확인 사례",
        "summary": "스위스 국가사이버보안센터(NCSC)는 2026년 11월 24일 AI 에이전트의 도움을 받은 사이버 공격으로 자국 기업·핵심기반시설이 침해된 첫 사례를 확인했다고 발표했습니다. 최근 며칠 사이 5건의 사례가 보고됐고, NCSC가 파악한 모든 사례에서 AI 에이전트 사용이 피해 조직 IT 시스템 장악으로 이어졌습니다. 공격에는 취약점 탐색과 공격 도구 선택, 결과 평가, 다음 단계 계획을 스스로 수행하는 '에이전틱 공격 프레임워크'가 쓰였습니다. 피해 기관은 최소 2개 분야에 걸쳐 있고 그중 3곳이 핵심기반시설 운영사이며 2곳은 침해가 성공했지만 큰 서비스 중단은 보고되지 않았습니다. 피해 기관명과 공격 주체는 공개되지 않았습니다.",
        "vector": block("AI 에이전트(에이전틱 공격 프레임워크)가 취약점을 찾아 자율적으로 공격, 피해 조직 IT 시스템 장악",
                        BACS, "2026-11-24"),
        "cause": block("알려진 미패치 취약점·기본/추측 가능한 비밀번호 등 기존 약점 악용. 공격 주체는 미확인",
                       BACS, "2026-11-24"),
        "impact": block("5건 보고, 4곳 IT 시스템 침해. 핵심기반시설 운영사 3곳 중 2곳 침해, 큰 서비스 중단은 미보고. 피해 기관명·규모 미확인",
                        THN_CH, "2026-11-27"),
        "remediation": block("인터넷 노출 시스템 24시간 내 보안 업데이트, 즉시 단절·격리, 노출 최소화·MFA 적용, 로그 상관분석·행위 모니터링",
                             BACS, "2026-11-24"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-24",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BACS,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BACS,
        "penalties": [],
        "stages": [
            stage("discovered", "NCSC에 첫 신고 접수", "2026-11-24", "2026-11-24",
                  "최근 며칠 사이 AI 에이전트 공격 피해 5건 보고, 첫 공식 확인", BACS),
            stage("disclosed", "NCSC 권고 발표", "2026-11-24", "2026-11-24",
                  "에이전틱 공격 프레임워크 위협과 대응 권고 공개", BACS),
        ],
        "sources": [
            src("스위스 NCSC(BACS) — Cyberattacks involving AI agents: First confirmed cases in Switzerland", BACS, "2026-11-24", "공식"),
            src("The Hacker News — Switzerland Confirms AI-Assisted Cyberattacks Breached Critical Infrastructure Operators", THN_CH, "2026-11-27", "언론"),
        ],
        "aliases": ["스위스 NCSC", "Switzerland", "AI 에이전트 공격", "BACS"],
        "incident_category": "breach",
    },
    {
        "incident_id": "1password-2026",
        "org": "1Password",
        "org_en": "AgileBits Inc. (1Password)",
        "region": "overseas",
        "country": "CA",
        "industry": "비밀번호 관리·보안 소프트웨어",
        "case_number": None,
        "case_number_note": "기관이 공개한 사건번호는 확인되지 않습니다(1Password 사고 안내 2026-11-25).",
        "vector_type": "credential",
        "headline": "직원 GitHub 계정 탈취로 백엔드에 악성코드 주입 — 고객 계정 정보 일부 유출",
        "summary": "1Password는 2026년 11월 25일 백엔드 시스템 보안 사고를 공개하고 고객 볼트는 영향을 받지 않았다고 밝혔습니다. 11월 19일 직원의 회사 GitHub 계정이 공격자에게 넘어간 정황을 인지했고, 공격자는 이 계정으로 소스코드에 접근하고 백엔드 서비스에 악성 코드를 주입해 일부 고객의 관리 데이터를 내려받았습니다. 유출된 정보는 이름·이메일, 계정·사용자 식별자와 생성·마지막 로그인 시각, 공개키, SRP 파라미터, 초대·프로비저닝·계정 복구 메일에 담긴 토큰 등 비밀이 아닌 계정 메타데이터입니다. 비밀번호·비밀키·복구 키 등 볼트 내용은 접근되지 않았습니다. 회사는 GitHub 계정 비활성화, 탈취 토큰 폐기, CI/CD·엔드포인트 통제 강화, 내부 자격증명 교체를 완료했습니다.",
        "vector": block("직원의 회사 GitHub 계정 탈취, 소스코드 접근과 백엔드 서비스 악성코드 주입",
                        ONEPASSWORD, "2026-11-25"),
        "cause": block("직원 GitHub 계정이 어떻게 탈취됐는지, 침입 시점과 탐지 경과는 공개되지 않음(미확인)",
                       THN_1P, "2026-11-26"),
        "impact": block("일부 고객의 이름·이메일·계정 식별자·로그인 시각·공개키·SRP 파라미터·초대/복구 메일 토큰 등 비밀 아닌 메타데이터. 볼트·비밀번호·복구키는 미접근",
                        ONEPASSWORD, "2026-11-25"),
        "remediation": block("영향 GitHub 계정 비활성화, 탈취 토큰 폐기, GitHub·CI/CD·엔드포인트 통제 강화, 서비스 정상 버전 복구, 내부 자격증명 회전, 초대·복구 코드 6자리→10자 확대",
                             ONEPASSWORD, "2026-11-25"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-11-19",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-25",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "복구 확인",
        "incident_status_source_url": ONEPASSWORD,
        "incident_status_checked_on": CHECKED,
        "regulatory_status": "미확인",
        "regulatory_status_source_url": ONEPASSWORD,
        "penalties": [],
        "stages": [
            stage("discovered", "직원 GitHub 계정 탈취 조사 착수", "2026-11-19", "2026-11-19",
                  "회사 GitHub 계정 비인가 접근 정황 인지, 조사 시작", ONEPASSWORD),
            stage("disclosed", "보안 사고 안내 공개", "2026-11-25", "2026-11-25",
                  "백엔드 침해·고객 계정 정보 일부 유출과 조치 공개, 볼트 미영향", ONEPASSWORD),
            stage("recovered", "서비스 정상화·자격증명 회전", "2026-11-25", "2026-11-25",
                  "영향 서비스 정상 버전 복구, 내부 자격증명 회전 완료, 앱·서비스 정상 동작", ONEPASSWORD),
        ],
        "sources": [
            src("1Password — Update on a security incident involving 1Password's backend systems", ONEPASSWORD, "2026-11-25", "공식"),
            src("The Hacker News — 1Password Hacked, Customer Data and Source Code Stolen", THN_1P, "2026-11-26", "언론"),
        ],
        "aliases": ["1Password", "원패스워드", "AgileBits"],
        "incident_category": "breach",
    },
]


def main():
    with open(PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    existing = {i["incident_id"] for i in incidents}
    added = []
    for item in NEW:
        if item["incident_id"] in existing:
            continue
        incidents.append(item)
        added.append(item["incident_id"])

    breach = sum(1 for i in incidents if i.get("incident_category") == "breach")
    regulatory = sum(1 for i in incidents if i.get("incident_category") == "regulatory")
    meta = data["meta"]
    meta["description"] = ("기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 규제·이전 위반 사례 %d건(합계 %d건), "
                           "그리고 일일 공시 수집 결과를 함께 보는 아카이브." % (breach, regulatory, len(incidents)))
    meta["curated_note"] = ("수록 %d건은 2026-11-29에 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문)과 "
                            "기업 공지, 교차 확인한 언론 보도를 직접 열람해 확인했습니다. "
                            "원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시합니다. "
                            "규제·이전 위반 사례 %d건은 유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. "
                            "국내 사례는 개인정보보호위원회 보도자료 nttId와 기관·기업 공지를, 해외 공시는 SEC EDGAR 8-K와 ICO 결정문, "
                            "각국 규제기관·기업 공지를 근거로 삼았습니다. "
                            "2026년에 조사가 시작돼 아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다."
                            % (len(incidents), regulatory))
    with open(PATH, "w", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print("added %d: %s" % (len(added), ", ".join(added)))
    print("total %d (breach %d / regulatory %d)" % (len(incidents), breach, regulatory))


if __name__ == "__main__":
    main()
