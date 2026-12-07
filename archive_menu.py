# -*- coding: utf-8 -*-
"""공통 셸(ui_shell)을 쓰지 않는 독립 페이지에 '전체 메뉴' 진입점을 붙인다.

대상: 취약점 레이더(vuln-radar.html) · 사기방패(shield.html).
두 페이지는 자체 상단바·색 체계(토스 스타일)를 그대로 두고, 우측 상단의
'← Infosec Archive' 옆에 '전체 메뉴' 버튼만 더한다. 버튼을 누르면 아카이브의
전체 메뉴(34페이지) 시트가 열려 다른 페이지로 바로 갈 수 있다.

- 메뉴 목록은 ui_shell.PAGES·GROUPS 가 단일 출처다(그룹 순서·이름·페이지 수 동일).
- CSP(script-src 'self')를 그대로 지키려고 인라인 스크립트 대신
  assets/archive-menu.js 파일로 동작한다(스타일은 assets/archive-menu.css).
- 주입 지점은 페이지 안의 주석 마커 세 곳이다.
    <!-- am-head:start --> ... <!-- am-head:end -->      (head: 스타일시트 링크)
    <!-- am-trigger:start --> ... <!-- am-trigger:end --> (상단바: 버튼)
    <!-- am-menu:start --> ... <!-- am-menu:end -->       (body 끝: 딤·시트·스크립트)
  마커 사이 내용만 매번 새로 채우므로 몇 번을 돌려도 결과가 같다(멱등).
"""
import re
from pathlib import Path

import ui_shell

ROOT = Path(__file__).resolve().parent
ASSET_DIR = ROOT / "assets"
CSS_PATH = ASSET_DIR / "archive-menu.css"
JS_PATH = ASSET_DIR / "archive-menu.js"
CSS_HREF = "assets/archive-menu.css"
JS_HREF = "assets/archive-menu.js"

_GRID_ICON = (
    '<svg class="am-trigger__icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<rect x="4" y="4" width="6.5" height="6.5" rx="1.6"></rect>'
    '<rect x="13.5" y="4" width="6.5" height="6.5" rx="1.6"></rect>'
    '<rect x="4" y="13.5" width="6.5" height="6.5" rx="1.6"></rect>'
    '<rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1.6"></rect></svg>'
)

_CLOSE_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg>'
)

# variant: 'pill' = 아이콘 + '전체 메뉴' 글자, 'icon' = 390px 폭에서도 겹치지 않는 아이콘 버튼
TRIGGERS = {
    "pill": (
        '<button type="button" class="am-trigger am-trigger--pill" id="amTrigger" '
        'data-am-open="amSheet" aria-haspopup="dialog" aria-controls="amSheet" '
        'aria-expanded="false">' + _GRID_ICON + '<span class="am-trigger__label">전체 메뉴</span></button>'
    ),
    "icon": (
        '<button type="button" class="am-trigger am-trigger--icon" id="amTrigger" '
        'data-am-open="amSheet" aria-haspopup="dialog" aria-controls="amSheet" '
        'aria-expanded="false" aria-label="전체 메뉴" title="전체 메뉴">' + _GRID_ICON + '</button>'
    ),
}


def _sheet_link(current, key):
    cls = "am-link"
    cur = ""
    if current == key:
        cls += " is-current"
        cur = ' aria-current="page"'
    return (
        '<a class="{cls}" href="{file}"{cur}><span class="am-link__label">{label}</span>'
        '<span class="am-link__file">{file}</span></a>'.format(
            cls=cls, file=ui_shell.PAGE_FILE[key], cur=cur, label=ui_shell.PAGE_LABEL[key]
        )
    )


def sheet_html(current):
    """전체 메뉴 시트(딤 + 시트 + 열기/닫기 스크립트) 마크업."""
    parts = [
        '<div class="am-backdrop" id="amBackdrop" hidden></div>',
        '<section class="am-sheet" id="amSheet" role="dialog" aria-modal="true" '
        'aria-labelledby="amTitle" hidden>',
        '<div class="am-sheet__head"><h2 class="am-sheet__title" id="amTitle">전체 메뉴</h2>',
        '<button type="button" class="am-sheet__close" id="amClose" aria-label="전체 메뉴 닫기">'
        + _CLOSE_ICON + '</button></div>',
        '<div class="am-sheet__body">',
    ]
    for title, items in ui_shell.GROUPS:
        parts.append('<p class="am-group">{title}</p>'.format(title=title))
        if ui_shell._has_subgroups(items):
            for item in items:
                if isinstance(item, str):
                    parts.append('<div class="am-links">' + _sheet_link(current, item) + '</div>')
                    continue
                sub_title, sub_keys = item
                parts.append('<p class="am-sub">{title}</p>'.format(title=sub_title))
                parts.append(
                    '<div class="am-links">'
                    + "".join(_sheet_link(current, key) for key in sub_keys)
                    + "</div>"
                )
            continue
        parts.append(
            '<div class="am-links">'
            + "".join(_sheet_link(current, key) for key in items)
            + "</div>"
        )
    parts.append('</div><p class="am-foot">Infosec Archive · 34페이지</p></section>')
    parts.append('<script src="' + JS_HREF + '" defer></script>')
    return "".join(parts)


