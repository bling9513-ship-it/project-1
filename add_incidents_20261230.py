# -*- coding: utf-8 -*-
"""2026-12-30 보안사고 아카이브 확충 — 원문 대조로 확인된 신규 사고만 추가한다.

추가 원칙
  - 원문(기사·기관·기업 공개 문서)을 직접 열람해 확인된 사실만 적는다.
  - 확인되지 않은 날짜·규모·원인은 비우고 '미확인'으로 둔다.
  - 공식 원문을 직접 열람한 건만 evidence_level='official' + '공식' 출처를 둔다.
  - 일반 취약점·악성코드 경보, 협박·수사 단계, 기획·칼럼은 넣지 않는다.
"""
import json
import os
import re

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "incidents_data.json")
TODAY = "2026-12-30"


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


def official_src(label, url, date):
    return {"label": label, "url": url, "date": date, "kind": "공식"}


NEW = []

# 1) 한국교육학술정보원 학술연구정보서비스(RISS) — 홈페이지 악성코드 삽입, 회원·소셜 로그인 정보 유출
u = "https://www.boannews.com/news/articleView.html?idxno=148324"
NEW.append({
    "incident_id": "riss-2026",
    "org": "한국교육학술정보원(학술연구정보서비스 RISS)",
    "org_en": "KERIS (RISS)",
    "region": "domestic",
    "country": "KR",
    "industry": "교육·학술 정보서비스",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. RISS가 2026-12-29 게시한 공지사항을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "학술연구정보서비스(RISS) 홈페이지 악성코드 삽입 공격 — 회원 정보·소셜 로그인 정보 유출",
    "summary": "한국교육학술정보원(KERIS)이 운영하는 학술연구정보서비스(RISS)가 홈페이지 악성코드 삽입 공격으로 회원 정보와 소셜 로그인 정보가 유출됐습니다. RISS는 12월 29일 공지사항에서 12월 26일 오후 7시 38분 교육부 사이버안전센터가 침해사고를 탐지했고, 원인과 피해 범위 조사 과정에서 12월 27일 오전 1시 개인정보 유출 사실을 최초 인지했다고 밝혔습니다. 외부 공격자가 홈페이지에 악성코드를 삽입해 회원정보와 소셜로그인정보를 유출한 것으로 확인됐습니다. 유출 항목은 이름, 영문이름, ID, 일방향 암호화된 비밀번호, 주소, 핸드폰번호, 이메일, 집전화번호, 소속기관 주소, 소속기관 전화번호, 사무실 주소, 생년월일, 신분·직업구분, 소속분야, 어린이회원 보호자 성명, 어린이회원 보호자 이메일, 외국인여부, 민감정보인 장애인등록 여부, 소셜로그인 이름, 소셜로그인 아이디, 소셜로그인 이메일 등입니다. RISS는 유출 인지 후 공격자 IP 차단과 악성코드 삭제, 업로드 경로 차단 등 긴급조치를 마쳤으며 24시간 모니터링을 이어가고 있습니다. 유출 규모와 침투 경로 상세는 공개되지 않았습니다.",
    "vector": block("외부 공격자가 홈페이지에 악성코드 삽입 — 회원정보·소셜 로그인 정보 유출(12-26 19:38 교육부 사이버안전센터 탐지, 12-27 01:00 유출 최초 인지)", u, "2026-12-29"),
    "cause": block("홈페이지 악성코드 삽입 — 구체적인 취약점·침투 경로는 미공개", u, "2026-12-29"),
    "impact": block("이름·영문이름·ID·일방향 암호화 비밀번호·주소·핸드폰번호·이메일·집전화번호·소속기관 주소·전화번호·사무실 주소·생년월일·신분·직업구분·소속분야·어린이회원 보호자 성명·보호자 이메일·외국인여부·장애인등록 여부·소셜로그인 이름·아이디·이메일. 유출 규모 미공개", u, "2026-12-29"),
    "remediation": block("공격자 IP 차단·악성코드 삭제·업로드 경로 차단, 24시간 모니터링, 재발 방지 보안 강화 대책 마련 예정", u, "2026-12-29"),
    "occurred_date": None,
    "occurred_precision": "unknown",
    "discovered_date": "2026-12-26",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-29 15:34)가 RISS가 12월 29일 게시한 공지사항을 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "탐지·인지 시각과 유출 항목·조치는 보도에 인용된 RISS 공지를 근거로 삼았습니다. 침해 발생 시점과 유출 규모, 취약점 상세는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("detected", "교육부 사이버안전센터 침해사고 탐지", "2026-12-26",
              "오후 7시 38분 교육부 사이버안전센터가 침해사고를 탐지하고 원인·피해 범위 조사 착수", u, "2026-12-26 19:38"),
        stage("confirmed", "개인정보 유출 최초 인지", "2026-12-27",
              "오전 1시 개인정보 유출 사실 최초 인지 — 외부 공격자가 홈페이지에 악성코드를 삽입해 회원정보·소셜로그인정보 유출 확인", u, "2026-12-27 01:00"),
        stage("disclosed", "긴급조치·공지사항 게시", "2026-12-29",
              "공격자 IP 차단·악성코드 삭제·업로드 경로 차단, 24시간 모니터링, 보안 강화 대책 마련 방침, 공지사항 게시", u),
    ],
    "sources": [
        press_src("보안뉴스 — 학술연구정보서비스, 회원 정보·소셜 로그인 정보 유출", u, "2026-12-29"),
    ],
    "aliases": ["학술연구정보서비스", "RISS", "한국교육학술정보원", "KERIS", "RISS 해킹"],
})

# 2) 토스증권 — 설문 공개 과정에서 업무 대금 지급 대상자 명단 조회 기능 오연결
u = "https://www.boannews.com/news/articleView.html?idxno=148316"
NEW.append({
    "incident_id": "toss-securities-2026",
    "org": "토스증권",
    "org_en": "Toss Securities",
    "region": "domestic",
    "country": "KR",
    "industry": "금융·증권",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 토스증권이 2026-12-29 게시한 공지를 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "설문 공개 과정서 대금 지급 대상자 명단 조회 기능 오연결 — 거래처명·비식별화 계좌번호 유출",
    "summary": "토스증권에서 거래처 개인정보가 유출됐습니다. 12월 29일 토스증권 공지에 따르면 외부에 설문을 공개하는 과정에서 급여와 대금 등 업무상 지급할 금액을 정산하기 위해 관리하는 지급 대상자 명단을 조회하는 기능이 잘못 연결됐고, 외부에서 명단을 조회할 수 있는 상태가 되면서 사고가 발생했습니다. 12월 17일 외부의 비정상적 접근과 정보조회가 발생했고 12월 26일 이를 차단하기까지 외부 IP에서 반복적으로 명단을 조회한 결과 개인정보가 포함된 지급 대상자 명단이 외부로 유출됐습니다. 유출 항목은 거래처명과 계좌번호이며 계좌번호는 가운데 5자리 이상 비식별화(마스킹) 처리된 상태였습니다. 토스증권은 유출 사실을 인지한 직후 공격에 사용된 IP와 공격당한 시스템의 외부 접근을 차단했고, 외부에 공개된 설문 외에는 내부 데이터가 외부로 연결된 설문이 없는 것으로 확인했습니다. 고객센터에서 유출 여부를 확인할 수 있도록 지원하고 있으며 유출 규모는 공개되지 않았습니다.",
    "vector": block("외부 설문 공개 과정에서 업무 대금 지급 대상자 명단 조회 기능 오연결 — 12-17 비정상 접근·정보조회, 12-26 차단", u, "2026-12-29"),
    "cause": block("설문 공개 시 지급 대상자 명단 조회 기능 오연결 — 구체적 설정 오류는 미공개", u, "2026-12-29"),
    "impact": block("거래처명, 계좌번호(가운데 5자리 이상 비식별화). 유출 규모 미공개", u, "2026-12-29"),
    "remediation": block("공격 이용 IP·공격 시스템 외부 접근 차단, 외부 데이터 연결 설문 없음 확인, 고객센터 유출 여부 확인 지원, 사과", u, "2026-12-29"),
    "occurred_date": "2026-12-17",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-29 14:46)가 토스증권 공지를 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·차단 일시와 유출 항목·조치는 보도에 인용된 토스증권 공지를 근거로 삼았습니다. 정확한 유출 규모와 인지 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "외부 비정상 접근·명단 조회 시작", "2026-12-17",
              "지급 대상자 명단 조회 기능 오연결 상태에서 외부 비정상적 접근·정보조회 발생", u),
        stage("contained", "외부 접근 차단", "2026-12-26",
              "공격 이용 IP·공격 시스템 외부 접근 차단, 내부 데이터 연결 설문 없음 확인", u),
        stage("disclosed", "공지 게시·고객 안내", "2026-12-29",
              "토스증권 공지 게시, 고객센터 유출 여부 확인 지원, 사과", u),
    ],
    "sources": [
        press_src("보안뉴스 — 토스증권 개인정보 유출... 업무 대금 지급 대상자 명단 노출 탓", u, "2026-12-29"),
    ],
    "aliases": ["토스증권", "Toss Securities", "토스증권 개인정보", "토스증권 유출"],
})

