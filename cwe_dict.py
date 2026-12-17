# -*- coding: utf-8 -*-
"""
cwe_dict.py — MITRE CWE 공식 사전 로컬 캐시

CVE 카드에는 CWE 식별자(CWE-79 등)만 있어 의미를 알기 어렵다.
MITRE 가 공개하는 공식 사전(cwec_latest.xml.zip)을 7~30일 주기로 한 번만 받아
`_work/cwe_dict.json` 에 캐시하고, 카드의 CWE 표기에 영문 공식명·요약 설명을 붙인다.
자주 나오는 CWE 는 짧은 한국어 이름도 함께 붙인다(공식 영문명은 언제나 그대로 보존).

  · 출처: https://cwe.mitre.org/data/xml/cwec_latest.xml.zip (MITRE, 로그인 불필요)
  · 갱신 주기 CACHE_MAX_AGE_DAYS(14일) — 사전은 분기마다 한 번 바뀌므로 매일 받지 않는다.
  · 받지 못하면(네트워크·차단) 직전 캐시를 그대로 쓴다. 캐시도 없으면 빈 사전으로
    넘어가 카드에는 지금처럼 CWE ID 만 남는다(빌드를 멈추지 않는다).

실행: python3 cwe_dict.py            # 캐시 갱신(필요할 때만) 후 통계 출력
      python3 cwe_dict.py --force    # 캐시를 새로 받는다
"""
import io
import os
import re
import json
import zipfile
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone, timedelta

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CACHE_DIR = os.path.join(BASE_DIR, "_work")
CACHE_FILE = os.path.join(CACHE_DIR, "cwe_dict.json")
CWE_ZIP_URL = "https://cwe.mitre.org/data/xml/cwec_latest.xml.zip"
UA = "InfosecArchive-CVE/1.0 (+https://github.com/bling9513-ship-it/project-1)"
CACHE_MAX_AGE_DAYS = 14
DESC_CHARS = 170          # 카드에 싣는 요약 설명 길이(한 줄 정도)
MAX_ZIP_BYTES = 24 * 1024 * 1024
KST = timezone(timedelta(hours=9))

