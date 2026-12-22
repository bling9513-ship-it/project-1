# -*- coding: utf-8 -*-
"""2026-12-23 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

추가 원칙
  - 원문(기사·기관 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 언론 보도 단계만 확인된 건은 evidence_level='press_unconfirmed', sources는 '언론'만.
  - 일반 취약점 경보·제품 홍보·단순 지원사업 공지·공식 확인 전 '주장'만 있는 건은 넣지 않는다.
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
TODAY = "2026-12-23"


def stage(key, label, date, detail, url, date_label=None):
    return {
        "key": key,
        "label": label,
        "date": date,
        "date_label": date_label if date_label is not None else (date or "미확인"),
        "detail": detail,
        "source_url": url,
    }


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def press_src(label, url, date, kind="언론"):
    return {"label": label, "url": url, "date": date, "kind": kind}


NEW = []

# 1) 마이풀(이카이스) — 업체용 관리시스템·강의 검색 기능 침해로 회원 정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210447"
NEW.append({
    "incident_id": "mypool-2026",
    "org": "이카이스(주)(외국어 학습 플랫폼 마이풀)",
    "org_en": "MYPOOL (Ikis)",
    "region": "domestic",
    "country": "KR",
    "industry": "외국어 학습·에듀테크",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 이카이스가 2026-12-17 공식 홈페이지에 게시한 '개인정보 유출 안내 및 사과' 공지 내용을 전한 데일리시큐 보도(2026-12-23 01:35 업데이트)로 확인했습니다.",
    "vector_type": "web",
    "headline": "외국어 학습 플랫폼 '마이풀' 해킹 — 회원 비밀번호·로그인 토큰·학습 기록 유출",
    "summary": "외국어 학습 플랫폼 마이풀(MYPOOL)을 운영하는 이카이스(주)가 외부 해킹 공격으로 회원 개인정보가 유출된 사실을 확인했습니다. 회사는 2026년 12월 17일 공식 홈페이지에 '개인정보 유출 안내 및 사과' 공지문을 게시하고 사고 경위와 유출 항목, 대응 조치를 공개했습니다. 회사에 따르면 10월 6일부터 7일까지 외부 공격자가 위조된 로그인 정보를 이용해 업체용 관리시스템에 접속해 회원 목록을 무단 조회했고, 이 과정에서 이메일·이름·닉네임·휴대전화 번호·소속 업체·가입 경로·회원 유형 및 상태·가입일 등이 유출됐습니다. 일부 회원은 로그인 방식·알림 설정·프로필 사진·이용권 정보도 포함됐으며 이 조회에서는 비밀번호가 유출 항목에 포함되지 않았습니다. 10월 15일부터 30일까지 발생한 또 다른 공격에서는 강의 검색 기능의 보안 취약점이 악용돼 유출 범위가 확대됐습니다. 이 기간의 유출 정보에는 이메일·이름·닉네임·전화번호·회원번호·가입 및 계정 정보·소속·프로모션 코드·파트너 정보·학습 기록 및 설정·기기·푸시 알림 정보·프로필 사진·개인정보 동의 기록·SNS 로그인 연결 정보·로그인 토큰·비밀번호 등이 포함됐습니다. 10월 15일과 18일에는 업체용 관리시스템의 학습 현황 화면에 대한 무단 조회로 일부 기업 소속 회원의 닉네임·이메일·등록 코드·수강 강의 수·학습 시간 등이 유출됐습니다. 실제 유출 항목은 회원별로 차이가 있습니다. 이카이스는 10월 비인가 정보 조회 기록을 12월 16일 확인(최초 비인가 조회 10월 6일부터 71일 후)하고 사고 확인 당일 해당 시스템의 접근을 제한하고 강의 검색 기능을 수정했으며, 17일에는 로그인 보안을 강화하고 개인정보보호위원회와 한국인터넷진흥원(KISA)에 신고했습니다. 피해 회원에게 이메일·카카오 알림톡·문자메시지로 개별 통지하고 있으며 연락이 닿지 않는 회원을 위해 홈페이지에도 공지를 게시했습니다. 회사는 마이풀 계정 비밀번호와 동일한 비밀번호를 쓰는 다른 서비스의 비밀번호를 함께 변경하고 마이풀을 사칭한 전화·문자·이메일을 주의하라고 당부했으며, 정확한 개인정보 유출 범위는 아직 조사 중입니다.",
    "vector": block("위조된 로그인 정보로 업체용 관리시스템 접속(10월 6~7일), 강의 검색 기능 보안 취약점 악용(10월 15~30일), 학습 현황 화면 무단 조회(10월 15일·18일)", u, TODAY),
    "cause": block("위조된 로그인 정보 사용·강의 검색 기능 취약점 악용 — 구체 취약점 미공개", u, TODAY),
    "impact": block("전체 피해 규모 미공개. 이메일·이름·닉네임·전화번호·회원번호·소속·학습 기록·로그인 토큰·비밀번호 등(회원별 상이), 일부 기업 회원 학습 기록 포함", u, TODAY),
    "remediation": block("12-16 시스템 접근 제한·강의 검색 기능 수정, 12-17 로그인 보안 강화·개인정보위·KISA 신고, 이메일·카카오 알림톡·문자 개별 통지·홈페이지 공지, 비밀번호 변경·피싱 주의 당부", u, TODAY),
    "occurred_date": "2026-10-06",
    "occurred_precision": "day",
    "discovered_date": "2026-12-16",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-23 01:35 업데이트, 길민권 기자) 보도를 직접 열람했습니다. 이카이스 공식 홈페이지 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·인지 일자, 유출 항목, 조치는 보도에 인용된 회사 공지를 근거로 삼았습니다. 전체 피해 규모는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "위조 로그인 정보로 업체용 관리시스템 접속", "2026-10-06", "위조된 로그인 정보로 업체용 관리시스템에 접속해 회원 목록 무단 조회(10월 6~7일)", u),
        stage("expansion", "강의 검색 기능 취약점 악용 — 유출 범위 확대", "2026-10-15", "강의 검색 기능 보안 취약점 악용(10월 15~30일), 학습 현황 화면 무단 조회(10월 15일·18일)", u),
        stage("noticed", "10월 비인가 조회 기록 확인", "2026-12-16", "최초 조회 71일 후 확인, 당일 시스템 접근 제한·강의 검색 기능 수정", u),
        stage("disclosed", "홈페이지 공지·개인정보위·KISA 신고", "2026-12-17", "로그인 보안 강화, 개인정보보호위원회·한국인터넷진흥원 신고, 공지 게시", u),
        stage("notified", "피해 회원 개별 통지", "", "이메일·카카오 알림톡·문자메시지 개별 통지, 비밀번호 변경·피싱 주의 당부", u),
    ],
    "sources": [
        press_src("데일리시큐 — 외국어 학습 플랫폼 '마이풀' 해킹…회원 개인정보·비밀번호·로그인 토큰 유출", u, "2026-12-23"),
        press_src("데일리시큐 — 외국어 학습 플랫폼 '마이풀' 해킹…회원 개인정보·비밀번호·로그인 토큰 유출(01:31 송고)", "https://www.dailysecu.com/news/articleView.html?idxno=210446", "2026-12-23"),
    ],
    "aliases": ["마이풀", "MYPOOL", "이카이스", "마이풀 해킹"],
})

# 2) 롤렉스 — 스위스 본사 IT시스템 침해로 각국 고객 개인정보 유출 가능성
u = "https://www.dailysecu.com/news/articleView.html?idxno=210441"
u2 = "https://www.boannews.com/news/articleView.html?idxno=148181"
NEW.append({
    "incident_id": "rolex-2026",
    "org": "롤렉스(Rolex SA)·한국로렉스",
    "org_en": "Rolex SA (Rolex Korea)",
    "region": "overseas",
    "country": "CH",
    "industry": "명품 시계·소매",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 롤렉스 본사 공지와 한국로렉스 고객 안내문(2026-12-22)을 전한 보안뉴스·데일리시큐 보도(2026-12-22)로 확인했습니다.",
    "vector_type": "system",
    "headline": "스위스 본사 IT시스템 침해 — 한국 고객 포함 각국 고객 개인정보 유출 가능성",
    "summary": "스위스 명품 시계 제조기업 롤렉스(Rolex SA)가 2026년 12월 초 외부 제3자의 자사 IT시스템 무단 접근과 데이터 외부 반출을 확인하고, 지난 18일부터 개인정보 유출 피해 가능성이 있는 각국 고객에게 개별 통지를 시작했습니다. 이 사고는 한국법인이 독립적으로 운영하는 시스템이 아니라 스위스 본사가 각국 법인을 위해 운영하는 IT시스템에서 발생했으며, 한국로렉스도 22일 국내 고객에게 개인정보 유출 관련 안내를 전달한 것으로 파악됐습니다. 국내 고객의 유출 가능 개인정보는 성명·생년월일·전화번호·주소·이메일 등이고, 해외 고객 통지문에는 소셜미디어 프로필과 행사 운영에 필요한 정보 등이 추가로 명시됐습니다(실제 유출 항목은 국가·고객별로 차이). 롤렉스는 비밀번호와 은행 관련 정보에는 공격자가 접근하지 않았다고 설명했습니다. 전체 피해 인원, 데이터 반출 규모, 침해 시스템의 구체적인 종류, 최초 침투 시점과 악용 취약점은 공개되지 않았습니다. 롤렉스는 사고 확인 후 침해된 시스템을 격리하고 접근 인증정보를 변경했으며 외부 사이버보안 전문기관을 투입해 조사했고, 스위스 연방 데이터보호·정보위원회(FDPIC)를 비롯한 감독기관에 통보했습니다. 현재까지 유출된 개인정보가 악용된 정황은 확인되지 않았으며, 롤렉스나 한국로렉스를 사칭한 피싱·사회공학적 공격에 주의하고 비밀번호나 은행 정보, 금전을 요구하지 않는다고 당부했습니다. 한국로렉스가 스위스 본사로부터 최초 사고 사실을 통보받은 시점과 국내 개인정보보호위원회·KISA 신고 여부는 확인되지 않았습니다.",
    "vector": block("외부 제3자에 의한 스위스 본사 IT시스템 무단 접근·데이터 반출(구체 경로 미공개)", u, TODAY),
    "cause": block("구체적인 침투 경로·악용 취약점 미공개 — 외부 전문기관 조사 중", u2, TODAY),
    "impact": block("전체 피해 인원 미공개(한국 고객 포함 각국 고객 통지). 국내 고객 유출 가능 항목: 성명·생년월일·전화번호·주소·이메일(해외 통지문은 소셜미디어 프로필·행사 운영 정보 등 추가). 비밀번호·은행 정보 미접근", u2, TODAY),
    "remediation": block("침해 시스템 격리·인증정보 변경·외부 보안기관 조사, FDPIC 등 감독기관 통보, 12-18부터 고객 개별 통지, 피싱·사칭 주의 당부", u, TODAY),
    "occurred_date": "2026-12",
    "occurred_precision": "month",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-18",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-22 19:32, 길민권 기자)와 보안뉴스(2026-12-22 17:52, 강현주 기자) 보도를 직접 열람했습니다. 롤렉스·한국로렉스 안내문 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시기·유출 가능 항목·조치는 보도에 인용된 한국로렉스 안내문과 롤렉스 홈페이지 공지를 근거로 삼았습니다. 피해 규모·최초 침투 시점·취약점은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "스위스 본사 IT시스템 무단 접근·데이터 반출", "", "2026년 12월 초 외부 제3자가 스위스 본사 IT시스템에 무단 접근해 데이터 반출", u),
        stage("disclosed", "각국 고객 개별 통지 시작", "2026-12-18", "개인정보 유출 피해 가능성 고객에게 개별 통지 시작", u),
        stage("notified", "한국로렉스 국내 고객 안내", "2026-12-22", "한국로렉스가 국내 고객에게 개인정보 유출 관련 안내 전달", u2),
    ],
    "sources": [
        press_src("데일리시큐 — 스위스 롤렉스 본사 해킹…한국 고객도 개인정보 유출 피해", u, "2026-12-22"),
        press_src("보안뉴스 — 명품 시계 롤렉스, 국내 고객 개인정보 유출... 본사 시스템 무단 접근", u2, "2026-12-22"),
    ],
    "aliases": ["롤렉스", "Rolex", "한국로렉스", "롤렉스 해킹"],
})

# 3) 아디안 — 글로벌 사모펀드 운용사 CRM 무단 접근
u = "https://www.dailysecu.com/news/articleView.html?idxno=210442"
NEW.append({
    "incident_id": "ardian-2026",
    "org": "아디안(Ardian)",
    "org_en": "Ardian",
    "region": "overseas",
    "country": "FR",
    "industry": "사모펀드·자산운용",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 아디안이 공식 홈페이지에 공개한 한국어 개인정보 유출 가능성 안내문 내용을 전한 데일리시큐 보도(2026-12-22 19:38)로 확인했습니다.",
    "vector_type": "system",
    "headline": "사모펀드 운용사 아디안 CRM 무단 접근 — 한국 정보주체 포함 개인정보 유출 가능성",
    "summary": "프랑스에 본사를 둔 글로벌 사모투자 운용사 아디안(Ardian)은 2026년 12월 17일 오전 8시 50분(파리 현지시간) 권한 없는 제3자가 자사 고객관계관리시스템(CRM)에 무단으로 접근한 사실을 인지하고 외부 사이버보안 전문가를 투입해 침해 경위와 피해 범위를 조사하고 있다고 밝혔습니다. 아디안은 한국에 소재한 정보주체의 개인정보도 영향을 받았을 가능성이 있다며 공식 홈페이지에 한국어 개인정보 유출 가능성 안내문을 공개했습니다. 공식적으로 밝힌 유출 가능 개인정보는 성명, 직급, 업무상 연락처 정보(이메일 주소 등), 이메일 서신 등이며 구체적으로 어떤 개인정보가 영향을 받았는지는 아직 확인되지 않았습니다. 전체 피해 인원, 국내 정보주체 피해 규모, 최초 침입 시점, 악용 취약점, 실제 데이터 반출 여부는 공개되지 않았습니다. 아디안은 사고 인지 직후 CRM 접근을 제한하고 추가 침해 방지를 위한 보안 강화 조치를 실시했습니다. 회사는 자사를 사칭한 이메일·전화·메시지에 주의하고 링크 클릭·첨부파일 열람을 피하라고 당부했습니다. 이메일 서신이 실제 유출될 경우 거래 맥락을 악용한 기업 이메일 침해(BEC), 투자금 송금·계좌 변경 사칭 등 표적형 피싱으로 이어질 수 있다는 우려가 제기됐습니다.",
    "vector": block("권한 없는 제3자의 고객관계관리시스템(CRM) 무단 접근(구체 경로 미공개)", u, TODAY),
    "cause": block("최초 침입 시점·악용 취약점 미공개 — 외부 사이버보안 전문가 조사 중", u, TODAY),
    "impact": block("전체 피해 인원·국내 피해 규모 미공개. 유출 가능 항목: 성명·직급·업무상 연락처(이메일 등)·이메일 서신. 실제 영향 범위 미확인", u, TODAY),
    "remediation": block("CRM 접근 제한, 외부 사이버보안 전문가 조사, 추가 침해 방지 보안 강화, 사칭 이메일·전화 주의 당부", u, TODAY),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": "2026-12-17",
    "discovered_precision": "day",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-22 19:38, 길민권 기자) 보도를 직접 열람했습니다. 아디안 공식 홈페이지 안내문 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "인지 시각·유출 가능 항목·조치는 보도에 인용된 아디안 안내문을 근거로 삼았습니다. 전체 피해 인원·최초 침입 시점·취약점은 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("noticed", "CRM 무단 접근 인지", "2026-12-17", "파리 현지시간 오전 8시 50분 권한 없는 제3자의 CRM 무단 접근 인지, 접근 제한·외부 전문가 조사 착수", u),
        stage("response", "보안 강화·피싱 주의 당부", "", "추가 침해 방지 보안 강화, 사칭 이메일·전화 주의 당부", u),
    ],
    "sources": [
        press_src("데일리시큐 — 글로벌 사모펀드 운용사 아디안 해킹…한국 고객 개인정보 유출 가능성", u, "2026-12-22"),
    ],
    "aliases": ["아디안", "Ardian", "아디안 해킹", "Ardian data breach"],
})

# 4) 미국 우편공사(USPS) — 협박조직 '더 카발' 게시 후 침해 확인
u = "https://www.bleepingcomputer.com/news/security/usps-confirms-cyberattack-after-the-cabal-claims-data-theft/"
NEW.append({
    "incident_id": "usps-2026",
    "org": "미국 우편공사(USPS)",
    "org_en": "United States Postal Service (USPS)",
    "region": "overseas",
    "country": "US",
    "industry": "우정·공공",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. USPS가 BleepingComputer에 보낸 성명을 전한 보도(2026-12-22 10:36)로 확인했습니다.",
    "vector_type": "system",
    "headline": "데이터 탈취 협박조직 '더 카발' 게시 후 미 우편공사 침해 확인 — 격리·조치 완료, 유출 여부 비공개",
    "summary": "데이터 탈취·협박 조직 '더 카발(The Cabal)'이 미 우편공사(USPS)를 협박 사이트에 올리고 고객·임직원·재무 데이터를 탈취했다고 주장한 가운데, USPS는 BleepingComputer에 보안 사고를 확인했습니다. USPS는 의심스러운 활동을 식별하자 즉시 사고 대응 절차를 가동해 조사·격리·복구 조치를 취했고 사고는 격리됐으며 시스템은 정상 운영 중이라고 밝혔습니다. 조사 결과 기업 전반에 대한 광범위한 공격 징후는 없다고 합니다. 더 카발은 12월 19일 USPS를 협박 사이트에 올리며 고객 기록, 주소, 임직원 디렉터리, 우표 거래, 수표 결제 기록과 수천 건의 자격증명(평문 비밀번호 약 5,700건 포함)을 탈취했다고 주장했고, 유출 샘플을 담은 7.7MB 압축파일 공개 대가로 금전을 요구했습니다. BleepingComputer는 해커의 주장을 독립적으로 검증하지 못했고 USPS는 데이터 탈취 여부를 확인하지 않았습니다. 더 카발은 최근 DoorDash와 스위스 식품·음료 기업 네슬레 침해를 주장한 비교적 새로운 협박 조직입니다. 이번 사고가 최근 미 정부기관 대상 공격(법무부 긴급통신시스템 침해 등)과 연관됐는지, AI 도구가 사용됐는지는 불분명합니다.",
    "vector": block("침해 경로 미공개 — USPS는 의심 활동 식별 즉시 대응 절차 가동·격리 완료라고만 확인", u, TODAY),
    "cause": block("침해 경로·공격자 연계 여부 미확인", u, TODAY),
    "impact": block("USPS는 데이터 유출 여부 미확인. 협박 조직 더 카발은 고객 기록·주소·임직원 디렉터리·우표 거래·수표 결제 기록·자격증명 수천 건(평문 비밀번호 약 5,700건 포함) 탈취 주장(미검증)", u, TODAY),
    "remediation": block("의심 활동 식별 즉시 사고 대응 절차 가동, 조사·격리·복구 조치, 시스템 정상 운영, 광범위 공격 징후 없음", u, TODAY),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-22 10:36, Lawrence Abrams) 보도를 직접 열람했습니다. USPS 성명은 보도에 인용된 형태로만 확인해 언론 보도 단계로 구분했습니다.",
    "source_note": "USPS 성명과 더 카발 주장은 보도에 인용된 내용을 근거로 삼았고, 해커 주장은 미검증임을 함께 적었습니다. 사고 발생·인지 시점, 유출 규모는 USPS가 밝히지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("extortion", "더 카발, 협박 사이트에 USPS 게시·데이터 탈취 주장", "2026-12-19", "고객 기록·주소·임직원 디렉터리·우표 거래·수표 결제 기록·자격증명 수천 건 탈취 주장, 7.7MB 압축파일 공개 대가 요구", u),
        stage("disclosed", "USPS, BleepingComputer에 사고 확인", "2026-12-22", "의심 활동 식별 즉시 대응 절차 가동·격리·복구 조치, 시스템 정상 운영, 데이터 탈취 여부는 미확인", u),
    ],
    "sources": [
        press_src("BleepingComputer — USPS confirms cyberattack after 'The Cabal' claims data theft", u, "2026-12-22"),
    ],
    "aliases": ["USPS", "미국 우편공사", "United States Postal Service", "The Cabal", "더 카발", "USPS cyberattack"],
})

# 5) 손보재팬 — 위탁 설문시스템 서버 무단 접근, 최대 2,757만 건 노출 가능
u = "https://www.bleepingcomputer.com/news/security/insurance-giant-sompo-warns-of-breach-exposing-276-million-records/"
NEW.append({
    "incident_id": "sompo-2026",
    "org": "손보재팬(Sompo Japan Insurance)·스칼라커뮤니케이션즈(Scala Communications)",
    "org_en": "Sompo Japan Insurance / Scala Communications",
    "region": "overseas",
    "country": "JP",
    "industry": "손해보험",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 손보재팬 업데이트(2026-12-21)와 손보재팬·스칼라 관련 보도를 전한 BleepingComputer 기사(2026-12-22 17:32)로 확인했습니다.",
    "vector_type": "system",
    "headline": "위탁 설문시스템 서버 무단 접근 — 고객 정보 최대 2,757만 건 노출 가능",
    "summary": "일본 대형 손해보험사 손보재팬(Sompo Japan Insurance)은 2026년 12월 4일 위탁 서비스 제공사 스칼라커뮤니케이션즈(Scala Communications)가 운영하는 'i-entry' 설문 시스템 서버에 대한 무단 접근으로 고객 정보 최대 2,757만 건이 노출됐을 가능성이 있다고 밝혔습니다. 손보재팬은 12월 7일 고객 정보 유출 가능성을 처음 공지했고, 12월 21일자 최신 업데이트에서 잠재적으로 영향받은 데이터 유형을 공개했습니다. 계약자 성명·연락처·생년월일·증권번호를 담은 1,162만 건, 계약자 성명·연락처·증권번호 239만 건, 피보험자 성명·연락처·증권번호 228만 건, 건강 정보를 포함할 수 있는 자유 서술 설문 응답 96만 건, 기타 조합 3,000건, 증권번호 미상 62만 건, 손보재팬 DB와 교차 대조 없이는 개인 식별이 불가능한 정보 970만 건입니다. 은행 계좌 정보, 신용카드 정보, 일본 국민 식별번호는 노출되지 않았다고 합니다. 이번 사고는 2026년 10월 7일 같은 스칼라가 운영하는 'i-ask' 고객 문의 시스템이 침해됐던 사고와는 별건입니다. 손보재팬은 내부 시스템은 침해되지 않았고 노출 데이터가 공개되거나 오용됐다는 증거는 아직 없다고 밝혔으며, 조사는 계속 중이고 영향을 확인한 고객에게 직접 통지할 예정입니다. 현재까지 랜섬웨어 조직이 책임을 주장하지 않았습니다.",
    "vector": block("위탁사 스칼라커뮤니케이션즈의 'i-entry' 설문 시스템 서버 무단 접근(구체 경로 미공개)", u, TODAY),
    "cause": block("침해 경로·악용 취약점 미공개 — 조사 중", u, TODAY),
    "impact": block("최대 2,757만 건 노출 가능: 계약자 정보 1,162만 건·239만 건, 피보험자 228만 건, 자유 서술 설문 응답 96만 건(건강 정보 포함 가능), 기타 3,000건, 증권번호 미상 62만 건, 교차 대조 필요 정보 970만 건. 계좌·신용카드·일본 국민 식별번호 미노출", u, TODAY),
    "remediation": block("12-07 유출 가능성 공지, 조사 지속, 영향 고객 직접 통지 예정, 외부 서비스 보안관리 체계 강화 약속", u, TODAY),
    "occurred_date": "2026-12-04",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-07",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-22 17:32, Bill Toulas) 보도를 직접 열람했습니다. 손보재팬 업데이트 PDF 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·공지일·데이터 유형·규모는 보도에 인용된 손보재팬 업데이트를 근거로 삼았습니다. 발견일·공격 주체는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "위탁 'i-entry' 설문 시스템 서버 무단 접근", "2026-12-04", "스칼라커뮤니케이션즈가 운영하는 설문 시스템 서버에 무단 접근", u),
        stage("disclosed", "손보재팬, 고객 정보 유출 가능성 첫 공지", "2026-12-07", "고객 정보 유출 가능성 공지", u),
        stage("updated", "최신 업데이트 — 최대 2,757만 건 잠재 영향 확인", "2026-12-21", "데이터 유형별 규모 공개(계약자 1,162만·239만, 피보험자 228만, 설문 응답 96만 등)", u),
    ],
    "sources": [
        press_src("BleepingComputer — Insurance giant Sompo warns of breach exposing 27.6 million records", u, "2026-12-22"),
    ],
    "aliases": ["손보재팬", "Sompo", "Sompo Japan", "스칼라커뮤니케이션즈", "Scala Communications", "i-entry"],
})

# 6) 디커데이터 — 마이크로소프트 CSP 관리 환경 침해
u = "https://www.bleepingcomputer.com/news/security/hackers-breach-microsoft-cloud-partner-environments-at-dicker-data/"
NEW.append({
    "incident_id": "dicker-data-2026",
    "org": "디커데이터(Dicker Data)",
    "org_en": "Dicker Data",
    "region": "overseas",
    "country": "AU",
    "industry": "IT 유통·클라우드 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 디커데이터 성명과 회사 블로그를 전한 BleepingComputer 보도(2026-12-22 16:25)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "마이크로소프트 CSP 관리 환경 침해 — 탈취 자격증명·임시 액세스 패스로 MFA 우회, 파트너 테넌시 62곳 표적",
    "summary": "호주 최대 IT 유통기업 중 하나인 디커데이터(Dicker Data)는 해커가 자사의 마이크로소프트 클라우드 솔루션 공급자(CSP) 관리 환경을 침해해 여러 테넌시에 접근한 사실을 확인했습니다. 침입은 2026년 12월 19일에서 20일 사이에 발생했고 53개 파트너가 관리하는 62개 테넌시가 표적이 됐습니다. 디커데이터는 공격자가 탈취한 자격증명으로 파트너의 마이크로소프트 서비스를 관리하는 환경에 로그인했고, 마이크로소프트 로그인 기능인 임시 액세스 패스(Temporary Access Pass)를 이용해 테넌시 전반에 적용된 다중 인증(MFA)을 우회했으며, 위임된 관리자 접근 권한으로 영향을 받은 테넌시에 사용자 계정을 만들고 관리자 권한을 부여하고 사용자 비밀번호를 재설정했다고 밝혔습니다. 공격자는 여러 테넌시에 성공적으로 접근했지만 아직 데이터 탈취·유출 증거는 발견되지 않았고, 내부 시스템·빌링 플랫폼·웹사이트는 영향받지 않았습니다. 디커데이터는 영향을 받은 모든 파트너에게 직접 통지했고 활성 세션 회수, 계정 자격증명 교체, 임시 액세스 패스 생성 일시 중지, 관리자 통제 강화 조치를 취했습니다. 회사는 공격자가 악성 관리자 계정이나 앱 등록을 통해 지속적 접근을 확보했을 수 있다고 경고하며 파트너에게 무단 계정·권한 변경·앱 등록·비밀번호 재설정·인증 설정 변경 여부를 점검하라고 권고했습니다. 침해 지표로 zz·zed·gdapops로 시작하는 사용자명, Azure CLI 애플리케이션 ID, IP 대역 38.179.74.0/24·149.126.93.0/24·154.64.155.0/24와 특정 user-agent가 공유됐습니다.",
    "vector": block("탈취 자격증명으로 CSP 관리 환경 로그인 — 임시 액세스 패스(TAP)로 MFA 우회 후 위임된 관리자 권한 악용", u, TODAY),
    "cause": block("탈취 자격증명 확보 경로 미공개", u, TODAY),
    "impact": block("파트너 53곳이 관리하는 테넌시 62곳 표적, 여러 테넌시 접근 확인. 데이터 탈취·유출 증거는 아직 없음. 내부 시스템·빌링·웹사이트 미영향", u, TODAY),
    "remediation": block("영향 파트너 직접 통지, 활성 세션 회수·자격증명 교체·TAP 생성 일시 중지·관리자 통제 강화, 파트너에 테넌트 점검 권고, 침해 지표 공유", u, TODAY),
    "occurred_date": "2026-12-19",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-22 16:25, Bill Toulas) 보도를 직접 열람했습니다. 디커데이터 성명·블로그 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 기간·표적 테넌시 수·조치는 보도에 인용된 디커데이터 성명을 근거로 삼았습니다. 침입 발견 시점·자격증명 탈취 경로는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "마이크로소프트 CSP 관리 환경 침해", "2026-12-19", "12월 19~20일 탈취 자격증명·임시 액세스 패스로 MFA 우회, 파트너 53곳의 테넌시 62곳 표적", u),
        stage("response", "세션 회수·자격증명 교체·TAP 생성 중지", "", "활성 세션 회수, 계정 자격증명 교체, 임시 액세스 패스 생성 일시 중지, 관리자 통제 강화, 영향 파트너 통지", u),
        stage("disclosed", "회사 확인·보도", "2026-12-22", "디커데이터 침해 확인, 파트너에 테넌트 점검 권고·침해 지표 공유", u),
    ],
    "sources": [
        press_src("BleepingComputer — Hackers breach Microsoft Cloud Partner environments at Dicker Data", u, "2026-12-22"),
    ],
    "aliases": ["디커데이터", "Dicker Data", "Dicker Data breach", "CSP 관리 환경"],
})

# 7) W3C — 공개 HTML 검증기(Nu HTML Checker) 취약점으로 내부 침해
u = "https://thehackernews.com/2026/12/hacker-breaches-w3c-via-critical-html.html"
NEW.append({
    "incident_id": "w3c-2026",
    "org": "월드와이드웹 컨소시엄(W3C)",
    "org_en": "World Wide Web Consortium (W3C)",
    "region": "overseas",
    "country": "US",
    "industry": "인터넷 표준화·비영리",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. W3C 사고 보고와 Nu HTML Checker 유지관리자 보안 권고를 전한 The Hacker News 보도(2026-12-22)로 확인했습니다.",
    "vector_type": "web",
    "headline": "공개 HTML 검증기(Nu HTML Checker) 취약점으로 내부 침해 — 계정 비밀번호 해시·임직원 메일함 등 유출",
    "summary": "웹 표준화 기구 월드와이드웹 컨소시엄(W3C)은 공개 HTML 검증기(Nu HTML Checker)를 통한 공격자 침입으로 네트워크가 침해돼 모든 계정 비밀번호를 재설정했다고 2026년 12월 21일 밝혔습니다. 공격자는 12월 19~20일 침투해 32시간 동안 내부 시스템을 이동한 뒤 차단됐습니다. W3C는 공격자가 임직원·이사회 메일함 일부와 회원 기록, 내부 문서, 소스 코드를 읽거나 복사할 수 있었고, 계정 자격증명 저장 디렉터리를 복사해 비밀번호 해시를 가져갔으며 해시는 오프라인 공격이 가능하다고 밝혔습니다. 취약점은 검증기 뒤의 오픈소스 소프트웨어 Nu HTML Checker의 결함으로, 로그인이나 사용자 상호작용 없이 검증기 웹 서비스에 요청을 보낼 수 있는 누구나 서버에서 명령을 실행할 수 있는 치명적 취약점(CVSS 9.8, GHSA-h42g-x9f9-rgvr, CVE 없음)입니다. 검증기 유지관리자는 12월 22일 버전 26.12.22로 수정본을 공개하고 자체 운영 중인 검증기를 업그레이드하라고 권고했습니다. 공격자는 이 결함으로 검증기 서버에서 명령을 실행하고 SSH 키·시스템 비밀번호·설정·백업 시스템 자격증명을 이용해 더 깊이 이동했으며, W3C가 만들지 않은 액세스 토큰 경고로 다음 날 침입을 발견해 당일 차단했습니다. 공격자는 탈취 메일에서 결제·은행·암호화폐 용어를 검색해 금전 목적을 시사했지만 정보가 오용됐다는 증거는 아직 없습니다. W3C는 명세·공개 문서는 변경되지 않았고 공격자가 자사 시스템에서 메일을 보낸 증거도 없다고 확인했습니다. W3C는 모든 시스템 자격증명 교체(DB 비밀번호부터 TLS 인증서까지), 영향 서버 정리·재구축, 인터넷 콘텐츠를 처리하는 서비스 격리, 비밀 관리 도구 도입과 이상 활동 경보 강화를 계획 중입니다. 검증기와 5개 검사 서비스는 현재 오프라인 상태입니다. 영향받은 계정·메일함·기록 수와 공격 주체는 공개되지 않았습니다.",
    "vector": block("Nu HTML Checker 스키마 처리 결함으로 원격 명령 실행 — SSH 키·시스템 비밀번호로 내부 이동", u, TODAY),
    "cause": block("Nu HTML Checker가 요청이 지정한 스키마를 가져와 컴파일하는 결함(GHSA-h42g-x9f9-rgvr, CVSS 9.8, CVE 없음) — 26.12.22에서 수정", u, TODAY),
    "impact": block("계정 비밀번호 해시 저장 디렉터리 복사, 임직원·이사회 메일함 일부 열람·복사, 회원 기록·내부 문서·소스 코드·설정·서버 간 통신 자격증명 노출 우려. 계정·메일함·기록 수 미공개", u, TODAY),
    "remediation": block("12-20 침입 차단, 전 계정 비밀번호 재설정, 모든 시스템 자격증명 교체·영향 서버 정리·재구축, 서비스 격리·비밀 관리 도구·경보 강화 계획, 검증기 26.12.22 배포·검증기 및 5개 검사 서비스 오프라인", u, TODAY),
    "occurred_date": "2026-12-19",
    "occurred_precision": "day",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-21",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-22, Swati Khandelwal) 보도를 직접 열람했습니다. W3C 사고 보고·Nu HTML Checker 보안 권고 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "침입 시점·유출 범위·취약점 정보는 보도에 인용된 W3C 사고 보고와 유지관리자 권고를 근거로 삼았습니다. 영향 규모·공격 주체는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "공격자 침투 — 32시간 내부 시스템 이동", "2026-12-19", "Nu HTML Checker 결함으로 명령 실행, SSH 키·시스템 비밀번호로 내부 이동", u),
        stage("noticed", "미생성 액세스 토큰 경고로 발견·당일 차단", "2026-12-20", "W3C가 만들지 않은 액세스 토큰 경고로 발견, 당일 공격자 접근 차단", u),
        stage("disclosed", "W3C 사고 보고·전 계정 비밀번호 재설정", "2026-12-21", "침해 공개, 계정 비밀번호 재설정 권고", u),
        stage("fixed", "Nu HTML Checker 26.12.22 수정본 공개", "2026-12-22", "유지관리자 수정본 배포·자체 운영 검증기 업그레이드 권고, 검증기·5개 검사 서비스 오프라인", u),
    ],
    "sources": [
        press_src("The Hacker News — Hacker Breaches W3C via Critical HTML Validator Flaw, Steals Account Password Hashes", u, "2026-12-22"),
    ],
    "aliases": ["W3C", "월드와이드웹 컨소시엄", "World Wide Web Consortium", "Nu HTML Checker", "W3C breach"],
})

# 8) 클릭(구 클릭디멘션스) — 고객 앱 시크릿 악용, 18개 테넌트 영향
u = "https://thehackernews.com/2026/12/clickdimensions-takes-platform-offline.html"
NEW.append({
    "incident_id": "clickdimensions-2026",
    "org": "클릭(구 클릭디멘션스, Click)",
    "org_en": "Click (formerly ClickDimensions)",
    "region": "overseas",
    "country": "US",
    "industry": "마케팅 자동화 소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 클릭 공지와 허스트리스(Huntress) 발표를 전한 The Hacker News 보도(2026-12-22)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "고객 앱 시크릿 무단 악용 — 18개 테넌트에서 토큰 발급, 플랫폼 선제 오프라인",
    "summary": "마케팅 자동화 플랫폼 클릭(구 클릭디멘션스, Click)은 고객 애플리케이션 시크릿이 '무단 악용'되고 있다는 보고가 나오자 예방 조치로 플랫폼을 임시 오프라인으로 전환했습니다. 보안업체 허스트리스(Huntress)는 자사가 관리하는 18개 마이크로소프트 365 또는 구글 워크스페이스 테넌트에서 공격자가 클릭디멘션스 고객 앱 시크릿을 패턴적으로 무단 악용한 정황을 관측했습니다. 앱은 이 시크릿으로 마이크로소프트 엔트라 ID에 자신을 증명하므로 시크릿을 얻은 공격자는 서비스 주체로 인증해 앱에 부여된 권한만큼의 토큰을 받을 수 있습니다. 영향받은 테넌트에서 시크릿은 Dataverse, Azure Resource Manager, 마이크로소프트 그래프 토큰 획득에 사용됐고, 한 테넌트에서는 공격자가 비밀번호만 사용하는 앱 소유자 계정을 탈취해 3개 앱에 새 시크릿 6개를 추가하기도 했습니다. 허스트리스는 탐지된 고객을 대신해 시크릿을 회수했습니다. 침해 지표로 IP 대역 38.179.74.0/24·149.126.93.0/24·154.64.155.0/24와 User-Agent Python-urllib/3.12, python-requests/2.34.2가 공유됐습니다. 클릭은 온라인 고객에게 마이크로소프트 엔트라 ID의 클릭 앱 등록에 연결된 클라이언트 시크릿을 제거하고 별도 통지 전까지 새 시크릿을 만들지 말며, 온프레미스 고객에게 서비스 계정 비밀번호를 변경하라고 권고했습니다. 회사는 CRM 접근에 쓰는 서비스 사용자의 권한 제거를 시도 중이며 서비스 복구 후 고객이 권한을 다시 추가해야 한다고 밝혔습니다.",
    "vector": block("고객 애플리케이션 시크릿 무단 악용 — 서비스 주체 인증으로 Dataverse·Azure Resource Manager·Graph 토큰 발급", u, TODAY),
    "cause": block("앱 시크릿 유출 경로 미공개 — 조사 중", u, TODAY),
    "impact": block("허스트리스가 관리하는 18개 M365·구글 워크스페이스 테넌트에서 악용 관측. 한 테넌트에서는 앱 소유자 계정 탈취·앱 3개에 새 시크릿 6개 추가. 전체 영향 고객 수 미공개", u, TODAY),
    "remediation": block("플랫폼 임시 오프라인, 온라인 고객 앱 등록 클라이언트 시크릿 제거·온프레미스 서비스 계정 비밀번호 변경 권고, 허스트리스가 탐지 고객 시크릿 회수, 서비스 사용자 CRM 연동 권한 제거 시도", u, TODAY),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-22, Ravie Lakshmanan) 보도를 직접 열람했습니다. 클릭 공지와 허스트리스 발표 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시점은 보도에 없어 비워 두었습니다. 테넌트 18곳·침해 지표는 보도에 인용된 허스트리스 발표를 근거로 삼았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "플랫폼 오프라인 전환·악용 정황 공개", "2026-12-22", "클릭, 앱 시크릿 무단 악용 우려로 플랫폼 임시 오프라인·고객 시크릿 제거 권고, 허스트리스 18개 테넌트 관측 발표", u),
    ],
    "sources": [
        press_src("The Hacker News — ClickDimensions Takes Platform Offline as Hackers Abuse App Secrets Across 18 Tenants", u, "2026-12-22"),
    ],
    "aliases": ["클릭디멘션스", "ClickDimensions", "Click", "허스트리스", "Huntress"],
})

# 9) 섹타나인 — 가맹점 관리자 계정 침해사고 조사 중 추가 유출 확인
u = "https://www.dailysecu.com/news/articleView.html?idxno=210444"
NEW.append({
    "incident_id": "sectanine-2026",
    "org": "㈜섹타나인",
    "org_en": "Sectanine",
    "region": "domestic",
    "country": "KR",
    "industry": "PG 결제대행·IT 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 섹타나인이 PG 서비스 고객에게 공개한 개인정보 추가 유출 안내·사과문 내용을 전한 데일리시큐 보도(2026-12-22 20:07)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "가맹점 관리자 계정 침해사고 조사 중 추가 유출 확인 — 주민등록번호·계좌번호·카드정보 등 14개 항목",
    "summary": "SPC그룹의 IT·마케팅 계열사 섹타나인은 2026년 11월 6일 발생한 가맹점 관리자 계정 침해사고의 원인과 피해 범위를 조사하던 중 12월 20일 개인정보가 추가로 유출된 사실을 확인하고, 전자지급결제대행(PG) 서비스 고객을 대상으로 개인정보 추가 유출 안내 및 사과문을 공개했습니다. 이번 추가 유출 공지에 명시된 개인정보는 주민등록번호, 고유식별정보, 이름, 계좌번호, 생년월일, 카드번호, 마스킹된 카드번호, 휴대전화 번호, 이메일, 유선·인터넷 전화번호, IP 주소, 주소, 가맹점 계정 비밀번호, 카드 유효기간 등 총 14개 항목입니다. 섹타나인은 현재까지 확인된 유출 정보에 마스킹된 카드번호가 포함돼 있으며 카드 비밀번호와 카드 보안코드(CVC) 등 카드 결제 인증정보가 유출된 사실은 확인되지 않았다고 설명했습니다. 추가 유출 피해 고객 수와 항목별 유출 규모, 가맹점 계정 비밀번호의 암호화 여부, 실제 금융 피해 발생 여부 등은 공개하지 않았습니다. 섹타나인은 현재 관계기관 조사에 협조하며 사고 원인과 추가 피해 여부를 확인하는 동시에 보안 취약점 점검과 개인정보보호 조치를 강화하고 있습니다. 고객에게 정산금 지급·계좌 확인·환불을 사칭한 문자·이메일 링크 클릭을 피하고, 계좌 비밀번호·일회용 비밀번호(OTP)·인증번호를 요구하지 않는다고 당부했습니다.",
    "vector": block("가맹점 관리자 계정 침해(2026-11-06) — 조사 과정에서 추가 유출 확인", u, TODAY),
    "cause": block("가맹점 관리자 계정 침해 경위·악용 취약점 미공개 — 관계기관 조사 중", u, TODAY),
    "impact": block("PG 서비스 고객 대상 추가 유출. 14개 항목(주민등록번호·고유식별정보·이름·계좌번호·생년월일·카드번호·마스킹 카드번호·휴대전화·이메일·유선·인터넷 전화번호·IP 주소·주소·가맹점 계정 비밀번호·카드 유효기간). 피해 고객 수·항목별 규모 미공개. 카드 비밀번호·CVC 유출 미확인", u, TODAY),
    "remediation": block("추가 유출 안내·사과문 공개, 관계기관 조사 협조, 보안 취약점 점검·개인정보보호 조치 강화, 피싱·금융사기 주의 당부, 피해 신고 확인 후 구제조치", u, TODAY),
    "occurred_date": "2026-11-06",
    "occurred_precision": "day",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-22 20:07, 길민권 기자) 보도를 직접 열람했습니다. 섹타나인 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·추가 유출 확인일·유출 항목은 보도에 인용된 회사 공지를 근거로 삼았습니다. 피해 규모·암호화 여부는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "가맹점 관리자 계정 침해사고 발생", "2026-11-06", "가맹점 관리자 계정 침해사고 발생, 원인·피해 범위 조사 착수", u),
        stage("noticed", "조사 중 추가 유출 확인", "2026-12-20", "사고 발생 44일 만에 개인정보 추가 유출 확인", u),
        stage("disclosed", "추가 유출 안내·사과문 공개", "2026-12-22", "PG 서비스 고객 대상 추가 유출 안내·사과문, 14개 항목 공개·피싱 주의 당부", u),
    ],
    "sources": [
        press_src("데일리시큐 — SPC 계열 섹타나인, 개인정보 추가 유출 확인…주민등록번호·계좌번호·카드정보까지", u, "2026-12-22"),
    ],
    "aliases": ["섹타나인", "Sectanine", "SPC 섹타나인", "섹타나인 추가 유출"],
})

# 10) 업스테이지 — 개발자 콘솔 이용자 개인정보·결제정보 유출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210443"
NEW.append({
    "incident_id": "upstage-2026",
    "org": "업스테이지(Upstage)",
    "org_en": "Upstage",
    "region": "domestic",
    "country": "KR",
    "industry": "AI·LLM 개발",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 업스테이지 발표 내용을 전한 데일리시큐 보도(2026-12-22 19:55 업데이트)로 확인했습니다.",
    "vector_type": "web",
    "headline": "개발자 콘솔 이용자 개인정보·결제정보 유출 — 사내 운영용 사이트 경유, 콘솔 이용자 약 1% 영향",
    "summary": "국내 인공지능 전문기업 업스테이지는 2026년 12월 15일 신원 미상의 공격자가 내부 시스템에 접근해 개발자용 콘솔(AI 모델·문서 처리 API 테스트, API 키 발급·결제 관리) 이용자들의 개인정보와 결제 기록 등을 무단으로 조회한 사실을 발견하고 해당 접근을 차단했습니다. 최초 침입 시점은 사고 발견 나흘 전인 12월 11일로 파악됐으며, 공격자는 사내 운영용 사이트를 통해 내부 시스템에 접근해 내부 업무용 로그에 남아 있던 고객정보가 노출된 것으로 알려졌습니다. 유출된 정보는 이메일 주소, 결제 내역, 신용카드 번호 마지막 4자리, 카드 유효기간, 소속, 회원 아이디 등이며 실제 유출 항목은 고객별 서비스 이용 이력에 따라 다릅니다. 업스테이지는 고객의 이름과 주민등록번호, 비밀번호, 신용카드 전체 번호, 카드 보안코드(CVC)는 유출되지 않았고 일반 AI 서비스 이용자도 이번 사고의 피해 대상이 아니라고 설명했습니다. 전체 콘솔 이용자의 약 1%가 영향을 받은 것으로 파악됐으나 전체 피해 인원, 악용된 구체적인 취약점, 데이터 반출 규모는 공개되지 않았습니다. 회사는 사고 인지 직후 침입 경로와 접근 권한을 차단하고 개인정보보호위원회와 한국인터넷진흥원(KISA)에 신고했으며 피해 고객에게 개별 통지했습니다. API 인증키·접근 토큰·고객이 입력한 데이터·업로드 문서의 공격자 접근 여부는 현재까지 유출로 확인되지 않았습니다. 업스테이지는 이번 침해가 정부 독자 AI 파운데이션 모델 개발 사업이나 거대언어모델(솔라)과는 무관하다고 밝혔습니다.",
    "vector": block("사내 운영용 사이트를 통한 내부 시스템 접근 — 내부 업무용 로그에 남아 있던 고객정보 노출", u, TODAY),
    "cause": block("사내 운영용 사이트 취약점 등 구체 경로 미공개", u, TODAY),
    "impact": block("전체 콘솔 이용자 약 1% 영향(전체 인원 미공개). 이메일·결제 내역·신용카드 번호 마지막 4자리·카드 유효기간·소속·회원 아이디 등(고객별 상이). 이름·주민등록번호·비밀번호·카드 전체 번호·CVC는 미유출", u, TODAY),
    "remediation": block("12-15 발견·침입 경로·접근 권한 차단, 개인정보위·KISA 신고, 피해 고객 개별 통지, 보안·인증체계 강화 예정", u, TODAY),
    "occurred_date": "2026-12-11",
    "occurred_precision": "day",
    "discovered_date": "2026-12-15",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-22 19:55 업데이트, 길민권 기자) 보도를 직접 열람했습니다. 업스테이지 공지 원문은 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·발견 일자, 유출 항목, 조치는 보도에 인용된 회사 발표를 근거로 삼았습니다. 전체 피해 인원·악용 취약점·반출 규모는 보도에 없어 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("intrusion", "사내 운영용 사이트 경유 내부 시스템 침입", "2026-12-11", "최초 침입 시점 — 사내 운영용 사이트를 통해 내부 시스템 접근, 업무용 로그의 고객정보 노출", u),
        stage("noticed", "내부 시스템 무단 접근 발견·차단", "2026-12-15", "개인정보·결제 기록 무단 조회 발견, 접근 차단, 개인정보위·KISA 신고, 피해 고객 개별 통지", u),
        stage("disclosed", "보도로 공개", "2026-12-22", "업스테이지 콘솔 이용자 정보·결제정보 유출 사실 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — AI 기업 업스테이지, 개발자 콘솔 이용자 개인정보·결제정보 유출", u, "2026-12-22"),
    ],
    "aliases": ["업스테이지", "Upstage", "업스테이지 해킹", "Upstage breach"],
})


def main():
    with open(DATA_PATH, encoding="utf-8") as f:
        data = json.load(f)
    incidents = data["incidents"]
    existing = {i["incident_id"] for i in incidents}
    added = []
    for inc in NEW:
        if inc["incident_id"] in existing:
            print("  [skip] 이미 있음: %s" % inc["incident_id"])
            continue
        incidents.append(inc)
        added.append(inc["incident_id"])

    breach = sum(1 for i in incidents if i["incident_category"] == "breach")
    regulatory = sum(1 for i in incidents if i["incident_category"] == "regulatory")
    domestic = sum(1 for i in incidents if i["region"] == "domestic")
    overseas = sum(1 for i in incidents if i["region"] == "overseas")
    meta = data["meta"]
    meta["description"] = (
        "기관·기업 공지와 공시, 교차 확인한 보도로 확인된 국내외 침해사고 %d건과 "
        "규제·이전 위반 사례 %d건(합계 %d건, 국내 %d건·해외 %d건), 그리고 일일 공시 수집 결과를 함께 보는 아카이브."
        % (breach, regulatory, len(incidents), domestic, overseas)
    )
    meta["curated_checked_on"] = TODAY
    note = meta.get("curated_note") or ""
    note = note.replace("수록 394건은 2026-12-22까지", "수록 %d건은 %s까지" % (len(incidents), TODAY))
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