# 3) 메디스태프 — 시스템 취약점 악용 외부 공격, 회원 정보 대량 조회
u = "https://www.boannews.com/news/articleView.html?idxno=148318"
NEW.append({
    "incident_id": "medistaff-2026",
    "org": "메디스태프",
    "org_en": "MediStaff",
    "region": "domestic",
    "country": "KR",
    "industry": "의료인 커뮤니티 플랫폼",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 메디스태프가 2026-12-25 게시한 공지사항을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "시스템 취약점 악용 외부 공격 — 회원 6만5천여 명 이름·휴대폰번호 등 유출, 앱·채팅 중단",
    "summary": "의료인 커뮤니티 플랫폼 메디스태프가 외부 공격으로 회원 개인정보가 유출됐습니다. 메디스태프는 12월 25일 공지사항에서 12월 23일 외부 공격자가 시스템 취약점을 이용해 일부 회원 계정에 접근해 정보를 조회했고, 12월 24일 오전 4시 23분부터 7시 43분까지 회원 정보를 대량으로 조회한 것으로 파악됐다고 밝혔습니다. 회사는 같은 날 오전 5시 13분 이상 징후를 포착하고 오전 7시 44분경 앱 서버를 중지했으며, 이후 조사에서 개인정보 유출을 확인했습니다. 유출 항목은 암호화된 이름(6만4,984명), 암호화되지 않은 이름(537명), 암호화된 휴대폰 번호(6만4,984명), 암호화되지 않은 휴대폰 번호(46명), 앱 잠금번호, 네이버 및 네이버페이 협업사 연동용 고유번호(비밀번호 미포함), 면허번호, 전문의 자격번호, 회원번호, 이메일 주소, 생년월일, 성별, 가입 정보, 회원 인증 정보, 이용 단말 정보·앱 버전, 서비스 이용 기록 일부(대화 내용 제외), 일부 가려진 네이버페이 아이디 등입니다. 게시글·댓글 작성자 정보와 채팅·슈터 대화 내용은 유출되지 않은 것으로 확인됐습니다. 회사는 공격 경로를 차단하고 전 회원 앱 로그인 코드를 교체했으며 기존 웹·채팅 로그인을 폐기했습니다. 한국인터넷진흥원(KISA)에 침해사고를 신고하고 앱과 채팅을 중단해 보안 점검을 진행 중입니다.",
    "vector": block("외부 공격자가 시스템 취약점을 이용해 회원 계정 접근 — 12-24 04:23~07:43 회원 정보 대량 조회", u, "2026-12-29"),
    "cause": block("시스템 취약점 이용 — 취약점 유형·상세는 미공개", u, "2026-12-29"),
    "impact": block("암호화된 이름 64,984명·암호화되지 않은 이름 537명, 암호화된 휴대폰 번호 64,984명·암호화되지 않은 휴대폰 번호 46명, 앱 잠금번호, 네이버·네이버페이 협업사 연동용 고유번호(비밀번호 미포함), 면허번호, 전문의 자격번호, 회원번호, 이메일 주소, 생년월일, 성별, 가입 정보, 회원 인증 정보, 이용 단말 정보·앱 버전, 서비스 이용 기록 일부(대화 내용 제외), 일부 가려진 네이버페이 아이디. 게시글·댓글 작성자 정보와 채팅·슈터 대화 내용은 미유출", u, "2026-12-29"),
    "remediation": block("공격 경로 차단, 전 회원 앱 로그인 코드 교체, 기존 웹·채팅 로그인 폐기, KISA 침해사고 신고, 앱·채팅 중단 후 보안 점검", u, "2026-12-29"),
    "occurred_date": "2026-12-23",
    "occurred_precision": "day",
    "discovered_date": "2026-12-24",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-25",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-29 15:06)가 메디스태프 홈페이지 12월 25일 공지사항을 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생·탐지 시각과 유출 항목·조치는 보도에 인용된 메디스태프 공지를 근거로 삼았습니다. 취약점 상세와 공격 주체는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "시스템 취약점 악용 외부 공격", "2026-12-23",
              "외부 공격자가 시스템 취약점을 이용해 일부 회원 계정에 접근, 정보 조회", u),
        stage("detected", "이상 징후 포착·앱 서버 중지", "2026-12-24",
              "오전 5시 13분 이상 징후 포착, 오전 7시 44분경 앱 서버 중지, 04:23~07:43 대량 조회 확인", u),
        stage("disclosed", "공지사항 게시·KISA 신고", "2026-12-25",
              "개인정보 유출 확인, KISA 침해사고 신고, 앱·채팅 중단 후 보안 점검, 공지사항 게시", u),
    ],
    "sources": [
        press_src("보안뉴스 — 의료인 커뮤니티 플랫폼 ‘메디스태프’, 외부 공격으로 개인정보 유출", u, "2026-12-29"),
    ],
    "aliases": ["메디스태프", "MediStaff", "메디스태프 유출"],
})

# 4) 네오위즈 피망 — 클라우드 접근 키 악용 외부 침입
u = "https://www.boannews.com/news/articleView.html?idxno=148333"
NEW.append({
    "incident_id": "neowiz-pmang-2026",
    "org": "네오위즈 피망(Neowiz Pmang)",
    "org_en": "Neowiz Pmang",
    "region": "domestic",
    "country": "KR",
    "industry": "게임·포털",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 네오위즈가 2026-12-29 피망 공지사항에 게시한 내용을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "클라우드 접근 키 악용 외부 침입 — 회원번호·CI·DI 유출, 18일 만에 공지",
    "summary": "네오위즈가 운영하는 게임 포털 피망에서 클라우드 접근 키 악용으로 이용자 정보가 유출됐습니다. 네오위즈는 12월 29일 피망 공지사항에서 외부 무단 접근으로 이용자 개인정보가 유출된 사실을 확인했다고 밝혔습니다. 12월 10일경 클라우드 서비스 접근 키를 악용한 외부 침입이 발생해 클라우드 저장소 파일 일부가 외부로 전송됐으며, 구체적 유출 규모와 피해 계정 수는 공지에 담기지 않았습니다. 유출 항목은 회원번호, 온라인 본인확인 식별값인 연계정보(CI), 중복가입확인정보(DI·미등록자 제외)이며 현재 사용 중인 계정뿐 아니라 과거 이용했거나 탈퇴한 계정 정보도 포함됐을 수 있습니다. 이름·생년월일·휴대전화번호·이메일·비밀번호·결제정보·주민등록번호는 유출되지 않았다고 네오위즈는 밝혔습니다. 네오위즈는 유출 이튿날인 12월 11일 클라우드 접근 키를 전면 차단하고 주요 접속 정보를 교체·폐기했으며 개인정보보호위원회와 한국인터넷진흥원(KISA)에 신고했습니다. 연락처가 확인된 대상자에게 이메일·문자로 개별 안내하고 탈퇴 계정 등에는 조회 페이지를 열었습니다. 차단 조처 뒤 대외 공지까지 18일이 걸린 점에 대해 회사는 사과했습니다.",
    "vector": block("클라우드 서비스 접근 키를 악용한 외부 침입 — 12-10경 클라우드 저장소 파일 일부 외부 전송", u, "2026-12-29"),
    "cause": block("클라우드 서비스 접근 키 악용 — 키 탈취 경로·취약점은 미공개", u, "2026-12-29"),
    "impact": block("회원번호, 연계정보(CI), 중복가입확인정보(DI·미등록자 제외). 현재·과거·탈퇴 계정 포함 가능. 이름·생년월일·휴대전화번호·이메일·비밀번호·결제정보·주민등록번호는 미유출(회사 확인). 유출 규모·피해 계정 수 미공개", u, "2026-12-29"),
    "remediation": block("12-11 클라우드 접근 키 전면 차단·주요 접속 정보 교체·폐기, 개인정보보호위원회·KISA 신고, 이메일·문자 개별 안내, 탈퇴 계정 조회 페이지 제공, 2차 사칭 피해 주의 당부", u, "2026-12-29"),
    "occurred_date": "2026-12-10",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-29 18:04)가 피망 공지사항을 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시점·유출 항목·조치는 보도에 인용된 피망 공지를 근거로 삼았습니다. 유출 규모·피해 계정 수와 인지 시점은 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "클라우드 접근 키 악용 외부 침입", "2026-12-10",
              "12월 10일경 클라우드 서비스 접근 키 악용 외부 침입, 클라우드 저장소 파일 일부 외부 전송", u),
        stage("contained", "접근 키 차단·신고", "2026-12-11",
              "클라우드 접근 키 전면 차단, 주요 접속 정보 교체·폐기, 개인정보보호위원회·KISA 신고", u),
        stage("disclosed", "공지사항 게시·개별 안내", "2026-12-29",
              "피망 공지사항 게시, 이메일·문자 개별 안내, 탈퇴 계정 조회 페이지 개설, 공지 지연 사과", u),
    ],
    "sources": [
        press_src("보안뉴스 — 네오위즈 피망, 클라우드 접근 키 악용으로 개인정보 유출", u, "2026-12-29"),
    ],
    "aliases": ["네오위즈", "피망", "Neowiz", "Pmang", "네오위즈 피망"],
})

