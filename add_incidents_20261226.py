# -*- coding: utf-8 -*-
"""2026-12-26 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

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
TODAY = "2026-12-26"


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

# 1) 연세대학교 — 12월 24일 대표 홈페이지 외부 비정상 접근, 랜섬웨어 공격 추정
u = "https://www.dailysecu.com/news/articleView.html?idxno=210495"
u2 = "https://www.boannews.com/news/articleView.html?idxno=148242"
NEW.append({
    "incident_id": "yonsei-dec-2026",
    "org": "연세대학교",
    "org_en": "Yonsei University",
    "region": "domestic",
    "country": "KR",
    "industry": "교육·대학",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 연세대 정보통신처 안내 이메일·문자를 인용한 데일리시큐·보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "대표 홈페이지 외부 비정상 접근 — 랜섬웨어 공격 추정, 학사정보시스템 접속 제한",
    "summary": "연세대학교가 2026년 12월 24일 낮 12시경 대표 홈페이지에 대한 외부의 비정상적인 접근 정황을 확인했고, 금전을 요구하는 협박성 이메일도 접수돼 경찰에 수사를 요청했습니다. 서울경찰청 사이버수사대는 24일 저녁 신고를 접수해 현장에 출동했으며 경찰은 이번 공격을 랜섬웨어 공격으로 추정하고 있습니다. 연세대 정보통신처는 같은 날 오후 11시 34분경 학내 구성원에게 이메일을 보내 대표 홈페이지에 대한 외부의 비정상적인 접근이 확인됐고 이 과정에서 일부 구성원의 개인정보가 유출됐을 가능성이 있다고 안내했습니다. 학교는 공격 경로를 차단하는 등 긴급 보안조치를 하고 추가 피해 방지를 위해 정보시스템 접속을 교내 인터넷망으로 제한했으며, 25일 오후까지 대표 홈페이지와 연세포털서비스·학사정보시스템의 교외 접속이 정상적으로 이뤄지지 않았습니다. 학교는 교육부 사이버안전센터와 한국인터넷진흥원(KISA)에도 사고를 알렸습니다. 공격 조직·최초 침투 경로·악용된 취약점·시스템 암호화 여부·개인정보 반출 규모는 아직 공개되지 않았고, 이번 공격과 지난 10월 연세포털서비스 해킹의 연관성도 확인되지 않았습니다.",
    "vector": block("대표 홈페이지에 대한 외부의 비정상적인 접근(2026-12-24 낮 12시경 확인) — 경찰은 랜섬웨어 공격으로 추정", u, "2026-12-25"),
    "cause": block("공격 조직·최초 침투 경로·악용된 취약점 미공개. 10월 포털 해킹과의 연관성도 미확인", u, "2026-12-25"),
    "impact": block("일부 구성원의 개인정보 유출 가능성(규모 미공개). 대표 홈페이지·학사정보시스템 접속 제한, 학사·성적 데이터 유출·훼손 여부는 미공개", u, "2026-12-25"),
    "remediation": block("공격 경로 차단, 정보시스템 접속을 교내 인터넷망으로 제한, 경찰 수사 요청·교육부 사이버안전센터·KISA 신고, 개인정보 유출 여부·피해 범위 조사 중", u, "2026-12-25"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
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
    "evidence_note": "데일리시큐(2026-12-25 14:24)·보안뉴스(2026-12-25 15:01) 보도를 직접 열람했습니다. 학교가 보낸 안내 이메일·공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "인지 일시·안내 시각·접속 제한은 보도에 인용된 정보통신처 안내를, 랜섬웨어 추정은 경찰 발표를 근거로 삼았습니다. 피해 규모는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "대표 홈페이지 외부 비정상 접근 확인", "2026-12-24",
              "낮 12시경 대표 홈페이지에 대한 외부의 비정상적인 접근 정황 확인, 협박성 이메일 접수", u, "2026-12-24 12:00"),
        stage("notified", "정보통신처 학내 구성원 이메일 안내", "2026-12-24",
              "오후 11시 34분경 외부 비정상 접근과 개인정보 유출 가능성 안내, 긴급 보안조치", u, "2026-12-24 23:34"),
        stage("disclosed", "경찰 수사·보도", "2026-12-25",
              "서울경찰청 사이버수사대 24일 저녁 신고 접수·현장 출동(랜섬웨어 추정), 25일 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — [긴급] 연세대, 두 달 만에 또 해킹…랜섬웨어 공격 추정, 홈페이지·학사정보시스템 접속 불가", u, "2026-12-25"),
        press_src("보안뉴스 — 연세대, 두 달 만에 또 해킹 정황... 대표 홈페이지도 '먹통'", u2, "2026-12-25"),
    ],
    "aliases": ["연세대", "연세대학교", "Yonsei University", "연세대 해킹"],
})

# 2) 연세대학교 — 10월 연세포털서비스 비인가 접근, 약 1만~1만 5,000명 개인정보 유출
u = "https://www.yna.co.kr/view/AKR20261022048751004"
u2 = "https://www.newsis.com/view/NISX20261022_0003837363"
u3 = "https://www.seoul.co.kr/news/society/accident/2026/10/23/20261023010010"
NEW.append({
    "incident_id": "yonsei-portal-2026",
    "org": "연세대학교",
    "org_en": "Yonsei University",
    "region": "domestic",
    "country": "KR",
    "industry": "교육·대학",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 연세대 정보통신처 '개인정보 유출 안내'(2026-10-22)를 인용한 연합뉴스·뉴시스·서울신문 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "연세포털서비스 외부 비인가 접근 — 재학생·졸업생 등 약 1만~1만 5,000명 개인정보 유출",
    "summary": "연세대학교 정보통신처가 2026년 10월 22일 '개인정보 유출 안내'를 통해 연세포털서비스에 대한 외부의 비인가 접근으로 일부 구성원의 개인정보가 유출된 사실이 확인됐다고 공지했습니다. 유출 사고는 10월 20일 오후 7시 41~43분과 10월 21일 오전 10시 4~11분 두 차례에 걸쳐 발생했습니다. 유출된 정보는 학번·사번, 이름, 휴대전화번호, 이메일 주소, 소속 부서, 신분 코드, 최종 로그인 IP와 로그인 식별키·비밀번호 오류 횟수·비밀번호 변경 일시·사용자 상태 코드 등 일부 시스템 관리 정보이며 주민등록번호·외국인등록번호·여권번호 등 고유식별정보와 민감정보는 포함되지 않았다고 학교는 설명했습니다. 피해 규모는 연합뉴스·뉴시스·서울신문이 '약 1만여 명'으로, 중앙일보·보안뉴스는 '약 1만 5,000명 안팎'으로 보도해 보도별 수치가 다릅니다. 학교는 공격자의 IP와 유출 경로를 차단하고 시스템 전반의 보안 점검을 실시했으며 개인정보보호위원회·한국인터넷진흥원(KISA)·교육부에 신고하고 수사를 의뢰했습니다. 서울경찰청 사이버범죄수사대가 내사에 착수했습니다. 사고 약 일주일 전인 10월 14일 텔레그램에 연세대 도메인 웹사이트의 웹쉘 접속 권한을 판매한다는 글이 올라와 학교가 점검했으나 당시 해킹 피해는 확인되지 않았고, 이번 사고와의 연관성도 확인되지 않았습니다.",
    "vector": block("연세포털서비스에 대한 외부의 비인가 접근 — 10월 20일 오후 7시 41~43분, 10월 21일 오전 10시 4~11분 두 차례", u, "2026-10-22"),
    "cause": block("외부 비인가 접근 — 구체적인 침해 경로·취약점은 공개되지 않음", u, "2026-10-22"),
    "impact": block("재학생·졸업생·교직원 등 약 1만~1만 5,000명의 학번·사번, 이름, 휴대전화번호, 이메일, 부서명, 최종 로그인 IP, 일부 시스템 관리 정보. 주민등록번호 등 고유식별정보·민감정보 미포함", u, "2026-10-22"),
    "remediation": block("공격자 IP·유출 경로 차단, 시스템 전반 보안 점검, 개인정보보호위원회·KISA·교육부 신고 및 수사 의뢰, 홈페이지 개인별 유출 항목 안내·피해 상담", u, "2026-10-22"),
    "occurred_date": "2026-10-20",
    "occurred_precision": "day",
    "discovered_date": "2026-10-21",
    "discovered_precision": "day",
    "disclosed_date": "2026-10-22",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "연합뉴스(2026-10-22 16:48)·뉴시스(2026-10-22 17:11)·서울신문(2026-10-23 00:05) 보도를 직접 열람했습니다. 학교 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 일시·유출 항목·조치는 보도에 인용된 정보통신처 안내를 근거로 삼았습니다. 피해 규모는 보도별로 '약 1만여 명'과 '약 1만 5,000명'으로 엇갈려 범위로 표기했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "연세포털서비스 1차 비인가 접근", "2026-10-20",
              "오후 7시 41~43분 연세포털서비스에 외부 비인가 접근", u, "2026-10-20 19:41"),
        stage("occurred", "2차 비인가 접근", "2026-10-21",
              "오전 10시 4~11분 다른 IP로 두 번째 비인가 접근, 차단", u, "2026-10-21 10:04"),
        stage("disclosed", "개인정보 유출 안내·보도", "2026-10-22",
              "정보통신처 '개인정보 유출 안내' 게시·구성원 문자 발송, 경찰 내사 착수", u),
    ],
    "sources": [
        press_src("연합뉴스 — 연세대 포털 해킹, 학생 등 1만여명 정보 유출…경찰 내사 착수(종합)", u, "2026-10-22"),
        press_src("뉴시스 — 경찰, '연세대 1만여명 개인정보 유출' 입건 전 조사 착수(종합)", u2, "2026-10-22"),
        press_src("서울신문 — [단독] 해킹 징후에도… 연세대 1만여명 개인정보 유출", u3, "2026-10-23"),
    ],
    "aliases": ["연세대", "연세대학교", "연세포털", "연세포털서비스", "Yonsei University"],
})

# 3) 네이버클라우드 — 공공기관용 클라우드 관리형 쿠버네티스(NKS) 외부 비정상 접근
u = "https://www.yna.co.kr/view/AKR20261225061400017"
u2 = "https://www.boannews.com/news/articleView.html?idxno=148245"
u3 = "https://www.etnews.com/20261226000001"
u4 = "https://zdnet.co.kr/view/?no=20261225210458"
NEW.append({
    "incident_id": "naver-cloud-2026",
    "org": "네이버클라우드(NAVER Cloud)",
    "org_en": "NAVER Cloud Corp.",
    "region": "domestic",
    "country": "KR",
    "industry": "클라우드·IT 서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 네이버클라우드 발표를 인용한 연합뉴스·전자신문·보안뉴스 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "공공기관용 클라우드 관리형 쿠버네티스(NKS) 외부 비정상 접근 — 일부 고객사 관리자 이메일·전화번호 유출",
    "summary": "네이버클라우드가 2026년 12월 25일 공공기관용 클라우드의 관리형 쿠버네티스 서비스(NKS)에서 외부 공격자의 비정상적인 접근 시도를 인지해 개인정보보호위원회와 한국인터넷진흥원(KISA) 등 관계 기관에 신고했다고 밝혔습니다. 사고 인지 시점은 회사 발표 기준 12월 23일이며, 일부 보도는 12월 22일 포착으로 적었고 KISA는 데일리시큐에 사고 발생일을 12월 23일로 밝혔습니다. 이번 사고로 NKS 구성에 필요한 일부 고객사 관리자 계정의 이메일 주소와 전화번호 일부가 유출된 것으로 파악됐습니다. 사고 영향은 공공기관용 클라우드에서 NKS를 이용하는 일부 고객사의 관리자 계정에 한정됐고 해당 공공기관이 운영하는 서비스 이용자 피해는 없었다고 회사는 설명했습니다. 네이버클라우드는 사고 인지 즉시 외부 접근을 차단하고 관리자 인증 수단을 파기하는 등 긴급 보안 조치를 완료했으며, 12월 25일 전체 클라우드 고객을 대상으로 임시 접근 인증 키 비활성화·재발급과 외부 프로그램을 통한 접근 키 발급, 하위 계정 생성·수정, 비밀번호 재설정 일시 제한을 공지했습니다. 정확한 사고 원인·침해 경로·유출 규모는 관계 기관과 조사 중입니다.",
    "vector": block("공공기관용 클라우드 관리형 쿠버네티스 서비스(NKS)에 외부 공격자의 비정상적인 접근 시도(회사 발표 기준 2026-12-23 인지)", u, "2026-12-25"),
    "cause": block("외부 공격자의 비정상 접근 — 원인·침해 경로는 관계 기관과 조사 중", u, "2026-12-25"),
    "impact": block("NKS 구성에 필요한 일부 고객사 관리자 계정의 이메일 주소·전화번호 일부. 공공기관 서비스 이용자 피해는 없다고 회사가 발표. 유출 규모 미공개", u, "2026-12-25"),
    "remediation": block("외부 접근 차단, 관리자 인증 수단 파기, 개인정보보호위원회·KISA 신고, 전체 고객 대상 임시 접근 키 비활성화·외부 프로그램 키 발급 제한, 조사 중", u, "2026-12-25"),
    "occurred_date": "2026-12-23",
    "occurred_precision": "day",
    "discovered_date": "2026-12-23",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "연합뉴스(2026-12-25 19:48)·전자신문(2026-12-26)·보안뉴스(2026-12-25 22:41)·ZDNet korea(2026-12-25 21:12) 보도를 직접 열람했습니다. 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 항목·조치·이용자 피해 없음은 회사 발표를 인용한 보도를 근거로 삼았습니다. 사고 인지일은 회사 발표 기준 12월 23일로 적었고, ZDNet은 22일 포착으로 보도했습니다. 피해 규모는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "NKS 외부 비정상 접근 인지·신고", "2026-12-23",
              "공공기관용 클라우드 NKS에서 외부 공격자의 비정상적 접근 시도 인지, 개인정보보호위원회·KISA 신고", u, "2026-12-23"),
        stage("disclosed", "회사 발표·보도", "2026-12-25",
              "일부 고객사 관리자 이메일·전화번호 유출 확인, 전체 고객 대상 긴급 보안 조치 공지", u),
    ],
    "sources": [
        press_src("연합뉴스 — 네이버클라우드 공공기관용 서비스 해킹…관리자 정보 유출", u, "2026-12-25"),
        press_src("전자신문 — 네이버클라우드 해킹 피해…공공기관 관리자 이메일·전화번호 유출", u3, "2026-12-26"),
        press_src("ZDNet korea — 네이버클라우드, 일부 고객사 관리자 연락처 유출…전 고객 긴급 보안 조치", u4, "2026-12-25"),
        press_src("보안뉴스 — 네이버클라우드 공공기관용 서비스 해킹... 일부 고객사 관리자 정보 유출", u2, "2026-12-25"),
    ],
    "aliases": ["네이버클라우드", "NAVER Cloud", "NKS", "공공기관용 클라우드", "네이버 클라우드 해킹"],
})

# 4) 관세청 — 여행자 휴대품 세관신고 웹 비정상 접근, 약 86만 명 개인정보 유출 추정
u = "https://www.yna.co.kr/view/AKR20261225038052002"
u2 = "https://www.boannews.com/news/articleView.html?idxno=148243"
u3 = "https://www.hani.co.kr/arti/economy/economy_general/1293689.html"
u4 = "https://www.kyeonggi.com/article/20261225580106"
NEW.append({
    "incident_id": "customs-2026",
    "org": "관세청·한국관세정보원",
    "org_en": "Korea Customs Service · Korea Customs Information Institute",
    "region": "domestic",
    "country": "KR",
    "industry": "공공행정·세관",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 관세청 보도자료(2026-12-25)를 인용한 연합뉴스·보안뉴스·한겨레 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "여행자 휴대품 세관신고 웹에 AI 활용 해킹 추정 비정상 접근 — 약 86만 명 개인정보 유출 추정",
    "summary": "관세청이 2026년 12월 25일 보도자료를 통해 지난 12월 22일 여행자 휴대품 세관신고 웹에서 인공지능(AI)을 활용한 해킹으로 판단되는 비정상적 접근을 확인하고 즉시 긴급 차단 등 보안 조치를 실시했다고 밝혔습니다. 관세청은 해당 해킹으로 현재까지 약 86만 명의 정보가 노출된 것으로 추정하고 있습니다. 유출이 추정되는 항목은 성명, 생년월일, 여권번호 앞 3자리(9자리 중 뒤 6자리는 마스킹), 일부 세관신고 내역, 동반 가족 수, 승무원 여부 등입니다. 해당 웹은 2021년 개설돼 약 5년간 축적된 정보가 유출된 것으로 보인다고 관세청 관계자는 설명했습니다. 경기일보에 따르면 한국관세정보원은 개인정보보호위원회에 유출 사실을 신고했습니다. 관세청은 12월 24일 이종욱 관세청장 주재로 긴급대책회의를 열고 긴급대응팀 구성·비상근무체계 가동에 나섰으며, 12월 25일 유출이 의심되는 정보주체 전원에게 알림톡으로 유출 안내문을 발송했습니다. 관세청은 해킹의 세부 과정과 원인을 정밀 분석하고 국가정보원과 한국인터넷진흥원에 합동 시스템 점검을 요청할 예정입니다. AI가 구체적으로 어떤 방식으로 활용됐는지와 실제 외부 유출 규모는 아직 확인되지 않았습니다.",
    "vector": block("여행자 휴대품 세관신고 웹에 AI를 활용한 해킹으로 판단되는 비정상적 접근(2026-12-22), 즉시 긴급 차단", u, "2026-12-25"),
    "cause": block("AI를 활용한 해킹으로 판단되는 비정상 접근 — 세부 과정·원인은 정밀 분석 중", u, "2026-12-25"),
    "impact": block("약 86만 명의 정보 노출 추정 — 성명, 생년월일, 여권번호 앞 3자리(뒤 6자리 마스킹), 일부 세관신고 내역, 동반 가족 수, 승무원 여부. 정확한 규모는 조사 중", u, "2026-12-25"),
    "remediation": block("긴급 차단 등 보안 조치, 긴급대책회의·긴급대응팀·비상근무, 유출 의심 정보주체 전원 알림톡 안내, 개인정보보호위원회 신고, 국정원·KISA 합동 시스템 점검 요청", u, "2026-12-25"),
    "occurred_date": "2026-12-22",
    "occurred_precision": "day",
    "discovered_date": "2026-12-22",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "연합뉴스(2026-12-25 15:24)·보안뉴스(2026-12-25 15:27)·한겨레(2026-12-25)·경기일보(2026-12-25) 보도를 직접 열람했습니다. 관세청 보도자료 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생일·유출 추정 규모·항목·조치는 보도에 인용된 관세청 보도자료를 근거로 삼았습니다. 한국관세정보원의 개인정보보호위원회 신고와 22일 오후 5시경 감지 시각은 경기일보 보도에서 확인했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "세관신고 웹 비정상 접근 감지·긴급 차단", "2026-12-22",
              "여행자 휴대품 세관신고 웹에 AI 활용 해킹으로 판단되는 비정상적 접근 확인, 즉시 긴급 차단", u, "2026-12-22"),
        stage("responding", "긴급대책회의·긴급대응팀 구성", "2026-12-24",
              "이종욱 관세청장 주재 긴급대책회의, 긴급대응팀 구성·비상근무체계 가동", u),
        stage("disclosed", "보도자료 발표·유출 안내문 발송", "2026-12-25",
              "관세청 보도자료 발표, 유출 의심 정보주체 전원에 알림톡 안내문 발송", u),
    ],
    "sources": [
        press_src("연합뉴스 — 여행자 세관신고 웹 뚫렸다…86만명 이름·여권번호 유출 추정(종합)", u, "2026-12-25"),
        press_src("보안뉴스 — 관세청 여행자 휴대품 세관신고 웹, AI 해킹으로 털렸나? 약 86만명 개인정보 유출", u2, "2026-12-25"),
        press_src("한겨레 — 관세청 “세관신고 웹 AI 해킹…86만명 개인정보 유출 추정”", u3, "2026-12-25"),
        press_src("경기일보 — 관세청 여행자 세관신고 웹 해킹…86만명 개인정보 유출 추정", u4, "2026-12-25"),
    ],
    "aliases": ["관세청", "한국관세정보원", "여행자 휴대품 세관신고", "세관신고 웹", "Korea Customs Service"],
})

# 5) Eclipse Adoptium — CI 시크릿 유출·마켓플레이스 서명 키로 Temurin 17 목록 변조
u = "https://thehackernews.com/2026/12/leaked-adoptium-key-used-to-sign.html"
NEW.append({
    "incident_id": "adoptium-2026",
    "org": "이클립스 어답티움(Eclipse Adoptium, Temurin)",
    "org_en": "Eclipse Adoptium (Eclipse Foundation)",
    "region": "overseas",
    "country": "CA",
    "industry": "오픈소스·소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. The Hacker News가 SafeDep·StepSecurity 보고서와 프로젝트의 X 성명을 인용해 보도했습니다.",
    "vector_type": "credential",
    "headline": "봇 계정 탈취로 CI 시크릿·마켓플레이스 서명 키 유출 — Temurin 17 다운로드 링크 외부 호스트로 변조 시도",
    "summary": "이클립스 어답티움(Eclipse Adoptium)의 봇 계정 두 개(eclipse-temurin-bot, adoptium-bot)가 탈취돼 2026년 12월 24일 공개 GitHub Actions 로그로 CI 시크릿을 십진수 목록 형태로 출력해 유출시켰습니다. 유출된 시크릿에는 마켓플레이스 서명 키, Artifactory·Docker Hub·Jenkins 자격증명, Slack·Codecov 토큰, 봇 계정 토큰 3개가 포함됐습니다. 같은 날 오후 3시 26분 50초(UTC) 탈취된 adoptium-bot 계정이 공식 마켓플레이스 목록 데이터 저장소(marketplace-data)에 풀 리퀘스트를 열어 스스로 병합하며 Temurin JDK 17.0.21.1+2 리눅스 x64 다운로드 링크를 공식 GitHub 릴리스 주소에서 외부 HTTP 호스트(93ymtz.dnslog[.]cn)로 바꿨고, 마켓플레이스 서명 파일 두 개도 교체했습니다. 같은 계정은 오후 3시 31분 00초(UTC)에 변경을 되돌렸습니다. SafeDep은 14시 40분(UTC) 프로젝트에 이 사고를 알렸고, StepSecurity는 12시 49분~16시 03분(UTC) 사이 11개 저장소에 61건의 커밋(되돌리기 포함)이 있었으며 api.adoptium.net 운영 배포 브랜치에 대한 직접 푸시가 14시 47분(UTC) 수용됐다고 집계했습니다. 어답티움은 19시 10분(UTC) 공개 성명에서 영향받은 시크릿을 모두 교체하고 조사 동안 어답티움 API를 선제적으로 중단한다고 밝혔습니다. 현재까지 Temurin 릴리스 파일·패키지 저장소·공식 도커 이미지가 바뀐 증거는 없고 아카이브 이름·SHA-256 체크섬도 그대로였으며, 변조된 목록이 실제로 제공됐는지와 이날 활동이 허가된 모의침투였는지는 확인되지 않았습니다.",
    "vector": block("봇 계정 탈취 후 워크플로를 푸시해 CI 시크릿을 공개 Actions 로그로 출력, 탈취한 마켓플레이스 서명 키로 다운로드 링크·서명 파일 교체(2026-12-24 15:26:50 UTC, 15:31:00 UTC 되돌림)", u, "2026-12-25"),
    "cause": block("봇 계정 2개 탈취 — 어떤 방법으로 계정이 탈취됐는지는 미확인. 커밋 메시지는 '허가된 모의침투'를 주장했지만 확인되지 않음", u, "2026-12-25"),
    "impact": block("마켓플레이스 서명 키, Artifactory·Docker Hub·Jenkins 자격증명, Slack·Codecov 토큰, 봇 계정 토큰 3개 유출. Temurin 릴리스 파일·패키지 저장소·공식 도커 이미지 변경 증거는 없음, 변조 목록이 실제 제공됐는지는 미확인", u, "2026-12-25"),
    "remediation": block("영향받은 시크릿 전부 교체, 조사 동안 Adoptium API 선제 중단, 무결성 점검 진행 중(복구 일정 미정)", u, "2026-12-25"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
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
    "evidence_note": "The Hacker News(2026-12-25, Swati Khandelwal) 보도를 직접 열람했습니다. SafeDep·StepSecurity 보고서와 프로젝트 X 성명 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "시각(UTC)·유출 시크릿 목록·커밋 수·API 중단은 보도에 인용된 SafeDep·StepSecurity 보고서와 어답티움 X 성명을 근거로 삼았습니다. 변조 목록이 실제로 노출됐는지는 확인되지 않아 단정하지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "봇 계정으로 CI 시크릿 로그 유출", "2026-12-24",
              "SafeDep 14:40 UTC에 프로젝트에 알림. 12:49~16:03 UTC 11개 저장소에 커밋 61건, api.adoptium.net 운영 브랜치 직접 푸시 14:47 UTC 수용", u, "2026-12-24 14:47 UTC"),
        stage("occurred", "마켓플레이스 목록 다운로드 링크 변조·되돌림", "2026-12-24",
              "adoptium-bot이 PR 자체 병합 15:26:50 UTC, Temurin 17.0.21.1+2 리눅스 x64 링크를 외부 호스트로 변경·서명 교체, 15:31:00 UTC 되돌림", u, "2026-12-24 15:26 UTC"),
        stage("disclosed", "프로젝트 공개 성명·보도", "2026-12-24",
              "19:10 UTC X 성명: 영향 시크릿 교체·Adoptium API 선제 중단, 조사 중", u, "2026-12-24 19:10 UTC"),
    ],
    "sources": [
        press_src("The Hacker News — Leaked Adoptium Key Used to Sign Temurin 17 Marketplace Listing with Altered Download URL", u, "2026-12-25"),
    ],
    "aliases": ["Adoptium", "Eclipse Adoptium", "Temurin", "어답티움", "adoptium-bot", "Temurin 17"],
})

# 6) 코인베이스 — 입금 처리 버그 악용, 법인 자금 탈취
u = "https://thehackernews.com/2026/12/hackers-exploit-coinbase-deposit.html"
NEW.append({
    "incident_id": "coinbase-deposit-2026",
    "org": "코인베이스(Coinbase)",
    "org_en": "Coinbase Global, Inc.",
    "region": "overseas",
    "country": "US",
    "industry": "가상자산 거래소",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 코인베이스 최고보안책임자(CSO) X 게시글을 인용한 The Hacker News 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "입금 처리 버그 악용해 법인 자금 소액 탈취 — 고객 자금·시스템 침해는 없다고 발표",
    "summary": "코인베이스가 2026년 12월 25일(현지시간) 입금 처리(deposit processing) 버그가 악용돼 자사 법인 자금 일부가 탈취됐다고 밝혔습니다. 코인베이스 최고보안책임자 제프 러글호퍼(Jeff Lunglhofer)는 X 게시글에서 '이날 아침 입금 처리 버그를 탐지했고 소액의 법인 현금이 탈취됐다'며 버그는 수정됐고 시스템·계정 접근이나 고객 자금 피해는 없었다고 설명했습니다. 코인베이스는 버그가 어떻게 이용됐는지나 기술적 세부 내용, 피해 금액을 공개하지 않았습니다. 온체인 추적업체들은 회사 발표 몇 시간 전부터 이상 출금을 포착했으며, Lookonchain은 후속 보고에서 약 8,560만 달러가 이더리움·DAI로 스왑됐다고 집계했습니다. 코인베이스는 이 같은 출금 추적 수치와 버그의 연관성을 확인하지 않았습니다. 회사는 자금 회수를 추진 중이라고 했으나 아직 회수된 금액은 없습니다.",
    "vector": block("입금 처리(deposit processing) 버그 악용 — 버그가 어떻게 이용됐는지는 미공개", u, "2026-12-25"),
    "cause": block("입금 처리 로직 버그 — 기술적 세부 내용은 미공개, 버그는 수정됐다고 발표", u, "2026-12-25"),
    "impact": block("자사 법인 현금 소액 탈취(회사는 규모 미공개). 시스템·계정 접근과 고객 자금 피해는 없다고 회사 발표. 온체인 추적업체들은 약 8,500만 달러대 출금을 포착했으나 회사는 연관성을 미확인", u, "2026-12-25"),
    "remediation": block("버그 수정, 자금 회수 추진 — 아직 회수 금액 없음", u, "2026-12-25"),
    "occurred_date": "2026-12-25",
    "occurred_precision": "day",
    "discovered_date": "2026-12-25",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-25, Swati Khandelwal) 보도를 직접 열람했습니다. 코인베이스 CSO의 X 게시글 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지·피해 범위·조치는 보도에 인용된 CSO 게시글을 근거로 삼았습니다. 온체인 추적 수치는 회사가 확인하지 않은 값이라 '미확인'으로 분리해 적었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "입금 처리 버그 악용 탐지", "2026-12-25",
              "이날 아침 입금 처리 버그 악용 탐지, 버그 수정", u),
        stage("disclosed", "CSO 게시글·보도", "2026-12-25",
              "CSO 제프 러글호퍼 X 게시글, The Hacker News 보도", u),
    ],
    "sources": [
        press_src("The Hacker News — Hackers Exploit Coinbase Deposit Processing Bug to Steal Corporate Funds", u, "2026-12-25"),
    ],
    "aliases": ["Coinbase", "코인베이스", "Coinbase 입금 버그"],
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

    # 기존 사고 후속 보도(연세대 10월 사고 → 12월 재발 보도) 근거를 보강
    fu = "https://www.dailysecu.com/news/articleView.html?idxno=210495"
    for inc in incidents:
        if inc["incident_id"] == "yonsei-portal-2026":
            if not any(s.get("url") == fu for s in (inc.get("sources") or [])):
                inc.setdefault("sources", []).append(
                    press_src("데일리시큐 — [긴급] 연세대, 두 달 만에 또 해킹…랜섬웨어 공격 추정", fu, "2026-12-25"))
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
