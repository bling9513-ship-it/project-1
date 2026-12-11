#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-11 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-11 09:19 실행에서 새로 잡은 공시·보도 중 incidents_data.json 에
없던 사건을 원문(개인정보위 보도자료·언론 보도·미 하원 법사위 서한)을 직접 열람해 확인한 사실만 넣는다.

새로 수록한 7건
- 아이스크림미디어: 관리자 페이지 8시간 46만 회 조회로 45만 건 유출, 개인정보위 과징금 17억 2,200만 원(공식)
- 롯데온: 비정상 시스템 호출·불법 로그인으로 개인회원 약 714만 명 정보 유출 가능(회사 공지 인용 보도)
- 법원행정처 사법정보공개포털: 우회 경로로 비공개 판례 21건 열람, 성명 29명·형선고 내역 1건 노출(법원행정처 공지 인용 보도)
- 점포라인: 외부 침입으로 DB 암호화·백업 복구, 회원·공인중개사 정보 유출 가능성(회사 공지 인용 보도)
- FBI(ShinyHunters): 채용 포털 FBIJobs.gov 취약점 침해로 최소 10만 명 인사·신원조사 기록 유출(미 하원 법사위 서한 = FBI 의회 보고 인용, 공식)
- FBI(NCIC): 전국 범죄정보 DB 침해 조사 — 침해 경위·범위 미공개(언론 보도)
- 미국 다수 주 실업급여 시스템: 17개 주 이상 계정 탈취·시스템 중단, 연방 노동부 형사 수사(주정부 확인 인용 보도)

이미 수록된 사건의 후속 보도라 새 항목을 만들지 않고 기존 항목을 보강한 것
- 네슬레: 12-10 회사가 임직원·소비자·협력사 정보 유출을 공식 확인(기존 nestle-2026)
- HashiCorp: 12-09 HCP Terraform 클라우드 환경 무단 접근 확인·서비스 중단(기존 hashicorp-github-2026)
- NHN페이코: 12-09부터 손해배상 공동소송 참여자 모집(기존 nhn-payco-2026)

규칙대로 제외한 것
- 루치노바(현대코퍼레이션 자회사)·코스닥 이차전지 부품사 — 공격자 주장만 있고 회사 확인 없음(12-10 판단 유지)
- Emperador·Imperialis(Symantec 연구) — 피해 기업 이름이 공개되지 않은 위협 분석
- Caspian Raven·TURNTAG·IIS2Bleed·NemesIIS·MS 패치·WordPress 피드 오염·OpenCode 가짜 캡차
  — 특정 기업 침해사고가 아닌 위협·취약점 경보
- 금융보안원 내부 통제·국가안보실 AI 전략·영국 국가 사이버 행동계획·개인정보위 예산 해명
  — 정책·제도 기사
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

PIPC = "https://pipc.go.kr/np/cop/bbs/selectBoardArticle.do?bbsId=BS074&mCode=C020010000&nttId=12700"
DS_ICECREAM = "https://www.dailysecu.com/news/articleView.html?idxno=210127"
DS_LOTTEON = "https://www.dailysecu.com/news/articleView.html?idxno=210157"
BN_LOTTEON = "https://www.boannews.com/media/view.asp?idx=147917"
BN_COURT = "https://www.boannews.com/media/view.asp?idx=147918"
DS_JEONPO = "https://www.dailysecu.com/news/articleView.html?idxno=210126"
BC_NESTLE = "https://www.bleepingcomputer.com/news/security/nestl-confirms-cyberattack-impacting-customer-partner-data/"
BC_HCP = "https://www.bleepingcomputer.com/news/security/hashicorp-confirms-terraform-cloud-breach-suspends-services/"
BC_TEXAS = "https://www.bleepingcomputer.com/news/security/texas-maryland-confirm-cyber-incidents-as-unemployment-sites-go-dark/"
BC_FBI = "https://www.bleepingcomputer.com/news/security/shinyhunters-fbi-breach-exposed-sensitive-data-of-at-least-100-000-people/"
RASKIN = ("https://democrats-judiciary.house.gov/sites/evo-subsites/democrats-judiciary.house.gov/"
          "files/evo-media-document/2026-12-09-raskin-to-patel-fbi-re-cyber-breaches.pdf")
DS_PAYCO = "https://www.dailysecu.com/news/articleView.html?idxno=210128"

TODAY = "2026-12-11"