# 5) 글로우픽 — 프로필·API 접근통제 취약점으로 2021년부터 자동 수집
u = "https://www.dailysecu.com/news/articleView.html?idxno=210590"
NEW.append({
    "incident_id": "glowpick-2026",
    "org": "글로우픽(글로우데이즈)",
    "org_en": "Glowpick (Glowdayz)",
    "region": "domestic",
    "country": "KR",
    "industry": "뷰티 정보 플랫폼",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 글로우픽이 2026-12-29 게시한 개인정보 유출 안내·사과문을 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "프로필·API 접근통제 취약점으로 13만4061명 조회 — 8만3858명 유출 확인, 2021년부터 자동 수집",
    "summary": "뷰티 정보 플랫폼 글로우픽에서 기존 해킹 사고와 별개로 고객 8만3,858명의 개인정보가 추가로 유출된 사실이 확인됐습니다. 글로우픽은 12월 29일 개인정보 유출 및 유출 가능성 안내와 사과문에서 기존 개인정보 유출 사고를 조사하는 과정에서 별도의 유출 사실을 확인했다고 밝혔습니다. 고객 프로필 페이지와 API의 접근통제 문제로 외부에서 자동화된 정보 수집(크롤링)이 이뤄졌습니다. 유출 시기는 2021년 12월 28일, 2024년 4월 1일~8월 12일, 2026년 6월 20일~12월 17일 등 세 차례로 확인됐습니다. 고객 프로필 화면에는 개인정보가 표시되지 않았지만 서버가 보내는 데이터에 이름·휴대전화번호·주소 등이 포함돼 있었습니다. 자동 수집 프로그램이 조회한 고객은 총 13만4,061명이며 이 중 8만3,858명의 유출이 확인됐고 나머지 5만203명은 유출 가능성이 있는 것으로 조사됐습니다. 유출 및 유출 가능 항목은 이름, 휴대전화번호, 주소, 닉네임, 나이, 출생연도, 성별, 피부 타입, 뷰티 프로필 등이며 일부 고객의 비공개 설정 두피 타입·모발 타입·퍼스널 컬러도 노출됐을 가능성이 있습니다. 앞서 글로우픽은 11월 9일 외부 공격자의 관리자 시스템 불법 접근으로 회원 계정 117만6,994개의 개인정보가 유출됐다고 공개했는데 이번 사고는 그와 별개입니다. 글로우픽은 12월 17일 노출과 자동화된 접근을 발견해 시스템을 수정했고 27일 유출 기간과 규모를 파악했으며 28일 개인정보보호위원회와 KISA에 신고했습니다. 정보 수집 주체와 기존 사고와의 피해 고객 중복 규모는 공개되지 않았습니다.",
    "vector": block("고객 프로필 페이지·API 접근통제 취약점을 이용한 자동화 수집 — 2021-12-28, 2024-04-01~08-12, 2026-06-20~12-17 세 차례", u, "2026-12-29"),
    "cause": block("고객 프로필 페이지·API 접근통제 문제(서버 응답에 개인정보 포함) — 크롤링으로 자동 수집, 수집 주체 미확인", u, "2026-12-29"),
    "impact": block("자동 수집 조회 134,061명 중 83,858명 유출 확인, 50,203명 유출 가능성. 이름·휴대전화번호·주소·닉네임·나이·출생연도·성별·피부 타입·뷰티 프로필 등(일부 비공개 두피·모발 타입·퍼스널 컬러 노출 가능). 기존 117만6994계정 유출 사고와 별개·중복 규모 미공개", u, "2026-12-29"),
    "remediation": block("12-17 노출·자동 접근 발견 후 시스템 수정, 12-27 유출 기간·규모 파악, 12-28 개인정보보호위원회·KISA 신고, 개별 통지, 스미싱·보이스피싱 주의 당부, 보안체계 점검·강화", u, "2026-12-29"),
    "occurred_date": "2021-12-28",
    "occurred_precision": "day",
    "discovered_date": "2026-12-17",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-29 20:25)가 글로우픽 12월 29일 개인정보 유출 안내·사과문을 인용해 보도했습니다. 안내문 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "유출 기간·규모·항목은 보도에 인용된 글로우픽 안내문을 근거로 삼았습니다. 발생일은 확인된 가장 이른 유출 기간(2021-12-28)을 대표 날짜로 적었고, 유출은 2024년·2026년에도 이어졌습니다. 정보 수집 주체·중복 피해 규모는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "1차 자동 수집 확인", "2021-12-28",
              "고객 프로필 페이지·API 접근통제 문제를 이용한 자동 수집 시작(2021-12-28)", u),
        stage("occurred", "2차 자동 수집", "2024-04-01",
              "2024-04-01~08-12 자동 수집 확인", u),
        stage("occurred", "3차 자동 수집", "2026-06-20",
              "2026-06-20~12-17 자동 수집 확인", u),
        stage("detected", "노출·자동화 접근 발견·시스템 수정", "2026-12-17",
              "개인정보 노출과 자동화된 접근 발견, 시스템 수정", u),
        stage("confirmed", "유출 기간·규모 파악", "2026-12-27",
              "접속기록 분석으로 유출 기간·규모 파악(오후 10시경)", u),
        stage("reported", "개인정보보호위원회·KISA 신고", "2026-12-28",
              "개인정보보호위원회·한국인터넷진흥원(KISA) 신고", u),
        stage("disclosed", "안내·사과문 게시", "2026-12-29",
              "개인정보 유출 및 유출 가능성 안내·사과문 게시, 개별 통지 진행", u),
    ],
    "sources": [
        press_src("데일리시큐 — 글로우픽, 기존 해킹과 별개로 8만3858명 개인정보 추가 유출…2021년부터 외부 수집 확인", u, "2026-12-29"),
    ],
    "aliases": ["글로우픽", "Glowpick", "글로우데이즈", "Glowdayz"],
})

# 6) 동대문엽기떡볶이(핫시즈너) — 웹 서버 비정상 접근·이상 파일 업로드
u = "https://www.boannews.com/news/articleView.html?idxno=148325"
NEW.append({
    "incident_id": "yupdduk-2026",
    "org": "동대문엽기떡볶이 가맹본부 핫시즈너",
    "org_en": "Hot Sizzler (Dongdaemun Yeopgi Tteokbokki)",
    "region": "domestic",
    "country": "KR",
    "industry": "외식·프랜차이즈",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 핫시즈너가 홈페이지 공지사항에 게시한 내용을 인용한 보안뉴스 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "웹 서버 비정상 접근·이상 파일 업로드 — 회원 개인정보 유출 가능성, 정밀 분석 중",
    "summary": "떡볶이 프랜차이즈 동대문엽기떡볶이의 가맹본부 핫시즈너가 웹 서버 파일 업로드 공격을 받아 개인정보 유출 가능성이 제기됐습니다. 핫시즈너는 홈페이지 공지사항에서 12월 10일부터 12일까지 회사가 운영하는 웹 서버에 외부의 비정상적인 접근 및 이상 파일 업로드 정황을 확인했고, 이후 12월 15일 한국인터넷진흥원(KISA) 신고 및 전문 분석업체 정밀 분석 의뢰 결과 회원 개인정보가 유출됐을 가능성이 확인됐다고 밝혔습니다. 회사는 실제 유출 여부와 범위를 조사하고 있습니다. 유출 가능성이 제기된 항목은 성명, 아이디, 이메일, 전화번호, 주민등록번호, 계좌번호, 비밀번호, IP주소, 현금영수증 발행 정보 등이며 일부 항목은 암호화돼 있고 개인별로 유출 항목이 다를 수 있습니다. 핫시즈너는 악성파일 탐지 후 서버 추가 점검, 전문 보안업체 정밀 분석, 계정 도용·추가 침해 예방을 위한 선제적 보안 조치를 진행하고 있으며 보안 체계를 전면 재점검하겠다고 밝혔습니다.",
    "vector": block("웹 서버에 외부 비정상 접근·이상 파일 업로드(12-10~12), 12-15 KISA 신고·정밀 분석 의뢰", u, "2026-12-29"),
    "cause": block("웹 서버 파일 업로드 공격 — 구체적 취약점·공격 경로는 미공개", u, "2026-12-29"),
    "impact": block("유출 가능성 항목: 성명, 아이디, 이메일, 전화번호, 주민등록번호, 계좌번호, 비밀번호, IP주소, 현금영수증 발행 정보 등(일부 암호화, 개인별 상이). 실제 유출 여부·범위 조사 중", u, "2026-12-29"),
    "remediation": block("악성파일 탐지 후 서버 추가 점검, 전문 보안업체 정밀 분석 의뢰, 12-15 KISA 신고, 계정 도용·추가 침해 예방 선제 조치, 보안 체계 전면 재점검", u, "2026-12-29"),
    "occurred_date": "2026-12-10",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "보안뉴스(2026-12-29 17:26)가 핫시즈너 홈페이지 공지사항을 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "접근 기간·유출 가능 항목·조치는 보도에 인용된 핫시즈너 공지를 근거로 삼았습니다. 실제 유출 여부·규모와 공지 게시일은 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "웹 서버 비정상 접근·이상 파일 업로드", "2026-12-10",
              "12월 10일~12일 웹 서버에 외부 비정상 접근·이상 파일 업로드 정황 확인", u),
        stage("reported", "KISA 신고·정밀 분석 의뢰", "2026-12-15",
              "한국인터넷진흥원(KISA) 신고 및 전문 분석업체에 정밀 분석 의뢰, 개인정보 유출 가능성 확인", u),
        stage("disclosed", "공지사항 게시·보도", "2026-12-29",
              "홈페이지 공지사항 게시, 보안뉴스 보도, 선제적 보안 조치·정밀 분석 진행", u),
    ],
    "sources": [
        press_src("보안뉴스 — ‘엽떡’ 웹 서버 파일 업로드 공격 당했다... 개인정보 유출 가능성", u, "2026-12-29"),
    ],
    "aliases": ["엽떡", "동대문엽기떡볶이", "핫시즈너", "엽기떡볶이", "Hot Sizzler"],
})

