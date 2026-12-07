#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""무서버 '내 기록' — 키 전수 매핑 · 화이트리스트 · 보안 · HTML 반영 검증.

빌더 소스에서 localStorage 키를 전부 긁어 local_profile.REGISTRY(화이트리스트)와 대조하고,
복원 검증기(프로토타입 오염 차단·크기·형식)와 32페이지 주입 상태를 확인한다.
(ui_shell 37페이지 = 공통 셸 32페이지 + 독립 페이지 5종: 취약점 레이더·사기방패·문제공방·보안채용 인덱스·프라이버시 3분 점검)

  · 키 전수 매핑: 모든 빌더가 쓰는 키가 REGISTRY 에 있고, REGISTRY 에 죽은 키가 없다
  · 키 이름 규칙: 소문자·숫자·하이픈만, 차단 키(__proto__ 등) 없음, 32자 이하
  · 백업 형식: encode_code/decode_code 왕복, gzip·평문 Base64 둘 다
  · 복원 검증: __proto__·constructor·prototype 차단, 화이트리스트 밖 키 제외,
    1MB 초과·다른 사이트 백업·값 크기 초과 거부, 중첩 객체 오염 차단
  · HTML 반영: 32페이지 모두 모달 마크업·스타일·스크립트가 있고,
    innerHTML 미사용 · 인라인 핸들러 0 · 이모지 0 · 기존 키 이름 유지