# 자주 보이는 CWE 의 짧은 한국어 이름. 공식 영문명(name)은 사전에서 그대로 가져온다.
# (없는 CWE 는 영문 공식명만 보여 준다 — 추측으로 이름을 만들지 않는다.)
KO_NAMES = {
    "CWE-20": "부적절한 입력 검증",
    "CWE-22": "경로 순회",
    "CWE-23": "상대 경로 순회",
    "CWE-59": "링크 팔로우",
    "CWE-74": "특수 요소 주입",
    "CWE-77": "명령어 주입",
    "CWE-78": "OS 명령어 주입",
    "CWE-79": "크로스 사이트 스크립팅(XSS)",
    "CWE-89": "SQL 삽입",
    "CWE-90": "LDAP 삽입",
    "CWE-94": "코드 삽입",
    "CWE-95": "동적 코드 실행",
    "CWE-116": "부적절한 인코딩·이스케이프",
    "CWE-117": "로그 삽입",
    "CWE-119": "메모리 버퍼 경계 오류",
    "CWE-120": "버퍼 크기 미검사 복사",
    "CWE-121": "스택 버퍼 오버플로",
    "CWE-122": "힙 버퍼 오버플로",
    "CWE-125": "범위 밖 읽기",
    "CWE-190": "정수 오버플로",
    "CWE-200": "민감 정보 노출",
    "CWE-209": "오류 메시지 정보 노출",
    "CWE-269": "권한 관리 미흡",
    "CWE-276": "잘못된 기본 권한",
    "CWE-284": "부적절한 접근 제어",
    "CWE-287": "부적절한 인증",
    "CWE-288": "대체 경로 인증 우회",
    "CWE-290": "스푸핑으로 인한 인증 우회",
    "CWE-295": "인증서 검증 미흡",
    "CWE-306": "인증 없는 중요 기능",
    "CWE-311": "민감 데이터 암호화 누락",
    "CWE-319": "평문 전송",
    "CWE-326": "불충분한 암호 강도",
    "CWE-327": "취약한 암호 알고리즘",
    "CWE-328": "취약한 해시",
    "CWE-330": "불충분한 난수",
    "CWE-345": "데이터 진위 검증 미흡",
    "CWE-352": "CSRF(사이트 간 요청 위조)",
    "CWE-362": "경쟁 조건",
    "CWE-367": "검사-사용 시간 차이(TOCTOU)",
    "CWE-400": "자원 고갈",
    "CWE-401": "메모리 해제 누락",
    "CWE-404": "자원 정리 미흡",
    "CWE-416": "해제 후 사용(UAF)",
    "CWE-434": "위험한 파일 업로드",
    "CWE-444": "HTTP 요청 밀수",
    "CWE-476": "널 포인터 역참조",
    "CWE-502": "신뢰할 수 없는 데이터 역직렬화",
    "CWE-521": "취약한 비밀번호 정책",
    "CWE-532": "로그에 민감 정보 기록",
    "CWE-601": "열린 리다이렉션",
    "CWE-611": "XML 외부 엔티티(XXE)",
    "CWE-639": "권한 없는 객체 참조(IDOR)",
    "CWE-668": "자원 노출",
    "CWE-674": "비제어 재귀",
    "CWE-693": "보호 메커니즘 실패",
    "CWE-732": "잘못된 권한 설정",
    "CWE-770": "자원 무제한 할당",
    "CWE-787": "범위 밖 쓰기",
    "CWE-798": "하드코딩된 자격 증명",
    "CWE-824": "초기화되지 않은 포인터 접근",
    "CWE-835": "종료되지 않는 반복",
    "CWE-843": "타입 혼동",
    "CWE-862": "인가 누락",
    "CWE-863": "잘못된 인가",
    "CWE-908": "초기화되지 않은 자원 사용",
    "CWE-918": "서버 측 요청 위조(SSRF)",
    "CWE-1021": "클릭재킹",
    "CWE-1104": "유지보수되지 않는 서드파티 구성요소",
    "CWE-1188": "안전하지 않은 기본 설정",
    "CWE-1284": "수량·범위 검증 미흡",
    "CWE-1321": "프로토타입 오염",
    "CWE-1333": "정규식 DoS(ReDoS)",
    "CWE-1395": "취약한 서드파티 의존성",
}

_CWE_ID_RE = re.compile(r"^CWE-\d{1,5}$")


def now_str():
    return datetime.now(KST).strftime("%Y-%m-%d %H:%M:%S KST")


def _clean(text, limit=None):
    s = re.sub(r"\s+", " ", "" if text is None else str(text)).strip()
    if limit and len(s) > limit:
        s = s[:limit].rstrip() + "…"
    return s


def parse_catalog(raw):
    """cwec XML(또는 그 zip)에서 {CWE-ID: {name, ko, desc, abstraction}} 를 뽑는다.

    raw 는 zip 바이트 또는 XML 바이트/문자열. 형식이 깨졌으면 빈 사전을 돌려준다.
    """
    data = raw if isinstance(raw, (bytes, bytearray)) else str(raw).encode("utf-8", "ignore")
    if data[:2] == b"PK":  # zip 이면 안의 XML 하나를 꺼낸다
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as zf:
                names = [n for n in zf.namelist() if n.lower().endswith(".xml")]
                if not names:
                    return {}, {}
                data = zf.read(names[0])
        except (zipfile.BadZipFile, OSError):
            return {}, {}
    try:
        root = ET.fromstring(data)
    except ET.ParseError:
        return {}, {}
    meta = {"version": root.get("Version") or "", "date": root.get("Date") or ""}
    out = {}
    for el in root.iter():
        tag = el.tag.rsplit("}", 1)[-1]
        if tag != "Weakness":
            continue
        num = (el.get("ID") or "").strip()
        if not num.isdigit():
            continue
        cid = "CWE-" + num
        name = _clean(el.get("Name"))
        desc = ""
        for child in el:
            if child.tag.rsplit("}", 1)[-1] == "Description":
                desc = _clean(" ".join(child.itertext()), DESC_CHARS)
                break
        out[cid] = {
            "name": name,
            "ko": KO_NAMES.get(cid, ""),
            "desc": desc,
            "abstraction": _clean(el.get("Abstraction")),
        }
    return out, meta