# 7) 전북특별자치도 산하 공공기관 9곳 공통업무시스템 — 메신저 서버 무단 접근
u = "https://www.dailysecu.com/news/articleView.html?idxno=210579"
NEW.append({
    "incident_id": "jeonbuk-common-system-2026",
    "org": "전북특별자치도 산하 공공기관 9곳 공통업무시스템",
    "org_en": "Jeonbuk-affiliated public agencies joint work system",
    "region": "domestic",
    "country": "KR",
    "industry": "공공·지방행정",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 전북도 공식 보도자료·계약정보 공개자료를 확인한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "system",
    "headline": "전북 산하 공공기관 9곳 공통업무시스템 침해 — 메신저 서버 무단 접근, 이용자 약 500명",
    "summary": "전북특별자치도 산하 공공기관 9곳이 사용하는 공통업무시스템에서 사이버 침해사고가 발생했습니다. 전북도는 12월 18일 오후 8시 53분경 산하 공공기관이 이용하는 공통업무시스템에서 외부인의 비인가 접근 정황을 확인했습니다. 해당 시스템은 도 산하 출연기관 9곳의 임직원 등 약 500명이 이용하며 예산·회계, 인사·근태, 전자문서, 이메일, 메신저 등의 업무를 처리합니다. 외부 공격자가 메신저 서버에 무단으로 접근해 서버 메모리와 데이터베이스에 저장된 정보를 조회한 정황이 파악됐고, 이메일 주소·전화번호·사용자 아이디 등 개인정보의 유출 가능성과 시스템 설정 파일 변경 정황도 확인됐습니다. 전북도는 사고 인지 직후 네트워크와 시스템을 분리·차단하고 접속 로그 등 증거자료를 확보했으며 개인정보 취급자의 시스템 비밀번호를 변경하고 한국인터넷진흥원(KISA)·행정안전부·개인정보보호위원회 등에 신고했습니다. 해당 시스템은 카카오클라우드를 기반으로 운영되고 있으며, 전북도 사고 인지 시점은 카카오엔터프라이즈가 카카오클라우드 관리자 계정 탈취 정황을 확인한 12월 24일보다 6일 앞섭니다. 다만 두 사고의 침투 경로·공격 주체·기술적 연관성과 실제 개인정보 유출 규모는 확인되지 않았습니다.",
    "vector": block("외부 공격자가 메신저 서버에 무단 접근해 서버 메모리·DB 조회(12-18 20:53 비인가 접근 정황 확인)", u, "2026-12-29"),
    "cause": block("메신저 서버 무단 접근 — 침투 경로·악용 취약점은 미확인", u, "2026-12-29"),
    "impact": block("이용자 약 500명(도 산하 출연기관 9곳 임직원 등). 이메일 주소·전화번호·사용자 아이디 유출 가능성, 시스템 설정 파일 변경 정황. 실제 유출 규모 미확인", u, "2026-12-29"),
    "remediation": block("인지 직후 네트워크·시스템 분리·차단, 접속 로그 등 증거 확보, 개인정보 취급자 시스템 비밀번호 변경, KISA·행정안전부·개인정보보호위원회 신고", u, "2026-12-29"),
    "occurred_date": "2026-12-18",
    "occurred_precision": "day",
    "discovered_date": "2026-12-18",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-29 10:58)가 전북도 공식 보도자료·계약정보 공개자료와 카카오엔터프라이즈 공지를 확인해 보도했습니다. 원문을 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시각·이용 규모·조치는 보도가 인용한 전북도 공식 보도자료를 근거로 삼았습니다. 공개일은 보도 시점(12-29)으로 적었으며 실제 유출 규모·침투 경로·카카오클라우드 사고와의 연관성은 미확인입니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "공통업무시스템 비인가 접근 정황 확인", "2026-12-18",
              "오후 8시 53분경 외부인의 비인가 접근 정황 확인, 즉시 네트워크·시스템 분리·차단 및 증거 확보", u, "2026-12-18 20:53"),
        stage("reported", "관계기관 신고·비밀번호 변경", "2026-12-18",
              "개인정보 취급자 시스템 비밀번호 변경, KISA·행정안전부·개인정보보호위원회 신고", u),
        stage("disclosed", "보도", "2026-12-29",
              "데일리시큐가 전북도 공식 보도자료·계약정보 공개자료 확인 후 보도", u),
    ],
    "sources": [
        press_src("데일리시큐 — [이슈 체크] 카카오클라우드 기반 전북 공공기관 9곳 업무시스템 해킹...카카오클라우드 침해 정황 확인보다 6일 앞서 발생", u, "2026-12-29"),
    ],
    "aliases": ["전북도 공통업무시스템", "전북 공공기관", "전북특별자치도", "전북도 해킹"],
})

# 8) 카카오엔터프라이즈 카카오클라우드 — 관리자 계정 탈취·인증정보 유출 정황
u = "https://www.dailysecu.com/news/articleView.html?idxno=210579"
NEW.append({
    "incident_id": "kakao-cloud-2026",
    "org": "카카오엔터프라이즈(카카오클라우드)",
    "org_en": "Kakao Enterprise (Kakao Cloud)",
    "region": "domestic",
    "country": "KR",
    "industry": "IT서비스·클라우드",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 카카오엔터프라이즈가 2026-12-27 공식 홈페이지에 게시한 공지를 인용한 데일리시큐 보도로 확인했습니다.",
    "vector_type": "credential",
    "headline": "카카오클라우드 관리자 계정 탈취 — 내부 시스템 접근·인증정보 유출 정황, 12-27 공지",
    "summary": "카카오엔터프라이즈가 12월 27일 공식 홈페이지를 통해 카카오클라우드 침해사고 및 개인정보 유출 사실을 공지했습니다. 12월 24일 오후 8시 16분경 외부의 비정상적인 접근을 통해 관리자 계정이 탈취된 정황을 확인했고 추가 분석 과정에서 외부인의 내부 시스템 접근 사실도 파악했습니다. 유출된 개인정보는 이메일 주소, 사용자명, 비밀번호 등이며 일부 비밀번호가 해독된 정황과 클라우드 자원 접근에 사용되는 액세스키, 시크릿키 등 인증정보의 유출 정황도 확인됐습니다. 전북특별자치도 산하 공공기관 9곳 공통업무시스템 침해가 카카오클라우드 침해 정황 확인보다 6일 앞서 인지됐지만 두 사고의 침투 경로·공격 주체·악용 취약점·기술적 연관성은 확인되지 않았습니다.",
    "vector": block("외부 비정상 접근으로 관리자 계정 탈취(12-24 20:16), 내부 시스템 접근 확인", u, "2026-12-29"),
    "cause": block("관리자 계정 탈취 — 침투 경로·악용 취약점은 미확인", u, "2026-12-29"),
    "impact": block("이메일 주소, 사용자명, 비밀번호(일부 해독 정황), 액세스키·시크릿키 등 클라우드 인증정보 유출 정황. 유출 규모 미공개", u, "2026-12-29"),
    "remediation": block("12-27 공식 홈페이지 공지, 추가 분석 및 대응 진행(구체적 조치 내용은 보도에 없음)", u, "2026-12-29"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
    "discovered_date": "2026-12-24",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-27",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "데일리시큐(2026-12-29 10:58)가 카카오엔터프라이즈 12월 27일 공식 홈페이지 공지를 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "발생 시각·유출 항목은 보도에 인용된 카카오엔터프라이즈 공지를 근거로 삼았습니다. 유출 규모와 구체적 조치는 공개되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "관리자 계정 탈취·내부 시스템 접근", "2026-12-24",
              "오후 8시 16분경 외부 비정상 접근으로 관리자 계정 탈취 정황 확인, 추가 분석에서 내부 시스템 접근 파악", u, "2026-12-24 20:16"),
        stage("disclosed", "공식 홈페이지 공지", "2026-12-27",
              "카카오엔터프라이즈 공식 홈페이지에 카카오클라우드 침해사고·개인정보 유출 공지", u),
    ],
    "sources": [
        press_src("데일리시큐 — [이슈 체크] 카카오클라우드 기반 전북 공공기관 9곳 업무시스템 해킹...카카오클라우드 침해 정황 확인보다 6일 앞서 발생", u, "2026-12-29"),
    ],
    "aliases": ["카카오클라우드", "카카오엔터프라이즈", "Kakao Cloud", "Kakao Enterprise"],
})

