#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""새 플랫폼 5종(취약점 레이더·사기방패·문제공방·보안채용 인덱스·프라이버시 3분 점검) 정식 편입 회귀 테스트.

네트워크 없이 돈다.

검증 구간
  1) 파일 배치: 각 페이지 HTML 과 자산·데이터 경로가 저장소 안에 있다(README·검증 스크립트 제외).
  2) 사이트 연결: 다섯 페이지 모두 Infosec Archive 로 돌아가는 링크와 '전체 메뉴' 진입점이 있고,
     공통 셸(ui_shell) 메뉴·전체 시트에 정식 항목으로 들어 있다(37페이지).
  3) 페이지 품질: CSP 메타 1개 · 인라인 스크립트 0 · 인라인 핸들러 0 · 이모지 0 · 스크립트는 자기 자산만.
  4) 보안채용 인덱스 데이터: job-insights/data/insights_data.json 이 archive.db(읽기 전용)의 현재 상태와
     건수·활성 수가 맞고, 원문 제목·회사명·URL 을 싣지 않는다.
  5) 오늘 허브(today.html): 새 도구 3개의 카드와 링크가 있다.

실행: python3 tests/test_new_platform_pages.py
"""
import json
import os
import re
import sqlite3
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import archive_menu  # noqa: E402
import ui_shell  # noqa: E402

failures = []

# 이번 편입에서 새로 들어온 3종 (기존 vulnradar·shield 와 함께 독립 페이지로 취급)
NEW_PAGES = (
    ("exam-bank.html", "exambank", "exam-bank"),
    ("job-insights.html", "jobinsights", "job-insights"),
    ("privacy-check.html", "privacycheck", "privacy-check"),
)
STANDALONE_KEYS = ("vulnradar", "shield", "exambank", "jobinsights", "privacycheck")
EMOJI_RE = re.compile("[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u2B00-\u2BFF]")


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


def read(rel):
    path = os.path.join(BASE_DIR, rel)
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return f.read()


def test_files():
    print("== 파일 배치 ==")
    for rel in (
        "vuln-radar.html",
        "vuln-radar/assets/styles.css",
        "vuln-radar/assets/app.js",
        "vuln-radar/assets/scanner.js",
        "vuln-radar/assets/samples.js",
        "vuln-radar/data/kev_feed.json",
        "vuln-radar/data/kev_feed.js",
        "shield.html",
        "shield/assets/styles.css",
        "shield/assets/app.js",
        "shield/assets/engine.js",
        "shield/assets/data.js",
        "shield/assets/fonts/PretendardVariable.woff2",
        "exam-bank.html",
        "exam-bank/assets/styles.css",
        "exam-bank/assets/app.js",
        "exam-bank/assets/engine.js",
        "exam-bank/assets/samples.js",
        "job-insights.html",
        "job-insights/assets/styles.css",
        "job-insights/assets/app.js",
        "job-insights/assets/fonts/PretendardVariable.woff2",
        "job-insights/data/insights_data.json",
        "job-insights/data/insights_data.js",
        "privacy-check.html",
        "privacy-check/assets/styles.css",
        "privacy-check/assets/app.js",
        "privacy-check/assets/data.js",
        "privacy-check/assets/fonts/PretendardVariable.woff2",
        "assets/archive-menu.css",
        "assets/archive-menu.js",
        "build_job_insights.py",
    ):
        check(rel, os.path.exists(os.path.join(BASE_DIR, rel)), "파일 없음")
    # 검증·설명 문서는 배포하지 않는다(루트 평면 구조에는 페이지만 둔다).
    for rel in ("exam-bank/README.md", "job-insights/README.md", "privacy-check/README.md",
                "exam-bank/tools/verify_ui.py", "job-insights/tools/verify_ui.py",
                "privacy-check/tests/verify.py"):
        check("%s 미배포" % rel, not os.path.exists(os.path.join(BASE_DIR, rel)), "검증 파일이 함께 들어감")


def test_pages():
    print("== 페이지 연결 ==")
    radar = read("vuln-radar.html")
    shield = read("shield.html")
    check("vuln-radar.html 읽기", radar is not None)
    check("shield.html 읽기", shield is not None)
    if radar:
        check("레이더 피드 스크립트", 'src="vuln-radar/data/kev_feed.js"' in radar)
        check("레이더 자산 경로", 'href="vuln-radar/assets/styles.css"' in radar)
        check("레이더 → Archive 링크", 'class="ia-back" href="index.html"' in radar)
        check("레이더 CSP 1개", radar.count("Content-Security-Policy") == 1, radar.count("Content-Security-Policy"))
        check("레이더 인라인 핸들러 0", " onclick=" not in radar and " onchange=" not in radar)
    if shield:
        check("사기방패 자산 경로", 'src="shield/assets/app.js"' in shield and 'href="shield/assets/styles.css"' in shield)
        check("사기방패 → Archive 링크", 'class="nav-archive" href="index.html"' in shield)
        check("사기방패 CSP 1개", shield.count("Content-Security-Policy") == 1, shield.count("Content-Security-Policy"))
        check("사기방패 인라인 핸들러 0", " onclick=" not in shield and " onchange=" not in shield)

    for filename, key, folder in NEW_PAGES:
        html = read(filename)
        check("%s 읽기" % filename, html is not None)
        if not html:
            continue
        print("  -- %s" % filename)
        check("  자산은 자기 폴더", 'href="%s/assets/styles.css"' % folder in html, "스타일 경로")
        check("  Archive 로 돌아가기", 'class="am-back" href="index.html"' in html, "am-back 없음")
        check("  전체 메뉴 버튼", 'id="amTrigger"' in html and 'id="amSheet"' in html)
        check("  전체 메뉴 스크립트", 'src="assets/archive-menu.js"' in html)
        check("  전체 메뉴 37페이지", html.count("am-link__label") == len(ui_shell.PAGES) == 37,
              html.count("am-link__label"))
        check("  현재 페이지 표시", 'class="am-link is-current" href="%s"' % ui_shell.PAGE_FILE[key] in html)
        check("  CSP 1개", html.count("Content-Security-Policy") == 1, html.count("Content-Security-Policy"))
        check("  script-src 'self'", "script-src 'self'" in html and "'unsafe-inline'" not in
              re.search(r'script-src[^;"]*', html).group(0))
        check("  인라인 스크립트 0", len(re.findall(r"<script(?![^>]*\bsrc=)[^>]*>", html)) == 0,
              re.findall(r"<script(?![^>]*\bsrc=)[^>]*>", html)[:2])
        check("  인라인 핸들러 0", not re.search(r"\son(click|load|change|input|submit|keydown)=", html, re.I),
              re.findall(r"\son\w+=", html)[:3])
        check("  이모지 0", not EMOJI_RE.search(html), EMOJI_RE.findall(html)[:3])
        ext = [s for s in re.findall(r'<script[^>]+src="([^"]+)"', html) if not s.startswith(folder + "/") and s != "assets/archive-menu.js"]
        check("  스크립트는 자기 자산만", not ext, ext)
        for other in STANDALONE_KEYS:
            check("  메뉴에 %s" % other, 'href="%s"' % ui_shell.PAGE_FILE[other] in html)

    check("셸 메뉴에 취약점 레이더", ui_shell.PAGE_FILE.get("vulnradar") == "vuln-radar.html")
    check("셸 메뉴에 사기방패", ui_shell.PAGE_FILE.get("shield") == "shield.html")
    check("셸 메뉴에 문제공방", ui_shell.PAGE_FILE.get("exambank") == "exam-bank.html")
    check("셸 메뉴에 보안채용 인덱스", ui_shell.PAGE_FILE.get("jobinsights") == "job-insights.html")
    check("셸 메뉴에 프라이버시 3분 점검", ui_shell.PAGE_FILE.get("privacycheck") == "privacy-check.html")
    check("셸 페이지 37개", len(ui_shell.PAGES) == 37, len(ui_shell.PAGES))
    sheet = ui_shell._sheet("today")
    for key in STANDALONE_KEYS:
        check("전체 시트에 %s" % key, 'href="%s"' % ui_shell.PAGE_FILE[key] in sheet)
    groups = [title for title, _items in ui_shell.GROUPS]
    check("전체 시트 그룹 순서", groups == ["보안·채용", "보안 도구", "오늘의 브리핑", "데일리·생활", "게임"], groups)
    tool_group = dict(ui_shell.GROUPS).get("보안 도구") or []
    check("보안 도구 그룹에 다섯 페이지", all(k in tool_group for k in STANDALONE_KEYS), tool_group)
    check("보안 도구 그룹이 두 기존 페이지를 앞에 둔다", tool_group[:2] == ["vulnradar", "shield"], tool_group)
    check("데스크톱 드롭다운에 다섯 페이지",
          all(k in ui_shell.desktop_dropdown_keys() for k in STANDALONE_KEYS))
    first_drop = ui_shell.DESKTOP_DROPDOWNS[0][1]
    check("데스크톱 드롭다운 '보안 도구' 소제목",
          any(not isinstance(i, str) and i[0] == "보안 도구" and i[1][:2] == ["vulnradar", "shield"]
              for i in first_drop), first_drop)
    tab_pages = []
    for _k, _label, _href, pages, _icon in ui_shell.MOBILE_TABS:
        tab_pages.extend(pages)
    check("모바일 탭이 다섯 페이지를 덮는다", all(k in tab_pages for k in STANDALONE_KEYS),
          [k for k in STANDALONE_KEYS if k not in tab_pages])
    check("archive_menu 대상 5개", len(archive_menu.TARGETS) == 5,
          [t[0] for t in archive_menu.TARGETS])
    check("새 3종은 사이트 바 배치",
          {t[0]: t[3] for t in archive_menu.TARGETS}.get("exam-bank.html") == "bar" and
          {t[0]: t[3] for t in archive_menu.TARGETS}.get("job-insights.html") == "bar" and
          {t[0]: t[3] for t in archive_menu.TARGETS}.get("privacy-check.html") == "bar")

    today = read("today.html") or ""
    for key in STANDALONE_KEYS:
        check("today.html %s 링크" % key, 'href="%s"' % ui_shell.PAGE_FILE[key] in today)


def test_insights_data():
    print("== 보안채용 인덱스 데이터 ==")
    raw = read("job-insights/data/insights_data.json")
    check("insights_data.json 읽기", raw is not None)
    if raw is None:
        return
    data = json.loads(raw)
    meta = data.get("meta") or {}
    postings = data.get("postings") or []
    check("메타 total = posting 수", meta.get("total") == len(postings), "%s vs %s" % (meta.get("total"), len(postings)))
    check("활성 수 = a=1 개수", meta.get("active") == sum(1 for p in postings if p.get("a") == 1))
    check("DB 표기가 상대 이름", meta.get("source_db") == "archive.db", meta.get("source_db"))
    check("원문 미포함(제목·회사·URL 필드 없음)",
          all(not {"title", "company", "url", "link"} & set(p) for p in postings[:50]))

    db_path = os.path.join(BASE_DIR, "archive.db")
    if not os.path.exists(db_path):
        check("archive.db 있음", False)
        return
    con = sqlite3.connect("file:%s?mode=ro" % db_path, uri=True)
    try:
        total = con.execute("SELECT COUNT(*) FROM jobs").fetchone()[0]
        active = con.execute("SELECT COUNT(*) FROM jobs WHERE UPPER(COALESCE(status,''))='ACTIVE'").fetchone()[0]
    finally:
        con.close()
    check("집계가 DB 현재 상태와 일치", meta.get("total") == total and meta.get("active") == active,
          "DB 전체 %s·활성 %s / 집계 %s·%s" % (total, active, meta.get("total"), meta.get("active")))
    check("차원 정의 9직무(8분류+일반)", len((data.get("dimensions") or {}).get("categories") or []) == 9,
          len((data.get("dimensions") or {}).get("categories") or []))
    check("플랫폼 11곳", len((data.get("dimensions") or {}).get("platforms") or []) == 11,
          len((data.get("dimensions") or {}).get("platforms") or []))
    js = read("job-insights/data/insights_data.js") or ""
    check("JS 동봉 데이터", js.startswith("/*") and "window.JOB_INSIGHTS = {" in js)
    check("JS·JSON 같은 total", ('"total":%s' % meta.get("total")) in js, meta.get("total"))


def test_build_wiring():
    print("== 매일 08:00 빌드 연결 ==")
    source = read("build_all_from_db.py") or ""
    check("build_job_insights 호출", "from build_job_insights import build as build_job_insights" in source)
    check("실패해도 빌드 계속(try/except)", re.search(
        r"try:\s*\n\s*job_insights = build_job_insights\(quiet=True\)\s*\n\s*except Exception", source) is not None)
    check("집계 실패 시 직전 유지 문구", "직전 집계 유지" in source)
    check("archive_menu 재주입이 빌드에 있음", "archive_menu.build()" in source)
    builder = read("build_job_insights.py") or ""
    check("빌더가 저장소 archive.db 를 읽는다", 'DEFAULT_DB = ROOT / "archive.db"' in builder)
    check("빌더가 job-insights/data 로 쓴다", 'DEFAULT_OUT = ROOT / "job-insights" / "data"' in builder)
    check("빌더는 읽기 전용 접속", "mode=ro" in builder)
    check("빌더는 임시 파일 → 교체", "os.replace(tmp, path)" in builder)


def test_every_page_menu():
    """37페이지 전수: 각 페이지의 전체 메뉴(공통 시트 또는 자체 시트)에 다섯 페이지 링크가 있는지."""
    print("== 37페이지 전체 메뉴 전수 검증 ==")
    missing = []
    for key, filename, _label, _short in ui_shell.PAGES:
        html = read(filename)
        if html is None:
            missing.append(filename + "(파일 없음)")
            continue
        menu_region_ok = ('id="amSheet"' in html) if key in STANDALONE_KEYS else ('id="iaSheet"' in html)
        has_all = all(('href="%s"' % ui_shell.PAGE_FILE[k]) in html for k in STANDALONE_KEYS)
        if not (menu_region_ok and has_all):
            missing.append(filename)
    check("37페이지 모두 전체 메뉴에 다섯 페이지 링크", not missing, missing)


def main():
    test_files()
    test_pages()
    test_insights_data()
    test_build_wiring()
    test_every_page_menu()
    print()
    if failures:
        print("실패 %d건:" % len(failures))
        for f in failures:
            print("  -", f)
        return 1
    print("새 플랫폼 5종 편입 검증 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