def read_cache():
    try:
        with open(CACHE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, ValueError):
        return None
    if not isinstance(data, dict) or not isinstance(data.get("items"), dict):
        return None
    return data


def cache_fresh(data, max_age_days=CACHE_MAX_AGE_DAYS):
    if not data or not data.get("fetched_at"):
        return False
    try:
        stamp = datetime.strptime(data["fetched_at"], "%Y-%m-%d %H:%M:%S KST").replace(tzinfo=KST)
    except ValueError:
        return False
    return (datetime.now(KST) - stamp) < timedelta(days=max_age_days)


def download_catalog(timeout=90):
    req = urllib.request.Request(CWE_ZIP_URL, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read(MAX_ZIP_BYTES + 1)
    if len(raw) > MAX_ZIP_BYTES:
        raise ValueError("cwe zip too large")
    return parse_catalog(raw)


def save_cache(items, meta):
    os.makedirs(CACHE_DIR, exist_ok=True)
    payload = {
        "source": CWE_ZIP_URL,
        "version": meta.get("version") or "",
        "date": meta.get("date") or "",
        "fetched_at": now_str(),
        "count": len(items),
        "items": items,
    }
    tmp = CACHE_FILE + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    os.replace(tmp, CACHE_FILE)
    return payload


def load(force=False, max_age_days=CACHE_MAX_AGE_DAYS, allow_fetch=True):
    """CWE 사전 {CWE-ID: {name, ko, desc, abstraction}} 을 돌려준다(캐시 우선).

    allow_fetch=False 면 캐시만 읽는다(테스트·오프라인 빌드).
    """
    cached = read_cache()
    if cached and not force and cache_fresh(cached, max_age_days):
        return cached["items"]
    if allow_fetch:
        try:
            items, meta = download_catalog()
            if items:
                save_cache(items, meta)
                print(f"  [CWE] 공식 사전 갱신 — CWE {len(items)}개 (버전 {meta.get('version') or '?'} · {meta.get('date') or '?'})")
                return items
            print("  [CWE] 공식 사전 파싱 결과가 비었습니다 — 직전 캐시 사용")
        except Exception as e:  # noqa: BLE001  (네트워크·차단·형식 변경)
            print(f"  [CWE] 공식 사전 내려받기 실패: {type(e).__name__}")
    if cached:
        return cached["items"]
    return {}


def lookup(cwe_id, items=None):
    """CWE 하나의 표시 정보 — 사전에 없으면 이름 없는 항목을 돌려준다(추측 금지)."""
    cid = (cwe_id or "").strip().upper()
    if not _CWE_ID_RE.match(cid):
        return None
    entry = (items or {}).get(cid) or {}
    return {
        "id": cid,
        "name": entry.get("name") or "",
        "ko": entry.get("ko") or KO_NAMES.get(cid, ""),
        "desc": entry.get("desc") or "",
    }


def meta_for(cwe_ids, items=None):
    """카드에 실을 CWE 표시 정보 묶음 — 실제로 쓰인 ID 만 담는다(파일 크기 절약)."""
    out = {}
    for cid in cwe_ids or []:
        info = lookup(cid, items)
        if not info:
            continue
        if not (info["name"] or info["ko"] or info["desc"]):
            continue
        out[info["id"]] = {"name": info["name"], "ko": info["ko"], "desc": info["desc"]}
    return out


if __name__ == "__main__":
    import sys
    items = load(force="--force" in sys.argv[1:])
    print(f"CWE 사전 {len(items)}개 · 한국어 이름 {sum(1 for v in items.values() if v.get('ko'))}개")
    for cid in ("CWE-79", "CWE-89", "CWE-918", "CWE-1333"):
        info = lookup(cid, items)
        print(f"  {cid}: {info['ko'] or '-'} | {info['name']} | {info['desc'][:80]}")