# 9) 미국 와이오밍주 — 연말 잇단 사이버 공격으로 비상사태 선포
u_ets = "https://ets.wyo.gov/cybersecurity/2026-cyber-incident-update"
u_bc = "https://www.bleepingcomputer.com/news/security/wyoming-declares-state-of-emergency-after-flood-of-cyberattacks/"
NEW.append({
    "incident_id": "wyoming-2026",
    "org": "와이오밍주 정부(미국)",
    "org_en": "State of Wyoming",
    "region": "overseas",
    "country": "US",
    "industry": "정부·공공",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. 와이오밍주 ETS(Enterprise Technology Services) 공식 상태 페이지와 주 당국자 기자회견을 보도한 BleepingComputer 기사로 확인했습니다.",
    "vector_type": "web",
    "headline": "연말 잇단 사이버 공격으로 비상사태 선포 — 주정부 서버·포털 침해, 직원·주민 개인정보 유출 확인",
    "summary": "미국 와이오밍주가 연말 잇단 사이버 공격으로 비상사태를 선포했습니다. 12월 28일(월) 마크 고든 주지사는 행정명령으로 와이오밍 주방위군 동원을 승인하고 연방 파트너와의 협력, 복구 자금 확보, 주 전체 기술 인프라 종합 보안 평가를 지시했습니다. 같은 날 기자회견에서 주 당국자들은 크리스마스인 12월 25일 웹 서버와 애플리케이션 취약점을 악용한 공격으로 주 직원과 주민의 개인정보가 도난당했다고 확인했습니다. 12월 20일에도 비슷한 공격으로 IT 시스템 장애가 발생했으며, 12월 8일에는 소프트웨어 업체 CGI가 데이터센터에서 의심 활동을 탐지해 시스템을 중단하면서 주 재정 시스템이 영향을 받았습니다. 12월 9일 크라우드스트라이크는 주 서버에 대규모 악용 사건이 발생했다고 ETS에 통보했습니다. 당국자들에 따르면 이달 초 조율된 연쇄 사이버 사건과 공급업체 관련 장애가 25개 넘는 주의 공공 부문 인프라에 영향을 줬습니다. 와이오밍주 ETS 공식 페이지에 따르면 주 웹 서버와 애플리케이션 일부가 침해돼 즉시 네트워크에서 분리됐고, 주지사실 웹사이트, 사업자 등록·신고 포털, 의료 관련 신청, 인력 서비스, 공유 주 로그인·신원 서비스 등이 영향을 받았습니다. 30개 넘는 주 기관·부서·위원회가 보안 평가나 복구 작업을 거치고 있으며, 영향받은 서비스는 새 서버에 재구축한 뒤 보안 평가·취약점 조치·자격증명 초기화를 거쳐 복구되고 있습니다. ETS 국장은 12월 20일과 25일 공격 일부에 AI 도구가 활용됐을 가능성을 언급했습니다. 유출 규모는 공개되지 않았습니다.",
    "vector": block("웹 서버·애플리케이션 취약점 악용(12-25 개인정보 도난 확인, 12-20 IT 장애, 12-08 공급업체 CGI 데이터센터 의심 활동)", u_bc, "2026-12-29"),
    "cause": block("웹 서버·애플리케이션 취약점 악용 — 구체 취약점 미공개. 25개 넘는 주를 겨냥한 전국적 공세의 일부(주 당국)", u_bc, "2026-12-29"),
    "impact": block("주 직원·주민 일부 개인정보 도난 확인(주지사 확인, 규모 미공개). 주지사실 웹사이트, 사업자 등록·신고 포털, 의료 신청, 인력 서비스, 공유 로그인·신원 서비스 등과 30개 넘는 주 기관·부서·위원회 서비스 중단·보안 평가", u_ets, "2026-12-29"),
    "remediation": block("영향 서버 즉시 네트워크 분리, 격리·포렌식, 새 서버에 재구축·보안 평가·취약점 조치·자격증명 초기화 후 단계적 복구, 24시간 모니터링, 주방위군 동원·연방(CISA) 협력, 비상사태 선포·주 전체 보안 평가 지시", u_ets, "2026-12-29"),
    "occurred_date": "2026-12-25",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_ets,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "source_note": "와이오밍주 ETS 공식 '2026 Cyber Incident Update' 페이지를 직접 열람해 주 웹 서버·애플리케이션 일부 침해, 서비스 중단·조치·복구 진행을 확인했습니다. 직원·주민 개인정보 도난 확인과 비상사태 선포·공격 경위는 주 당국자 기자회견을 보도한 BleepingComputer(2026-12-29) 기사를 근거로 삼았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ets,
    "penalties": [],
    "stages": [
        stage("occurred", "공급업체 CGI 데이터센터 의심 활동·시스템 중단", "2026-12-08",
              "소프트웨어 업체 CGI가 데이터센터 의심 활동 탐지 후 시스템 중단, 주 재정 시스템 영향", u_bc),
        stage("occurred", "비슷한 공격으로 IT 시스템 장애", "2026-12-20",
              "12월 20일 공격으로 IT 시스템 장애, 주정부 일부 서비스 중단", u_bc),
        stage("occurred", "크리스마스 공격 — 개인정보 도난", "2026-12-25",
              "웹 서버·애플리케이션 취약점 악용 공격, 주 직원·주민 개인정보 도난 확인", u_bc),
        stage("disclosed", "비상사태 선포·기자회견", "2026-12-28",
              "주지사 비상사태 선포·주방위군 동원 승인, 기자회견에서 개인정보 도난 확인, 30개 넘는 기관 보안 평가·복구 진행", u_bc),
    ],
    "sources": [
        official_src("와이오밍주 ETS — 2026 Cyber Incident Update (공식 상태 페이지)", u_ets, "2026-12-29"),
        press_src("BleepingComputer — Wyoming declares state of emergency after flood of cyberattacks", u_bc, "2026-12-29"),
    ],
    "aliases": ["와이오밍", "Wyoming", "와이오밍주", "Wyoming cyberattack"],
})

# 10) Red Hat Ansible Galaxy — 임포트 워커 제로데이 악용, 악성 컬렉션 업로드
u_thn = "https://thehackernews.com/2026/12/hackers-breached-ansible-galaxy-and.html"
u_bc = "https://www.bleepingcomputer.com/news/security/red-hat-takes-ansible-galaxy-offline-following-security-breach/"
NEW.append({
    "incident_id": "ansible-galaxy-2026",
    "org": "앤서블 갤러리(Red Hat)",
    "org_en": "Ansible Galaxy (Red Hat)",
    "region": "overseas",
    "country": "US",
    "industry": "오픈소스·소프트웨어 레지스트리",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Ansible 커뮤니티팀 보안 공지와 Lava·StepSecurity 조사 결과를 인용한 The Hacker News·BleepingComputer 보도로 확인했습니다.",
    "vector_type": "web",
    "headline": "앤서블 갤러리 임포트 워커 제로데이 악용 — 악성 컬렉션 업로드, 관리자 자격증명·GitHub OAuth 토큰 탈취 시도",
    "summary": "Red Hat이 운영하는 Ansible 공개 레지스트리 Ansible Galaxy가 보안 침해 조사로 12월 26일(토)부터 오프라인 상태가 됐습니다. 보안업체 Lava가 12월 26일 제로데이 취약점이 12월 7일 악용돼 프로덕션 인프라가 침해됐다고 보고한 뒤입니다. Ansible 커뮤니티팀은 12월 28일 보안 공지에서 사이트 오프라인, 자격증명 교체, 모든 Galaxy 세션 무효화 등 봉쇄 조치를 시행했다고 밝혔습니다. Lava 연구원에 따르면 공격자는 최초 침해 후 16분 안에 exfilpoc, exfilprobe, exfilprobe2~5 같은 이름의 컬렉션 6개를 업로드하고 Galaxy 관리자 자격증명을 탈취했습니다. 악성 코드는 Galaxy의 클라우드·클러스터 자격증명, 데이터베이스, Galaxy 사용자의 GitHub OAuth 토큰을 겨냥했고 Galaxy 자체 AWS 액세스 키와 관리자 자격증명도 노출됐습니다. Lava에 따르면 로그에 Galaxy API 토큰 31개, GitHub 사용자 토큰 62개, 프로덕션 DB 비밀번호, AWS 액세스 키 쌍, Galaxy GitHub OAuth 앱 클라이언트 시크릿, Django 시크릿 키, Redis 비밀번호, 관리자 4명의 비밀번호 해시가 노출됐으며 데이터베이스에는 사용자 계정 38,215개, API 토큰 6,686개, 연결된 GitHub 계정 20,432개가 있었다고 밝혔습니다. StepSecurity는 12월 7일 한 네임스페이스에서 09:11~09:22 UTC에 14개 컬렉션이 업로드된 기록을 확인했고, 공격 코드는 Galaxy 서버에서 실행돼 수집 결과를 임포트 오류 메시지에 적어 보여주는 방식이었다고 설명했습니다. 공개된 자료만으로는 어떤 토큰이 실제로 탈취·사용됐는지 확인되지 않았습니다. Lava와 StepSecurity는 Galaxy에 GitHub으로 로그인한 적 있는 사용자에게 GitHub 설정에서 'Ansible Galaxy' 앱 권한 취소, API 토큰 교체, 12월 7일 이후 받은 컬렉션 검증을 권고했습니다.",
    "vector": block("Ansible Galaxy 임포트 워커의 제로데이 취약점 악용(12-07) — 악성 컬렉션 6개 업로드, 12-26 사이트 오프라인", u_bc, "2026-12-29"),
    "cause": block("임포트 워커가 컬렉션 임포트 시 ansible-doc 문서 생성 기능을 기본 활성화 — 제로데이 악용(기술 상세 비공개)", u_thn, "2026-12-29"),
    "impact": block("Lava 분석: Galaxy API 토큰 31개, GitHub 사용자 토큰 62개, 프로덕션 DB 비밀번호, AWS 액세스 키 쌍, GitHub OAuth 앱 클라이언트 시크릿, Django 시크릿 키, Redis 비밀번호, 관리자 4명 비밀번호 해시가 로그에 노출. DB에 사용자 계정 38,215개·API 토큰 6,686개·연결 GitHub 계정 20,432개. 토큰 실제 탈취·사용 증거는 공개 시점까지 없음. 서비스 오프라인 유지", u_thn, "2026-12-29"),
    "remediation": block("사이트 오프라인, 자격증명 교체·모든 세션 무효화, 임포트 워커 문서 생성 설정 비활성화, 포렌식·복구·검증 진행. 사용자 대상 GitHub OAuth 앱 'Ansible Galaxy' 권한 취소·API 토큰 교체·12-07 이후 다운로드 점검 권고", u_bc, "2026-12-29"),
    "occurred_date": "2026-12-07",
    "occurred_precision": "day",
    "discovered_date": "2026-12-26",
    "discovered_precision": "day",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_bc,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-29)와 BleepingComputer(2026-12-29 07:28)가 Lava·StepSecurity 조사 결과와 Ansible 커뮤니티팀 보안 공지를 인용해 보도했습니다. 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
    "source_note": "침해 시점·피해 범위는 보도가 인용한 Lava·StepSecurity 조사 결과를, 조치·사이트 상태는 Ansible 커뮤니티팀 공지를 인용한 보도를 근거로 삼았습니다. 실제 토큰 탈취·악성 수정 여부는 미확인입니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_bc,
    "penalties": [],
    "stages": [
        stage("occurred", "임포트 워커 제로데이 악용·악성 컬렉션 업로드", "2026-12-07",
              "12월 7일 임포트 워커 제로데이 악용, 09:11~09:22 UTC 한 네임스페이스에서 악성 컬렉션 업로드", u_thn),
        stage("detected", "Lava 보고·사이트 오프라인", "2026-12-26",
              "Lava가 제로데이 침해 보고, Ansible 커뮤니티팀 Galaxy 사이트 오프라인·자격증명 교체·세션 무효화", u_bc),
        stage("disclosed", "보안 공지·보도", "2026-12-28",
              "커뮤니티팀 보안 공지(월요일), BleepingComputer·The Hacker News 보도", u_bc),
    ],
    "sources": [
        press_src("The Hacker News — Hackers Breached Ansible Galaxy and Planted Code Targeting Users’ GitHub OAuth Tokens", u_thn, "2026-12-29"),
        press_src("BleepingComputer — Red Hat takes Ansible Galaxy offline following security breach", u_bc, "2026-12-29"),
    ],
    "aliases": ["Ansible Galaxy", "앤서블 갤러리", "Red Hat Galaxy", "Ansible"],
})