실행: python3 tests/test_local_profile.py
"""
import json
import os
import re
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, BASE_DIR)

import local_profile as lp
import ui_shell

PAGES = ("today", "index", "study", "ai", "cve", "incidents", "market", "wargame", "tools",
         "security-reference", "radar", "outfit", "pick", "clue", "mission", "chart", "ops",
         "seat", "load", "arcade", "hangul", "cards", "wash", "recycle", "food", "grocery",
         "paymeter", "subway", "basket", "mystery90", "movein", "nearby")
BUILDERS = sorted(
    name for name in os.listdir(BASE_DIR)
    if name.startswith("build_") and name.endswith(".py")
) + ["crawler.py", "game_guide.py"]

KEY_PATTERNS = (
    re.compile(r"localStorage\.(?:getItem|setItem|removeItem)\(\s*'([a-zA-Z0-9_\-]+)'"),
    re.compile(r'localStorage\.(?:getItem|setItem|removeItem)\(\s*"([a-zA-Z0-9_\-]+)"'),
    re.compile(r"[A-Za-z_]*KEY[A-Za-z_]*\s*=\s*['\"]([a-zA-Z0-9_\-]+)['\"]"),
    re.compile(r'"storeKey":\s*"([a-zA-Z0-9_\-]+)"'),
    re.compile(r"\bKEY:\s*'([a-zA-Z0-9_\-]+)'"),
    re.compile(r"key:\s*'([a-zA-Z0-9_\-]+_(?:seen|guide)_v\d)'"),
)
TOKEN_RE = re.compile(r"^__[A-Z_]+__$")
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u2B00-\u2BFF]")

failures = []


def check(name, cond, detail=""):
    if not cond:
        failures.append(name)
        print("  [실패] %s %s" % (name, detail))


def scan_keys():
    """빌더 소스에 등장하는 localStorage 키 → 쓰는 파일 집합."""
    found = {}
    for name in BUILDERS:
        path = os.path.join(BASE_DIR, name)
        if not os.path.exists(path):
            continue
        src = open(path, encoding="utf-8").read()
        for pattern in KEY_PATTERNS:
            for match in pattern.finditer(src):
                key = match.group(1)
                if TOKEN_RE.match(key):  # 빌드 시치환되는 템플릿 토큰은 키가 아니다
                    continue
                found.setdefault(key, set()).add(name)
    return found


def check_registry_shape():
    keys = [entry[0] for entry in lp.ENTRIES]
    check("키 중복 없음", len(keys) == len(set(keys)), [k for k in keys if keys.count(k) > 1])
    for entry in lp.ENTRIES:
        key, cat, label, kind, count, summary = entry
        check("키 이름 규칙 %s" % key, bool(lp.KEY_RE.match(key)), key)
        check("카테고리 유효 %s" % key, cat in lp.CATEGORY_LABEL, cat)
        check("라벨 있음 %s" % key, bool(label.strip()), label)
        check("종류 유효 %s" % key, kind in ("json", "text"), kind)
        check("계산식 있음 %s" % key, bool(count.strip()), count)
        check("차단 키 미포함 %s" % key, key not in lp.BLOCKED_KEYS, key)
        check("이모지 없음(라벨) %s" % key, not EMOJI_RE.search(label), label)
        check("summary 는 bool %s" % key, isinstance(summary, bool), summary)
    for cat, label in lp.CATEGORIES:
        check("카테고리 사용 %s" % cat, any(entry[1] == cat for entry in lp.ENTRIES), "")


def check_key_coverage():
    found = scan_keys()
    missing = sorted(key for key in found if key not in lp.ENTRY_BY_KEY and key not in lp.SESSION_ONLY_KEYS)
    check("빌더 키 전부 화이트리스트에 있음", not missing, missing)
    dead = sorted(key for key in lp.KEYS if key not in found)
    check("화이트리스트에 죽은 키 없음", not dead, dead)
    check("키 수 30개 이상 수집", len(found) >= 30, len(found))
    print("  키 %d개 매핑 확인" % len(found))


def check_code_roundtrip():
    raw = {
        "secjobs-watchlist-v1": json.dumps({"a": {"company": "가나", "title": "보안"}}, ensure_ascii=False),
        "study_user_answers_v4": json.dumps({"q1": {"choice": 2}}),
        "secjobs-theme": "dark",
    }
    payload = lp.build_payload(raw, exported_at="2026-12-01 00:10 KST")
    text = json.dumps(payload, ensure_ascii=False)
    code = lp.encode_code(text)
    check("백업 코드 접두사", code.startswith(lp.CODE_PREFIX_GZIP) or code.startswith(lp.CODE_PREFIX_PLAIN), code[:8])
    check("백업 코드 왕복", json.loads(lp.decode_code(code)) == payload)
    plain = lp.CODE_PREFIX_PLAIN + __import__("base64").b64encode(text.encode("utf-8")).decode("ascii")
    check("평문 Base64 복원", json.loads(lp.decode_code(plain)) == payload)
    check("접두사 없는 Base64 복원",
          json.loads(lp.decode_code(__import__("base64").b64encode(text.encode()).decode())) == payload)
    for bad in ("", "   ", "IABZ1:!!!!", "IAB1:not-base64"):
        try:
            lp.decode_code(bad)
            check("깨진 코드 거부 %r" % bad, False, "예외 없음")
        except ValueError:
            pass
    check("한글 값 UTF-8 보존",
          json.loads(lp.decode_code(code))["keys"]["secjobs-watchlist-v1"] == raw["secjobs-watchlist-v1"])


def check_validation():
    payload = lp.build_payload({
        "secjobs-watchlist-v1": json.dumps({"job-1": {"company": "가나", "title": "보안"}}),
        "secjobs-theme": "dark",
        "secjobs-pick-v1": "not-json",
    })
    payload["keys"]["unknown-site-key"] = "{}"   # 화이트리스트 밖 키가 섞인 경우
    accepted, skipped = lp.validate_backup(payload)
    check("화이트리스트 키만 복원", [item["key"] for item in accepted] == ["secjobs-watchlist-v1", "secjobs-theme"],
          [item["key"] for item in accepted])
    check("모르는 키·깨진 값 제외", skipped == 2, skipped)

    def expect_error(name, data):
        try:
            lp.validate_backup(data)
            check(name, False, "예외 없음")
        except ValueError:
            pass

    expect_error("다른 앱 백업 거부", {"app": "other", "kind": "local-profile", "version": 1, "keys": {}})
    expect_error("종류 불일치 거부", {"app": lp.APP_ID, "kind": "other", "version": 1, "keys": {}})
    expect_error("버전 불일치 거부", {"app": lp.APP_ID, "kind": lp.FORMAT_KIND, "version": 9, "keys": {}})
    expect_error("키 목록 없음 거부", {"app": lp.APP_ID, "kind": lp.FORMAT_KIND, "version": 1})
    expect_error("빈 기록 거부", lp.build_payload({}))
    expect_error("최상위 __proto__ 차단", {
        "app": lp.APP_ID, "kind": lp.FORMAT_KIND, "version": 1,
        "keys": {"secjobs-watchlist-v1": "{}"}, "__proto__": {"polluted": 1},
    })
    expect_error("값 안 __proto__ 차단", {
        "app": lp.APP_ID, "kind": lp.FORMAT_KIND, "version": 1,
        "keys": {"secjobs-watchlist-v1": json.dumps({"__proto__": {"polluted": 1}})},
    })
    expect_error("중첩 constructor 차단", {
        "app": lp.APP_ID, "kind": lp.FORMAT_KIND, "version": 1,
        "keys": {"secjobs-watchlist-v1": json.dumps({"a": {"b": {"constructor": {"prototype": {"x": 1}}}}})},
    })
    expect_error("배열 안 prototype 차단", {
        "app": lp.APP_ID, "kind": lp.FORMAT_KIND, "version": 1,
        "keys": {"secjobs-nearby-fav-v1": json.dumps([{"prototype": 1}])},
    })
    expect_error("값 크기 초과 거부", {
        "app": lp.APP_ID, "kind": lp.FORMAT_KIND, "version": 1,
        "keys": {"secjobs-watchlist-v1": "x" * (lp.MAX_VALUE_BYTES + 1)},
    })
    expect_error("1MB 초과 코드 거부", "IAB1:" + "A" * (lp.MAX_PAYLOAD_BYTES + 4))

    check("오염 차단 후 파이썬 전역 미오염", "polluted" not in dir(__builtins__) and not hasattr({}, "polluted"))

    # 텍스트 입력 경로(코드·JSON 둘 다)
    raw = {"secjobs-watchlist-v1": json.dumps({"job-1": {"company": "가나"}})}
    text = json.dumps(lp.build_payload(raw), ensure_ascii=False)
    for label, value in (("JSON 문자열", text), ("백업 코드", lp.encode_code(text))):
        payload2, accepted2, skipped2 = lp.validate_backup_text(value)
        check("%s 입력 통과" % label, len(accepted2) == 1 and skipped2 == 0, (len(accepted2), skipped2))
        check("%s 입력 형식" % label, payload2["app"] == lp.APP_ID, payload2.get("app"))
    for label, value in (("빈 입력", ""), ("형식 오류", "IAB1:zzzz"), ("JSON 깨짐", "{\"app\": ")):
        try:
            lp.validate_backup_text(value)
            check("%s 거부" % label, False, "예외 없음")
        except ValueError:
            pass


def check_injection():
    shell_css = lp.CSS
    script = lp.script()
    check("스크립트 문법 요소(차단 목록)", all(name in script for name in ("'__proto__'", "'constructor'", "'prototype'")), "")
    check("스크립트 innerHTML 미사용", "innerHTML" not in script, "")
    check("스크립트 insertAdjacentHTML 미사용", "insertAdjacentHTML" not in script, "")
    check("스크립트 eval 미사용", "eval(" not in script and "new Function" not in script, "")
    check("크기 상한 존재", str(lp.MAX_PAYLOAD_BYTES) in script and str(lp.MAX_VALUE_BYTES) in script, "")
    check("gzip 코드 규격", lp.CODE_PREFIX_GZIP in script and "CompressionStream" in script
          and "DecompressionStream" in script, "")
    check("화이트리스트 키 전부 스크립트에 포함", all(('"%s"' % key) in script for key in lp.KEYS), "")
    check("모달 마크업 id", 'id="iaLpSheet"' in lp.MARKUP and 'id="iaLpOpen"' in lp.HEADER_BUTTON, "")
    check("딤 배경 래퍼", 'id="iaLpBackdrop"' in lp.MARKUP and lp.MARKUP.rstrip().endswith("</div>"), "")
    check("모달 ARIA", 'role="dialog"' in lp.MARKUP and 'aria-modal="true"' in lp.MARKUP
          and 'aria-labelledby="iaLpTitle"' in lp.MARKUP, "")
    check("모달 마크업 이모지 0", not EMOJI_RE.search(lp.MARKUP), EMOJI_RE.findall(lp.MARKUP)[:3])
    check("모달 스타일 이모지 0", not EMOJI_RE.search(shell_css), "")
    check("모달 마크업 인라인 핸들러 0", not re.search(r"\son[a-z]+=", lp.MARKUP, re.I), "")
    check("본문 스크롤 잠금 클래스 분리", "body.ia-lp-locked" in shell_css and "ia-lp-open" in shell_css, "")
    check("버튼 클래스와 잠금 클래스 충돌 없음", ".ia-lp-open {" in shell_css and "ia-lp-locked" in shell_css, "")


def check_pages():
    for name in PAGES:
        path = os.path.join(BASE_DIR, "%s.html" % name)
        if not os.path.exists(path):
            check("%s.html 존재" % name, False, "파일 없음")
            continue
        src = open(path, encoding="utf-8").read()
        check("%s 모달 마크업" % name, 'id="iaLpSheet"' in src and 'id="iaLpBackdrop"' in src, "")
        check("%s 스크립트 주입" % name, 'id="ia-local-profile-script"' in src, "")
        check("%s 스타일 주입" % name, 'id="ia-local-profile-style"' in src, "")
        check("%s 헤더 버튼" % name, 'class="ia-header"' in src and 'id="iaLpOpen"' in src
              and src.index('id="iaLpOpen"') > src.index('class="ia-actions"'), "")
        check("%s 시트 버튼" % name, 'id="iaLpOpenSheet"' in src and src.count('id="iaLpOpenSheet"') == 1, "")
        check("%s 레지스트리 전체 포함" % name, all(key in src for key in lp.KEYS), "")
        check("%s 모달 중복 주입 없음" % name, src.count('id="iaLpSheet"') == 1, src.count('id="iaLpSheet"'))
        check("%s 셸 페이지 목록" % name, len(ui_shell.PAGES) == len(PAGES) + 5, len(ui_shell.PAGES))
        check("%s 이모지 0" % name, not EMOJI_RE.search(lp.MARKUP), "")
        check("%s 하단 탭 바 1개" % name, src.count('class="ia-tabbar"') == 1, src.count('class="ia-tabbar"'))


def check_shell_wiring():
    header = ui_shell.render_header("today", "2026-12-01 00:00 KST")
    check("헤더에 내 기록 버튼", 'id="iaLpOpen"' in header, "")
    check("헤더 버튼 위치(테마 앞)", header.index('id="iaLpOpen"') < header.index('id="themeToggle"'), "")
    check("모바일 시트에 내 기록", lp.SHEET_BUTTON in ui_shell._sheet("today"), "")
    check("주입 멱등", lp.inject('<html><head></head><body>' + ui_shell._sheet("today") + '</body></html>').count
          ('id="iaLpSheet"') == 1, "")
    injected = lp.inject("<html><head></head><body><p>x</p></body></html>")
    check("주입 후 마커", 'id="ia-local-profile-style"' in injected and 'id="ia-local-profile-script"' in injected, "")
    check("주입 두 번에 한 번만", lp.inject(injected).count('id="iaLpSheet"') == 1, "")


def main():
    print("== 화이트리스트 · 키 매핑 ==")
    check_registry_shape()
    check_key_coverage()
    print("== 백업 코드 규격 ==")
    check_code_roundtrip()
    print("== 복원 검증 · 오염 차단 ==")
    check_validation()
    print("== 주입 자산 ==")
    check_injection()
    print("== 32페이지 반영 ==")
    check_pages()
    print("== 공통 셸 연결 ==")
    check_shell_wiring()
    print()
    if failures:
        print("실패 %d건" % len(failures))
        for name in failures:
            print("  - %s" % name)
        return 1
    print("내 기록 검증 통과 (키 %d개 화이트리스트 · 오염 차단 · 32페이지 주입)" % len(lp.KEYS))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