def head_html():
    return '<link rel="stylesheet" href="' + CSS_HREF + '">'


_CSS = """/* Infosec Archive 전체 메뉴(독립 페이지 공용) — 토스 스타일: 흰 바탕·슬레이트 글자·단일 블루 */
.am-trigger {
  display: inline-flex; align-items: center; justify-content: center; gap: 5px;
  height: 32px; padding: 0 11px; flex: none;
  border-radius: 999px; border: 1px solid #e5e8eb; background: #f7f8fa; color: #4e5968;
  font: inherit; font-size: 12px; font-weight: 700; letter-spacing: -0.01em; cursor: pointer;
  transition: background-color 140ms ease, color 140ms ease, transform 140ms ease;
}
.am-trigger:hover { background: #eef1f4; color: #191f28; }
.am-trigger:active { transform: scale(0.97); }
.am-trigger:focus-visible { outline: 2px solid #3182f6; outline-offset: 2px; }
.am-trigger__icon { width: 14px; height: 14px; flex: none; }
.am-trigger--icon { width: 32px; height: 32px; padding: 0; }
.am-trigger--icon .am-trigger__icon { width: 17px; height: 17px; }

.am-backdrop {
  position: fixed; inset: 0; z-index: 1200;
  background: rgba(15, 23, 42, 0.44); opacity: 0;
  transition: opacity 200ms cubic-bezier(0.2, 0.8, 0.2, 1);
}
.am-backdrop.is-open { opacity: 1; }

.am-sheet {
  position: fixed; left: 50%; bottom: 0; z-index: 1201;
  width: min(560px, 100%); max-height: 84vh; overflow-y: auto;
  -webkit-overflow-scrolling: touch;
  padding: 6px 18px calc(20px + env(safe-area-inset-bottom));
  background: #fff; color: #191f28;
  border-radius: 20px 20px 0 0;
  box-shadow: 0 -18px 40px -22px rgba(15, 23, 42, 0.4);
  transform: translate(-50%, 100%);
  transition: transform 240ms cubic-bezier(0.2, 0.8, 0.2, 1);
  font-family: inherit; letter-spacing: -0.01em;
}
.am-sheet.is-open { transform: translate(-50%, 0); }

.am-sheet__head {
  position: sticky; top: 0; z-index: 1; display: flex; align-items: center;
  justify-content: space-between; gap: 10px; padding: 12px 0 10px; background: #fff;
}
.am-sheet__title { margin: 0; font-size: 17px; font-weight: 700; letter-spacing: -0.03em; color: #191f28; }
.am-sheet__close {
  display: inline-flex; align-items: center; justify-content: center;
  width: 34px; height: 34px; border-radius: 10px; border: 1px solid #e5e8eb;
  background: #f7f8fa; color: #4e5968; cursor: pointer;
  transition: background-color 140ms ease, transform 140ms ease;
}
.am-sheet__close svg { width: 17px; height: 17px; }
.am-sheet__close:active { transform: scale(0.94); }
.am-sheet__close:focus-visible { outline: 2px solid #3182f6; outline-offset: 2px; }
.am-sheet__body { padding-bottom: 4px; }

.am-group {
  margin: 14px 0 7px; font-size: 11.5px; font-weight: 700; letter-spacing: 0.01em; color: #8b95a1;
}
.am-sub { margin: 9px 0 5px; font-size: 10.5px; font-weight: 700; color: #8b95a1; }
.am-links { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 7px; }
.am-link {
  display: flex; flex-direction: column; gap: 2px; min-width: 0;
  padding: 10px 12px; border: 1px solid #e5e8eb; border-radius: 12px;
  background: #f9fafb; color: #191f28; text-decoration: none;
  transition: transform 140ms ease, border-color 140ms ease, background-color 140ms ease;
}
.am-link:hover { border-color: #d7dce1; background: #fff; }
.am-link:active { transform: scale(0.98); }
.am-link:focus-visible { outline: 2px solid #3182f6; outline-offset: 2px; }
.am-link.is-current { border-color: #3182f6; background: #e8f3ff; }
.am-link__label { font-size: 13.5px; font-weight: 600; letter-spacing: -0.02em; }
.am-link__file { font-size: 10.5px; font-weight: 500; color: #8b95a1; }
.am-foot { margin: 16px 0 0; font-size: 11px; color: #8b95a1; }

@media (min-width: 769px) {
  .am-sheet {
    top: 50%; bottom: auto; max-height: 82vh; border-radius: 20px;
    transform: translate(-50%, -46%);
  }
  .am-sheet.is-open { transform: translate(-50%, -50%); }
  .am-links { grid-template-columns: repeat(3, minmax(0, 1fr)); }
}

@media (max-width: 400px) {
  .am-sheet { padding-left: 14px; padding-right: 14px; }
  .am-links { gap: 6px; }
  .am-link { padding: 9px 10px; }
  .am-link__label { font-size: 12.5px; }
}

/* 360px 이하에서는 상단바가 넘치지 않도록 '전체 메뉴' 글자를 아이콘으로 접는다. */
@media (max-width: 380px) {
  .am-trigger--pill { width: 32px; height: 32px; padding: 0; }
  .am-trigger--pill .am-trigger__label { display: none; }
  .am-trigger--pill .am-trigger__icon { width: 16px; height: 16px; }
}

@media (prefers-reduced-motion: reduce) {
  .am-trigger, .am-sheet, .am-backdrop, .am-link, .am-sheet__close { transition: none !important; }
}
"""