# 11) Lantern VPN — 12월 침해로 Android·Linux 서명 키 노출
u = "https://thehackernews.com/2026/12/lantern-vpn-breach-exposed-android-and.html"
NEW.append({
    "incident_id": "lantern-2026",
    "org": "랜턴(Lantern VPN, Brave New Software Project)",
    "org_en": "Lantern (Brave New Software Project, Inc.)",
    "region": "overseas",
    "country": "US",
    "industry": "VPN·인터넷 우회 소프트웨어",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. The Hacker News가 Lantern 개발자 기록·공개 저장소·Privacy Affairs 보도를 확인해 보도했으며 공개 사고 보고서는 없습니다.",
    "vector_type": "credential",
    "headline": "12월 침해로 Android·Linux 서명 키 노출 — 직접 다운로드 APK는 노출 키로 계속 서명",
    "summary": "검열 우회용 비영리 VPN 랜턴(Lantern)이 12월 침해로 서명 키가 노출됐습니다. The Hacker News가 12월 29일 확인한 결과, Project의 자체 다운로드 채널에서 쓰는 Android 앱 서명 키가 침해로 노출된 뒤에도 계속 사용되고 있으며 12월 27일(일) 공개된 테스트 빌드도 같은 서명을 갖고 있었습니다. 개발자들은 설치된 앱이 이미 신뢰하는 인증서로 서명된 업데이트만 받아들이기 때문에 키를 일부러 유지했다고 밝혔고, Google Play 업로드는 새 키로 옮겼습니다. 침해로 노출된 서명 키는 세 개로, Linux 패키지 저장소 서명 키와 Spark 전송 모듈 서명 키는 교체됐고 Android 직접 다운로드용 키는 그대로 남아 있습니다. Linux 키는 운영 자격증명 저장소에서 유출됐으며 지난주 두 단계로 교체됐습니다. 중국어 포럼의 한 게시자에 따르면 랜턴은 이메일로 이용자에게 이메일 주소, 계정 ID, 구독 상태, 언어 설정, 최초·최근 사용일이 복사됐다고 알렸고, 침해자는 12월 15일과 16일 직원 컴퓨터와 저장된 로그인 정보를 통해 접근했으며 12월 18일 인지돼 유럽 데이터보호기관에 신고됐습니다. 다만 Privacy Affairs도 게시자의 요약만 확인했다고 밝혔고 이용자 수·비밀번호·결제 정보는 언급되지 않았습니다. 랜턴 프로젝트의 공개 사고 보고서는 아직 없습니다. 공개 증거상 노출된 키로 가짜 업데이트를 배포한 사례는 확인되지 않았습니다.",
    "vector": block("12월 직원 컴퓨터·저장된 로그인 정보 경유 침해로 서명 키·자격증명 저장소 노출(12-15~16 침해, 12-18 인지)", u, "2026-12-29"),
    "cause": block("직원 컴퓨터·저장된 로그인 정보를 통한 침해(중국어 포럼 게시자 전언) — 침투 경로 상세·근본 원인은 미확인", u, "2026-12-29"),
    "impact": block("Android 직접 다운로드 서명 키(계속 사용 중), Linux 저장소 서명 키·Spark 모듈 서명 키(교체 완료) 노출. 이메일 주소·계정 ID·구독 상태·언어 설정·최초/최근 사용일 복사 가능성(포럼 게시자 전언, 미확인). 이용자 수·비밀번호·결제 정보는 언급 없음", u, "2026-12-29"),
    "remediation": block("Linux 저장소 서명 키·Spark 모듈 서명 키 교체, Google Play 업로드 키 새 키로 전환, Android 직접 다운로드 키는 설치 앱 호환성 때문에 유지(마이그레이션 미배포), 12-19 lantern.io 파일 버킷 쓰기 권한 차단. 공개 사고 보고서 없음", u, "2026-12-29"),
    "occurred_date": "2026-12-15",
    "occurred_precision": "day",
    "discovered_date": "2026-12-18",
    "discovered_precision": "day",
    "disclosed_date": None,
    "disclosed_precision": "unknown",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u,
    "incident_status_checked_on": TODAY,
    "evidence_level": "press_unconfirmed",
    "evidence_note": "The Hacker News(2026-12-29, Swati Khandelwal)가 Privacy Affairs 보도·Lantern 개발자 기록·GitHub 공개 저장소를 확인해 보도했습니다. Lantern의 공개 사고 보고서가 없어 언론 보도 단계로 구분했습니다.",
    "source_note": "서명 키 노출·교체·직접 다운로드 키 유지는 개발자 기록과 공개 저장소를 확인한 보도를 근거로 삼았습니다. 직원 컴퓨터 경유 침해 시점·이용자 정보 항목은 포럼 게시자 전언으로 미확인이며, 공개일은 확인되지 않아 비워 두었습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u,
    "penalties": [],
    "stages": [
        stage("occurred", "직원 컴퓨터·저장된 로그인 정보 경유 침해", "2026-12-15",
              "12월 15일·16일 직원 컴퓨터와 저장된 로그인 정보를 통해 침해(포럼 게시자 전언)", u),
        stage("detected", "인지·유럽 데이터보호기관 신고", "2026-12-18",
              "12월 18일 침해 인지, 유럽 데이터보호기관에 신고(포럼 게시자 전언)", u),
        stage("remediated", "파일 버킷 접근 차단·키 교체", "2026-12-19",
              "12월 19일 lantern.io 파일 버킷 익명 쓰기 차단, 이후 Linux 저장소·Spark 모듈 서명 키 교체, Google Play 업로드 키 전환", u),
    ],
    "sources": [
        press_src("The Hacker News — Lantern VPN Breach Exposed Android and Linux Signing Keys, Direct APK Downloads Still Use One", u, "2026-12-29"),
    ],
    "aliases": ["Lantern", "랜턴", "Lantern VPN", "Brave New Software Project"],
})