def blk(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


def src(label, url, date, kind):
    return {"label": label, "url": url, "date": date, "kind": kind}


def stage(key, label, date, detail, url, date_label=None):
    return {"key": key, "label": label, "date": date, "date_label": date_label or date,
            "detail": detail, "source_url": url}


NEW = [
    {
        "incident_id": "icecream-media-2026",
        "org": "㈜아이스크림미디어",
        "org_en": "i-Scream Media Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "교육·에듀테크",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 개인정보위 제24회 전체회의(2026-12-09) 의결·보도자료 기준입니다.",
        "vector_type": "web",
        "headline": "관리자 페이지 8시간 46만 회 조회로 45만 건 유출 — 과징금 17억 2,200만 원",
        "summary": (
            "개인정보보호위원회는 2026년 12월 9일 제24회 전체회의를 열고 개인정보 보호법을 위반한 ㈜아이스크림미디어에 "
            "과징금 17억 2,200만 원과 시정명령·처분사실 공표명령을 의결했고, 12월 10일 보도자료로 발표했습니다. "
            "아이스크림미디어는 초등학교 교과서를 발행하고 초등교사 대상 수업 준비 콘텐츠를 제공하는 '아이스크림S' 등 "
            "교육 온라인 서비스를 운영합니다. 2025년 6월 해커가 관리자 페이지에 로그인한 뒤 회원별 식별번호를 순차적으로 "
            "변경하며 회원정보를 반복 조회하고 조회 화면을 HTML 파일로 저장하는 방식으로 개인정보를 탈취했으며, 약 8시간 "
            "동안 관리자 페이지에 약 46만 회 접근한 것으로 확인됐습니다. 회사는 관리자 페이지의 외부 접근을 제한하지 않고 "
            "안전한 인증수단을 적용하지 않았으며, 2025년 6월 탈취 직후 디도스 경보 메일과 모니터링 도구로 외부 IP의 대량 "
            "접근을 확인하고도 대응하지 않았습니다. 접속기록 보관 의무도 지키지 않았습니다. 유출 사실은 사고 약 9개월 뒤인 "
            "2026년 3월 한국인터넷진흥원(KISA)이 다른 침해사고를 조사하다 정황을 발견해 통보하면서 인지했습니다. "
            "당초 약 20만 건으로 파악된 유출 규모는 개인정보위 디지털 포렌식 결과 약 45만 건으로 늘었습니다. "
            "유출 항목은 아이디, 이름, 닉네임, 성별, 생년월일, 이메일 주소, 연락처와 소속 학교정보(학교명·주소·연락처, "
            "교장 이름, 학급수, 담임 여부·학년·반, 전담·전임 학년·반, 임용연도, 연도별 학급정보, 자문교사, 교사인증 여부·날짜)입니다."
        ),
        "vector": blk("관리자 페이지에 로그인해 회원정보 조회 기능을 반복 호출 — 2025년 6월, 약 8시간 동안 약 46만 회 접근",
                      PIPC, "2026-12-10"),
        "cause": blk("관리자 페이지 접근 제한·안전한 인증수단 미적용, 이상행위 탐지·대응 미흡, 접속기록 미보관 — "
                     "2025년 6월 대량 접근을 확인하고도 KISA 통보 전까지 대응 없음", PIPC, "2026-12-10"),
        "impact": blk("약 45만 건(당초 20만 건 → 디지털 포렌식으로 45만 건 확인) — 아이디·이름·닉네임·성별·생년월일·"
                      "이메일·연락처·소속 학교정보 등", PIPC, "2026-12-10"),
        "remediation": blk("과징금 17억 2,200만 원 부과, 시정명령·처분사실 공표명령 의결(2026-12-09)",
                           PIPC, "2026-12-10"),
        "occurred_date": "2025-06",
        "occurred_precision": "month",
        "discovered_date": "2026-03",
        "discovered_precision": "month",
        "disclosed_date": "2026-12-10",
        "disclosed_precision": "day",
        "decision_date": "2026-12-09",
        "decision_precision": "day",
        "incident_status": "미확인",
        "incident_status_source_url": PIPC,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "regulatory_status": "결정",
        "regulatory_status_source_url": PIPC,
        "penalties": [{
            "kind": "과징금",
            "currency": "KRW",
            "amount_min": 1722000000,
            "amount_max": 1722000000,
            "stage": "결정",
            "source_url": PIPC,
            "source_date": "2026-12-10",
            "note": "과징금 17억 2,200만 원. 시정명령·처분사실 공표명령 별도.",
        }],
        "stages": [
            stage("occurred", "관리자 페이지 탈취", "2025-06",
                  "해커가 관리자 페이지에 로그인해 회원정보를 반복 조회·HTML 저장, 약 8시간 동안 약 46만 회 접근", PIPC),
            stage("discovered", "KISA 통보로 유출 인지", "2026-03",
                  "KISA가 다른 침해사고 조사 중 정황을 발견해 통보, 사고 약 9개월 만에 인지", PIPC),
            stage("decision", "전체회의 의결", "2026-12-09",
                  "개인정보위 제24회 전체회의에서 과징금 17억 2,200만 원·시정명령·공표명령 의결", PIPC),
            stage("disclosed", "보도자료 발표", "2026-12-10",
                  "디지털 포렌식으로 유출 규모가 20만 건에서 45만 건으로 확인됐다고 발표", PIPC),
        ],
        "sources": [
            src("개인정보보호위원회 보도자료 — 개인정보위, 초등교사 개인정보 유출한 '아이스크림미디어' 제재", PIPC, "2026-12-10", "공식"),
            src("데일리시큐 — 아이스크림미디어 해킹으로 개인정보 45만 건 유출…과징금 17억 2,200만 원", DS_ICECREAM, "2026-12-10", "언론"),
        ],
        "aliases": ["아이스크림미디어", "아이스크림S", "i-Scream Media"],
        "source_note": "개인정보위 보도자료(2026-12-10)를 직접 열람해 위반 내용·처분 내역을 확인했습니다. 데일리시큐 보도는 교차 확인용입니다.",
    },
    {
        "incident_id": "lotte-on-2026",
        "org": "롯데쇼핑 롯데온(LOTTE ON)",
        "org_en": "LOTTE ON (Lotte Shopping)",
        "region": "domestic",
        "country": "KR",
        "industry": "유통·이커머스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. KISA·개인정보위 신고와 경찰 수사 의뢰 단계이며, 회사 공지(2026-12-10)를 인용한 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "비정상 시스템 호출·불법 로그인 — 개인회원 약 714만 명 정보 유출 가능",
        "summary": (
            "롯데쇼핑의 이커머스 플랫폼 롯데온은 2026년 12월 10일 홈페이지 공지사항으로 12월 5일 오전 10시경 외부의 "
            "비정상적인 시스템 호출을 통한 불법 로그인이 발생해 고객 개인정보가 유출된 사실을 확인했다고 밝혔습니다. "
            "유출 대상은 개인회원 약 714만 명으로, 연계정보(CI)만 유출된 고객이 약 336만 명, 일반 회원정보까지 함께 "
            "유출된 고객이 약 378만 명입니다. 롯데그룹 통합 멤버십 '롯데멤버스(엘포인트)'와의 계정 연동 구조 때문에 "
            "규모가 커진 것으로 보도됐습니다. 유출 가능 항목은 회원번호·아이디·이름·휴대전화번호·이메일·생년월일·성별·"
            "닉네임·연계정보(CI)·롯데멤버스 온·오프라인 고객번호·개인통관고유부호·환불계좌 정보·배송지 정보(수령인 이름·"
            "연락처·주소·공동현관 비밀번호)·주문 내역입니다. 회사는 기술적 한계로 고객별 실제 유출 항목을 특정하기 어려워 "
            "유출 가능성이 있는 항목을 모두 안내한다고 설명했습니다. 사고 인지 직후 공격에 악용된 IP와 비정상 접근 경로를 "
            "차단하고 KISA·개인정보보호위원회에 신고했으며 경찰에 수사를 의뢰했습니다. 12월 7일 사고를 인지한 뒤 조치했고 "
            "대상 고객에게 개별 통지를 진행 중입니다. 실제로 유출된 고객별 항목과 2차 피해 규모는 아직 확인되지 않았습니다."
        ),
        "vector": blk("외부의 비정상적인 시스템 호출을 통한 불법 로그인 — 2026-12-05 오전 10시경", BN_LOTTEON, "2026-12-10"),
        "cause": blk("불법 로그인 경로·악용 취약점은 미공개. 롯데멤버스 SSO·연동 구조로 노출 범위가 확대된 것으로 보도",
                     BN_LOTTEON, "2026-12-10"),
        "impact": blk("개인회원 약 714만 명(CI만 유출 336만 명·추가 항목 유출 378만 명) — 회원번호·아이디·이름·휴대전화·이메일·"
                      "생년월일·성별·CI·롯데멤버스 고객번호·개인통관고유부호·환불계좌·배송지·공동현관 비밀번호·주문 내역 등 유출 가능",
                      BN_LOTTEON, "2026-12-10"),
        "remediation": blk("공격 IP·비정상 접근 경로 차단, KISA·개인정보위 신고, 경찰 수사 의뢰, 대상 고객 개별 통지, "
                           "전사 보안 취약점 전수 점검·실시간 관제 강화", BN_LOTTEON, "2026-12-10"),
        "occurred_date": "2026-12-05",
        "occurred_precision": "day",
        "discovered_date": "2026-12-07",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-10",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BN_LOTTEON,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공지사항을 인용한 보안뉴스·데일리시큐 보도를 열람해 언론 보도 단계로 구분했습니다. 롯데온 공지 원문은 직접 열람하지 못했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": BN_LOTTEON,
        "penalties": [],
        "stages": [
            stage("occurred", "불법 로그인·정보 유출", "2026-12-05",
                  "오전 10시경 외부의 비정상적인 시스템 호출을 통한 불법 로그인", BN_LOTTEON),
            stage("discovered", "사고 인지·차단", "2026-12-07",
                  "공격 IP·비정상 접근 경로 차단, KISA·개인정보위 신고, 경찰 수사 의뢰", BN_LOTTEON),
            stage("disclosed", "공지사항 게시·개별 통지", "2026-12-10",
                  "유출 규모와 유출 가능 항목 안내, 대상 고객 문자 통지 진행", BN_LOTTEON),
        ],
        "sources": [
            src("보안뉴스 — 롯데ON 개인정보 '714만명' 유출... 롯데멤버스 '고객번호' 포함", BN_LOTTEON, "2026-12-10", "언론"),
            src("데일리시큐 — 롯데온 해킹, 회원 714만 명 개인정보 유출…환불계좌·공동현관 비밀번호까지", DS_LOTTEON, "2026-12-10", "언론"),
        ],
        "aliases": ["롯데온", "LOTTE ON", "롯데쇼핑", "롯데멤버스", "엘포인트"],
        "source_note": "보안뉴스(2026-12-10 17:37)·데일리시큐(2026-12-10 16:38) 보도를 열람했습니다.",
    },
    {
        "incident_id": "court-portal-2026",
        "org": "법원행정처 사법정보공개포털",
        "org_en": "National Court Administration (Supreme Court of Korea)",
        "region": "domestic",
        "country": "KR",
        "industry": "공공·사법",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 법원행정처 공지(2026-12-10)를 인용한 보도로 확인했습니다.",
        "vector_type": "web",
        "headline": "판례 검색 우회 경로로 비공개 판례 21건 열람 — 성명 29명·형선고 내역 1건 노출",
        "summary": (
            "법원행정처는 2026년 12월 7일 사법정보공개포털 내 판례 검색 시스템 점검 과정에서 비공개 대상 판례 데이터가 "
            "정상적이지 않은 우회 경로로 외부에 노출·열람된 사실을 인지했다고 12월 10일 공지했습니다. "
            "2025년 1월 9일부터 2026년 6월 25일 사이 선고된 대법원 판례 21건이 열람됐고, 이 문서에는 29명의 성명과 "
            "1명의 형선고 내역이 기재돼 있었습니다. 법원행정처는 사고 인지 직후 시스템 접근 통제와 보안 개선 작업을 완료하고, "
            "해당 데이터를 열람한 이용자를 특정해 직접 연락해 판례 데이터를 모두 파기·삭제하도록 조치하고 확인했습니다. "
            "침해 경로와 열람자 수, 추가 유출 여부는 공개되지 않았습니다."
        ),
        "vector": blk("비공개 판례 데이터가 정상적이지 않은 우회 경로로 외부에 노출·열람 — 포털 점검 중 인지(2026-12-07)",
                     BN_COURT, "2026-12-10"),
        "cause": blk("판례 검색 시스템의 접근 통제 우회 경로 — 구체적 원인은 공개되지 않음", BN_COURT, "2026-12-10"),
        "impact": blk("대법원 판례 21건(2025-01-09~2026-06-25 선고) 열람 — 성명 29명, 형선고 내역 1건", BN_COURT, "2026-12-10"),
        "remediation": blk("시스템 접근 통제·보안 개선 완료, 열람자 특정·직접 연락해 데이터 파기·삭제 조치 및 확인",
                           BN_COURT, "2026-12-10"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-07",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-10",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "복구 확인",
        "incident_status_source_url": BN_COURT,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "법원행정처 공지를 인용한 보안뉴스 보도만 열람해 언론 보도 단계로 구분했습니다. 법원행정처 공지 원문은 직접 열람하지 못했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BN_COURT,
        "penalties": [],
        "stages": [
            stage("discovered", "포털 점검 중 노출 인지", "2026-12-07",
                  "판례 검색 시스템 점검 과정에서 비공개 판례 데이터의 우회 열람 확인", BN_COURT),
            stage("responded", "접근 통제·데이터 회수", "2026-12-10",
                  "시스템 접근 통제·보안 개선 완료, 열람자에게 연락해 데이터 파기·삭제 확인", BN_COURT),
            stage("disclosed", "법원행정처 공지", "2026-12-10",
                  "판례 21건·성명 29명·형선고 내역 1건 노출 사실 공지", BN_COURT),
        ],
        "sources": [
            src("보안뉴스 — 대법원 포털 우회 접근... 비공개 판례 데이터 유출", BN_COURT, "2026-12-10", "언론"),
        ],
        "aliases": ["법원행정처", "사법정보공개포털", "대법원 판례검색", "법원 판례검색"],
        "source_note": "보안뉴스(2026-12-10 18:05) 보도를 열람했습니다. 법원행정처 공지 내용을 인용한 보도입니다.",
    },
    {
        "incident_id": "jeomporain-2026",
        "org": "점포라인",
        "org_en": "Jeomporain",
        "region": "domestic",
        "country": "KR",
        "industry": "부동산·창업정보 플랫폼",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 회사 공지(2026-12-08)를 인용한 보도로 확인했습니다.",
        "vector_type": "ransomware",
        "headline": "외부 침입으로 DB 암호화 — 회원·공인중개사 정보 유출 가능성",
        "summary": (
            "상가·점포 매매 및 창업정보 플랫폼 점포라인이 2026년 12월 4일 서버 장애 원인을 점검하는 과정에서 외부 침입과 "
            "데이터베이스 암호화 피해를 확인하고 긴급 대응에 나섰습니다. 공격자가 시스템에 침입해 데이터를 암호화했다는 점에서 "
            "랜섬웨어 공격으로 추정됩니다. 회사는 12월 8일 공식 홈페이지를 통해 사이버 침해사고 및 개인정보 유출 가능성을 "
            "공지했습니다. 유출 가능성이 있는 개인정보는 이름·아이디·암호화된 비밀번호·휴대전화번호·이메일·닉네임·"
            "회원분류정보이고, 공인중개사 회원은 중개사무소명·소재지·대표자명·대표전화번호·사업자등록번호·직책도 포함될 수 "
            "있습니다. 회사는 공격 경로를 차단하고 백업 데이터베이스로 시스템을 복구하며 보안 점검을 진행했습니다. "
            "공격 조직의 정체, 악성코드 유형, 금전 요구 여부, 실제 외부 반출 여부와 전체 피해 규모는 확인되지 않았습니다."
        ),
        "vector": blk("외부 침입 후 데이터베이스 암호화 — 2026-12-04 서버 장애 점검 중 확인", DS_JEONPO, "2026-12-10"),
        "cause": blk("침입 경로·악용 취약점은 미확인. DB 암호화와 백업 복구 진행으로 랜섬웨어 공격 가능성 추정",
                     DS_JEONPO, "2026-12-10"),
        "impact": blk("회원·공인중개사 개인정보 유출 가능성 — 이름·아이디·암호화 비밀번호·휴대전화·이메일·닉네임·회원분류정보, "
                      "공인중개사는 사무소명·소재지·대표자명·대표전화·사업자등록번호·직책. 실제 반출·피해 규모 미확인",
                      DS_JEONPO, "2026-12-10"),
        "remediation": blk("공격 경로 차단, 백업 데이터베이스 활용 시스템 복구, 보안 점검, 12-08 홈페이지 공지", DS_JEONPO, "2026-12-10"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": "2026-12-04",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-08",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": DS_JEONPO,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 공지사항을 인용한 데일리시큐 보도만 열람해 언론 보도 단계로 구분했습니다. 회사 공지 원문은 직접 열람하지 못했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": DS_JEONPO,
        "penalties": [],
        "stages": [
            stage("discovered", "서버 장애 점검 중 침입 확인", "2026-12-04",
                  "외부 침입과 데이터베이스 암호화 피해 확인, 긴급 대응 착수", DS_JEONPO),
            stage("responded", "공격 경로 차단·백업 복구", "2026-12-08",
                  "공격 경로 차단, 백업 DB로 시스템 복구, 보안 점검", DS_JEONPO),
            stage("disclosed", "홈페이지 공지", "2026-12-08",
                  "사이버 침해사고 및 개인정보 유출 가능성 공지", DS_JEONPO),
        ],
        "sources": [
            src("데일리시큐 — 점포라인 랜섬웨어 공격 추정, 회원·공인중개사 개인정보 유출 가능성", DS_JEONPO, "2026-12-10", "언론"),
        ],
        "aliases": ["점포라인", "Jeomporain"],
        "source_note": "데일리시큐(2026-12-10 10:08) 보도를 열람했습니다. 회사 12-08 공지를 인용한 보도입니다.",
    },
    {
        "incident_id": "fbi-shinyhunters-2026",
        "org": "미국 연방수사국(FBI)",
        "org_en": "Federal Bureau of Investigation",
        "region": "overseas",
        "country": "US",
        "industry": "공공·수사기관",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. FBI의 의회 보고 내용을 인용한 미 하원 법사위원회 서한(2026-12-09) 기준입니다.",
        "vector_type": "web",
        "headline": "채용 포털 취약점 침해 — 최소 10만 명 인사·신원조사 기록 유출",
        "summary": (
            "2026년 9월 갈취 조직 ShinyHunters가 FBI 채용 포털 FBIJobs.gov를 침해해 FBI가 관리하는 AWS GovCloud 환경으로 "
            "이동했고, 2~3테라바이트의 데이터를 탈취했다고 주장했습니다. 미 하원 법사위원회 제이미 래스킨 의원이 2026년 12월 9일 "
            "FBI 국장에게 보낸 서한에 따르면, FBI는 의회에 최소 10만 명의 개인정보가 침해됐고 전체 규모는 이보다 훨씬 클 것이라고 "
            "보고했습니다. 유출 범위에는 FBI 요원과 연방·주·지방 법집행기관 직원의 인사 기록, 백악관 직원·연방 판사·의회 직원의 "
            "보안면허 조사 자료가 포함됐습니다. 침해는 FBIJobs.gov가 사용하는 소프트웨어의 취약점을 통해 이뤄졌는데, 제작사 "
            "오라클이 6월 패치를 내고 CISA가 연방기관에 3일 내 조치를 명령했는데도 FBI와 계약 업체는 시스템을 내렸다가 한 달 뒤 "
            "취약점이 남아 있는 다른 버전으로 복구했고, 침해를 발견한 뒤에야 패치했습니다. FBI는 사고를 은폐했다는 의혹을 부인했습니다. "
            "FBI는 이후 ShinyHunters 관련 용의자들을 여러 차례 체포·구금했습니다."
        ),
        "vector": blk("채용 포털 FBIJobs.gov의 알려진 소프트웨어 취약점 악용 → AWS GovCloud로 측면 이동 — 2026년 9월",
                     RASKIN, "2026-12-09"),
        "cause": blk("오라클이 6월 공개한 취약점 패치를 적용하지 않았고, 복구 시에도 취약한 버전을 다시 올려 2개월 넘게 방치",
                     RASKIN, "2026-12-09"),
        "impact": blk("최소 10만 명(전체 규모는 더 클 것으로 FBI가 의회에 보고) — FBI 요원·연방·주·지방 법집행기관 직원 인사 기록, "
                      "백악관 직원·연방 판사·의회 직원 보안면허 조사 자료. 조직은 2~3TB 탈취 주장",
                      RASKIN, "2026-12-09"),
        "remediation": blk("취약 시스템 오프라인·패치, 의회 보고, ShinyHunters 관련 용의자 체포·수사, 영향 대상 통지",
                           BC_FBI, "2026-12-10"),
        "occurred_date": "2026-09",
        "occurred_precision": "month",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-09",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BC_FBI,
        "incident_status_checked_on": TODAY,
        "evidence_level": "official",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": RASKIN,
        "penalties": [],
        "stages": [
            stage("occurred", "ShinyHunters 침해", "2026-09",
                  "FBIJobs.gov 취약점 악용 후 AWS GovCloud로 이동, 2~3TB 탈취 주장", BC_FBI),
            stage("disclosed", "의회 보고·서한 공개", "2026-12-09",
                  "FBI가 의회에 최소 10만 명 정보 침해 보고, 하원 법사위 서한 공개", RASKIN),
            stage("disclosed", "추가 보도", "2026-12-10",
                  "탈취 범위와 침해 경위, 사후 대응이 보도로 확인", BC_FBI),
        ],
        "sources": [
            src("미 하원 법사위원회 — 래스킨 의원 FBI 국장 서한(2026-12-09)", RASKIN, "2026-12-09", "공식"),
            src("BleepingComputer — ShinyHunters FBI breach exposed sensitive data of at least 100,000 people", BC_FBI, "2026-12-10", "언론"),
        ],
        "aliases": ["FBI", "미국 연방수사국", "ShinyHunters", "FBIJobs", "샤이니헌터스"],
        "source_note": "미 하원 법사위원회 공개 서한(2026-12-09) PDF와 BleepingComputer 보도(2026-12-10)를 열람했습니다.",
    },
    {
        "incident_id": "fbi-ncic-2026",
        "org": "미국 연방수사국(FBI) 국가범죄정보센터(NCIC)",
        "org_en": "Federal Bureau of Investigation — National Crime Information Center",
        "region": "overseas",
        "country": "US",
        "industry": "공공·수사기관",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. FBI가 침해 경위와 범위를 공개하지 않아 언론 보도 단계입니다.",
        "vector_type": "system",
        "headline": "전국 범죄정보 DB(NCIC) 침해 — 경위·범위는 비공개",
        "summary": (
            "2026년 11월 21일 언론 보도로 FBI가 국가범죄정보센터(NCIC) 침해를 조사하고 있는 사실이 알려졌습니다. "
            "NCIC은 수배·수배자, 체포영장, 도난 차량·화기, 보호명령 등 법집행 기록 1,800만 건 이상을 보유한 연방 데이터베이스로, "
            "경찰이 교통검문·수사·신원조회에 상시 사용합니다. 하원 법사위원회가 2026년 12월 9일 FBI 국장에게 보낸 서한에 따르면 "
            "FBI 관계자는 그 주 초에 침입을 인지했지만, 침입 경로와 침해 범위는 공개되지 않았습니다. 서한은 FBI가 이 사안의 "
            "수사를 문서로 남기지 않도록 지시하고 피해 법집행기관에 대한 공개도 제한했다고 주장했고, FBI는 정보 은폐 의혹을 부인했습니다. "
            "이 침해가 9월 ShinyHunters 사건과 연관됐다는 징후는 아직 없습니다."
        ),
        "vector": blk("NCIC 데이터베이스 침입 — 침입 경로는 공개되지 않음, 2026-11 중순 FBI 인지", BC_FBI, "2026-12-10"),
        "cause": blk("침입 경로·악용 취약점 미공개", BC_FBI, "2026-12-10"),
        "impact": blk("NCIC 보유 1,800만 건 이상 기록 DB 침해 — 실제 노출 범위 미공개", BC_FBI, "2026-12-10"),
        "remediation": blk("FBI 내부 조사, 의회 보고·청문 요구, 피해 법집행기관 통지 — 구체적 조치 미공개", RASKIN, "2026-12-09"),
        "occurred_date": "2026-11",
        "occurred_precision": "month",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-11-21",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BC_FBI,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": (
            "FBI가 침해 경위·범위를 공개하지 않아 언론 보도 단계로 구분했습니다. 미 하원 법사위 서한(2026-12-09)의 "
            "NCIC 관련 서술은 위원회가 받은 정보와 보도를 인용한 것으로, FBI의 공식 확인은 아닙니다."
        ),
        "regulatory_status": "미확인",
        "regulatory_status_source_url": BC_FBI,
        "penalties": [],
        "stages": [
            stage("disclosed", "언론 보도로 침해 알려짐", "2026-11-21",
                  "FBI가 NCIC 침해를 조사 중이라는 보도, FBI는 침입을 그 주 초에 인지", BC_FBI),
            stage("disclosed", "의회 서한 공개", "2026-12-09",
                  "하원 법사위가 침해 경위·범위 공개와 국장 출석을 요구, FBI는 은폐 의혹 부인", RASKIN),
        ],
        "sources": [
            src("BleepingComputer — ShinyHunters FBI breach exposed sensitive data of at least 100,000 people", BC_FBI, "2026-12-10", "언론"),
        ],
        "aliases": ["NCIC", "국가범죄정보센터", "FBI 범죄정보 DB"],
        "source_note": "BleepingComputer 보도(2026-12-10)를 열람했고, 미 하원 법사위 서한(2026-12-09)의 NCIC 관련 서술을 교차 확인했습니다.",
    },
    {
        "incident_id": "us-unemployment-2026",
        "org": "미국 다수 주 실업급여 시스템(텍사스 노동위원회·메릴랜드 노동부 등)",
        "org_en": "U.S. state unemployment insurance systems",
        "region": "overseas",
        "country": "US",
        "industry": "공공·고용서비스",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "공개된 사건번호가 없습니다. 주정부 기관 발표와 연방 노동부 수사 보도 단계입니다.",
        "vector_type": "credential",
        "headline": "17개 주 이상 실업급여 시스템 공격 — 계정 탈취·시스템 중단, 연방 노동부 수사",
        "summary": (
            "미국 여러 주의 실업급여 시스템이 사이버 공격을 받아 2026년 12월 초부터 온라인 서비스가 중단됐습니다. "
            "텍사스 노동위원회(TWC)는 12월 9일 BleepingComputer에 사이버 사고에 대응 중이라며 실업수당 포털과 여러 온라인 "
            "시스템이 지난주부터 오프라인 상태라고 밝혔습니다. 이번 중단은 주민 계정이 밤사이 탈취됐다는 신고에 뒤따랐습니다. "
            "메릴랜드주도 실업 시스템 장애를 사이버 사고로 규정했습니다. 워싱턴포스트 보도에 따르면 최소 17개 주의 실업 시스템이 "
            "공격을 받아 7개 주가 시스템을 내렸고, 미 노동부가 형사 수사를 개시했습니다. 공격은 금요일 시작됐으며 AI를 활용한 "
            "공격으로 청구인의 이메일·계좌 정보가 통상과 다르게 변경되는 양상이 나타났다고 한 주 관계자가 AP에 말했습니다. "
            "TWC는 수당 지급 등 핵심 기능은 계속된다고 밝혔고, 침해 규모와 공격자, 몸값 요구 여부는 확인되지 않았습니다."
        ),
        "vector": blk("실업급여 계정 탈취·청구인 이메일·계좌 정보 변경 — 2026-12-04(금) 공격 시작", BC_TEXAS, "2026-12-10"),
        "cause": blk("구체적 침입 경로 미공개. 한 주 관계자는 AI를 활용한 공격이라고 AP에 언급", BC_TEXAS, "2026-12-10"),
        "impact": blk("최소 17개 주 실업 시스템 공격, 7개 주 시스템 오프라인 — 청구인 계정 탈취·연락처·계좌 정보 변경. "
                      "피해 인원 미공개", BC_TEXAS, "2026-12-10"),
        "remediation": blk("영향 시스템 격리·오프라인, 핵심 수당 지급 유지, 미 노동부 형사 수사, 주정부 보안 조치",
                           BC_TEXAS, "2026-12-10"),
        "occurred_date": "2026-12-04",
        "occurred_precision": "day",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-10",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": BC_TEXAS,
        "incident_status_checked_on": TODAY,
        "evidence_level": "press_unconfirmed",
        "evidence_note": "주정부 기관 발표와 워싱턴포스트·AP 보도를 인용한 BleepingComputer 보도만 열람해 언론 보도 단계로 구분했습니다.",
        "regulatory_status": "조사",
        "regulatory_status_source_url": BC_TEXAS,
        "penalties": [],
        "stages": [
            stage("occurred", "공격 시작·계정 탈취", "2026-12-04",
                  "금요일부터 여러 주 실업 시스템 공격, 청구인 계정 탈취 신고", BC_TEXAS),
            stage("responded", "시스템 오프라인·수사 착수", "2026-12-09",
                  "텍사스 TWC 사고 대응 확인, 미 노동부 형사 수사, 7개 주 시스템 오프라인", BC_TEXAS),
            stage("disclosed", "주정부 발표·보도", "2026-12-10",
                  "메릴랜드 주지사 등이 사이버 사고로 장애 원인 규정, 피해 범위 조사 중", BC_TEXAS),
        ],
        "sources": [
            src("BleepingComputer — Texas, Maryland confirm cyber incidents as unemployment sites go dark", BC_TEXAS, "2026-12-10", "언론"),
        ],
        "aliases": ["실업급여", "unemployment", "텍사스 노동위원회", "TWC", "메릴랜드 노동부"],
        "source_note": "BleepingComputer 보도(2026-12-10 03:01)를 열람했습니다. TWC 성명과 주지사 발언, 워싱턴포스트·AP 보도를 인용한 기사입니다.",
    },
]


def enrich_nestle(incidents):
    for inc in incidents:
        if inc["incident_id"] != "nestle-2026":
            continue
        inc["summary"] = (
            inc["summary"].rstrip()
            + " 이후 네슬레는 2026년 12월 10일 공격자가 시스템에 침입해 임직원·소비자·사업 협력사 정보에 접근했다고 공식 "
              "확인했습니다. 회사는 외부 보안 전문가와 사고를 억제하고 조사 중이며, 영향이 확인된 개인에게 직접 통지하겠다고 "
              "밝혔습니다. 공격자 지목, 피해 인원, 최초 침입 경로는 아직 공개하지 않았습니다."
        )
        inc["impact"]["label"] = ("회사 확인 — 임직원·소비자·협력사 정보 접근·유출. 엠페라도르는 51GB·36만 파일과 8천만 달러 요구, "
                                  "더 카발은 987,400건 엔트라 ID 레코드 유출을 주장. 피해 인원·공격자 미공개")
        inc["incident_status"] = "대응 중"
        inc["incident_status_checked_on"] = TODAY
        inc.setdefault("stages", []).append({
            "key": "confirmed",
            "label": "회사, 정보 유출 공식 확인",
            "date": "2026-12-10",
            "date_label": "2026-12-10",
            "detail": "임직원·소비자·협력사 정보 접근 확인, 영향 대상 직접 통지 예고",
            "source_url": BC_NESTLE,
        })
        inc.setdefault("sources", []).append(src(
            "BleepingComputer — Nestlé confirms cyberattack impacting customer, partner data",
            BC_NESTLE, "2026-12-10", "언론"))
        inc["source_note"] = (inc.get("source_note") or "").rstrip() + \
            " 2026-12-10에는 회사의 유출 확인을 보도한 BleepingComputer 기사를 추가로 열람했습니다."
        return True
    return False


def enrich_hashicorp(incidents):
    for inc in incidents:
        if inc["incident_id"] != "hashicorp-github-2026":
            continue
        inc["summary"] = (
            inc["summary"].rstrip()
            + " 이어 2026년 12월 9일 HashiCorp는 보안 공지 갱신을 통해 HCP Terraform 클라우드 환경에 공격자가 무단 접근한 "
              "사실을 확인하고 서비스를 일시 중단했다고 밝혔습니다. 접근 시점, 고객 데이터 접근 여부, 영향 고객 수는 아직 "
              "공개하지 않았고, 셀프 호스팅·온프레미스 제품은 영향이 없다고 설명했습니다. 회사는 두 사고의 연관성과 유출된 "
              "자격증명이 클라우드 환경 접근에 쓰였는지는 확인하지 못했다고 밝혔습니다."
        )
        inc["impact"]["label"] = (
            inc["impact"]["label"].rstrip()
            + " / 2026-12-09 HCP Terraform 클라우드 환경 무단 접근 확인·서비스 일시 중단(고객 데이터 접근 여부 미공개)"
        )
        inc["incident_status"] = "대응 중"
        inc["incident_status_checked_on"] = TODAY
        inc.setdefault("stages", []).append({
            "key": "second-incident",
            "label": "HCP Terraform 클라우드 환경 무단 접근·서비스 중단",
            "date": "2026-12-09",
            "date_label": "2026-12-09",
            "detail": "HashiCorp 보안 공지 갱신으로 클라우드 환경 무단 접근 확인, HCP Terraform 서비스 일시 중단",
            "source_url": BC_HCP,
        })
        inc.setdefault("sources", []).append(src(
            "BleepingComputer — HashiCorp confirms Terraform cloud breach, suspends services",
            BC_HCP, "2026-12-09", "언론"))
        inc["source_note"] = (inc.get("source_note") or "").rstrip() + \
            " 2026-12-11에는 HCP Terraform 클라우드 환경 침해를 보도한 BleepingComputer 기사를 추가로 열람했습니다."
        return True
    return False


def enrich_payco(incidents):
    for inc in incidents:
        if inc["incident_id"] != "nhn-payco-2026":
            continue
        inc.setdefault("stages", []).append({
            "key": "litigation",
            "label": "손해배상 공동소송 참여자 모집",
            "date": "2026-12-09",
            "date_label": "2026-12-09",
            "detail": "법무법인 엘케이파트너스, 1인당 30만 원 청구로 공동소송 참여 신청 접수 시작",
            "source_url": DS_PAYCO,
        })
        inc.setdefault("sources", []).append(src(
            "데일리시큐 — NHN페이코 570만 명 개인정보 유출 사건…손해배상 공동소송 진행",
            DS_PAYCO, "2026-12-10", "언론"))
        inc["incident_status_checked_on"] = TODAY
        inc["source_note"] = (inc.get("source_note") or "").rstrip() + \
            " 2026-12-11에는 손해배상 공동소송 모집을 보도한 데일리시큐 기사를 추가로 열람했습니다."
        return True
    return False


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

    updated = [enrich_nestle(incidents), enrich_hashicorp(incidents), enrich_payco(incidents)]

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
        "수록 %d건은 2026-12-11까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지·거래소 공시·의회 서한)과 "
        "교차 확인한 언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))
    print("기존 항목 보강(네슬레·HashiCorp·페이코):", updated)


if __name__ == "__main__":
    main()
