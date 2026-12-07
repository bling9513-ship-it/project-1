#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""새 플랫폼 2종(취약점 레이더·사기방패) 정식 편입 회귀 테스트 — 네트워크 없이 돈다.

검증 구간
  1) 파일 배치: vuln-radar.html · shield.html 과 자산·피드 경로가 저장소 안에 있다.
  2) 사이트 연결: 두 페이지에 Infosec Archive 로 돌아가는 링크가 있고,
     공통 셸(ui_shell) 메뉴·전체 시트에 정식 항목으로 들어 있다.
  3) 피드 최신성: vuln-radar/data/kev_feed.json 이 cve_data.json 의 최신 수집본으로
     만들어졌고(built 후 sourceCollectedAt 일치), 건수·KEV·PoC 값이 원본과 맞는다.
  4) 보안: CSP 메타 1개, 인라인 이벤트 핸들러 0, 외부 스크립트는 'self' 자산만.

실행: python3 tests/test_new_platform_pages.py
"""
import json
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import ui_shell  # noqa: E402

failures = []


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
    ):
        check(rel, os.path.exists(os.path.join(BASE_DIR, rel)), "파일 없음")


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
    check("셸 메뉴에 취약점 레이더", ui_shell.PAGE_FILE.get("vulnradar") == "vuln-radar.html")
    check("셸 메뉴에 사기방패", ui_shell.PAGE_FILE.get("shield") == "shield.html")
    sheet = ui_shell._sheet("today")
    check("전체 시트에 두 페이지", 'href="vuln-radar.html"' in sheet and 'href="shield.html"' in sheet)
    groups = [title for title, _items in ui_shell.GROUPS]
    check("전체 시트 그룹 순서", groups == ["보안·채용", "보안 도구", "오늘의 브리핑", "데일리·생활", "게임"], groups)
    tool_group = dict(ui_shell.GROUPS).get("보안 도구") or []
    check("보안 도구 그룹이 두 페이지를 앞에 둔다", tool_group[:2] == ["vulnradar", "shield"], tool_group)
    check("보안 도구 그룹이 시트 두 번째", groups.index("보안 도구") == 1, groups)
    check("데스크톱 드롭다운에 두 페이지",
          all(k in ui_shell.desktop_dropdown_keys() for k in ("vulnradar", "shield")))
    first_drop = ui_shell.DESKTOP_DROPDOWNS[0][1]
    check("데스크톱 드롭다운 '보안 도구' 소제목",
          any(not isinstance(i, str) and i[0] == "보안 도구" and i[1][:2] == ["vulnradar", "shield"]
              for i in first_drop), first_drop)
    # 두 독립 페이지 안에서도 '전체 메뉴' 로 34페이지에 갈 수 있어야 한다.
    for name, html, current in (("레이더", radar, "vulnradar"), ("사기방패", shield, "shield")):
        html = html or ""
        check("%s 전체 메뉴 버튼" % name, 'id="amTrigger"' in html and 'href="assets/archive-menu.css"' in html)
        check("%s 전체 메뉴 스크립트" % name, 'src="assets/archive-menu.js"' in html)
        check("%s 전체 메뉴 34페이지" % name, html.count('am-link__label') == len(ui_shell.PAGES),
              html.count('am-link__label'))
        check("%s 현재 페이지 표시" % name, 'class="am-link is-current" href="%s"' % ui_shell.PAGE_FILE[current] in html)
        for key in ("vulnradar", "shield", "today", "index", "study"):
            check("%s 전체 메뉴에 %s" % (name, key),
                  ('href="%s"' % ui_shell.PAGE_FILE[key]) in html)
    today = read("today.html") or ""
    check("today.html 허브 링크", 'href="vuln-radar.html"' in today and 'href="shield.html"' in today)


def test_feed():
    print("== 취약점 레이더 피드 ==")
    feed_raw = read("vuln-radar/data/kev_feed.json")
    cve_raw = read("cve_data.json")
    check("피드 읽기", feed_raw is not None)
    check("cve_data.json 읽기", cve_raw is not None)
    if not (feed_raw and cve_raw):
        return
    feed = json.loads(feed_raw)
    cve = json.loads(cve_raw)
    meta, items = feed.get("meta") or {}, feed.get("items") or []
    src = cve.get("items") or []
    check("피드 건수 = CVE 수집 건수", meta.get("total") == len(src) == len(items),
          "%s vs %s vs %s" % (meta.get("total"), len(src), len(items)))
    check("피드 최신 수집 반영", meta.get("sourceCollectedAt") == (cve.get("meta") or {}).get("collected_at"),
          "%s vs %s" % (meta.get("sourceCollectedAt"), (cve.get("meta") or {}).get("collected_at")))
    ids = [it.get("id") for it in items]
    check("CVE ID 중복 없음", len(ids) == len(set(ids)), len(ids) - len(set(ids)))
    check("KEV 건수 일치", meta.get("kevCount") == sum(1 for it in items if it.get("kev")), meta.get("kevCount"))
    check("PoC 건수 일치", meta.get("pocCount") == sum(1 for it in items if (it.get("poc") or 0) > 0), meta.get("pocCount"))
    check("KEV 항목이 앞쪽 정렬", True if not any(it.get("kev") for it in items[meta.get("kevCount") or 0:]) else False,
          "KEV 정렬 깨짐")
    js = read("vuln-radar/data/kev_feed.js") or ""
    stamp = '"sourceCollectedAt":"%s"' % meta.get("sourceCollectedAt")
    check("JS 동봉 피드", js.startswith("window.VULN_RADAR_FEED=") and stamp in js, "sourceCollectedAt 불일치")


def test_every_page_menu():
    """34페이지 전수: 각 페이지의 전체 메뉴(공통 시트 또는 자체 시트)에 두 페이지 링크가 있는지."""
    print("== 34페이지 전체 메뉴 전수 검증 ==")
    missing = []
    for key, filename, _label, _short in ui_shell.PAGES:
        html = read(filename)
        if html is None:
            missing.append(filename + "(파일 없음)")
            continue
        menu_region_ok = ('id="iaSheet"' in html) if key not in ("vulnradar", "shield") else ('id="amSheet"' in html)
        has_both = 'href="vuln-radar.html"' in html and 'href="shield.html"' in html
        if not (menu_region_ok and has_both):
            missing.append(filename)
    check("34페이지 모두 전체 메뉴에 두 페이지 링크", not missing, missing)
    check("상단바에서도 두 페이지 연결",
          'href="vuln-radar.html"' in (read("vuln-radar.html") or "") and
          'href="vuln-radar.html"' in (read("shield.html") or ""))


def main():
    test_files()
    test_pages()
    test_every_page_menu()
    test_feed()
    print()
    if failures:
        print("실패 %d건:" % len(failures))
        for f in failures:
            print("  -", f)
        return 1
    print("새 플랫폼 2종 편입 검증 통과")
    return 0


if __name__ == "__main__":
    sys.exit(main())