_JS = """(function () {
  'use strict';
  var sheet = document.getElementById('amSheet');
  var backdrop = document.getElementById('amBackdrop');
  var trigger = document.getElementById('amTrigger');
  var closeBtn = document.getElementById('amClose');
  if (!sheet || !backdrop || !trigger) return;

  var lastFocus = null;
  var hideTimer = null;
  var isOpen = false;

  function items() {
    return Array.prototype.slice.call(sheet.querySelectorAll('a[href], button:not([disabled])'));
  }

  function open() {
    if (hideTimer) { window.clearTimeout(hideTimer); hideTimer = null; }
    lastFocus = document.activeElement;
    isOpen = true;
    sheet.hidden = false;
    backdrop.hidden = false;
    document.body.classList.add('am-open');
    trigger.setAttribute('aria-expanded', 'true');
    window.requestAnimationFrame(function () {
      window.requestAnimationFrame(function () {
        if (!isOpen) return;
        sheet.classList.add('is-open');
        backdrop.classList.add('is-open');
      });
    });
    if (closeBtn) closeBtn.focus();
  }

  function close() {
    if (!isOpen) return;
    isOpen = false;
    sheet.classList.remove('is-open');
    backdrop.classList.remove('is-open');
    document.body.classList.remove('am-open');
    trigger.setAttribute('aria-expanded', 'false');
    hideTimer = window.setTimeout(function () {
      sheet.hidden = true;
      backdrop.hidden = true;
      hideTimer = null;
    }, 240);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
    else trigger.focus();
  }

  trigger.addEventListener('click', function () {
    if (isOpen) close(); else open();
  });
  if (closeBtn) closeBtn.addEventListener('click', close);
  backdrop.addEventListener('click', close);

  document.addEventListener('keydown', function (event) {
    if (!isOpen) return;
    if (event.key === 'Escape') { event.preventDefault(); close(); return; }
    if (event.key !== 'Tab') return;
    var list = items();
    if (!list.length) return;
    var first = list[0];
    var last = list[list.length - 1];
    if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
    else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
  });

  // 메뉴에서 다른 페이지로 이동할 때 스크롤 잠금 표시가 남지 않게 한다.
  window.addEventListener('pagehide', function () {
    document.body.classList.remove('am-open');
  });
})();
"""

_LOCK_CSS = """

/* 시트가 열린 동안 배경 스크롤 잠금 */
body.am-open { overflow: hidden !important; }
"""


def write_assets():
    """공용 CSS·JS 파일을 저장소에 쓴다(내용이 같으면 다시 쓰지 않는다)."""
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    for path, body in ((CSS_PATH, _CSS + _LOCK_CSS), (JS_PATH, _JS)):
        if not path.exists() or path.read_text(encoding="utf-8") != body:
            path.write_text(body, encoding="utf-8")
    return CSS_PATH, JS_PATH


def _fill(html, marker, body):
    pattern = re.compile(
        r"(<!-- %s:start -->)(.*?)(<!-- %s:end -->)" % (marker, marker), re.S
    )
    if not pattern.search(html):
        raise ValueError("마커를 찾지 못했습니다: " + marker)
    return pattern.sub(lambda m: m.group(1) + body + m.group(3), html, count=1)


def inject(html, current, trigger="pill"):
    """마커 사이에 head 링크·전체 메뉴 버튼·시트를 채운다."""
    html = _fill(html, "am-head", head_html())
    html = _fill(html, "am-trigger", TRIGGERS[trigger])
    html = _fill(html, "am-menu", sheet_html(current))
    return html


TARGETS = (
    ("vuln-radar.html", "vulnradar", "pill"),
    ("shield.html", "shield", "icon"),
)


def build():
    write_assets()
    changed = []
    for filename, current, trigger in TARGETS:
        path = ROOT / filename
        before = path.read_text(encoding="utf-8")
        after = inject(before, current, trigger)
        if after != before:
            path.write_text(after, encoding="utf-8")
            changed.append(filename)
    return changed


if __name__ == "__main__":
    print("updated:", ", ".join(build()) or "없음(이미 최신)")
