#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""2026-12-06 보안사고 아카이브 확충.

incident_crawler.py 가 2026-12-06 에 새로 잡은 공식 공시·보도 중 incidents_data.json 에 없던
사건을 원문(데일리시큐·BleepingComputer·GL.iNet 공식 사고 페이지)을 직접 열람해 확인한 사실만 넣는다.

- 웅진씽크빅: 데일리시큐 단독 보도(2026-12-05)만 확인 → 언론 보도 단계
- Mixpanel: BleepingComputer 보도(2026-12-05)만 확인(회사 trust 페이지 500 응답) → 언론 보도 단계
- GL.iNet: 회사 공식 사고 타임라인 페이지(2026-12-04 갱신) 직접 열람 → 공식 근거
바른손카드(보안뉴스 12-03)·더존비즈온(보안뉴스 12-04)은 이미 수록된 사건의 후속·교차 보도라 새 항목을 만들지 않았다.
"""
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(BASE, "incidents_data.json")

WOONGJIN = "https://www.dailysecu.com/news/articleView.html?idxno=209981"
MIXPANEL = ("https://www.bleepingcomputer.com/news/security/"
            "mixpanel-discloses-new-security-breach-impacting-customers/")
GLINET_OFFICIAL = ("https://www.gl-inet.com/en-us/blogs/blog/"
                   "goodcloud-security-incident-timeline-and-update-2026-12-04")
GLINET_BC = ("https://www.bleepingcomputer.com/news/security/"
             "glinet-admits-using-reverse-shells-on-routers-during-breach-response/")


def block(label, url, date):
    return {"label": label, "source_url": url, "source_date": date}


NEW = [
    {
        "incident_id": "woongjin-thinkbig-2026",
        "org": "웅진씽크빅",
        "org_en": "Woongjin ThinkBig Co., Ltd.",
        "region": "domestic",
        "country": "KR",
        "industry": "교육·에듀테크(학습지)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사가 홈페이지에 게시한 사과문·공지를 인용한 데일리시큐 보도(2026-12-05)로 확인한 건입니다.",
        "vector_type": "web",
        "headline": "DKT수학 진단평가 API로 응시 이력 조회 — 보호자·자녀 개인정보 유출",
        "summary": "학습지·에듀테크 기업 웅진씽크빅의 'DKT수학 진단평가' 응시 이력과 회원 개인정보가 외부 공격으로 유출됐습니다. 회사는 2026년 12월 4일 홈페이지에 사과문을 올리고, 유출 정보에 보호자 이름과 자녀의 이름·생년월일, 자녀가 어느 학년·학기에 평가를 치렀는지 알 수 있는 기록이 포함됐다고 밝혔습니다. 외부인은 12월 3일 오전 4시 1분부터 오전 11시 3분까지 응용프로그램 인터페이스(API)를 통해 진단평가 응시 이력을 조회했고, 회사는 같은 날 오후 4시 45분에 이를 확인했습니다. 공지된 유출 항목은 보호자·자녀 인적 사항과 회원코드, 진단평가 기록의 진단자 이름·응시 학년·학기이며, 평가 점수와 문항별 답안은 유출 항목에 기재되지 않았습니다. 회사는 이메일·휴대전화번호·주민등록번호·결제정보는 이번 유출에 포함되지 않았다고 설명했습니다. 피해 아동과 보호자가 몇 명인지는 공개하지 않았습니다.",
        "vector": block("응용프로그램 인터페이스(API)를 통한 진단평가 응시 이력 조회 — 2026-12-03 04:01~11:03", WOONGJIN, "2026-12-05"),
        "cause": block("API 접근 권한 검증 미흡으로 추정되나 침입 경로·취약점은 회사가 공개하지 않음", WOONGJIN, "2026-12-05"),
        "impact": block("보호자 이름, 자녀 이름·생년월일, 회원코드, 진단자 이름, 응시 학년·학기 유출. 이메일·휴대전화번호·주민등록번호·결제정보는 미포함이라고 회사 설명. 피해 인원 미공개", WOONGJIN, "2026-12-05"),
        "remediation": block("공격자 접속 차단, 취약점 점검·보완, 개인정보보호위원회·한국인터넷진흥원(KISA) 신고, 유출 확인 고객 문자 통지, 홈페이지 '개인정보 유출 여부 조회하기' 제공, 개인정보 언급 연락·인증번호 요구 주의 안내", WOONGJIN, "2026-12-05"),
        "occurred_date": "2026-12-03",
        "occurred_precision": "day",
        "discovered_date": "2026-12-03",
        "discovered_precision": "day",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": WOONGJIN,
        "incident_status_checked_on": "2026-12-06",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 홈페이지 사과문을 인용한 데일리시큐 단독 보도로 확인했으나 회사 공지 원문은 직접 열람하지 못해 언론 보도 단계로 구분했습니다.",
        "source_note": "데일리시큐 보도(2026-12-05 17:03)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": WOONGJIN,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "API로 응시 이력 조회", "date": "2026-12-03", "date_label": "2026-12-03 04:01~11:03",
             "detail": "외부인이 API를 통해 DKT수학 진단평가 응시 이력을 조회(약 7시간)", "source_url": WOONGJIN},
            {"key": "discovered", "label": "이상 접근 확인·차단", "date": "2026-12-03", "date_label": "2026-12-03 16:45",
             "detail": "회사가 같은 날 오후 4시 45분 경 확인, 접속 차단·취약점 점검", "source_url": WOONGJIN},
            {"key": "disclosed", "label": "사과문 게시·기관 신고", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "홈페이지 사과문으로 유출 항목 공개, 개인정보보호위원회·KISA 신고, 고객 문자 통지", "source_url": WOONGJIN},
        ],
        "sources": [
            {"label": "데일리시큐 — [단독] 웅진씽크빅 해킹, 보호자·자녀 개인정보 유출…자녀 이름·생년월일에 수학 진단평가 응시 이력까지",
             "url": WOONGJIN, "date": "2026-12-05", "kind": "언론"},
        ],
        "aliases": ["웅진씽크빅", "Woongjin ThinkBig", "DKT수학", "DKT"],
    },
    {
        "incident_id": "mixpanel-2026",
        "org": "믹스패널(Mixpanel)",
        "org_en": "Mixpanel, Inc.",
        "region": "overseas",
        "country": "US",
        "industry": "데이터 분석(프로덕트 애널리틱스)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 보안 업데이트를 인용한 BleepingComputer 보도(2026-12-05)로 확인한 건이며, 회사 trust 페이지는 응답 오류(HTTP 500)로 직접 열람하지 못했습니다.",
        "vector_type": "web",
        "headline": "서드파티 오픈소스 소프트웨어 취약점으로 시스템 무단 접근 — 일부 고객 영향",
        "summary": "프로덕트 애널리틱스 플랫폼 믹스패널(Mixpanel)이 2026년 12월 4일(금) 보안 업데이트를 통해 새 침해 사고를 공개했습니다. 회사는 사고가 그 주 초에 시작돼 일부 고객에게 영향을 줬으며, 외부 보안 전문가의 조사를 거쳐 웹 애플리케이션에 쓰는 서드파티 오픈소스 소프트웨어의 취약점이 원인이었다고 밝혔습니다. 대응으로 취약점을 패치하고 공격자 접근을 차단했으며, 예방 조치로 모든 사용자 세션을 종료하고 내부 자격증명을 교체했습니다. 또 export·query API의 프로젝트 API 시크릿 인증을 비활성화해 서비스 계정만 인증할 수 있게 했고, OAuth로 연결된 서드파티 애플리케이션의 접근 권한도 회수했으며, 노출된 데이터에 접근할 수 없도록 캐시를 삭제했습니다. 회사는 영향받은 고객에게 직접 통지하고 자격증명·결제를 요구하는 피싱 메일에 주의하라고 당부했습니다. 어떤 소프트웨어 취약점이 악용됐는지, 영향 고객 수와 유출된 데이터는 공개하지 않았고 BleepingComputer의 질의에도 답하지 않았습니다. 믹스패널은 2025년 11월 SMS 피싱 공격으로 OpenAI·코인트래커 등 고객사에 영향을 준 유출 사고를 겪은 바 있습니다.",
        "vector": block("웹 애플리케이션이 쓰는 서드파티 오픈소스 소프트웨어 취약점을 통한 시스템 무단 접근", MIXPANEL, "2026-12-05"),
        "cause": block("서드파티 오픈소스 소프트웨어 취약점(제품·CVE 미공개), 침입 시점·경로 상세 미공개", MIXPANEL, "2026-12-05"),
        "impact": block("일부 고객 계정 영향. 영향 고객 수와 유출 데이터 종류는 회사가 공개하지 않음", MIXPANEL, "2026-12-05"),
        "remediation": block("취약점 패치, 공격자 접근 차단, 전 사용자 세션 종료, 내부 자격증명 교체, export·query API 프로젝트 시크릿 인증 비활성화(서비스 계정만 허용), OAuth 연동 서드파티 앱 접근 회수, 캐시 삭제, 영향 고객 통지·피싱 주의 안내", MIXPANEL, "2026-12-05"),
        "occurred_date": None,
        "occurred_precision": "unknown",
        "discovered_date": None,
        "discovered_precision": "unknown",
        "disclosed_date": "2026-12-04",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": MIXPANEL,
        "incident_status_checked_on": "2026-12-06",
        "evidence_level": "press_unconfirmed",
        "evidence_note": "회사 보안 업데이트를 인용한 BleepingComputer 보도로 확인했으나 회사 trust 페이지(trust.mixpanel.com)가 HTTP 500으로 열리지 않아 언론 보도 단계로 구분했습니다.",
        "source_note": "BleepingComputer 보도(2026-12-05 15:33)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": MIXPANEL,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "서드파티 취약점 악용 무단 접근", "date": None, "date_label": "2026년 12월 첫 주(정확한 날짜 미공개)",
             "detail": "회사는 사고가 '그 주 초'에 시작됐다고만 밝힘", "source_url": MIXPANEL},
            {"key": "disclosed", "label": "보안 업데이트 공개", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "패치·접근 차단·세션 종료·자격증명 교체 등 조치와 함께 보안 업데이트 게시", "source_url": MIXPANEL},
        ],
        "sources": [
            {"label": "BleepingComputer — Mixpanel discloses new security breach impacting customers",
             "url": MIXPANEL, "date": "2026-12-05", "kind": "언론"},
        ],
        "aliases": ["믹스패널", "Mixpanel", "Mixpanel Inc."],
    },
    {
        "incident_id": "glinet-goodcloud-2026",
        "org": "GL.iNet",
        "org_en": "GL.iNet (GL Intelligence Inc.)",
        "region": "overseas",
        "country": "US",
        "industry": "네트워크 장비(라우터·KVM)",
        "incident_category": "breach",
        "case_number": None,
        "case_number_note": "사건번호는 확인되지 않았습니다. 회사 공식 사고 타임라인 페이지(2026-12-04 갱신)와 BleepingComputer 보도(2026-12-05)로 확인한 건입니다.",
        "vector_type": "system",
        "headline": "GoodCloud 권한 설정 오류 악용해 라우터·KVM에 무단 명령 — 일부 기기 악성코드 감염",
        "summary": "네트워크 장비 제조사 GL.iNet의 원격 관리 서비스 'GoodCloud'가 2026년 11월 침해돼 일부 라우터와 원격 KVM에 무단 명령이 전달되고 악성코드가 발견됐습니다. 회사 공식 타임라인에 따르면 로그 재검토에서 11월 19일 01:32(UTC) 무단 활동이 확인됐고, 11월 20일 03:08 모니터링이 여러 기기의 비정상 GoodCloud 연결을 탐지했습니다. 03:55에는 KVM 원격 터미널 서비스와 AstroWarp/SD-WAN에 쓰이는 라우터 관리 구성요소 등 무단 명령이 기기에 도달하는 경로를 확인했고, 05:44 GoodCloud 메시징 서비스의 권한 설정 오류를 바로잡아 클라우드 측 공격 경로를 차단했습니다. 회사는 같은 날 18:06 초기 보안 공지를 내고 사용자 통지, KVM 7종·라우터 18종 보안 펌웨어 배포(11월 22~24일), 12월 1일 라우터 10종 추가 펌웨어 배포를 진행했습니다. 12월 4일에는 조사 과정에서 11월 20일 19:13~11월 21일 12:57(UTC) 사이 170.39.226.219로 향한 역셸(reverse shell) 연결이 공격자가 아닌 회사 자체의 조사·복구 활동이었다고 밝히고 사과했습니다. 보안 연구기관 RemoteToHome Consulting은 회사가 공격자와 같은 AstroWarp/SD-WAN 명령 주입 취약점을 대응 과정에서 사용했고 그 연결이 암호화되지 않았다고 주장했으나, 제3자가 실제로 가로챘다는 증거는 없다고 밝혔습니다. 회사는 미 법집행기관과 CISA에 알리고 외부 법률·보안업체와 포렌식 조사를 진행 중이며, 감염 기기 수와 KVM에 연결된 컴퓨터의 접근 여부는 아직 확정하지 못했습니다.",
        "vector": block("GoodCloud 메시징 서비스 권한 설정 오류 및 KVM 원격 터미널·AstroWarp/SD-WAN 관리 구성요소를 통한 무단 명령 전달", GLINET_OFFICIAL, "2026-12-04"),
        "cause": block("GoodCloud 메시징 서비스의 권한 설정 오류(2026-11-20 05:44 수정). 일부 KVM 모델은 클라우드 계정 연결 전에도 클라우드 서비스가 기본 활성화", GLINET_OFFICIAL, "2026-12-04"),
        "impact": block("일부 라우터·KVM에 악성코드 감염 및 무단 명령 수신. 감염 기기 수·KVM 연결 PC 접근 여부는 조사 중. RemoteToHome 조사에서는 점검 라우터 183대 중 152대에서 의심 활동, 24대에서 루트 권한 역셸 확인", GLINET_BC, "2026-12-05"),
        "remediation": block("GoodCloud 권한 설정 수정·클라우드 공격 경로 차단, 사용자 통지·보안 공지, KVM 7종·라우터 18종(11-22~24) 및 라우터 10종(12-01) 보안 펌웨어 배포, 관리자 비밀번호·VPN/SSH 키 교체 권고, 감염 의심 기기 설정 유지 없는 펌웨어 재설치 권고, 미 법집행기관·CISA 통보, 외부 법률·보안업체·포렌식 조사 착수", GLINET_OFFICIAL, "2026-12-04"),
        "occurred_date": "2026-11-19",
        "occurred_precision": "day",
        "discovered_date": "2026-11-20",
        "discovered_precision": "day",
        "disclosed_date": "2026-11-20",
        "disclosed_precision": "day",
        "decision_date": None,
        "decision_precision": "unknown",
        "incident_status": "대응 중",
        "incident_status_source_url": GLINET_OFFICIAL,
        "incident_status_checked_on": "2026-12-06",
        "evidence_level": "official",
        "evidence_note": "회사 공식 사고 타임라인·업데이트 페이지(2026-12-04 갱신)를 직접 열람해 날짜·조치를 확인했고, 역셸 주체와 연구기관 주장은 BleepingComputer 보도로 교차 확인했습니다.",
        "source_note": "GL.iNet 공식 페이지(2026-12-04)와 BleepingComputer 보도(2026-12-05 10:05)를 열람했습니다.",
        "regulatory_status": "미확인",
        "regulatory_status_source_url": GLINET_OFFICIAL,
        "penalties": [],
        "stages": [
            {"key": "occurred", "label": "GoodCloud 통해 무단 명령", "date": "2026-11-19", "date_label": "2026-11-19 01:32 UTC",
             "detail": "로그 재검토에서 무단 활동 최초 시각 확인", "source_url": GLINET_OFFICIAL},
            {"key": "discovered", "label": "비정상 연결 탐지·경로 차단", "date": "2026-11-20", "date_label": "2026-11-20 03:08~05:44 UTC",
             "detail": "모니터링이 비정상 GoodCloud 연결 탐지, 권한 설정 오류 수정으로 클라우드 공격 경로 차단", "source_url": GLINET_OFFICIAL},
            {"key": "disclosed", "label": "초기 보안 공지·사용자 통지", "date": "2026-11-20", "date_label": "2026-11-20 18:06 UTC",
             "detail": "초기 보안 공지 발행, 11-21 사용자 통지, 11-22~24·12-01 보안 펌웨어 배포", "source_url": GLINET_OFFICIAL},
            {"key": "disclosed", "label": "역셸 주체 확인·추가 업데이트", "date": "2026-12-04", "date_label": "2026-12-04",
             "detail": "170.39.226.219로 향한 역셸이 자사 조사·복구 활동이었음을 확인·사과, 외부 포렌식 조사 착수", "source_url": GLINET_OFFICIAL},
        ],
        "sources": [
            {"label": "GL.iNet — GoodCloud Security Incident: Timeline and Update (2026-12-04)", "url": GLINET_OFFICIAL, "date": "2026-12-04", "kind": "공식"},
            {"label": "BleepingComputer — GL.iNet admits using reverse shells on routers during breach response", "url": GLINET_BC, "date": "2026-12-05", "kind": "언론"},
        ],
        "aliases": ["GL.iNet", "지엘아이넷", "GL Intelligence", "GoodCloud"],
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
    data["meta"]["curated_checked_on"] = "2026-12-06"
    data["meta"]["curated_note"] = (
        "수록 %d건은 2026-12-06까지 기관 원문(보도자료·처분 고지서·8-K·감독기관 결정문·기업 공지)과 교차 확인한 "
        "언론 보도를 직접 열람해 확인했습니다. 원문에서 확인되지 않은 날짜·금액은 비워 두고 '미확인'으로 표시하며, "
        "공식 확인 전인 보도 단계 사건은 근거 수준 '언론 보도 · 공식 확인 전'으로 구분합니다. 규제·이전 위반 사례 %d건은 "
        "유출·침해 없이 법령상 의무 위반으로 처분된 건으로, 침해사고 집계와 나누어 표시합니다. 2026년에 조사가 시작돼 "
        "아직 처분 전인 사건은 규제 상태 '조사' 또는 '미확인'으로 두고 처분 금액을 비웠습니다." % (total, reg))

    with open(PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print("추가 %d건 · 총 %d건 (침해 %d / 규제 %d, 국내 %d / 해외 %d)" % (added, total, breach, reg, dom, ovs))


if __name__ == "__main__":
    main()
