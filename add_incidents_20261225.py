# -*- coding: utf-8 -*-
"""2026-12-25 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

추가 원칙
  - 원문(기사·기관·기업 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 공식 원문을 직접 열람하지 못한 건은 evidence_level='press_unconfirmed', sources는 '언론'만.
  - 일반 취약점 경보·제품 홍보·단순 지원사업 공지·공식 확인 전 '주장'만 있는 건은 넣지 않는다.
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
TODAY = "2026-12-25"


def stage(key, label, date, detail, url, date_label=None):
    return {
        "key": key,
        "label": label,
        "date": date,
        "date_label": date_label if date_label is not None else (date or "미확인"),
        "detail": detail,
        "source_url": url,
    }


def block(label, url, date, source_date=None):
    return {"label": label, "source_url": url, "source_date": source_date or date}


def press_src(label, url, date, kind="언론"):
    return {"label": label, "url": url, "date": date, "kind": kind}


NEW = []

# 1) 개인정보위 — 델인터내셔널 API 안전조치 의무 위반 과징금 6억 3,400만 원
u = "https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=C020010000&nttId=12759"
NEW.append({
    "incident_id": "del-international-2026",
    "org": "델인터내셔널 주식회사",
    "org_en": "Dell International",
    "region": "domestic",
    "country": "KR",
    "industry": "IT·컴퓨터 제조·판매",
    "incident_category": "regulatory",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 개인정보위 제25회 전체회의(2026-12-23) 의결 보도자료로 확인했습니다.",
    "vector_type": "regulatory",
    "headline": "API 권한 인증 절차 미비·10만 배 호출 트래픽 방치로 고객 16,420명 보증정보 유출 — 과징금 6억 3,400만 원",
    "summary": "개인정보보호위원회는 2026년 12월 23일 제25회 전체회의를 열고 안전조치 의무를 소홀히 한 델인터내셔널 주식회사에 과징금 6억 3,400만 원과 공표명령 부과를 의결했습니다. 개인정보위 조사 결과 2024년 2월경 신원 미상의 공격자가 델이 운영하는 제품 보증·고객지원 포털에 접속했고, 사전에 탈취한 기존 계정과 그 계정으로 새로 만든 계정을 이용해 2024년 4~5월까지 제품 정보 조회 API를 호출해 기업 고객 소속 직원 및 개인 고객 16,420명의 보증 관련 개인정보(성명·주소·주문정보·보증정보)를 조회·다운로드했습니다. 델은 사고 기간 평소보다 최대 10만 배 많은 API 호출 트래픽이 발생했는데도 한 달 넘게 탐지·대응하지 않았고, API 권한 인증 절차를 마련하지 않아 정당한 권한이 없는 자가 개인정보처리시스템에 접근할 수 있도록 했습니다. 개인정보위는 과징금과 함께 사업자 홈페이지에 처분 사실을 공표하도록 명령했습니다.",
    "vector": block("보증·고객지원 포털 계정 탈취 후 제품 정보 조회 API로 고객 16,420명 보증 관련 정보 조회·다운로드(2024년 2월~4~5월). API 권한 인증 절차 미비, 최대 10만 배 호출 트래픽을 한 달 넘게 미탐지", u, "2026-12-24"),
    "cause": block("안전조치 의무 소홀 — API 권한 인증 절차 미비, 비정상 대량 호출에 대한 탐지·대응 미흡", u, "2026-12-24"),
    "impact": block("기업 고객 소속 직원 및 개인 고객 16,420명의 성명·주소·주문정보(기기 고유번호·제품 설명·주문일자)·보증정보", u, "2026-12-24"),
    "remediation": block("과징금 6억 3,400만 원 부과 및 사업자 홈페이지 공표명령 의결(2026-12-23)", u, "2026-12-24"),
    "occurred_date": "2024-02",
    "occurred_precision": "month",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": "2026-12-23",
    "decision_precision": "day",
    "incident_status": "미확인",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "개인정보위 보도자료(2026-12-24, 조사1과) 원문을 직접 열람했습니다.",
    "source_note": "위반 내용·피해 규모·처분은 보도자료에 적힌 값을 그대로 썼습니다. 사건번호는 보도자료에 없어 비워 두었습니다.",
    "regulatory_status": "결정",
    "regulatory_status_source_url": u,
    "penalties": [
        {
            "kind": "과징금",
            "currency": "KRW",
            "amount_min": 634000000,
            "amount_max": 634000000,
            "stage": "결정",
            "source_url": u,
            "source_date": "2026-12-23",
            "note": "과징금 6억 3,400만 원과 함께 사업자 홈페이지 공표명령 부과를 의결.",
        }
    ],
    "stages": [
        stage("decision", "제25회 전체회의 의결", "2026-12-23", "델인터내셔널에 과징금 6억 3,400만 원과 공표명령 부과 의결", u),
        stage("published", "개인정보위 보도자료 게시", "2026-12-24", "처분 내용과 위반 사항 보도자료 게시", u),
    ],
    "sources": [
        press_src("개인정보위 보도자료 — 개인정보위, 안전조치 의무 위반한 델인터내셔널에 6억 3,400만 원 과징금 부과", u, "2026-12-24", kind="공식"),
    ],
    "aliases": ["델인터내셔널", "Dell International", "델 과징금", "델인터내셔널 과징금", "API 10만 배"],
})

# 2) 서울대학교병원 — 카드결제 위탁업체 한국결제네트웍스 SmartRPA 해킹
u = "https://www.dailysecu.com/news/articleView.html?idxno=210490"
u2 = "https://www.yna.co.kr/view/AKR20261224170700002?section=economy%2Fall"
NEW.append({
    "incident_id": "snuh-2026",
    "org": "서울대학교병원",
    "org_en": "Seoul National University Hospital",
    "region": "domestic",
    "country": "KR",
    "industry": "의료·병원",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 서울대학교병원이 2026-12-24 홈페이지에 게시한 공지를 인용한 데일리시큐·연합뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "카드결제 위탁업체 한국결제네트웍스 SmartRPA 해킹 — 환자번호·카드번호 일부 유출",
    "summary": "서울대학교병원이 카드결제 업무를 위탁한 한국결제네트웍스의 가맹점 업무 서비스 시스템(SmartRPA)에서 외부인의 비인가 접근이 발생해 일부 환자의 개인정보가 유출됐다고 2026년 12월 24일 홈페이지에 공지했습니다. 병원에 따르면 사고는 12월 12일 오전 6시 58분경 발생했고, 병원은 사고 발생 11일 뒤인 12월 23일 오후 2시 20분경 위탁업체로부터 유출 사실을 통보받았습니다. 유출 대상은 올해 1~3월과 8월 병원에서 결제한 고객 일부이며, 환자번호와 암호화 및 일부 가림 처리된 카드번호 등이 유출됐습니다. 2014년 카드번호와 유효기간 정보도 유출 대상에 포함됐습니다. 카드 뒷면 보안코드(CVC)와 환자의 진료정보는 유출되지 않았고, 구체적인 피해 인원은 공개되지 않았습니다. 한국결제네트웍스는 해당 웹서비스를 중단하고 외부 접근을 차단했으며 정밀조사와 보안 모니터링·접근통제 강화에 착수했고, 서울대학교병원은 유출 대상자에게 문자메시지로 피해 사실을 순차 통지하고 있습니다.",
    "vector": block("카드결제 위탁업체 한국결제네트웍스의 가맹점 업무 서비스 시스템(SmartRPA)에 외부인 비인가 접근(2026-12-12 06:58)", u, "2026-12-25"),
    "cause": block("위탁업체 시스템에 대한 외부인 비인가 접근 — 구체적인 침해 경로는 공개되지 않음", u, "2026-12-25"),
    "impact": block("올해 1~3월·8월 결제 고객 일부의 환자번호, 암호화 및 일부 가림 카드번호, 2014년 카드번호·유효기간. CVC·진료정보 미유출, 피해 인원 미공개", u, "2026-12-25"),
    "remediation": block("한국결제네트웍스 해당 웹서비스 중단·외부 접근 차단·정밀조사·보안 모니터링 및 접근통제 강화, 서울대학교병원 피해 고객 문자 통지", u, "2026-12-25"),
    "occurred_date": "2026-12-12",
    "occurred_precision": "day",
    "discovered_date": "2026-12-23",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-25 00:13)·연합뉴스(2026-12-24 20:15) 보도를 직접 열람했습니다. 병원 홈페이지 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 일시·통보 일시·유출 항목은 보도에 인용된 병원 공지와 위탁업체 설명을 근거로 삼았습니다. 피해 인원은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "위탁업체 SmartRPA 비인가 접근", "2026-12-12", "오전 6시 58분경 한국결제네트웍스 가맹점 업무 서비스 시스템에 외부인 비인가 접근", u, "2026-12-12 06:58"),
        stage("notified", "위탁업체로부터 유출 사실 통보", "2026-12-23", "오후 2시 20분경 사고 발생 11일 만에 병원에 통보", u, "2026-12-23 14:20"),
        stage("disclosed", "병원 홈페이지 공지·보도", "2026-12-24", "홈페이지에 유출 사고 안내 게시, 언론 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 서울대병원, 결제 위탁업체 해킹으로 환자정보 유출…부산교통공사도 모바일앱 뚫려", u, "2026-12-25"),
        press_src("연합뉴스 — 서울대병원 환자 개인정보 유출…카드결제 위탁업체 해킹", u2, "2026-12-24"),
    ],
    "aliases": ["서울대병원", "서울대학교병원", "한국결제네트웍스", "SmartRPA", "스마트RPA"],
})

# 3) 부산교통공사 — 부산도시철도 모바일 앱 불법 접근, 유출 의심 정황
u = "https://www.dailysecu.com/news/articleView.html?idxno=210490"
NEW.append({
    "incident_id": "busan-transport-2026",
    "org": "부산교통공사",
    "org_en": "Busan Transportation Corporation",
    "region": "domestic",
    "country": "KR",
    "industry": "공공교통",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 부산교통공사가 2026-12-24 공식 홈페이지에 게시한 공지를 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "부산도시철도 모바일 앱 불법 접근 — 회원 개인정보 유출 의심 정황, 조사 중",
    "summary": "부산교통공사가 2026년 12월 24일 공식 홈페이지를 통해 부산도시철도 모바일 앱 이용자의 개인정보 유출 가능성을 공지했습니다. 공사에 따르면 12월 23일 공사 홈페이지와 부산도시철도 모바일 앱에 외부의 불법 접근이 발생했습니다. 홈페이지에서는 피해가 확인되지 않았으나 모바일 앱에서는 개인정보 유출이 의심되는 정황이 발견됐습니다. 유출 가능성이 있는 항목은 성명, 생년월일, 아이디(ID), 연락처, 이메일, 본인인증정보(CI), 비밀번호 등입니다. 현재까지 피해 이용자를 특정하지 못했고 실제 유출 여부와 피해 규모·유출 항목은 조사 결과에 따라 달라질 수 있습니다. 공사는 이상징후를 인지한 직후 시스템 점검과 긴급 보안조치, 네트워크 격리 조치를 실시했으며 사고 원인과 피해 범위를 조사하고 있습니다.",
    "vector": block("부산도시철도 모바일 앱에 외부의 불법 접근(2026-12-23) — 홈페이지는 피해 미확인, 앱에서 개인정보 유출 의심 정황", u, "2026-12-25"),
    "cause": block("외부의 불법 접근 — 구체적인 침해 경로는 조사 중으로 미확인", u, "2026-12-25"),
    "impact": block("성명·생년월일·아이디·연락처·이메일·본인인증정보(CI)·비밀번호 등의 유출 가능성. 피해 이용자·실제 유출 여부·규모 미확인", u, "2026-12-25"),
    "remediation": block("이상징후 인지 직후 시스템 점검·긴급 보안조치·네트워크 격리, 사고 원인과 피해 범위 조사, 피해 이용자 특정 시 개별 통지 예정", u, "2026-12-25"),
    "occurred_date": "2026-12-23",
    "occurred_precision": "day",
    "discovered_date": "2026-12-23",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-25 00:13) 보도를 직접 열람했습니다. 공사 홈페이지 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "공지 내용을 인용한 보도를 근거로 삼았습니다. 발생 원인·실제 유출 여부·피해 규모는 조사 중으로 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "홈페이지·모바일 앱 외부 불법 접근", "2026-12-23", "공사 홈페이지와 부산도시철도 모바일 앱에 외부 불법 접근 발생", u),
        stage("disclosed", "공식 홈페이지 공지·보도", "2026-12-24", "모바일 앱 이용자 개인정보 유출 가능성 공지, 언론 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — 서울대병원, 결제 위탁업체 해킹으로 환자정보 유출…부산교통공사도 모바일앱 뚫려", u, "2026-12-25"),
    ],
    "aliases": ["부산교통공사", "부산도시철도", "부산도시철도 앱", "Busan Transportation Corporation"],
})

# 4) 대원엔터테인먼트 채널J — 관리자 페이지 45시간 노출
u = "https://www.dailysecu.com/news/articleView.html?idxno=210493"
NEW.append({
    "incident_id": "channelj-2026",
    "org": "대원엔터테인먼트(채널J)",
    "org_en": "Daewon Entertainment (Channel J)",
    "region": "domestic",
    "country": "KR",
    "industry": "방송·미디어 콘텐츠",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 채널J가 2026-12-24 공식 홈페이지에 게시한 사과문을 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "로그인 방식 변경 중 관리자 인증 오류로 관리자 페이지 45시간 노출 — 회원 개인정보 유출 가능성",
    "summary": "대원엔터테인먼트가 운영하는 일본 콘텐츠 전문 방송 채널J의 홈페이지 관리자 페이지가 약 45시간 동안 외부에서 접근 가능한 상태로 노출됐습니다. 채널J는 2026년 12월 24일 오후 6시 24분 공식 홈페이지에 사과문을 게시하고 회원 개인정보 유출 가능성을 공개했습니다. 사고는 12월 21일 오후 1시경부터 23일 오전 10시까지 발생했으며, 홈페이지 로그인 방식을 변경하는 과정에서 관리자 인증 절차가 정상 작동하지 않은 것이 원인입니다. 유출 가능성이 있는 개인정보는 이름, 생년월일, 성별, 연락처, 주소, 이메일 등 6개 항목입니다. 채널J는 23일 오전 10시 관리자 페이지를 복구하고 외부 접근을 차단했으며, 접속 기록을 확보해 실제 외부 접속과 회원정보 열람 여부를 조사하고 있습니다. 24일 오후 5시 16분에는 개인정보보호위원회에 신고를 완료했습니다. 회사는 예정됐던 홈페이지 회원제 서비스 종료 일정도 조사가 마무리될 때까지 연기했습니다.",
    "vector": block("홈페이지 로그인 방식 변경 과정에서 관리자 인증 절차 오작동 — 관리자 페이지가 약 45시간(2026-12-21 13:00~12-23 10:00) 외부 접근 가능 상태로 노출", u, "2026-12-25"),
    "cause": block("로그인 방식 변경 과정의 관리자 인증 절차 오류 — 실제 외부 접속·열람 여부는 조사 중", u, "2026-12-25"),
    "impact": block("이름·생년월일·성별·연락처·주소·이메일 등 6개 항목의 유출 가능성. 실제 회원정보 열람 여부·피해 규모 미확인", u, "2026-12-25"),
    "remediation": block("관리자 페이지 복구·외부 접근 차단(12-23 10:00), 접속 기록 확보 및 조사, 개인정보보호위원회 신고(12-24 17:16), 회원제 서비스 종료 연기", u, "2026-12-25"),
    "occurred_date": "2026-12-21",
    "occurred_precision": "day",
    "discovered_date": "2026-12-23",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-25 02:53) 보도를 직접 열람했습니다. 채널J 홈페이지 사과문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "사고 기간·원인·유출 가능 항목·조치는 보도에 인용된 채널J 사과문을 근거로 삼았습니다. 실제 열람 여부는 조사 중으로 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "관리자 페이지 노출 시작", "2026-12-21", "오후 1시경부터 관리자 페이지가 외부에서 접근 가능한 상태로 노출", u, "2026-12-21 13:00"),
        stage("contained", "관리자 페이지 복구·외부 접근 차단", "2026-12-23", "오전 10시 관리자 페이지 복구 및 외부 접근 차단", u, "2026-12-23 10:00"),
        stage("reported", "개인정보보호위원회 신고", "2026-12-24", "오후 5시 16분 개인정보보호위원회에 신고 완료", u, "2026-12-24 17:16"),
        stage("disclosed", "홈페이지 사과문 게시·보도", "2026-12-24", "오후 6시 24분 공식 홈페이지에 사과문 게시, 언론 보도", u, "2026-12-24 18:24"),
    ],
    "sources": [
        press_src("데일리시큐 — 대원엔터테인먼트 채널J, 관리자 페이지 45시간 노출…회원 개인정보 유출 우려", u, "2026-12-25"),
    ],
    "aliases": ["채널J", "대원엔터테인먼트", "Channel J", "채널J 개인정보"],
})

# 5) 커리어넷(취업포털 커리어·C16) — 개인정보 유출 공식 확인
u = "https://www.dailysecu.com/news/articleView.html?idxno=210494"
u2 = "https://www.boannews.com/media/view.asp?idx=148240"
NEW.append({
    "incident_id": "careernet-2026",
    "org": "커리어넷(취업포털 커리어·C16)",
    "org_en": "CareerNet (career.co.kr · C16)",
    "region": "domestic",
    "country": "KR",
    "industry": "HR·채용포털",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 커리어넷이 2026-12-24 공식 홈페이지에 게시한 서비스별 개인정보 유출 공지를 인용한 데일리시큐·보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "취업포털 커리어·C16 개인정보 유출 확인 — 이력서·AI 직무역량검사 결과 포함, 건라 연관성 미확인",
    "summary": "취업포털 커리어와 AI 기반 직무역량검사 서비스 C16을 운영하는 커리어넷이 2026년 12월 24일 오후 공식 홈페이지를 통해 이날 오전 6시 50분경 개인정보 유출 사실을 인지했으며 정확한 피해 대상과 범위를 조사하고 있다고 밝혔습니다. 데일리시큐가 서비스별 공지를 확인한 결과 취업포털 커리어에서는 회원정보와 이력서 정보, 해시 처리된 비밀번호가, C16에서는 회원정보와 검사 결과, 해시 처리된 비밀번호가 유출된 것으로 파악됐습니다. 커리어넷은 주민등록번호는 수집하지 않는다고 설명했으나 서비스별 세부 유출 항목과 전체 피해 인원은 아직 공개하지 않았습니다. 앞서 랜섬웨어 조직 건라(Gunra)는 12월 22일 커리어넷을 공격 대상으로 지목하고 50GB 규모 데이터를 탈취했다고 주장했으며, 24일 다크웹에 개인 회원 정보가 포함된 샘플 이미지를 공개했습니다. 다만 건라의 공격 주장과 이번 사고의 직접적인 연관성, 실제 데이터 반출 규모와 랜섬웨어 감염 여부는 아직 확인되지 않았습니다. 커리어넷은 접근 통제와 보안 점검, 관계기관 신고와 회원 통지, 비밀번호 변경 권고를 진행 중입니다.",
    "vector": block("커리어넷 시스템 비인가 접근으로 취업포털 커리어·C16의 회원정보·이력서·검사 결과 유출 — 침해 경로는 조사 중", u, "2026-12-25"),
    "cause": block("시스템 접근 기록·보안 로그 분석 중으로 미확인. 건라 랜섬웨어조직의 50GB 탈취 주장과의 연관성은 확인되지 않음", u, "2026-12-25"),
    "impact": block("커리어: 회원정보·이력서 정보·해시 처리된 비밀번호. C16: 회원정보·AI 직무역량검사 결과·해시 처리된 비밀번호. 주민등록번호는 미수집. 세부 유출 항목·전체 피해 인원 미공개", u, "2026-12-25"),
    "remediation": block("접근 통제와 보안 점검, 시스템 접근 기록·보안 로그 분석, 관계기관 신고와 회원 통지, 회원 비밀번호 변경 및 의심스러운 채용 제안 문자·이메일 주의 당부", u, "2026-12-25"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-24",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-25 03:05)·보안뉴스(2026-12-24 17:37) 보도를 직접 열람했습니다. 커리어넷 공식 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "보안뉴스는 대상을 '한국직업능력연구원이 운영하는 커리어넷'으로 적었으나, 데일리시큐와 도메인(careernet.co.kr·career.co.kr) 확인상 취업포털 커리어·C16을 운영하는 채용 전문기업 커리어넷 사건입니다. 공격 주장과의 연관성은 확인되지 않아 단정하지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("noticed", "개인정보 유출 사실 인지", "2026-12-24", "오전 6시 50분경 개인정보 유출 사실 인지", u, "2026-12-24 06:50"),
        stage("disclosed", "서비스별 공지 게시·보도", "2026-12-24", "홈페이지에 서비스별 개인정보 유출 공지 게시, 언론 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — [단독 후속] 랜섬웨어 조직 건라 해킹 주장 커리어넷, 개인정보 유출 공식 확인…이력서·AI 직무역량검사 결과까지", u, "2026-12-25"),
        press_src("보안뉴스 — 랜섬웨어 '건라', 커리어넷 내부 데이터 공개... 개인 회원 정보 포함", u2, "2026-12-24"),
    ],
    "aliases": ["커리어넷", "커리어", "C16", "careernet", "건라 랜섬웨어"],
})

# 6) 홈플러스 — 사내 정보시스템 해킹으로 임직원 약 8,700명 개인정보 유출
u = "https://www.boannews.com/media/view.asp?idx=148221"
NEW.append({
    "incident_id": "homeplus-2026",
    "org": "홈플러스",
    "org_en": "Homeplus",
    "region": "domestic",
    "country": "KR",
    "industry": "대형마트·유통",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 홈플러스가 2026-12-23 임직원에게 보낸 문자 안내를 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "사내 정보시스템 해킹으로 재직 임직원 약 8,700명 개인정보 유출",
    "summary": "홈플러스에서 사내 정보시스템 해킹으로 임직원 약 8,700명의 개인정보가 유출되는 사고가 발생했습니다. 홈플러스는 2026년 12월 23일 임직원들에게 문자 메시지를 보내 12월 20일 외부 공격자의 불법 접근으로 개인정보가 유출된 사실을 확인했다고 안내했습니다. 유출 규모는 현재 재직 중인 임직원 전체에 달하는 약 8,700명 수준이며 고객 관련 정보는 유출되지 않은 것으로 알려졌습니다. 유출된 정보는 직원 이름, 생년월일, 휴대전화번호, 암호화된 비밀번호 등입니다. 회사는 12월 20일 새벽 침해사고가 발생했으며 관계당국에 신고를 완료했다고 밝혔고, 앞서 12월 21일에는 해외 IP 접속을 차단했다고 공지했습니다.",
    "vector": block("사내 정보시스템에 대한 외부 공격자의 불법 접근(2026-12-20 새벽)", u, "2026-12-24"),
    "cause": block("사내 정보시스템 해킹 — 구체적인 침해 경로는 보도에 없어 미확인", u, "2026-12-24"),
    "impact": block("재직 임직원 약 8,700명의 이름·생년월일·휴대전화번호·암호화된 비밀번호. 고객 관련 정보는 미유출로 알려짐", u, "2026-12-24"),
    "remediation": block("관계당국 신고 완료(12-20 사고 공지), 12-21 해외 IP 접속 차단 공지", u, "2026-12-24"),
    "occurred_date": "2026-12-20",
    "occurred_precision": "day",
    "discovered_date": "2026-12-20",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-23",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-24 10:16) 보도를 직접 열람했습니다. 홈플러스의 임직원 문자 안내 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·유출 규모·유출 항목·조치는 보도에 인용된 홈플러스 안내를 근거로 삼았습니다. 고객 정보 유출 여부는 '알려진 바로는 미유출'로 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "사내 정보시스템 침해사고 발생", "2026-12-20", "새벽 외부 공격자의 불법 접근으로 임직원 개인정보 유출", u),
        stage("response", "해외 IP 접속 차단 공지", "2026-12-21", "해외 IP 접속을 차단했다고 공지", u),
        stage("disclosed", "임직원 문자 안내·보도", "2026-12-23", "임직원에게 개인정보 유출 사실 문자 안내, 관계당국 신고 완료", u),
    ],
    "sources": [
        press_src("보안뉴스 — 홈플러스, 8700명 임직원 개인정보 유출", u, "2026-12-24"),
    ],
    "aliases": ["홈플러스", "Homeplus", "홈플러스 임직원"],
})

# 7) 일본 토요코인·액티밸류즈 위탁 시스템 침해 — 210개 기업 629개 시설
u = "https://www.dailysecu.com/news/articleView.html?idxno=210489"
NEW.append({
    "incident_id": "toyoko-inn-2026",
    "org": "토요코인(Toyoko Inn)·액티밸류즈(ActiValues)",
    "org_en": "Toyoko Inn · ActiValues",
    "region": "overseas",
    "country": "JP",
    "industry": "호텔·숙박",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 토요코인이 2026-12-17 한국어 공식 홈페이지에 게시한 공지와 위탁업체 액티밸류즈의 12-23 추가 공지를 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "위탁 시스템 액티밸류즈 해킹으로 210개 기업·629개 시설 고객 정보 유출 가능성",
    "summary": "일본 호텔 체인 토요코인은 2026년 12월 17일 한국어 공식 홈페이지를 통해 위탁업체 액티밸류즈가 운영하는 시스템에서 12월 5일 외부인의 불법 접근이 확인됐다고 공지했습니다. 사고 영향 대상은 2026년 4월 13일부터 12월 5일까지 체크인 시간 변경, 결제 오류 신고, 외국어 문의 서비스를 이용한 고객이며, 유출 가능성이 있는 정보는 이름, 전화번호, 이메일 주소, 문의 내용 등입니다. 사고 원인은 비인가 사용자의 접근을 제한하는 프로그램의 결함으로 확인됐고, 위탁업체는 사고 당일 불법 접근을 차단하고 프로그램 수정을 완료했습니다. 액티밸류즈가 12월 23일 공개한 추가 공지에 따르면 전체 영향 범위는 210개 기업, 629개 시설에 달하며 일본 ANA 크라운플라자 히로시마 호텔도 같은 위탁 시스템 침해로 고객 개인정보 유출 가능성을 공지했습니다. 액티밸류즈는 12월 7일 일본 개인정보보호위원회에 사고를 신고했고 비정상 접근 자동 탐지·차단 기능을 도입했습니다.",
    "vector": block("위탁업체 액티밸류즈 시스템에 외부인 불법 접근(2026-12-05) — 비인가 사용자 접근 제한 프로그램의 결함", u, "2026-12-24"),
    "cause": block("비인가 사용자의 접근을 제한하는 프로그램의 결함", u, "2026-12-24"),
    "impact": block("2026-04-13~12-05 체크인 시간 변경·결제 오류 신고·외국어 문의 이용 고객의 이름·전화번호·이메일 주소·문의 내용 등 유출 가능성. 전체 210개 기업·629개 시설 영향", u, "2026-12-24"),
    "remediation": block("사고 당일 불법 접근 차단·프로그램 수정, 12-07 일본 개인정보보호위원회 신고, 비정상 접근 자동 탐지·차단 기능 도입, 호텔 사칭 피싱·스미싱 주의 당부", u, "2026-12-24"),
    "occurred_date": "2026-12-05",
    "occurred_precision": "day",
    "discovered_date": "2026-12-05",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-17",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-24 23:26) 보도를 직접 열람했습니다. 토요코인·액티밸류즈 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "사고 일시·대상 기간·유출 가능 항목·영향 범위는 보도에 인용된 두 회사 공지를 근거로 삼았습니다. 실제 유출 인원은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "위탁 시스템 불법 접근", "2026-12-05", "액티밸류즈 운영 시스템에 외부인 불법 접근, 당일 차단·프로그램 수정", u),
        stage("reported", "일본 개인정보보호위원회 신고", "2026-12-07", "액티밸류즈가 사고를 신고", u),
        stage("disclosed", "토요코인 한국어 홈페이지 공지", "2026-12-17", "고객 개인정보 유출 가능성 공지", u),
        stage("followup", "액티밸류즈 추가 공지 — 영향 범위 확대", "2026-12-23", "전체 영향 범위 210개 기업·629개 시설, ANA 크라운플라자 히로시마 호텔도 영향", u),
    ],
    "sources": [
        press_src("데일리시큐 — 일본 호텔 체인 토요코인, 호텔 위탁 시스템 해킹…629개 시설 영향, 한국 여행객도 피해 우려", u, "2026-12-24"),
    ],
    "aliases": ["토요코인", "Toyoko Inn", "액티밸류즈", "ActiValues"],
})

# 8) 왓챠 — 선물하기 취약점·TV 로그인 무작위 인증번호 공격으로 회원 694명 정보 유출
u = "https://www.boannews.com/media/view.asp?idx=148226"
NEW.append({
    "incident_id": "watcha-2026",
    "org": "왓챠",
    "org_en": "Watcha",
    "region": "domestic",
    "country": "KR",
    "industry": "OTT·동영상 스트리밍",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 왓챠가 2026-12-23 공지사항에 게시한 내용을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "개별구매 선물하기 조회 취약점·TV 로그인 무작위 인증번호 공격으로 회원 694명 정보 유출",
    "summary": "온라인 동영상 서비스(OTT) 플랫폼 왓챠가 2026년 12월 23일 공지사항을 통해 12월 21일 외부 공격으로 회원 694명이 보낸 개별구매 선물하기 정보와 회원 1명의 계정 정보가 유출됐다고 밝혔습니다. 유출된 정보는 회원 694명이 보낸 개별구매 선물하기 1,289건으로 선물 카드 메시지, 콘텐츠 코드, 결제수단 종류, 결제 금액, 선물 상태 정보 등이며, 개인정보가 유출된 회원 1명의 경우 계정, 로그인 인증값, 구독권 상태, 결제 시각, 프로필 등이 유출됐습니다. 공격자는 왓챠가 운영하는 개별구매 선물하기 조회 기능의 취약점을 이용해 침투했고, TV 로그인용 인증번호를 무작위로 수백만 번 입력하는 비정상적인 방법으로 회원 1명의 계정에 접속했습니다. 왓챠는 사고 당일 공격에 사용된 계정의 접속을 차단하고 TV 로그인 프로세스에서 비정상 로그인 시도를 막도록 보안을 강화했으며 선물하기 조회 기능 취약점을 수정했습니다. 12월 22일 한국인터넷진흥원(KISA)에 신고를 마쳤고 유출 회원에게 이메일로 별도 안내했습니다.",
    "vector": block("개별구매 선물하기 조회 기능 취약점 악용 + TV 로그인용 인증번호 무작위 대입(수백만 번)으로 회원 1명 계정 접속(2026-12-21)", u, "2026-12-24"),
    "cause": block("개별구매 선물하기 조회 기능 취약점 및 TV 로그인 인증번호 무작위 대입 공격 — 보도는 '크리덴셜 스터핑'으로 설명", u, "2026-12-24"),
    "impact": block("회원 694명의 개별구매 선물하기 1,289건(선물 카드 메시지·콘텐츠 코드·결제수단 종류·결제 금액·선물 상태)과 회원 1명의 계정·로그인 인증값·구독권 상태·결제 시각·프로필", u, "2026-12-24"),
    "remediation": block("공격에 사용된 계정 접속 차단, TV 로그인 프로세스 보안 강화, 선물하기 조회 기능 취약점 수정(사고 당일), 12-22 KISA 신고, 유출 회원 이메일 안내", u, "2026-12-24"),
    "occurred_date": "2026-12-21",
    "occurred_precision": "day",
    "discovered_date": "2026-12-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-23",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-24 11:21) 보도를 직접 열람했습니다. 왓챠 공지사항 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 규모·항목·공격 방식·조치는 보도에 인용된 왓챠 공지를 근거로 삼았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "선물하기 조회 기능 취약점·인증번호 대입 공격", "2026-12-21", "회원 694명 선물하기 정보와 회원 1명 계정 정보 유출, 당일 접속 차단·조치", u),
        stage("reported", "KISA 신고", "2026-12-22", "한국인터넷진흥원에 신고", u),
        stage("disclosed", "공지사항 게시·보도", "2026-12-23", "왓챠 공지사항에 유출 사실 공개, 언론 보도", u),
    ],
    "sources": [
        press_src("보안뉴스 — 왓챠, 694명 개인정보 유출... '크리덴셜 스터핑'에 회원 계정 무단 접속도", u, "2026-12-24"),
    ],
    "aliases": ["왓챠", "Watcha", "왓챠 개인정보", "선물하기 취약점"],
})

# 9) 영국 노동당 — 당원·지지자 개인정보 일부 무단 접근
u = "https://www.boannews.com/media/view.asp?idx=148191"
NEW.append({
    "incident_id": "uk-labour-2026",
    "org": "영국 노동당(Labour Party)",
    "org_en": "Labour Party (UK)",
    "region": "overseas",
    "country": "GB",
    "industry": "정당·정치",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 노동당이 2026-12-22 당원에게 보낸 이메일을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "영국 노동당 데이터 침해 — 당원·지지자 일부 개인정보 무단 접근 가능성, 선거운동·당원 관리 도구 중단",
    "summary": "영국 집권 노동당이 2026년 12월 22일(현지시각) 데이터 침해 사고를 확인하고 일부 당원에게 개인정보를 누군가 열람했을 수 있다고 알렸습니다. 노동당은 당원과 지지자의 개인정보 일부가 침해됐으며 온라인 선거운동 도구와 당원 관리 도구의 가동을 멈췄습니다. 핵심 당원 관리·후원 시스템과 그 안의 금융 정보에는 누구도 무단 접근하지 않았으나 당의 다른 디지털 시스템에 있던 일부 데이터에 누군가 접근했고 여기에는 앞서 당에 제공된 개인정보 일부도 들어 있었습니다. 일부 수신자에게는 본인 관련 개인정보 일부를 누군가 열람했을 수 있다는 내용을 따로 보냈습니다. 노동당은 국가사이버보안센터(NCSC)와 정보감독기구 정보위원회, 경찰에 사고를 신고했고 디지털 포렌식 전문가와 함께 수습하고 있으며 피해자에게 1월에 노출 정보를 자세히 알리기로 했습니다. 피해 인원과 배후는 밝히지 않았습니다.",
    "vector": block("당의 디지털 시스템 일부에 대한 무단 접근 — 구체적인 침해 경로·일시는 공개되지 않음(2026-12-22 확인)", u, "2026-12-24"),
    "cause": block("미공개 — 노동당은 디지털 포렌식 전문가와 수습 중이라고 밝힘", u, "2026-12-24"),
    "impact": block("당원·지지자 일부의 개인정보가 열람됐을 가능성. 핵심 당원 관리·후원 시스템과 금융 정보는 무단 접근 없음. 피해 인원 미공개", u, "2026-12-24"),
    "remediation": block("온라인 선거운동·당원 관리 도구 가동 중단, NCSC·정보위원회(ICO)·경찰 신고, 디지털 포렌식 수습, 1월 노출 정보 상세 통보 예정, 피싱 주의 당부", u, "2026-12-24"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-24 13:30) 보도를 직접 열람했습니다. 노동당의 당원 이메일 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "사고 확인일·조치·신고 기관은 보도에 인용된 노동당 발표를 근거로 삼았습니다. 발생 시점·피해 인원·배후는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("disclosed", "데이터 침해 확인·당원 이메일 안내", "2026-12-22", "당원·지지자 개인정보 일부 침해 확인, 선거운동·당원 관리 도구 중단", u),
    ],
    "sources": [
        press_src("보안뉴스 — 영국 집권 노동당 데이터 침해... 당원·지지자 개인정보 일부 무단 접근", u, "2026-12-24"),
    ],
    "aliases": ["영국 노동당", "Labour Party", "UK Labour", "노동당 데이터 침해"],
})

# 10) 콴다(메스프레소) — 11만 5,258명 개인정보 추가 유출
u = "https://www.boannews.com/media/view.asp?idx=148230"
NEW.append({
    "incident_id": "qanda-2026",
    "org": "메스프레소(콴다·QANDA)",
    "org_en": "Mathpresso (QANDA)",
    "region": "domestic",
    "country": "KR",
    "industry": "에듀테크·AI 학습",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 메스프레소가 2026-12-24 공지한 내용을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "테스트 서버 사본·관리 프로그램 계정 생성 취약점으로 11만 5,258명 추가 유출 — 누적 12만 4,748건",
    "summary": "인공지능(AI) 학습 플랫폼 콴다(QANDA)를 운영하는 에듀테크 스타트업 메스프레소가 2026년 12월 17일 외부 공격자의 침입으로 회원 9,490명의 개인정보가 유출된 사고를 조사하던 중 같은 침입으로 회원 11만 5,258명의 개인정보가 추가로 유출된 것을 확인해 12월 24일 공지했습니다. 추가 유출은 서비스 개발과 시험에 쓰는 별도 서버에 예전 회원 정보 사본이 남아 있었고 이 서버의 관리 프로그램에 외부 사람도 계정을 만들 수 있는 취약점이 있어 공격자가 직접 만든 계정으로 들어가 사본을 조회하면서 발생했습니다. 회원 관리용 내부 프로그램에도 외부 사람이 계정을 만들 수 있는 문제가 있었습니다. 추가 확인된 유출 정보는 회원번호, 로그인에 쓴 서비스 이름과 계정 고유번호, 이름, 닉네임, 성별, 이메일 주소, 프로필 사진 주소, 콴다 계정 고유 식별값, 가입·소셜 로그인 연결·마지막 로그인 시각, 언어·시간대 설정 등 11만 5,226명분과 AI 튜터 대화 제목, 앱 알림 내용, 에너지 잔액, 프렌즈 이름 등입니다. 현재까지 추가 확인된 유출에 비밀번호, 휴대전화번호, 카드번호, 계좌번호, 주민등록번호 등 민감·금융 정보는 없다고 회사는 밝혔습니다. 메스프레소는 공격자 접속을 차단하고 개인정보보호위원회·한국인터넷진흥원 등 관계기관에 신고했으며, 계정 생성 취약점을 막는 조치를 하고 22일부터 추가 유출 회원에게 이메일로 유출 항목을 고지하고 있습니다.",
    "vector": block("개발·시험용 별도 서버의 관리 프로그램과 회원 관리용 내부 프로그램에서 외부인이 계정을 만들 수 있는 취약점 악용(2026-12-17 침입)", u, "2026-12-24"),
    "cause": block("테스트 서버에 남아 있던 옛 회원 정보 사본 + 외부인 계정 생성이 가능한 관리 프로그램 취약점", u, "2026-12-24"),
    "impact": block("추가 유출 11만 5,258명(상세 11만 5,226명분). 회원번호·이름·닉네임·이메일·소셜 계정 정보·AI 튜터 대화 제목·앱 알림·에너지 잔액 등. 비밀번호·휴대전화번호·카드·계좌·주민등록번호는 미확인. 기존 9,490명과 합산 12만 4,748건", u, "2026-12-24"),
    "remediation": block("공격자 접속 차단, 개인정보보호위원회·한국인터넷진흥원 등 관계기관 신고, 개발·시험 서버와 내부 프로그램의 계정 생성 차단·허용 계정 제한, 12-22부터 추가 유출 회원에게 이메일 고지", u, "2026-12-24"),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": "2026-12-17",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-24 13:23) 보도를 직접 열람했습니다. 메스프레소 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 규모·항목·원인·조치는 보도에 인용된 메스프레소 공지를 근거로 삼았습니다. 최초 9,490명 유출의 공지 시점은 보도에 명확하지 않아 12-17 인지로만 기록했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "외부 공격자 침입·일부 회원 정보 유출", "2026-12-17", "내부 시스템 해킹으로 회원 9,490명 개인정보 유출", u),
        stage("followup", "조사 중 추가 유출 확인·공지", "2026-12-24", "회원 11만 5,258명 추가 유출 확인 및 공지, 계정 생성 취약점 조치", u),
    ],
    "sources": [
        press_src("보안뉴스 — AI 학습 '콴다' 11만5000여명 개인정보 추가 유출", u, "2026-12-24"),
    ],
    "aliases": ["콴다", "QANDA", "메스프레소", "Mathpresso"],
})

# 11) 일본 KFC — 위탁 클라우드 데이터 분석 서비스 해킹, 앱 회원 최대 1,745만 명
u = "https://japan.kfc.co.jp/news_release/8208"
u2 = "https://www.bleepingcomputer.com/news/security/kfc-japan-warns-of-data-breach-affecting-up-to-1745-million-customers/"
NEW.append({
    "incident_id": "kfc-japan-2026",
    "org": "일본 KFC(켄터키프라이드치킨 재팬)",
    "org_en": "Kentucky Fried Chicken Japan, Ltd.",
    "region": "overseas",
    "country": "JP",
    "industry": "외식·프랜차이즈",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 일본 KFC가 2026-12-23 공식 뉴스릴리스로 게시한 공지로 확인했습니다.",
    "vector_type": "system",
    "headline": "위탁 클라우드 데이터 분석 서비스 해킹 — KFC 앱 회원 최대 1,745만 명 정보 유출 가능성",
    "summary": "일본 KFC가 2026년 12월 23일 공식 뉴스릴리스에서 자사가 이용하는 외부 사업자의 클라우드형 데이터 분석 서비스에 제3자의 부정 접근이 발생해 고객 개인정보 일부가 외부로 유출됐을 가능성이 있다고 밝혔습니다. 공지에 따르면 2026년 12월 18일 해당 서비스에 제3자의 부정 접근이 발생하고 고객 개인정보에 대한 부정 데이터 추출 조작이 이뤄진 사실이 12월 19일 판명됐습니다. 유출 가능성이 있는 정보는 KFC 앱 회원 최대 약 1,745만 명분으로, 회원번호, 성명(가나·일부 한자), 전화번호, 생년월일, 이메일 주소(일부), KFC 카드(선불카드) 번호 및 PIN, 외부 서비스 연동 정보(Ponta 회원 ID, V 회원번호) 등입니다. 신용카드 번호는 회사가 보유하지 않아 유출되지 않았고 앱은 이메일 인증 방식이어서 로그인 비밀번호도 보유하지 않습니다. 직원 등의 개인정보도 유출됐을 가능성이 있어 조사 중입니다. 회사는 부정 접근 경로를 차단하고 일부 선불카드 기능을 정지했으며 일본 개인정보보호위원회에 보고했습니다.",
    "vector": block("외부 사업자의 클라우드형 데이터 분석 서비스에 제3자 부정 접근·부정 데이터 추출 조작(2026-12-18 발생, 12-19 판명)", u, "2026-12-23"),
    "cause": block("위탁 클라우드 데이터 분석 서비스에 대한 제3자 부정 접근 — 침해 경로는 조사 중", u, "2026-12-23"),
    "impact": block("KFC 앱 회원 최대 약 1,745만 명분의 회원번호·성명·전화번호·생년월일·이메일(일부)·KFC 카드 번호 및 PIN·외부 서비스 연동 정보(Ponta·V 회원번호). 신용카드번호·로그인 비밀번호 미보유. 직원 정보도 유출 가능성 있어 조사 중", u, "2026-12-23"),
    "remediation": block("부정 접근 경로 차단, 영향 범위 조사, KFC 카드 일부 기능 정지, 일본 개인정보보호위원회 보고 및 관계기관 상담, 피싱·사칭 주의 당부", u, "2026-12-23"),
    "occurred_date": "2026-12-18",
    "occurred_precision": "day",
    "discovered_date": "2026-12-19",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-23",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "일본 KFC 공식 뉴스릴리스(2026-12-23) 원문과 BleepingComputer 보도(2026-12-24, Bill Toulas)를 직접 열람했습니다.",
    "source_note": "발생·판명일, 대상·유출 항목, 조치는 일본 KFC 공식 뉴스릴리스를 근거로 삼았습니다. '최대 약 1,745만 명'은 조사 대상 회원 정보의 규모로 실제 유출 인원 확정치가 아닙니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "위탁 클라우드 데이터 분석 서비스 부정 접근·부정 추출", "2026-12-18", "제3자의 부정 접근으로 고객 개인정보에 대한 부정 데이터 추출 조작 발생", u),
        stage("discovered", "부정 추출 판명", "2026-12-19", "12월 19일 부정 데이터 추출 조작 판명", u),
        stage("disclosed", "공식 뉴스릴리스 게시·보도", "2026-12-23", "공식 홈페이지에 사과·안내문 게시, BleepingComputer 보도", u),
    ],
    "sources": [
        press_src("일본 KFC 뉴스릴리스 — 外部事業者クラウドサービスへの不正アクセスに伴う個人情報流出の可能性に関するお詫びとお知らせ", u, "2026-12-23", kind="공식"),
        press_src("BleepingComputer — KFC Japan warns of data breach affecting up to 17.45 million customers", u2, "2026-12-24"),
    ],
    "aliases": ["KFC Japan", "일본 KFC", "케터키프라이드치킨 재팬", "KFC 앱"],
})

# 12) 싱가포르 NHG Health — CRM 침해로 약 110만 명 정보 노출
u = "https://www.bleepingcomputer.com/news/security/singapore-healthcare-data-breach-impacts-11-million-people/"
NEW.append({
    "incident_id": "nhg-health-2026",
    "org": "NHG Health·Synapxe(싱가포르)",
    "org_en": "NHG Health · Synapxe",
    "region": "overseas",
    "country": "SG",
    "industry": "공공의료",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. NHG Health·Synapxe 공동 성명을 인용한 BleepingComputer 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "피드백 설문 앱 취약점·세션 키 오용으로 CRM 침해 — 환자·입주민 약 110만 명 정보 노출",
    "summary": "싱가포르 공공의료기관 NHG Health와 공공의료 IT 제공사 Synapxe가 2026년 12월 24일(현지시각) 공동 성명에서 약 110만 명의 개인정보가 노출된 데이터 침해 사고를 공개했습니다. 침해는 12월 22일 사이버 위협 점검 중 발견됐으며, IT팀이 비정상 접근을 탐지한 뒤 이력 로그를 분석해 공격자가 2026년 8월과 9월 세 차례에 걸쳐 NHG Health의 고객관계관리(CRM) 시스템에 침입한 사실을 확인했습니다. 공격자는 환자·입주민과의 상호작용을 관리하는 피드백 설문 애플리케이션을 통해 접근했고, 조사 결과 애플리케이션 취약점과 세션 키 오용이 결합돼 공격자 활동을 정상 접근과 구별하기 어렵게 만들었습니다. 노출된 개인정보는 성명, 연락처, 주민등록번호(NRIC), 연령, 만성질환 관리 코드 등입니다. NHG Health는 영향받은 계정을 비활성화하고 고객경험 설문을 오프라인으로 전환했으며, 해당 CRM은 의료기록·금융정보 시스템과 분리된 외부 클라우드 환경에 있어 의료기록과 금융정보는 노출되지 않았다고 밝혔습니다. 싱가포르 보건부 장관은 데이터 변조·유출 증거는 아직 없고 몸값 요구도 없었다며 AI 도구를 이용한 기회주의적 공격 가능성을 언급했습니다. 사고는 싱가포르 사이버보안청·개인정보보호위원회·경찰에 신고됐습니다.",
    "vector": block("피드백 설문 애플리케이션 취약점과 세션 키 오용으로 CRM 시스템에 침입(2026년 8~9월 세 차례)", u, "2026-12-24"),
    "cause": block("설문 애플리케이션 취약점 + 세션 키 오용 — 어느 공급사 소프트웨어의 취약점인지는 미공개", u, "2026-12-24"),
    "impact": block("약 110만 명의 성명·연락처·NRIC·연령·만성질환 관리 코드. 의료기록·금융정보는 미노출. 데이터 변조·유출 증거와 몸값 요구는 없다고 싱가포르 보건부 장관이 발표", u, "2026-12-24"),
    "remediation": block("영향받은 계정 비활성화, 고객경험 설문 오프라인 전환, 10월 보안 업데이트 적용 후 추가 침해 미탐지, 싱가포르 사이버보안청·개인정보보호위원회·경찰 신고, 보건부의 보안 업데이트 주기 확대 및 AI 모의침투테스트 도입", u, "2026-12-24"),
    "occurred_date": "2026-08",
    "occurred_precision": "month",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-24",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "BleepingComputer(2026-12-24 15:35, Lawrence Abrams) 보도를 직접 열람했습니다. NHG Health·Synapxe 공동 성명 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시기(8~9월 세 차례)·노출 항목·조치는 보도에 인용된 공동 성명을 근거로 삼았습니다. 침해 세 차례 중 첫 시기를 2026-08로 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "CRM 시스템 세 차례 침해", "2026-08", "2026년 8~9월 세 차례에 걸쳐 피드백 설문 앱을 통해 CRM 침해", u),
        stage("discovered", "비정상 접근 탐지·이력 로그 분석", "2026-12-22", "사이버 위협 점검 중 비정상 접근을 발견하고 이력 로그 분석", u),
        stage("disclosed", "공동 성명 발표·보도", "2026-12-24", "NHG Health·Synapxe 공동 성명, BleepingComputer 보도", u),
    ],
    "sources": [
        press_src("BleepingComputer — Singapore healthcare data breach impacts 1.1 million people", u, "2026-12-24"),
    ],
    "aliases": ["NHG Health", "Synapxe", "싱가포르 의료", "Singapore healthcare"],
})

# 13) 국제성모병원 — 결제 위탁사 한국신용카드결제(KOCES) SmartRPA 해킹 피해
u = "https://www.ish.or.kr/main/contents.do?a_num=95162410&b_num=12720&proc_type=view"
NEW.append({
    "incident_id": "ismh-2026",
    "org": "가톨릭관동대학교 국제성모병원",
    "org_en": "International St. Mary's Hospital",
    "region": "domestic",
    "country": "KR",
    "industry": "의료·병원",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 국제성모병원이 2026-12-23 공식 홈페이지에 게시한 개인정보 유출 사고 안내로 확인했습니다.",
    "vector_type": "credential",
    "headline": "결제 위탁사 한국신용카드결제(KOCES) SmartRPA 해킹 피해 — 환자번호 유출",
    "summary": "가톨릭관동대학교 국제성모병원이 카드 결제와 현금영수증 처리를 위해 이용하는 한국신용카드결제(주)(KOCES)가 제공하는 가맹점 업무 서비스 시스템(SmartRPA)에 외부인이 비인가 접근해 병원을 이용한 고객의 개인정보 및 개인신용정보 일부가 유출된 사실을 확인했습니다. 병원은 2026년 12월 23일 공식 홈페이지에 개인정보 유출 사고 안내를 게시했습니다. 안내에 따르면 사고는 2026년 12월 12일 오전 11시 24분경 발생했고, 병원은 12월 21일 오전 11시 30분경 한국신용카드결제로부터 통보받아 확인했습니다. 대상은 2020년 7월부터 2025년 12월까지 병원에서 카드 또는 현금영수증으로 결제한 고객 중 일부이며, 현재까지 확인된 유출 항목은 환자번호입니다. 카드 유효기간과 CVC, 의료정보, 아이디·비밀번호 등 계정 정보는 유출 항목에 포함되지 않았습니다. 병원은 한국신용카드결제와 협력해 대응하고 있으며 피해 의심 고객에게 카드 이용내역 확인과 카드사 신고를 안내하고 있습니다.",
    "vector": block("결제 위탁사 한국신용카드결제(KOCES)의 가맹점 업무 서비스 시스템(SmartRPA)에 외부인 비인가 접근(2026-12-12 11:24)", u, "2026-12-23"),
    "cause": block("외부인의 비인가 접근 — 한국신용카드결제 관리자 계정 탈취 사고로 보도됨(2026-12-23)", u, "2026-12-23"),
    "impact": block("2020-07~2025-12 카드·현금영수증 결제 고객 일부의 환자번호. 카드 유효기간·CVC·의료정보·계정 정보는 미유출. 피해 인원 미공개", u, "2026-12-23"),
    "remediation": block("한국신용카드결제 탈취 계정 삭제·해외 IP 차단·접속 IP 제한·취약점 점검 및 모의해킹, 카드사 이상거래 감시, 병원의 피해 예방 안내", u, "2026-12-23"),
    "occurred_date": "2026-12-12",
    "occurred_precision": "day",
    "discovered_date": "2026-12-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-23",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "evidence_note": "국제성모병원 공식 홈페이지 개인정보 유출 사고 안내(2026-12-23 17:14) 원문을 직접 열람했습니다.",
    "source_note": "발생 일시·통보 일시·대상·유출 항목·조치는 병원 공식 안내를 근거로 삼았습니다. 관리자 계정 탈취 경위는 한국신용카드결제(KOCES) 2026-12-23 공지를 인용한 보도를 참고했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "KOCES SmartRPA 비인가 접근", "2026-12-12", "오전 11시 24분경 한국신용카드결제 가맹점 업무 서비스 시스템에 외부인 비인가 접근", u, "2026-12-12 11:24"),
        stage("notified", "KOCES로부터 통보", "2026-12-21", "오전 11시 30분경 한국신용카드결제로부터 통보받아 확인", u, "2026-12-21 11:30"),
        stage("disclosed", "병원 홈페이지 개인정보 유출 사고 안내", "2026-12-23", "공식 홈페이지에 개인정보 유출 사고 안내 게시", u, "2026-12-23 17:14"),
    ],
    "sources": [
        press_src("가톨릭관동대학교 국제성모병원 — 개인정보 유출 사고 안내(2026-12-23)", u, "2026-12-23", kind="공식"),
    ],
    "aliases": ["국제성모병원", "가톨릭관동대학교 국제성모병원", "International St. Mary's Hospital", "한국신용카드결제"],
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

    # 기존 사고 후속 보도(극동대 추가 유출) 근거를 보강
    fu = "https://www.dailysecu.com/news/articleView.html?idxno=210491"
    for inc in incidents:
        if inc["incident_id"] == "far-east-univ-2026":
            if not any(s.get("url") == fu for s in (inc.get("sources") or [])):
                inc.setdefault("sources", []).append(
                    press_src("데일리시큐 — 극동대, 개인정보 추가 유출 정황…주민등록번호 포함 입시·생활관 자료 11만여 건", fu, "2026-12-25"))
            inc["incident_status_checked_on"] = TODAY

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
    import re
    note = re.sub(r"수록 \d+건은 [0-9-]+까지", "수록 %d건은 %s까지" % (len(incidents), TODAY), note)
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