# 12) Google(Alphabet) Gemini 4 — 직원 자격증명 관련 취약점으로 테스트 환경 침해 (SEC 8-K 공식)
u_sec = "https://www.sec.gov/Archives/edgar/data/0001652044/000165204426000091/goog-20261224.htm"
u_blog = "https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/"
u_bc = "https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/"
u_thn = "https://thehackernews.com/2026/12/google-confirms-hackers-stole-gemini-4.html"
NEW.append({
    "incident_id": "google-gemini4-2026",
    "org": "구글(알파벳)",
    "org_en": "Google (Alphabet Inc.)",
    "region": "overseas",
    "country": "US",
    "industry": "AI·클라우드·빅테크",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Alphabet Inc.가 2026-12-29 SEC에 제출한 Form 8-K(Item 1.05 Material Cybersecurity Incidents, 사건 보고일 2026-12-24)와 Google 보안 블로그(2026-12-29)로 확인했습니다.",
    "vector_type": "credential",
    "headline": "직원 자격증명 관련 취약점으로 클라우드 테스트 환경 침해 — Gemini 4 Hydrogen·Carbon 코드 복제",
    "summary": "구글이 2026년 12월 24일과 25일 독립형 클라우드 테스트 환경에 대한 사이버 침입을 겪었고, 공격자가 직원 자격증명과 관련된 취약점을 악용해 널리 제공되는 두 AI 모델(Gemini 4 Hydrogen, Gemini 4 Carbon)의 코드 사본을 확보했습니다. Alphabet은 12월 29일 SEC Form 8-K Item 1.05에서 사건 보고일을 12월 24일로 적고 이 같이 공시했습니다. 구글 보안팀은 공격자의 테스트 환경 접근을 차단했으며, 모델 변조나 내부자 개입, 고객·사용자·학습 데이터에 대한 무단 접근 징후는 없다고 밝혔습니다. 공격자가 아직 공개되지 않은 차세대 모델을 포함한 다른 모델에 접근했다는 징후도 없고 제품과 운영은 정상 작동 중입니다. 구글은 법 집행기관과 협력해 침해를 조사하고 공격자를 식별 중입니다. 구글은 별도 블로그에서 구글과 다른 AI 기업의 모델 코드에 접근·증류·유출을 시도하는 여러 시도를 관측하고 있으며 자동화 탐지, 증류 방지 샘플링, 신속한 계정 집행과 SAIF(Secure AI Framework) 통제로 대응하고 있다고 밝혔습니다. 취약점 상세와 유출된 코드의 규모, 공격 주체는 공개되지 않았습니다.",
    "vector": block("직원 자격증명과 관련된 취약점 악용 — 12-24·25 독립형 클라우드 테스트 환경 침해, Gemini 4 Hydrogen·Carbon 코드 사본 확보", u_sec, "2026-12-29"),
    "cause": block("직원 자격증명 관련 취약점 악용 — 취약점 상세·침투 경로는 미공개", u_sec, "2026-12-29"),
    "impact": block("Gemini 4 Hydrogen·Gemini 4 Carbon 코드 사본 확보. 모델 변조·내부자 개입·고객/사용자/학습 데이터 무단 접근 징후 없음. 미공개 차세대 모델 포함 다른 모델 접근 징후 없음(회사 밝힘). 유출 규모 미공개", u_sec, "2026-12-29"),
    "remediation": block("공격자 테스트 환경 접근 차단, 법 집행기관과 협력한 조사·공격자 식별, 자동화 탐지·증류 방지 샘플링·신속 계정 집행·SAIF 통제, 타 AI 기업과 위협 정보 공유", u_blog, "2026-12-29"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-29",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "대응 중",
    "incident_status_source_url": u_sec,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "source_note": "Alphabet Inc.가 2026-12-29 SEC에 제출한 Form 8-K(Item 1.05, 사건 보고일 2026-12-24) 원문과 Google 보안 블로그(2026-12-29, Heather Adkins·Chris Betz)를 직접 열람해 확인했습니다. 취약점 상세·유출 규모·공격 주체는 공개되지 않았습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_sec,
    "penalties": [],
    "stages": [
        stage("occurred", "클라우드 테스트 환경 침해·코드 복제", "2026-12-24",
              "12월 24일~25일 독립형 클라우드 테스트 환경 침해, 직원 자격증명 관련 취약점 악용으로 Gemini 4 Hydrogen·Carbon 코드 사본 확보", u_sec),
        stage("contained", "공격자 접근 차단", "2026-12-25",
              "구글 보안팀이 공격자의 테스트 환경 접근 차단(정확한 차단일은 공시에 없음)", u_sec),
        stage("disclosed", "SEC 8-K 제출·블로그 공개", "2026-12-29",
              "Alphabet Form 8-K Item 1.05 제출, Google 보안 블로그 게시, BleepingComputer·The Hacker News 보도", u_sec),
    ],
    "sources": [
        official_src("SEC EDGAR — Alphabet Inc. Form 8-K (2026-12-29 제출, Item 1.05 Material Cybersecurity Incidents)", u_sec, "2026-12-29"),
        official_src("Google 보안 블로그 — Unauthorized exfiltration from a testing environment (2026-12-29)", u_blog, "2026-12-29"),
        press_src("BleepingComputer — Google confirms hackers stole Gemini 4 AI model code in breach", u_bc, "2026-12-29"),
        press_src("The Hacker News — Google Confirms Hackers Stole Gemini 4 AI Model Code in Christmas Cyberattack", u_thn, "2026-12-29"),
    ],
    "aliases": ["구글 제미나이", "Gemini 4", "Google Gemini", "Alphabet 8-K", "제미나이 4"],
})

# 13) Citrix Endpoint Management 클라우드 — Apache Axis 취약점(CVE-2026-90436) 악용
u_ct = "https://community.citrix.com/techzone-blogs/110_security-updates/notice-of-security-incident-citrix-endpoint-management-cloud-service-r1675/"
u_bc = "https://www.bleepingcomputer.com/news/security/citrix-urges-customers-to-rotate-api-keys-access-tokens-after-cloud-breach/"
u_thn = "https://thehackernews.com/2026/12/citrix-says-hacker-stole-customer-data.html"
u_kb = "https://support.citrix.com/support-home/kbsearch/article?articleNumber=CTX697472"
NEW.append({
    "incident_id": "citrix-cem-2026",
    "org": "시트릭스(Citrix, Cloud Software Group)",
    "org_en": "Citrix (Cloud Software Group)",
    "region": "overseas",
    "country": "US",
    "industry": "기업 소프트웨어·클라우드",
    "incident_category": "breach",
    "case_number": None,
    "case_number_note": "공개된 사건번호가 없습니다. Cloud Software Group/Citrix의 공식 'Notice of Security Incident: Citrix Endpoint Management Cloud Service' 공지와 보안 공지 CTX697472로 확인했습니다.",
    "vector_type": "web",
    "headline": "엔드포인트 관리 클라우드(CEM) 침해 — Apache Axis 취약점(CVE-2026-90436) 악용, 고객 데이터 복사",
    "summary": "시트릭스가 12월 28일 Citrix Endpoint Management(CEM, 구 XenMobile) 클라우드 서비스 침해 사실을 공지했습니다. 2026년 12월 24일 공격자가 Apache Axis 1.4의 알려진 취약점 CVE-2026-90436을 악용해 CEM 클라우드 서버 한 대를 장악한 뒤 서비스 자격증명, 고객 데이터베이스, 백업 데이터 등 CEM 클라우드 프로덕션 환경의 다른 영역에 접근했습니다. 공격자는 프로덕션 환경에 무단 접근해 고객 데이터를 복사했습니다. 시트릭스는 공격자 접근을 회수하고 네트워크 주소를 차단했으며, 공격에 사용된 서버를 격리·포렌식 보존하고, 모든 CEM 클라우드 고객을 새로 구축한 서버로 옮기고, Citrix가 관리하는 자격증명·키·인증서를 교체했습니다. 취약 컴포넌트를 제거하도록 서비스를 패치하고 구내용 XenMobile Server용 패치(보안 공지 CTX697472)도 발표했습니다. 영향을 받은 일부 CEM 클라우드 고객의 데이터에는 사용자명, 이메일 주소, 휴대전화번호, 위치 이력이 포함된 기기 세부정보, 디렉터리·게이트웨이 설정, 서비스에 구성된 자격증명·토큰·인증서·키가 포함될 수 있으며, 시트릭스는 영향을 받은 고객이 서비스에 저장한 모든 자격증명과 키(암호화된 값 포함)를 노출된 것으로 간주하고 있습니다. 다른 Citrix·Cloud Software Group 제품이 접근됐다는 증거는 없고 공격 주체는 특정하지 않았습니다. 피해 고객 수는 공개되지 않았습니다. The Hacker News는 CVE-2026-90436이 지난달 이미 실제 공격(N-able N-central)에 쓰여 CISA KEV에 등재(11-18)된 취약점이라고 전했습니다.",
    "vector": block("Apache Axis 1.4 취약점 CVE-2026-90436 악용 — CEM 클라우드 서버 한 대 장악 후 프로덕션 환경 다른 영역 접근·고객 데이터 복사(12-24)", u_ct, "2026-12-28"),
    "cause": block("Apache Axis 1.4의 알려진 취약점 CVE-2026-90436 악용 — 구내 XenMobile Server도 같은 취약점 공격 관측", u_ct, "2026-12-28"),
    "impact": block("일부 CEM 클라우드 고객 데이터: 사용자명, 이메일 주소, 휴대전화번호, 기기 세부정보(위치 이력 포함), 디렉터리·게이트웨이 설정, 서비스에 구성된 자격증명·토큰·인증서·키. 영향을 받은 고객의 서비스 내 자격증명·키(암호화 값 포함)를 노출로 간주. 피해 고객 수 미공개", u_ct, "2026-12-28"),
    "remediation": block("공격자 접근 회수·네트워크 주소 차단, 공격 서버 격리·포렌식 보존, 모든 CEM 클라우드 고객을 새 서버로 재구축, Citrix 관리 자격증명·키·인증서 교체, 취약 컴포넌트 패치·XenMobile Server 패치(CTX697472) 배포, 모니터링. 고객에 API 키·토큰·인증서·AD/Entra ID 자격증명·Wi-Fi/VPN 비밀번호 교체 등 권고", u_ct, "2026-12-28"),
    "occurred_date": "2026-12-24",
    "occurred_precision": "day",
    "discovered_date": None,
    "discovered_precision": "unknown",
    "disclosed_date": "2026-12-28",
    "disclosed_precision": "day",
    "decision_date": None,
    "decision_precision": "unknown",
    "incident_status": "복구 확인",
    "incident_status_source_url": u_ct,
    "incident_status_checked_on": TODAY,
    "evidence_level": "official",
    "source_note": "Cloud Software Group/Citrix가 게시한 'Notice of Security Incident: Citrix Endpoint Management Cloud Service' 공지 원문을 직접 열람해 침해·영향·조치를 확인했습니다. XenMobile Server 공격 관측과 CVE-2026-90436의 CISA KEV 등재 경위는 Citrix 보안 공지 CTX697472를 인용한 The Hacker News(2026-12-29) 보도를 참조했습니다.",
    "regulatory_status": "미확인",
    "regulatory_status_source_url": u_ct,
    "penalties": [],
    "stages": [
        stage("occurred", "CEM 클라우드 프로덕션 환경 무단 접근·고객 데이터 복사", "2026-12-24",
              "12월 24일 Apache Axis 1.4 취약점 CVE-2026-90436 악용으로 CEM 클라우드 서버 장악, 프로덕션 환경 접근·고객 데이터 복사", u_ct),
        stage("disclosed", "공식 공지·보안 공지 발표", "2026-12-28",
              "Citrix 공식 사고 공지 게시, 서비스 재구축·자격증명 교체·패치(CTX697472) 발표, BleepingComputer·The Hacker News 보도", u_ct),
    ],
    "sources": [
        official_src("Citrix Community — Notice of Security Incident: Citrix Endpoint Management Cloud Service (Cloud Software Group 공식 공지)", u_ct, "2026-12-28"),
        official_src("Citrix Support — Citrix Security Advisory for Impact of CVE-2026-90436 on Citrix Endpoint Management / XenMobile Server (CTX697472)", u_kb, "2026-12-28"),
        press_src("BleepingComputer — Citrix discloses breach, urges customers to rotate credentials", u_bc, "2026-12-29"),
        press_src("The Hacker News — Citrix Says Hacker Stole Customer Data in Endpoint Management Cloud Breach, Urges Credential Rotation", u_thn, "2026-12-29"),
    ],
    "aliases": ["Citrix", "시트릭스", "Citrix Endpoint Management", "CEM", "XenMobile", "CVE-2026-90436"],
})


def apply_updates(by_id):
    """기존 항목의 후속 확인 사실 보강(건수 변동 없음)."""
    # 매트릭스클라우드 — 오뚜기 1,621건 유출 확인
    mc = by_id.get("matrixcloud-2026")
    if mc:
        uo = "https://www.boannews.com/news/articleView.html?idxno=148320"
        if not any(s.get("url") == uo for s in mc.get("sources") or []):
            mc["sources"].append(press_src(
                "보안뉴스 — 매트릭스클라우드 해킹, 오뚜기로 번졌다... 고객 개인정보 1621건 유출", uo, "2026-12-29"))
        extra = (" 2026년 12월 29일에는 오뚜기가 매트릭스클라우드 서버 해킹으로 12월 25일 오뚜기 1,023건, "
                 "오뚜기라면 598건 등 총 1,621건의 개인정보(전화번호·통화 식별번호·통화 날짜)가 유출됐다고 밝혔습니다. "
                 "이름·주소·상담 내용·통화 녹음 음성은 유출되지 않았습니다. 오뚜기는 유출 고객에게 문자로 개별 통지하고 "
                 "추가 유출 여부를 모니터링하고 있습니다.")
        if "오뚜기" not in mc.get("summary", ""):
            mc["summary"] = (mc.get("summary") or "").rstrip() + extra
            mc["headline"] = "콜센터 상담 솔루션 웹 프로그램 취약점 악용 — 음성콜백 녹음 파일명 목록(전화번호) 탈취, 동원F&B 5,168개·오뚜기 1,621건 확인"
        if not any(st.get("key") == "customer-spread" for st in mc.get("stages") or []):
            mc["stages"].append(stage(
                "customer-spread", "오뚜기 1,621건 유출 확인", "2026-12-29",
                "오뚜기(1,023건)·오뚜기라면(598건) 총 1,621건 유출 밝힘, 문자 개별 통지·모니터링", uo))
        mc["incident_status_checked_on"] = TODAY

    # 법무부 K-ETA·비자포털·하이코리아 — 3개 홈페이지 합계 약 39만 8천 건 유출 추정으로 확대
    mk = by_id.get("moj-keta-2026")
    if mk:
        um = "https://www.dailysecu.com/news/articleView.html?idxno=210591"
        if not any(s.get("url") == um for s in mk.get("sources") or []):
            mk["sources"].append(press_src(
                "데일리시큐 — 법무부 K-ETA·비자포털·하이코리아 잇단 해킹…외국인 개인정보 39만8000건 유출 추정", um, "2026-12-29"))
        extra = (" 2026년 12월 29일 법무부는 전자여행허가·비자포털·하이코리아 3개 홈페이지에 대한 외부 공격의 비정상 접근 기록을 "
                 "분석한 결과 약 39만 8천 건의 개인정보가 유출된 것으로 추정된다고 밝혔습니다. 시스템별 추정 규모는 전자여행허가(K-ETA) "
                 "신청정보 약 1만 2천 건, 비자포털 사증 신청정보 약 35만 2천 건, 하이코리아 체류정보 약 3만 4천 건입니다. "
                 "공격은 12월 13일 전자여행허가를 시작으로 14일 비자포털·하이코리아, 19일 하이코리아 추가 공격 순으로 이어졌습니다. "
                 "유출 추정 항목은 성명, 생년월일, 국적, 여권번호, 연락처, 국내 체류 외국인의 체류자격·체류기간 만료일 등이며 "
                 "개인별 유출 항목에는 차이가 있고 전체 피해 인원·중복 여부는 공개되지 않았습니다. 법무부는 유출 추정 대상자에게 "
                 "개별 통지하고 관련 조회 서비스를 중단했으며 보안 취약점을 개선하는 한편 개인정보보호위원회 조사와 경찰 수사에 "
                 "협조하고 있습니다. 39만 8천 건은 접속기록 분석에 따른 잠정 수치로 정확한 규모는 개인정보보호위원회 조사 등을 거쳐 "
                 "확정될 예정입니다.")
        if "39만 8천 건" not in mk.get("summary", ""):
            mk["summary"] = (mk.get("summary") or "").rstrip() + extra
            mk["headline"] = "전자여행허가(K-ETA)·비자포털·하이코리아 잇단 침해 — 외국인 개인정보 약 39만 8천 건 유출 추정"
        mk["impact"] = block(
            "전자여행허가(K-ETA) 신청정보 약 1만 2천 건, 비자포털 사증 신청정보 약 35만 2천 건, 하이코리아 체류정보 약 3만 4천 건 등 총 약 39만 8천 건 유출 추정(12-29 법무부 발표, 접속기록 분석 잠정치). 성명·생년월일·국적·여권번호·연락처·체류자격·체류기간 만료일 등. 전체 피해 인원·중복 여부 미공개",
            um, "2026-12-29")
        if not any(st.get("key") == "expanded" for st in mk.get("stages") or []):
            mk["stages"].append(stage(
                "expanded", "3개 홈페이지 총 39만 8천 건 유출 추정 발표", "2026-12-29",
                "법무부가 비정상 접근 기록 분석 결과 K-ETA 1만 2천 건·비자포털 35만 2천 건·하이코리아 3만 4천 건 등 총 39만 8천 건 유출 추정 발표, 개별 통지·조회 서비스 중단·PIPC 조사·경찰 수사 협조, 12-19 하이코리아 추가 공격", um))
        mk["incident_status_checked_on"] = TODAY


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
    by_id = {i["incident_id"]: i for i in incidents}
    apply_updates(by_id)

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
    note = re.sub(r"수록 \d+건은 [0-9-]+까지", "수록 %d건은 %s까지" % (len(incidents), TODAY), note)
    meta["curated_note"] = note

    with open(DATA_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("-> 추가 %d건: %s" % (len(added), ", ".join(added)))
    print("-> 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (len(incidents), breach, regulatory, domestic, overseas))


if __name__ == "__main__":
    main()
