# -*- coding: utf-8 -*-
"""무서버 '내 기록' — 현황 요약 · 백업/복원 · 선택 초기화 (공통 셸 주입용).

원칙
- 서버·쿠키·로그인 없이 브라우저 localStorage 안에서만 동작한다. 어떤 값도 밖으로 보내지 않는다.
- REGISTRY(화이트리스트)에 등록한 키만 읽고 쓴다. 기존 키 이름은 그대로 두어 이미 쌓인 기록이 유지된다.
- 복원 입력은 크기·형식·키·값 type 을 검증하고 __proto__ / constructor / prototype 을 차단한다.
- 화면은 textContent 와 createElement 로만 그린다(innerHTML 금지). 이모지·그라데이션 없이 기존 토스 스타일을 따른다.

이 모듈 하나가 세 곳에서 쓰인다.
1) ui_shell.apply() 가 CSS·모달 마크업·스크립트를 모든 페이지에 주입한다.
2) tests/test_local_profile.py 가 REGISTRY·validate_backup() 으로 화이트리스트와 오염 차단을 검증한다.
3) 백업 코드 형식(encode_code / decode_code)의 기준 구현이 된다(브라우저 JS 와 같은 규격).
"""
import base64
import gzip
import json
import re

APP_ID = "infosec-archive"
FORMAT_KIND = "local-profile"
FORMAT_VERSION = 1

# 복원 입력 상한: 백업 JSON 1MB, 값 하나 200KB.
MAX_PAYLOAD_BYTES = 1024 * 1024
MAX_VALUE_BYTES = 200 * 1024
MAX_DEPTH = 40

BLOCKED_KEYS = ("__proto__", "constructor", "prototype")
KEY_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{2,63}$")

CODE_PREFIX_GZIP = "IABZ1:"
CODE_PREFIX_PLAIN = "IAB1:"

# 카테고리 표시 순서 — (id, 라벨)
CATEGORIES = [
    ("jobs", "채용"),
    ("study", "학습"),
    ("games", "게임"),
    ("life", "생활"),
    ("settings", "설정·안내"),
]

# (키, 카테고리, 라벨, 종류, 항목 수 계산식(JS 본문), 요약 포함)
#   종류: "json"(JSON 문자열) · "text"(짧은 문자열/플래그)
#   계산식에서 쓰는 도우미: n(객체 키 수) · a(배열 길이) · b(값 있음) · c(객체에서 조건에 맞는 수) · rows(랭킹 행 수)
ENTRIES = [
    # 채용
    ("secjobs-watchlist-v1", "jobs", "관심 공고", "json", "n(v)", True),
    ("secjobs-saved-searches-v1", "jobs", "저장 검색", "json", "a(v)", True),

    # 학습
    ("study_user_answers_v4", "study", "푼 문항", "json", "n(v)", True),
    ("study_bookmarks_v1", "study", "북마크한 문항", "json", "n(v)", True),
    ("study_review_queue_v1", "study", "복습 대기", "json", "n(v && v.items)", True),
    ("study_view_mode_v1", "study", "풀이 보기 방식", "text", "b(v)", False),
    ("cve_saved_v1", "study", "저장한 CVE", "json", "n(v)", True),
    ("cve_read_v1", "study", "확인한 CVE", "json", "n(v)", True),
    ("ai_saved_v1", "study", "저장한 AI 소식", "json", "n(v)", True),
    ("ai_read_v1", "study", "읽은 AI 소식", "json", "n(v)", True),

    # 게임
    ("secjobs-wargame-v1", "games", "워게임 풀이",
     "json", "c(v, function (r) { return !!r && (r.attempts > 0 || r.solved); })", True),
    ("secjobs-clue-v1", "games", "3단서 추리",
     "json", "c(v, function (r) { return !!r && (r.attempts > 0 || r.solved || r.gaveUp); })", True),
    ("secjobs-mission-v1", "games", "퇴근길 미션", "json", "n(v && v.daily) + n(v && v.practice)", True),
    ("secjobs-chart-v1", "games", "차트 추리실",
     "json", "c(v && v.records, function (r) { return !!r && (r.clues > 0 || r.solved || r.gaveUp || r.pick >= 0); })", True),
    ("secjobs-subway-v1", "games", "지하철역 맞히기", "json", "n(v && v.history)", True),
    ("secjobs-mystery90-v1", "games", "90초 생활 추리", "json", "n(v && v.history)", True),
    ("seat_puzzle_stats_v1", "games", "막차 자리 배치", "json", "n(v && v.days)", True),
    ("ops_room_stats_v1", "games", "60초 관제실", "json", "n(v && v.days)", True),
    ("load_cart_stats_v1", "games", "한 번 더 싣기", "json", "n(v && v.days)", True),
    ("hangul_ladder_stats_v1", "games", "한글 한 칸",
     "json", "n(v && v.daily && v.daily.days) + n(v && v.practice && v.practice.puzzles)", True),
    ("arcade_ranking_v1", "games", "아케이드 랭킹", "json", "rows(v)", True),
    ("arcade_last_nick", "games", "아케이드 닉네임", "text", "b(v)", False),

    # 생활
    ("secjobs-pick-v1", "life", "뽑은 메뉴", "json", "a(v && v.fav) + a(v && v.recent)", True),
    ("secjobs-grocery-saved-v1", "life", "관심 품목", "json", "a(v)", True),
    ("secjobs-basket-v1", "life", "장바구니 리그", "json", "n(v && v.history)", True),
    ("secjobs-movein-v1", "life", "입주 점검", "json", "n(v && v.states)", True),
    ("secjobs-nearby-fav-v1", "life", "찜한 곳", "json", "a(v)", True),
    ("secjobs-paymeter-v1", "life", "급여·근무 설정", "json", "b(v)", True),
    ("daily_cards_saved_v1", "life", "저장한 카드", "json", "a(v)", True),
    ("daily_cards_done_v1", "life", "오늘 실천한 카드", "json", "a(v && v.ids)", True),
    ("secjobs-radar-v1", "life", "피싱 레이더 풀이", "json", "n(v && v.answers)", True),
    ("secjobs-radar-checks-v1", "life", "의심 신호 검사", "json", "a(v)", True),

    # 설정·안내 (백업·초기화에는 포함, 현황 합계에서는 제외)
    ("secjobs-theme", "settings", "화면 테마", "text", "b(v)", False),
    ("wargame_demo_seen_v1", "settings", "워게임 안내 확인", "text", "b(v)", False),
    ("clue_demo_seen_v1", "settings", "3단서 추리 안내 확인", "text", "b(v)", False),
    ("mission_demo_seen_v1", "settings", "퇴근길 미션 안내 확인", "text", "b(v)", False),
    ("chart_demo_seen_v1", "settings", "차트 추리실 안내 확인", "text", "b(v)", False),
    ("seat_demo_seen_v1", "settings", "막차 자리 배치 안내 확인", "text", "b(v)", False),
    ("ops_demo_seen_v1", "settings", "60초 관제실 안내 확인", "text", "b(v)", False),
    ("load_demo_seen_v1", "settings", "한 번 더 싣기 안내 확인", "text", "b(v)", False),
    ("mystery90_guide_seen_v1", "settings", "90초 추리 안내 확인", "text", "b(v)", False),
    ("hangul_guide_seen_v1", "settings", "한글 한 칸 안내 확인", "text", "b(v)", False),
    ("arcade_guide_seen_v1", "settings", "아케이드 안내 확인", "text", "b(v)", False),
]

KEYS = tuple(entry[0] for entry in ENTRIES)
ENTRY_BY_KEY = {entry[0]: entry for entry in ENTRIES}

# 세션 전용 키 — 브라우저 sessionStorage 에만 두고 '내 기록'(localStorage) 백업·복원·초기화 대상이 아니다.
# CPPG 잠금 해제 비밀번호는 비밀값이라 어떤 백업 코드에도 담지 않는다(탭을 닫으면 사라진다).
SESSION_ONLY_KEYS = ("study_cppg_pass_v1",)
CATEGORY_LABEL = dict(CATEGORIES)


# ---------------------------------------------------------------- 백업 형식
def build_payload(raw_by_key, exported_at=""):
    """{키: localStorage 원본 문자열} → 백업 payload(dict). 화이트리스트 밖 키는 담지 않는다."""
    keys = {key: raw for key, raw in raw_by_key.items() if key in ENTRY_BY_KEY and isinstance(raw, str)}
    return {
        "app": APP_ID,
        "kind": FORMAT_KIND,
        "version": FORMAT_VERSION,
        "exported_at": exported_at,
        "keys": keys,
    }


def encode_code(payload_text):
    """백업 JSON 문자열 → Base64 코드(gzip). 압축이 이득이 없으면 평문 Base64 로 떨어진다."""
    data = payload_text.encode("utf-8")
    packed = gzip.compress(data, mtime=0)
    if len(packed) < len(data):
        return CODE_PREFIX_GZIP + base64.b64encode(packed).decode("ascii")
    return CODE_PREFIX_PLAIN + base64.b64encode(data).decode("ascii")


def decode_code(code):
    """백업 코드 → JSON 문자열. 형식이 아니면 ValueError."""
    text = (code or "").strip()
    if not text:
        raise ValueError("복원할 내용이 비어 있습니다.")
    if len(text.encode("utf-8")) > MAX_PAYLOAD_BYTES:
        raise ValueError("복원 내용이 너무 큽니다(1MB 초과).")
    if text.startswith(CODE_PREFIX_GZIP):
        try:
            raw = gzip.decompress(base64.b64decode(text[len(CODE_PREFIX_GZIP):], validate=True))
        except Exception as exc:  # 잘린 코드·깨진 압축
            raise ValueError("백업 코드를 읽지 못했습니다.") from exc
    elif text.startswith(CODE_PREFIX_PLAIN):
        try:
            raw = base64.b64decode(text[len(CODE_PREFIX_PLAIN):], validate=True)
        except Exception as exc:
            raise ValueError("백업 코드를 읽지 못했습니다.") from exc
    else:
        try:
            raw = base64.b64decode(text, validate=True)
        except Exception as exc:
            raise ValueError("백업 코드를 읽지 못했습니다.") from exc
    if len(raw) > MAX_PAYLOAD_BYTES:
        raise ValueError("복원 내용이 너무 큽니다(1MB 초과).")
    return raw.decode("utf-8")


# ---------------------------------------------------------------- 검증
def find_blocked_key(value, path="", depth=0):
    """객체 어디에든 __proto__ / constructor / prototype 이 있으면 그 경로를 돌려준다."""
    if depth > MAX_DEPTH:
        return path + " (구조가 너무 깊습니다)"
    if isinstance(value, dict):
        for name in value.keys():
            if name in BLOCKED_KEYS:
                return (path + "." if path else "") + str(name)
            found = find_blocked_key(value[name], (path + "." if path else "") + str(name), depth + 1)
            if found:
                return found
    elif isinstance(value, list):
        for index, item in enumerate(value):
            found = find_blocked_key(item, "%s[%d]" % (path, index), depth + 1)
            if found:
                return found
    return ""


def sanitize_value(value, depth=0):
    """깊이 제한 안에서 안전한 새 객체로 다시 만든다(차단 키 제외)."""
    if depth > MAX_DEPTH:
        raise ValueError("구조가 너무 깊습니다.")
    if isinstance(value, list):
        return [sanitize_value(item, depth + 1) for item in value]
    if isinstance(value, dict):
        clean = {}
        for key, item in value.items():
            if key in BLOCKED_KEYS:
                continue
            clean[str(key)] = sanitize_value(item, depth + 1)
        return clean
    return value


def validate_backup(payload):
    """payload(dict) 를 검증한다 → (accepted 리스트, skipped 수).

    accepted: [{"key":..., "label":..., "kind":..., "raw":..., "count":...}]
    화이트리스트 밖 키·형식이 어긋난 값은 skipped 로 세고 버린다.
    안전하지 않은(차단) 키가 보이면 전체를 거부한다(ValueError).
    """
    if not isinstance(payload, dict):
        raise ValueError("백업 파일 형식이 아닙니다.")
    if payload.get("app") != APP_ID or payload.get("kind") != FORMAT_KIND:
        raise ValueError("이 사이트의 백업 파일이 아닙니다.")
    try:
        version = int(payload.get("version"))
    except (TypeError, ValueError):
        version = -1
    if version != FORMAT_VERSION:
        raise ValueError("지원하지 않는 백업 버전입니다.")
    keys = payload.get("keys")
    if not isinstance(keys, dict):
        raise ValueError("백업에 기록 목록이 없습니다.")
    blocked = find_blocked_key(payload)
    if blocked:
        raise ValueError("안전하지 않은 키가 포함되어 복원할 수 없습니다: " + blocked)

    accepted = []
    skipped = 0
    for key, raw in keys.items():
        entry = ENTRY_BY_KEY.get(key)
        if entry is None or not isinstance(raw, str) or len(raw.encode("utf-8")) > MAX_VALUE_BYTES:
            skipped += 1
            continue
        if entry[3] == "json":
            try:
                parsed = json.loads(raw)
            except ValueError:
                skipped += 1
                continue
            blocked = find_blocked_key(parsed, key)
            if blocked:
                raise ValueError("안전하지 않은 키가 포함되어 복원할 수 없습니다: " + blocked)
        accepted.append({"key": key, "label": entry[2], "kind": entry[3], "raw": raw})
    if not accepted:
        raise ValueError("복원할 수 있는 기록이 없습니다.")
    return accepted, skipped


def validate_backup_text(text):
    """백업 코드 또는 JSON 문자열 → (payload, accepted, skipped)."""
    value = (text or "").strip()
    if not value:
        raise ValueError("복원할 내용이 비어 있습니다.")
    if len(value.encode("utf-8")) > MAX_PAYLOAD_BYTES:
        raise ValueError("복원 내용이 너무 큽니다(1MB 초과).")
    body = value if value[:1] == "{" else decode_code(value)
    if len(body.encode("utf-8")) > MAX_PAYLOAD_BYTES:
        raise ValueError("복원 내용이 너무 큽니다(1MB 초과).")
    try:
        payload = json.loads(body)
    except ValueError as exc:
        raise ValueError("JSON 형식이 올바르지 않습니다.") from exc
    accepted, skipped = validate_backup(payload)
    return payload, accepted, skipped


# ---------------------------------------------------------------- 주입 자산
def _registry_js():
    rows = []
    for key, cat, label, kind, count, summary in ENTRIES:
        rows.append(
            "    {key: %s, cat: %s, label: %s, kind: %s, summary: %s, count: function (v) { return %s; }}"
            % (
                json.dumps(key),
                json.dumps(cat),
                json.dumps(label, ensure_ascii=False),
                json.dumps(kind),
                "true" if summary else "false",
                count,
            )
        )
    return "[\n" + ",\n".join(rows) + "\n  ]"


def _categories_js():
    return "[" + ", ".join(
        "{id: %s, label: %s}" % (json.dumps(cat), json.dumps(label, ensure_ascii=False))
        for cat, label in CATEGORIES
    ) + "]"


_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
    'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M4 7.5h16v11a1.5 1.5 0 0 1-1.5 1.5h-13A1.5 1.5 0 0 1 4 18.5z"></path>'
    '<path d="M3 4h18v3.5H3z"></path><path d="M9.5 12.5h5"></path></svg>'
)
_CLOSE_ICON = (
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
    'stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg>'
)

HEADER_BUTTON = (
    '<button type="button" class="ia-lp-open" id="iaLpOpen" aria-haspopup="dialog" '
    'aria-controls="iaLpSheet" title="내 기록 · 백업/복원">'
    + _ICON
    + '<span class="ia-lp-open-text">내 기록</span></button>'
)

SHEET_BUTTON = (
    '<button type="button" class="ia-lp-sheet-open" id="iaLpOpenSheet" aria-haspopup="dialog" '
    'aria-controls="iaLpSheet"><span class="ia-lp-sheet-label">내 기록</span>'
    '<span class="ia-lp-sheet-sub">백업 · 복원 · 초기화</span></button>'
)

MARKUP = (
    '<div class="ia-lp-backdrop" id="iaLpBackdrop" hidden>'
    '<section class="ia-lp" id="iaLpSheet" role="dialog" aria-modal="true" '
    'aria-labelledby="iaLpTitle" hidden>'
    '<div class="ia-lp-head">'
    '<div class="ia-lp-titles">'
    '<h2 class="ia-lp-title" id="iaLpTitle">내 기록</h2>'
    '<p class="ia-lp-sub">이 브라우저에만 저장된 기록을 모아 보고, 옮기고, 지웁니다.</p>'
    '</div>'
    '<button type="button" class="ia-lp-close" id="iaLpClose" aria-label="내 기록 닫기">'
    + _CLOSE_ICON + '</button>'
    '</div>'
    '<div class="ia-lp-body">'

    '<section class="ia-lp-sec">'
    '<div class="ia-lp-sec-head">'
    '<h3 class="ia-lp-sec-title">현황</h3>'
    '<button type="button" class="ia-lp-mini" id="iaLpDetailToggle" aria-expanded="false" '
    'aria-controls="iaLpRows">항목별 보기</button>'
    '</div>'
    '<div class="ia-lp-total"><span class="ia-lp-total-value" id="iaLpTotal">0</span>'
    '<span class="ia-lp-total-unit">개 기록</span></div>'
    '<ul class="ia-lp-cats" id="iaLpCats"></ul>'
    '<ul class="ia-lp-rows" id="iaLpRows" hidden></ul>'
    '<p class="ia-lp-empty" id="iaLpEmpty" hidden>아직 이 브라우저에 저장된 기록이 없습니다. '
    '관심 공고를 담거나 게임을 한 판 하면 여기에 쌓입니다.</p>'
    '</section>'

    '<section class="ia-lp-sec">'
    '<h3 class="ia-lp-sec-title">백업</h3>'
    '<p class="ia-lp-note">파일로 저장하거나 코드로 복사해 두면 브라우저 기록을 지워도 되살릴 수 있습니다. '
    '휴대폰과 PC 사이는 코드를 메신저로 보내 옮깁니다.</p>'
    '<div class="ia-lp-btns">'
    '<button type="button" class="ia-lp-btn is-primary" id="iaLpDownload">JSON 파일 저장</button>'
    '<button type="button" class="ia-lp-btn" id="iaLpCopy">백업 코드 복사</button>'
    '</div>'
    '<p class="ia-lp-status" id="iaLpBackupStatus" role="status" aria-live="polite"></p>'
    '<textarea class="ia-lp-code" id="iaLpCodeOut" rows="2" readonly hidden '
    'aria-label="백업 코드"></textarea>'
    '</section>'

    '<section class="ia-lp-sec">'
    '<h3 class="ia-lp-sec-title">복원</h3>'
    '<p class="ia-lp-note">백업 파일을 고르거나 백업 코드를 붙여 넣고 미리보기로 확인한 뒤 적용합니다.</p>'
    '<label class="ia-lp-file" for="iaLpFile"><input type="file" id="iaLpFile" '
    'accept="application/json,.json,text/plain"><span id="iaLpFileName">파일 선택</span></label>'
    '<textarea class="ia-lp-code" id="iaLpCodeIn" rows="3" placeholder="백업 코드 붙여넣기" '
    'aria-label="복원할 백업 코드"></textarea>'
    '<div class="ia-lp-btns">'
    '<button type="button" class="ia-lp-btn" id="iaLpPreview">미리보기</button>'
    '<button type="button" class="ia-lp-btn is-primary" id="iaLpApply" disabled>복원 적용</button>'
    '</div>'
    '<p class="ia-lp-status" id="iaLpRestoreStatus" role="status" aria-live="polite"></p>'
    '<div class="ia-lp-preview" id="iaLpPreviewBox" hidden>'
    '<p class="ia-lp-preview-title" id="iaLpPreviewTitle"></p>'
    '<ul class="ia-lp-rows" id="iaLpPreviewRows"></ul>'
    '<div class="ia-lp-modes" role="radiogroup" aria-label="복원 방식">'
    '<label class="ia-lp-mode"><input type="radio" name="iaLpMode" value="merge" checked>'
    '<span>병합 — 기존 기록에 더하기</span></label>'
    '<label class="ia-lp-mode"><input type="radio" name="iaLpMode" value="replace">'
    '<span>덮어쓰기 — 백업 내용으로 교체</span></label>'
    '</div>'
    '</div>'
    '<button type="button" class="ia-lp-btn is-quiet" id="iaLpReload" hidden>새로고침</button>'
    '</section>'

    '<section class="ia-lp-sec is-danger">'
    '<h3 class="ia-lp-sec-title">초기화</h3>'
    '<p class="ia-lp-note">되돌릴 수 없습니다. 지우기 전에 백업을 받아 두세요.</p>'
    '<ul class="ia-lp-reset" id="iaLpResetList"></ul>'
    '<div class="ia-lp-btns">'
    '<button type="button" class="ia-lp-btn is-danger" id="iaLpResetSelected">선택 초기화</button>'
    '<button type="button" class="ia-lp-btn is-danger-ghost" id="iaLpResetAll">전체 초기화</button>'
    '</div>'
    '<p class="ia-lp-status" id="iaLpResetStatus" role="status" aria-live="polite"></p>'
    '</section>'

    '<p class="ia-lp-foot">기록은 이 브라우저(localStorage)에만 있고 서버로 보내지 않습니다. '
    '비밀번호·결제 정보·API 키는 저장하지 않습니다. 입주 점검 메모처럼 직접 입력한 내용도 백업에 담기니 '
    '백업 파일과 코드는 공유하지 마세요.</p>'
    '</div></section></div>'
)

CSS = """
  /* ===== 내 기록 (local_profile.py) ===== */
  .ia-lp-open {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    height: 34px;
    padding: 0 11px;
    border: 1px solid var(--border-default);
    border-radius: 10px;
    background: var(--bg-surface);
    color: var(--text-secondary);
    font-family: inherit;
    font-size: 12.5px;
    font-weight: 600;
    letter-spacing: -0.02em;
    cursor: pointer;
    white-space: nowrap;
    transition: background-color var(--ia-press), color var(--ia-press), transform var(--ia-press);
  }
  .ia-lp-open svg { width: 16px; height: 16px; flex-shrink: 0; }
  .ia-lp-open:hover { background: var(--bg-subtle); color: var(--text-primary); border-color: var(--border-strong); }
  .ia-lp-open:active { transform: scale(0.96); }

  .ia-lp-sheet-open {
    display: flex;
    flex-direction: column;
    gap: 2px;
    width: 100%;
    margin: 10px 0 2px;
    padding: 12px 13px;
    border: 1px solid var(--accent-subtle);
    border-radius: 12px;
    background: var(--accent-subtle);
    font-family: inherit;
    text-align: left;
    cursor: pointer;
    transition: transform var(--ia-press), background-color var(--ia-press);
  }
  .ia-lp-sheet-open:active { transform: scale(0.99); }
  .ia-lp-sheet-label { font-size: 13.5px; font-weight: 700; letter-spacing: -0.02em; color: var(--accent-primary); }
  .ia-lp-sheet-sub { font-size: 11px; font-weight: 500; color: var(--text-secondary); }

  /* 배경(딤) 겸 중앙 정렬용 래퍼 — 모달은 이 안에 들어간다. */
  .ia-lp-backdrop {
    position: fixed;
    inset: 0;
    z-index: 94;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 20px;
    background: rgba(15, 23, 42, 0.46);
    opacity: 0;
    transition: opacity 200ms var(--ia-ease);
  }
  .ia-lp-backdrop.is-open { opacity: 1; }
  .ia-lp-backdrop[hidden] { display: none; }

  .ia-lp {
    position: relative;
    z-index: 1;
    display: block;
    width: min(560px, 100%);
    max-height: 100%;
    overflow-y: auto;
    -webkit-overflow-scrolling: touch;
    background: var(--bg-surface);
    color: var(--text-primary);
    border-radius: 18px;
    box-shadow: 0 26px 60px -28px rgba(15, 23, 42, 0.45);
    opacity: 0;
    transition: opacity 180ms var(--ia-ease);
  }
  .ia-lp.is-open { opacity: 1; }
  .ia-lp[hidden] { display: none; }

  .ia-lp-head {
    position: sticky;
    top: 0;
    z-index: 1;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 12px;
    padding: 16px 18px 12px;
    background: var(--bg-surface);
    border-bottom: 1px solid var(--border-subtle);
  }
  .ia-lp-titles { min-width: 0; }
  .ia-lp-title { font-size: 17px; font-weight: 700; letter-spacing: -0.03em; }
  .ia-lp-sub {
    margin-top: 3px;
    font-size: 11.5px;
    line-height: 1.5;
    color: var(--text-muted);
    letter-spacing: -0.01em;
  }
  .ia-lp-close {
    flex: 0 0 auto;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    width: 32px;
    height: 32px;
    border: 1px solid var(--border-default);
    border-radius: 9px;
    background: var(--bg-page);
    color: var(--text-secondary);
    cursor: pointer;
    transition: background-color var(--ia-press), transform var(--ia-press);
  }
  .ia-lp-close svg { width: 16px; height: 16px; }
  .ia-lp-close:active { transform: scale(0.94); }

  .ia-lp-body {
    padding: 12px 18px 20px;
  }

  .ia-lp-sec {
    padding: 13px 0 15px;
    border-bottom: 1px solid var(--border-subtle);
  }
  .ia-lp-sec:last-of-type { border-bottom: 0; }
  .ia-lp-sec-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; }
  .ia-lp-sec-title { font-size: 13px; font-weight: 700; letter-spacing: -0.02em; }
  .ia-lp-note {
    margin: 6px 0 10px;
    font-size: 11.5px;
    line-height: 1.6;
    color: var(--text-secondary);
  }
  .ia-lp-mini {
    border: 1px solid var(--border-default);
    border-radius: 8px;
    background: var(--bg-surface);
    color: var(--text-secondary);
    font-family: inherit;
    font-size: 11px;
    font-weight: 600;
    padding: 4px 8px;
    cursor: pointer;
  }
  .ia-lp-mini:hover { background: var(--bg-subtle); color: var(--text-primary); }

  .ia-lp-total {
    display: flex;
    align-items: baseline;
    gap: 5px;
    margin: 8px 0 10px;
  }
  .ia-lp-total-value { font-size: 26px; font-weight: 700; letter-spacing: -0.04em; color: var(--text-primary); }
  .ia-lp-total-unit { font-size: 12px; font-weight: 600; color: var(--text-muted); }

  .ia-lp-cats {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 7px;
    list-style: none;
  }
  .ia-lp-cat {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 8px;
    padding: 9px 11px;
    border: 1px solid var(--border-default);
    border-radius: 11px;
    background: var(--bg-page);
  }
  .ia-lp-cat-label { font-size: 12px; font-weight: 600; color: var(--text-secondary); }
  .ia-lp-cat-value { font-size: 13px; font-weight: 700; color: var(--text-primary); letter-spacing: -0.02em; }
  .ia-lp-cat-value.is-zero { color: var(--text-muted); font-weight: 600; }

  .ia-lp-rows { list-style: none; margin-top: 9px; }
  .ia-lp-row {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    gap: 10px;
    padding: 5px 2px;
    border-bottom: 1px dashed var(--border-subtle);
    font-size: 11.5px;
  }
  .ia-lp-row:last-child { border-bottom: 0; }
  .ia-lp-row-label { color: var(--text-secondary); min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
  .ia-lp-row-value { color: var(--text-primary); font-weight: 600; flex: 0 0 auto; }
  .ia-lp-row-value.is-zero { color: var(--text-muted); font-weight: 500; }

  .ia-lp-empty {
    margin-top: 8px;
    padding: 12px;
    border: 1px dashed var(--border-default);
    border-radius: 11px;
    font-size: 11.5px;
    line-height: 1.6;
    color: var(--text-muted);
  }

  .ia-lp-btns { display: flex; flex-wrap: wrap; gap: 7px; }
  .ia-lp-btn {
    flex: 1 1 120px;
    min-height: 38px;
    padding: 9px 12px;
    border: 1px solid var(--border-default);
    border-radius: 11px;
    background: var(--bg-surface);
    color: var(--text-primary);
    font-family: inherit;
    font-size: 12.5px;
    font-weight: 600;
    letter-spacing: -0.02em;
    cursor: pointer;
    transition: background-color var(--ia-press), border-color var(--ia-press), transform var(--ia-press);
  }
  .ia-lp-btn:hover { background: var(--bg-subtle); }
  .ia-lp-btn:active { transform: scale(0.98); }
  .ia-lp-btn:disabled { opacity: 0.45; cursor: not-allowed; }
  .ia-lp-btn.is-primary {
    border-color: var(--accent-primary);
    background: var(--accent-primary);
    color: #ffffff;
  }
  .ia-lp-btn.is-primary:hover { background: var(--accent-hover); border-color: var(--accent-hover); }
  .ia-lp-btn.is-quiet { flex: 0 0 auto; margin-top: 8px; min-height: 34px; font-size: 12px; }
  .ia-lp-btn.is-danger { border-color: var(--no-border); background: var(--no-bg); color: var(--no-text); }
  .ia-lp-btn.is-danger:hover { background: #fde8e8; }
  .ia-lp-btn.is-danger.is-armed { background: var(--no-text); color: #ffffff; border-color: var(--no-text); }
  .ia-lp-btn.is-danger-ghost { border-color: var(--border-default); color: var(--no-text); }
  .ia-lp-btn.is-danger-ghost.is-armed { background: var(--no-text); color: #ffffff; border-color: var(--no-text); }

  .ia-lp-status {
    margin-top: 8px;
    font-size: 11.5px;
    line-height: 1.55;
    color: var(--text-secondary);
    min-height: 0;
  }
  .ia-lp-status.is-error { color: var(--no-text); }
  .ia-lp-status.is-ok { color: var(--ok-text); }

  .ia-lp-code {
    display: block;
    width: 100%;
    margin-top: 8px;
    padding: 9px 10px;
    border: 1px solid var(--border-default);
    border-radius: 10px;
    background: var(--bg-page);
    color: var(--text-secondary);
    font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    font-size: 10.5px;
    line-height: 1.5;
    resize: vertical;
    word-break: break-all;
  }
  .ia-lp-code:focus { outline: 2px solid var(--accent-primary); outline-offset: 1px; }

  .ia-lp-file {
    position: relative;
    display: flex;
    align-items: center;
    gap: 8px;
    padding: 10px 12px;
    border: 1px dashed var(--border-strong);
    border-radius: 10px;
    background: var(--bg-page);
    font-size: 12px;
    font-weight: 600;
    color: var(--text-secondary);
    cursor: pointer;
    overflow: hidden;
  }
  .ia-lp-file input {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    opacity: 0;
    cursor: pointer;
  }
  .ia-lp-file span { min-width: 0; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

  .ia-lp-preview {
    margin-top: 10px;
    padding: 10px 12px;
    border: 1px solid var(--border-default);
    border-radius: 11px;
    background: var(--bg-page);
  }
  .ia-lp-preview-title { font-size: 11.5px; font-weight: 700; color: var(--text-primary); }
  .ia-lp-modes { display: flex; flex-direction: column; gap: 6px; margin-top: 9px; }
  .ia-lp-mode {
    display: flex;
    align-items: center;
    gap: 7px;
    font-size: 11.5px;
    font-weight: 500;
    color: var(--text-secondary);
    cursor: pointer;
  }
  .ia-lp-mode input { accent-color: var(--accent-primary); width: 15px; height: 15px; }

  .ia-lp-reset { list-style: none; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 6px; margin-bottom: 10px; }
  .ia-lp-reset-item {
    display: flex;
    align-items: center;
    gap: 7px;
    padding: 8px 10px;
    border: 1px solid var(--border-default);
    border-radius: 10px;
    background: var(--bg-page);
    font-size: 11.5px;
    font-weight: 600;
    color: var(--text-secondary);
    cursor: pointer;
  }
  .ia-lp-reset-item input { accent-color: var(--accent-primary); width: 15px; height: 15px; flex-shrink: 0; }
  .ia-lp-reset-count { margin-left: auto; font-weight: 600; color: var(--text-muted); }

  .ia-lp-foot {
    padding: 12px 0 2px;
    font-size: 10.5px;
    line-height: 1.65;
    color: var(--text-muted);
  }

  body.ia-lp-locked { overflow: hidden; }

  /* 데스크톱: 배경 래퍼가 가운데 정렬한다(모달 자체는 transform·auto 마진을 쓰지 않는다). */
  @media (min-width: 769px) {
    .ia-lp { max-width: 560px; }
  }

  /* 모바일: 아래에 붙는 시트 */
  @media (max-width: 768px) {
    .ia-lp-backdrop { align-items: flex-end; padding: 0; }
    .ia-lp {
      width: 100%;
      max-width: none;
      max-height: 88vh;
      border-top-left-radius: 18px;
      border-top-right-radius: 18px;
      border-bottom-left-radius: 0;
      border-bottom-right-radius: 0;
      padding-bottom: env(safe-area-inset-bottom);
    }
    .ia-lp-head { padding: 14px 16px 10px; }
    .ia-lp-body { padding: 10px 16px calc(20px + env(safe-area-inset-bottom)); }
    .ia-lp-title { font-size: 16px; }
  }

  @media (max-width: 900px) {
    .ia-lp-open { padding: 0; width: 34px; justify-content: center; }
    .ia-lp-open-text { display: none; }
  }

  @media (max-width: 380px) {
    .ia-lp-cats, .ia-lp-reset { grid-template-columns: minmax(0, 1fr); }
    .ia-lp-btn { flex: 1 1 100%; }
  }

  @media (prefers-reduced-motion: reduce) {
    .ia-lp, .ia-lp-backdrop, .ia-lp-btn, .ia-lp-open, .ia-lp-close, .ia-lp-sheet-open { transition: none !important; }
  }
"""

# 주입 스크립트 — __REGISTRY__ / __CATEGORIES__ / 상수를 치환해 쓴다.
JS = r"""
(function () {
  'use strict';

  var APP = '__APP__';
  var KIND = '__KIND__';
  var FORMAT = __VERSION__;
  var MAX_BYTES = __MAX_BYTES__;
  var MAX_VALUE_BYTES = __MAX_VALUE_BYTES__;
  var MAX_DEPTH = __MAX_DEPTH__;
  var BLOCKED = ['__proto__', 'constructor', 'prototype'];
  var PREFIX_GZIP = '__PREFIX_GZIP__';
  var PREFIX_PLAIN = '__PREFIX_PLAIN__';
  var CATEGORIES = __CATEGORIES__;
  var REGISTRY = __REGISTRY__;

  /* ---------- 작은 도우미 ---------- */
  function isArray(value) { return Object.prototype.toString.call(value) === '[object Array]'; }

  function n(value) {
    if (!value || typeof value !== 'object' || isArray(value)) return 0;
    return Object.keys(value).length;
  }

  function a(value) { return isArray(value) ? value.length : 0; }
  function b(value) { return value ? 1 : 0; }

  function c(value, test) {
    if (!value || typeof value !== 'object' || isArray(value)) return 0;
    var keys = Object.keys(value);
    var total = 0;
    for (var i = 0; i < keys.length; i += 1) {
      try { if (test(value[keys[i]])) total += 1; } catch (err) { /* 한 항목이 이상해도 나머지는 센다 */ }
    }
    return total;
  }

  function rows(value) {
    var boards = value && value.boards;
    if (!boards || typeof boards !== 'object' || isArray(boards)) return 0;
    var keys = Object.keys(boards);
    var total = 0;
    for (var i = 0; i < keys.length; i += 1) total += a(boards[keys[i]]);
    return total;
  }

  function categoryLabel(id) {
    for (var i = 0; i < CATEGORIES.length; i += 1) {
      if (CATEGORIES[i].id === id) return CATEGORIES[i].label;
    }
    return id;
  }

  function entryOf(key) {
    for (var i = 0; i < REGISTRY.length; i += 1) {
      if (REGISTRY[i].key === key) return REGISTRY[i];
    }
    return null;
  }

  function store() {
    try { return window.localStorage; } catch (err) { return null; }
  }

  function readRaw(key) {
    var ls = store();
    if (!ls) return null;
    try { return ls.getItem(key); } catch (err) { return null; }
  }

  function pad(value) { return value < 10 ? '0' + value : String(value); }

  /* 브라우저 시간대와 상관없이 한국 시간(KST)으로 날짜를 만든다. */
  function kstParts(now) {
    var date = new Date(now || Date.now());
    try {
      var parts = {};
      new Intl.DateTimeFormat('en-GB', {
        timeZone: 'Asia/Seoul', year: 'numeric', month: '2-digit', day: '2-digit',
        hour: '2-digit', minute: '2-digit', hour12: false
      }).formatToParts(date).forEach(function (part) { parts[part.type] = part.value; });
      if (parts.year && parts.month && parts.day) return parts;
    } catch (err) { /* Intl 이 없으면 아래 UTC+9 계산으로 */ }
    var shifted = new Date(date.getTime() + (date.getTimezoneOffset() + 540) * 60000);
    return {
      year: String(shifted.getFullYear()), month: pad(shifted.getMonth() + 1),
      day: pad(shifted.getDate()), hour: pad(shifted.getHours()), minute: pad(shifted.getMinutes())
    };
  }

  function kstDate(now) {
    var parts = kstParts(now);
    return parts.year + '-' + parts.month + '-' + parts.day;
  }

  function kstStamp(now) {
    var parts = kstParts(now);
    return kstDate(now) + ' ' + pad(Number(parts.hour)) + ':' + pad(Number(parts.minute)) + ' KST';
  }

  /* ---------- 값 읽기 ---------- */
  function countOf(entry, raw) {
    if (entry.kind === 'text') return raw ? 1 : 0;
    var parsed;
    try { parsed = JSON.parse(raw); } catch (err) { return 0; }
    try { return entry.count(parsed) || 0; } catch (err) { return 0; }
  }

  function collect() {
    var items = [];
    for (var i = 0; i < REGISTRY.length; i += 1) {
      var entry = REGISTRY[i];
      var raw = readRaw(entry.key);
      if (raw === null) continue;
      items.push({ entry: entry, raw: raw, count: countOf(entry, raw) });
    }
    return items;
  }

  /* ---------- 화면 그리기 (textContent 만 사용) ---------- */
  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = String(text);
    return node;
  }

  function status(node, message, tone) {
    if (!node) return;
    node.textContent = message || '';
    node.className = 'ia-lp-status' + (tone ? ' is-' + tone : '');
  }

  var sheet = document.getElementById('iaLpSheet');
  var backdrop = document.getElementById('iaLpBackdrop');
  var openBtn = document.getElementById('iaLpOpen');
  var openSheetBtn = document.getElementById('iaLpOpenSheet');
  var closeBtn = document.getElementById('iaLpClose');
  if (!sheet || !backdrop) return;

  var totalEl = document.getElementById('iaLpTotal');
  var catsEl = document.getElementById('iaLpCats');
  var rowsEl = document.getElementById('iaLpRows');
  var emptyEl = document.getElementById('iaLpEmpty');
  var detailToggle = document.getElementById('iaLpDetailToggle');
  var previewBox = document.getElementById('iaLpPreviewBox');
  var previewTitle = document.getElementById('iaLpPreviewTitle');
  var previewRows = document.getElementById('iaLpPreviewRows');
  var applyBtn = document.getElementById('iaLpApply');
  var reloadBtn = document.getElementById('iaLpReload');
  var backupStatus = document.getElementById('iaLpBackupStatus');
  var restoreStatus = document.getElementById('iaLpRestoreStatus');
  var resetStatus = document.getElementById('iaLpResetStatus');
  var codeOut = document.getElementById('iaLpCodeOut');
  var codeIn = document.getElementById('iaLpCodeIn');
  var fileInput = document.getElementById('iaLpFile');
  var fileName = document.getElementById('iaLpFileName');

  var pending = null;   // 미리보기로 검증된 복원 내용
  var lastFocus = null;

  function hasRecords() {
    return collect().length > 0;
  }

  function renderSummary() {
    var items = collect();
    var total = 0;
    var byCat = {};
    for (var i = 0; i < items.length; i += 1) {
      if (!items[i].entry.summary) continue;
      total += items[i].count;
      byCat[items[i].entry.cat] = (byCat[items[i].entry.cat] || 0) + items[i].count;
    }
    if (totalEl) totalEl.textContent = String(total);

    if (catsEl) {
      catsEl.textContent = '';
      for (var j = 0; j < CATEGORIES.length; j += 1) {
        var cat = CATEGORIES[j];
        if (cat.id === 'settings') continue;
        var value = byCat[cat.id] || 0;
        var li = el('li', 'ia-lp-cat');
        li.appendChild(el('span', 'ia-lp-cat-label', cat.label));
        li.appendChild(el('span', 'ia-lp-cat-value' + (value ? '' : ' is-zero'), value + '개'));
        catsEl.appendChild(li);
      }
    }

    if (rowsEl) {
      rowsEl.textContent = '';
      for (var k = 0; k < items.length; k += 1) {
        var item = items[k];
        var row = el('li', 'ia-lp-row');
        row.appendChild(el('span', 'ia-lp-row-label',
          item.entry.label + ' · ' + categoryLabel(item.entry.cat)));
        row.appendChild(el('span', 'ia-lp-row-value' + (item.count ? '' : ' is-zero'),
          item.entry.kind === 'text' ? (item.count ? '있음' : '없음') : item.count + '개'));
        rowsEl.appendChild(row);
      }
    }

    if (emptyEl) emptyEl.hidden = items.length > 0;
    renderReset(items);
  }

  function renderReset(items) {
    var list = document.getElementById('iaLpResetList');
    if (!list) return;
    list.textContent = '';
    var counts = {};
    for (var i = 0; i < items.length; i += 1) {
      var cat = items[i].entry.cat;
      counts[cat] = (counts[cat] || 0) + 1;
    }
    for (var j = 0; j < CATEGORIES.length; j += 1) {
      var category = CATEGORIES[j];
      var label = el('label', 'ia-lp-reset-item');
      var box = document.createElement('input');
      box.type = 'checkbox';
      box.value = category.id;
      box.setAttribute('data-ia-lp-reset', category.id);
      box.checked = (counts[category.id] || 0) > 0;
      label.appendChild(box);
      label.appendChild(el('span', null, category.label));
      label.appendChild(el('span', 'ia-lp-reset-count', (counts[category.id] || 0) + '키'));
      list.appendChild(label);
    }
  }

  /* ---------- 백업 ---------- */
  function buildPayload() {
    var items = collect();
    var keys = {};
    for (var i = 0; i < items.length; i += 1) keys[items[i].entry.key] = items[i].raw;
    return { app: APP, kind: KIND, version: FORMAT, exported_at: kstStamp(), keys: keys };
  }

  function payloadText() {
    return JSON.stringify(buildPayload());
  }

  function download() {
    var text = payloadText();
    var name = 'infosec-archive-backup-' + kstDate() + '.json';
    try {
      var blob = new Blob([text], { type: 'application/json' });
      var url = URL.createObjectURL(blob);
      var link = document.createElement('a');
      link.href = url;
      link.download = name;
      link.rel = 'noopener';
      document.body.appendChild(link);
      link.click();
      link.remove();
      window.setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
      status(backupStatus, name + ' 파일로 저장했습니다. 다운로드 폴더에서 확인해 주세요.', 'ok');
    } catch (err) {
      status(backupStatus, '파일을 만들지 못했습니다. 백업 코드 복사를 대신 써 주세요.', 'error');
    }
  }

  function bytesToBase64(bytes) {
    var chunk = '';
    for (var i = 0; i < bytes.length; i += 0x8000) {
      chunk += String.fromCharCode.apply(null, bytes.subarray(i, i + 0x8000));
    }
    return window.btoa(chunk);
  }

  function base64ToBytes(text) {
    var bin = window.atob(text.replace(/\s+/g, ''));
    var bytes = new Uint8Array(bin.length);
    for (var i = 0; i < bin.length; i += 1) bytes[i] = bin.charCodeAt(i);
    return bytes;
  }

  function gzipBase64(text) {
    if (typeof window.CompressionStream !== 'function' || typeof window.Blob !== 'function'
        || typeof window.Response !== 'function') return Promise.resolve(null);
    try {
      var stream = new Blob([new TextEncoder().encode(text)]).stream()
        .pipeThrough(new window.CompressionStream('gzip'));
      return new window.Response(stream).arrayBuffer().then(function (buffer) {
        var packed = new Uint8Array(buffer);
        return packed.length < text.length ? bytesToBase64(packed) : null;
      }).catch(function () { return null; });
    } catch (err) {
      return Promise.resolve(null);
    }
  }

  function gunzipBase64(text) {
    if (typeof window.DecompressionStream !== 'function') {
      return Promise.reject(new Error('decompress-unsupported'));
    }
    var bytes = base64ToBytes(text);
    var stream = new Blob([bytes]).stream().pipeThrough(new window.DecompressionStream('gzip'));
    return new window.Response(stream).arrayBuffer().then(function (buffer) {
      return new TextDecoder().decode(new Uint8Array(buffer));
    });
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).then(function () { return true; }).catch(function () { return false; });
    }
    return Promise.resolve(false);
  }

  function showCode(text) {
    if (!codeOut) return;
    codeOut.hidden = false;
    codeOut.value = text;
    if (codeOut.focus) codeOut.focus();
    if (codeOut.select) codeOut.select();
  }

  function copyBackupCode() {
    var text = payloadText();
    return gzipBase64(text).then(function (packed) {
      var code = packed
        ? PREFIX_GZIP + packed
        : PREFIX_PLAIN + bytesToBase64(new TextEncoder().encode(text));
      return copyText(code).then(function (done) {
        if (done) {
          if (codeOut) { codeOut.hidden = true; codeOut.value = ''; }
          status(backupStatus, '백업 코드를 복사했습니다. 메신저로 붙여 넣어 옮기세요.', 'ok');
        } else {
          showCode(code);
          status(backupStatus, '자동 복사가 막혀 코드를 아래에 표시했습니다. 길게 눌러 복사해 주세요.');
        }
      });
    });
  }

  /* ---------- 복원 검증 ---------- */
  function findBlocked(value, path, depth) {
    if (depth > MAX_DEPTH) return (path || '') + ' 구조가 너무 깊습니다';
    if (!value || typeof value !== 'object') return '';
    var names;
    try { names = Object.getOwnPropertyNames(value); } catch (err) { return ''; }
    for (var i = 0; i < names.length; i += 1) {
      var name = names[i];
      var here = (path ? path + '.' : '') + name;
      if (BLOCKED.indexOf(name) >= 0) return here;
      var found = findBlocked(value[name], here, depth + 1);
      if (found) return found;
    }
    return '';
  }

  function sanitize(value, depth) {
    if (depth > MAX_DEPTH) throw new Error('too-deep');
    if (isArray(value)) {
      var list = [];
      for (var i = 0; i < value.length; i += 1) list.push(sanitize(value[i], depth + 1));
      return list;
    }
    if (value && typeof value === 'object') {
      var clean = {};
      var keys = Object.keys(value);
      for (var j = 0; j < keys.length; j += 1) {
        if (BLOCKED.indexOf(keys[j]) >= 0) continue;
        Object.defineProperty(clean, keys[j], {
          value: sanitize(value[keys[j]], depth + 1), enumerable: true, writable: true, configurable: true
        });
      }
      return clean;
    }
    return value;
  }

  function validate(payload) {
    if (!payload || typeof payload !== 'object' || isArray(payload)) {
      return { error: '백업 파일 형식이 아닙니다.' };
    }
    if (payload.app !== APP || payload.kind !== KIND) {
      return { error: '이 사이트(Infosec Archive)의 백업이 아닙니다.' };
    }
    if (Number(payload.version) !== FORMAT) {
      return { error: '지원하지 않는 백업 버전입니다.' };
    }
    var keys = payload.keys;
    if (!keys || typeof keys !== 'object' || isArray(keys)) {
      return { error: '백업에 기록 목록이 없습니다.' };
    }
    var blocked = findBlocked(payload, '', 0);
    if (blocked) {
      return { error: '안전하지 않은 키가 있어 복원하지 않았습니다: ' + blocked };
    }

    var entries = [];
    var skipped = 0;
    var total = 0;
    var names = Object.keys(keys);
    for (var i = 0; i < names.length; i += 1) {
      var key = names[i];
      var entry = entryOf(key);
      var raw = keys[key];
      if (!entry || typeof raw !== 'string' || raw.length > MAX_VALUE_BYTES) { skipped += 1; continue; }
      var parsed = null;
      if (entry.kind === 'json') {
        try { parsed = JSON.parse(raw); } catch (err) { skipped += 1; continue; }
        var inner = findBlocked(parsed, key, 0);
        if (inner) return { error: '안전하지 않은 키가 있어 복원하지 않았습니다: ' + inner };
      }
      var count = 0;
      try {
        count = entry.kind === 'text' ? (raw ? 1 : 0) : (entry.count(parsed) || 0);
      } catch (err) { count = 0; }
      entries.push({ entry: entry, raw: raw, parsed: parsed, count: count });
      if (entry.summary) total += count;
    }
    if (!entries.length) {
      return { error: skipped ? '복원할 수 있는 기록이 없습니다. 이 사이트의 백업인지 확인해 주세요.' : '백업에 담긴 기록이 없습니다.' };
    }
    return { entries: entries, skipped: skipped, total: total };
  }

  function parseInput(text) {
    var value = String(text || '').trim();
    if (!value) return Promise.resolve({ error: '복원할 파일이나 코드를 먼저 넣어 주세요.' });
    if (value.length > MAX_BYTES) return Promise.resolve({ error: '복원 내용이 너무 큽니다(1MB 초과).' });
    var body;
    if (value.charAt(0) === '{') {
      body = Promise.resolve(value);
    } else if (value.indexOf(PREFIX_GZIP) === 0) {
      body = gunzipBase64(value.slice(PREFIX_GZIP.length)).then(null, function () { return null; });
    } else if (value.indexOf(PREFIX_PLAIN) === 0) {
      try {
        body = Promise.resolve(new TextDecoder().decode(base64ToBytes(value.slice(PREFIX_PLAIN.length))));
      } catch (err) {
        body = Promise.resolve(null);
      }
    } else {
      try {
        body = Promise.resolve(new TextDecoder().decode(base64ToBytes(value)));
      } catch (err) {
        body = Promise.resolve(null);
      }
    }
    return body.then(function (json) {
      if (json === null) return { error: '백업 코드를 읽지 못했습니다. 코드가 잘리지 않았는지 확인해 주세요.' };
      if (json.length > MAX_BYTES) return { error: '복원 내용이 너무 큽니다(1MB 초과).' };
      var payload;
      try { payload = JSON.parse(json); } catch (err) {
        return { error: 'JSON 형식이 올바르지 않습니다. 백업 파일이나 코드를 다시 확인해 주세요.' };
      }
      return validate(payload);
    });
  }

  function renderPreview(result) {
    pending = result;
    if (!previewBox || !previewRows || !previewTitle) return;
    previewRows.textContent = '';
    var preview = result.entries.slice(0, 12);
    for (var i = 0; i < preview.length; i += 1) {
      var row = el('li', 'ia-lp-row');
      row.appendChild(el('span', 'ia-lp-row-label', preview[i].entry.label));
      row.appendChild(el('span', 'ia-lp-row-value' + (preview[i].count ? '' : ' is-zero'),
        preview[i].entry.kind === 'text' ? (preview[i].count ? '있음' : '없음') : preview[i].count + '개'));
      previewRows.appendChild(row);
    }
    if (result.entries.length > preview.length) {
      previewRows.appendChild(el('li', 'ia-lp-row',
        '외 ' + (result.entries.length - preview.length) + '개 항목'));
    }
    var head = result.entries.length + '개 항목 · ' + result.total + '개 기록을 복원합니다.';
    if (result.skipped) head += ' (이 사이트 기록이 아닌 ' + result.skipped + '개는 제외)';
    previewTitle.textContent = head;
    previewBox.hidden = false;
    if (applyBtn) applyBtn.disabled = false;
  }

  function clearPreview() {
    pending = null;
    if (previewBox) previewBox.hidden = true;
    if (previewRows) previewRows.textContent = '';
    if (applyBtn) applyBtn.disabled = true;
  }

  function setOwn(target, key, value) {
    Object.defineProperty(target, key, { value: value, enumerable: true, writable: true, configurable: true });
  }

  function mergeValue(old, incoming) {
    if (isArray(old) && isArray(incoming)) {
      var seen = {};
      var out = [];
      var push = function (item) {
        var sig;
        try { sig = JSON.stringify(item); } catch (err) { sig = String(item); }
        if (Object.prototype.hasOwnProperty.call(seen, sig)) return;
        setOwn(seen, sig, 1);
        out.push(item);
      };
      old.forEach(push);
      incoming.forEach(push);
      return out.slice(0, 500);
    }
    if (old && incoming && typeof old === 'object' && typeof incoming === 'object'
        && !isArray(old) && !isArray(incoming)) {
      var merged = {};
      var oldKeys = Object.keys(old);
      for (var i = 0; i < oldKeys.length; i += 1) {
        if (BLOCKED.indexOf(oldKeys[i]) >= 0) continue;
        setOwn(merged, oldKeys[i], old[oldKeys[i]]);
      }
      var newKeys = Object.keys(incoming);
      for (var j = 0; j < newKeys.length; j += 1) {
        if (BLOCKED.indexOf(newKeys[j]) >= 0) continue;
        setOwn(merged, newKeys[j], incoming[newKeys[j]]);
      }
      return merged;
    }
    return incoming;
  }

  function applyRestore() {
    if (!pending) {
      status(restoreStatus, '먼저 미리보기로 복원할 내용을 확인해 주세요.', 'error');
      return;
    }
    var ls = store();
    if (!ls) {
      status(restoreStatus, '이 브라우저에서는 기록 저장소를 쓸 수 없습니다.', 'error');
      return;
    }
    var mode = document.querySelector('input[name="iaLpMode"]:checked');
    var merge = !mode || mode.value !== 'replace';
    var written = 0;
    var failed = 0;

    for (var i = 0; i < pending.entries.length; i += 1) {
      var item = pending.entries[i];
      var raw = item.raw;
      if (item.entry.kind === 'json') {
        var clean;
        try {
          clean = merge ? mergeValue(JSON.parse(readRaw(item.entry.key) || 'null'), item.parsed) : item.parsed;
          raw = JSON.stringify(sanitize(clean, 0));
        } catch (err) {
          failed += 1;
          continue;
        }
      }
      try {
        ls.setItem(item.entry.key, raw);
        written += 1;
      } catch (err) {
        failed += 1;
      }
    }

    renderSummary();
    clearPreview();
    if (codeIn) codeIn.value = '';
    if (fileInput) fileInput.value = '';
    if (fileName) fileName.textContent = '파일 선택';
    if (reloadBtn) reloadBtn.hidden = false;
    if (!written) {
      status(restoreStatus, '복원하지 못했습니다. 브라우저 저장 공간을 확인해 주세요.', 'error');
      return;
    }
    var message = written + '개 항목을 ' + (merge ? '병합' : '덮어쓰기') + '로 복원했습니다. 새로고침하면 화면에 반영됩니다.';
    if (failed) message += ' (' + failed + '개는 형식이 맞지 않아 건너뜀)';
    status(restoreStatus, message, 'ok');
  }

  /* ---------- 초기화 ---------- */
  var armTimers = {};

  function armReset(button, action) {
    if (!button) return;
    if (button.getAttribute('data-armed') === '1') {
      button.setAttribute('data-armed', '0');
      button.classList.remove('is-armed');
      if (armTimers[button.id]) { window.clearTimeout(armTimers[button.id]); armTimers[button.id] = null; }
      action();
      return;
    }
    button.setAttribute('data-armed', '1');
    button.classList.add('is-armed');
    var original = button.getAttribute('data-label') || button.textContent;
    button.setAttribute('data-label', original);
    button.textContent = '한 번 더 누르면 지웁니다';
    armTimers[button.id] = window.setTimeout(function () {
      button.setAttribute('data-armed', '0');
      button.classList.remove('is-armed');
      button.textContent = original;
      armTimers[button.id] = null;
    }, 5000);
  }

  function removeKeys(keys) {
    var ls = store();
    if (!ls) return 0;
    var removed = 0;
    for (var i = 0; i < keys.length; i += 1) {
      try {
        if (ls.getItem(keys[i]) !== null) {
          ls.removeItem(keys[i]);
          removed += 1;
        }
      } catch (err) { /* 저장소 접근 실패는 무시하고 다음 키로 */ }
    }
    return removed;
  }

  function keysOfCategory(categoryId) {
    var keys = [];
    for (var i = 0; i < REGISTRY.length; i += 1) {
      if (REGISTRY[i].cat === categoryId) keys.push(REGISTRY[i].key);
    }
    return keys;
  }

  function afterReset(removed) {
    renderSummary();
    clearPreview();
    if (reloadBtn) reloadBtn.hidden = false;
    if (!removed) {
      status(resetStatus, '지울 기록이 없습니다.');
      return;
    }
    status(resetStatus, removed + '개 항목을 지웠습니다. 새로고침하면 화면에 반영됩니다.', 'ok');
  }

  /* ---------- 열기/닫기 ---------- */
  var sheetWasOpen = false;

  function open() {
    if (!sheet.hidden) return;
    lastFocus = document.activeElement;
    if (fileInput) fileInput.value = '';
    if (fileName) fileName.textContent = '파일 선택';
    if (codeIn) codeIn.value = '';
    clearPreview();
    status(restoreStatus, '');
    status(backupStatus, '');
    status(resetStatus, '');
    if (codeOut) { codeOut.hidden = true; codeOut.value = ''; }
    if (reloadBtn) reloadBtn.hidden = true;
    renderSummary();
    sheet.hidden = false;
    backdrop.hidden = false;
    document.body.classList.add('ia-lp-locked');
    if (openBtn) openBtn.setAttribute('aria-expanded', 'true');
    if (openSheetBtn) openSheetBtn.setAttribute('aria-expanded', 'true');
    var reduce = false;
    try {
      reduce = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);
    } catch (err) { reduce = false; }
    if (reduce) {
      sheet.classList.add('is-open');
      backdrop.classList.add('is-open');
    } else {
      window.requestAnimationFrame(function () {
        window.requestAnimationFrame(function () {
          sheet.classList.add('is-open');
          backdrop.classList.add('is-open');
        });
      });
    }
    if (closeBtn) {
      try { closeBtn.focus({ preventScroll: true }); } catch (err) { closeBtn.focus(); }
    }
  }

  function close() {
    if (sheet.hidden) return;
    sheet.classList.remove('is-open');
    backdrop.classList.remove('is-open');
    document.body.classList.remove('ia-lp-locked');
    if (openBtn) openBtn.setAttribute('aria-expanded', 'false');
    if (openSheetBtn) openSheetBtn.setAttribute('aria-expanded', 'false');
    window.setTimeout(function () {
      if (!sheet.classList.contains('is-open')) {
        sheet.hidden = true;
        backdrop.hidden = true;
      }
    }, 180);
    var target = lastFocus;
    if (sheetWasOpen) {
      var allBtn = document.getElementById('iaAllBtn');
      target = allBtn || target;
    }
    sheetWasOpen = false;
    if (target && target.focus) {
      try { target.focus({ preventScroll: true }); } catch (err) { target.focus(); }
    }
  }

  function openFromSheet() {
    var menu = document.getElementById('iaSheet');
    if (menu && !menu.hidden) {
      var closeMenu = document.getElementById('iaSheetClose');
      sheetWasOpen = true;
      if (closeMenu) closeMenu.click();
    }
    open();
  }

  if (openBtn) openBtn.addEventListener('click', open);
  if (openSheetBtn) openSheetBtn.addEventListener('click', openFromSheet);
  if (closeBtn) closeBtn.addEventListener('click', close);
  if (backdrop) backdrop.addEventListener('click', function (event) {
    if (event.target === backdrop) close();
  });

  document.addEventListener('keydown', function (event) {
    if (sheet.hidden) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      close();
      return;
    }
    if (event.key !== 'Tab') return;
    var items = sheet.querySelectorAll('button:not([disabled]), input, textarea, [href], select');
    if (!items.length) return;
    var first = items[0];
    var last = items[items.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  /* ---------- 버튼 연결 ---------- */
  var downloadBtn = document.getElementById('iaLpDownload');
  if (downloadBtn) downloadBtn.addEventListener('click', download);

  var copyBtn = document.getElementById('iaLpCopy');
  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      if (!hasRecords()) {
        status(backupStatus, '아직 백업할 기록이 없습니다.');
        return;
      }
      status(backupStatus, '백업 코드를 만드는 중입니다.');
      copyBackupCode();
    });
  }

  if (fileInput) {
    fileInput.addEventListener('change', function () {
      var file = fileInput.files && fileInput.files[0];
      if (!file) return;
      if (fileName) fileName.textContent = file.name;
      if (file.size > MAX_BYTES) {
        status(restoreStatus, '파일이 너무 큽니다(1MB 초과).', 'error');
        return;
      }
      var reader = new FileReader();
      reader.onload = function () {
        if (codeIn) codeIn.value = String(reader.result || '');
        status(restoreStatus, '파일을 읽었습니다. 미리보기로 확인해 주세요.');
      };
      reader.onerror = function () { status(restoreStatus, '파일을 읽지 못했습니다.', 'error'); };
      reader.readAsText(file);
    });
  }

  var previewBtn = document.getElementById('iaLpPreview');
  if (previewBtn) {
    previewBtn.addEventListener('click', function () {
      status(restoreStatus, '백업을 확인하는 중입니다.');
      parseInput(codeIn ? codeIn.value : '').then(function (result) {
        if (result.error) {
          clearPreview();
          status(restoreStatus, result.error, 'error');
          return;
        }
        renderPreview(result);
        status(restoreStatus, '');
      });
    });
  }

  if (applyBtn) applyBtn.addEventListener('click', applyRestore);
  if (reloadBtn) reloadBtn.addEventListener('click', function () { window.location.reload(); });

  if (detailToggle) {
    detailToggle.addEventListener('click', function () {
      var open = detailToggle.getAttribute('aria-expanded') === 'true';
      detailToggle.setAttribute('aria-expanded', open ? 'false' : 'true');
      detailToggle.textContent = open ? '항목별 보기' : '접기';
      if (rowsEl) rowsEl.hidden = open;
    });
  }

  var resetSelected = document.getElementById('iaLpResetSelected');
  if (resetSelected) {
    resetSelected.addEventListener('click', function () {
      var boxes = sheet.querySelectorAll('input[data-ia-lp-reset]');
      var keys = [];
      for (var i = 0; i < boxes.length; i += 1) {
        if (boxes[i].checked) keys = keys.concat(keysOfCategory(boxes[i].value));
      }
      if (!keys.length) {
        status(resetStatus, '초기화할 범위를 먼저 골라 주세요.');
        return;
      }
      armReset(resetSelected, function () {
        resetSelected.textContent = '선택 초기화';
        afterReset(removeKeys(keys));
      });
    });
  }

  var resetAll = document.getElementById('iaLpResetAll');
  if (resetAll) {
    resetAll.addEventListener('click', function () {
      armReset(resetAll, function () {
        resetAll.textContent = '전체 초기화';
        afterReset(removeKeys(REGISTRY.map(function (entry) { return entry.key; })));
      });
    });
  }

  /* 다른 탭에서 기록이 바뀌면 현황을 다시 그린다. */
  window.addEventListener('storage', function () {
    if (!sheet.hidden) renderSummary();
  });
})();
"""


def _js_constants():
    return {
        "__APP__": APP_ID,
        "__KIND__": FORMAT_KIND,
        "__VERSION__": str(FORMAT_VERSION),
        "__MAX_BYTES__": str(MAX_PAYLOAD_BYTES),
        "__MAX_VALUE_BYTES__": str(MAX_VALUE_BYTES),
        "__MAX_DEPTH__": str(MAX_DEPTH),
        "__PREFIX_GZIP__": CODE_PREFIX_GZIP,
        "__PREFIX_PLAIN__": CODE_PREFIX_PLAIN,
        "__CATEGORIES__": _categories_js(),
        "__REGISTRY__": _registry_js(),
    }


def script():
    """완성된 주입 스크립트(REGISTRY·상수 치환 완료)."""
    out = JS
    for token, value in _js_constants().items():
        out = out.replace(token, value)
    return out


def inject(html):
    """완성된 페이지 HTML 에 '내 기록' 모달·스타일·스크립트를 넣는다(멱등)."""
    if 'id="iaLpSheet"' in html:
        return html
    style = '<style id="ia-local-profile-style">' + CSS + '</style>\n'
    if "</head>" in html:
        html = html.replace("</head>", style + "</head>", 1)
    tail = (
        MARKUP
        + '<script id="ia-local-profile-script">'
        + script()
        + "</script>\n</body>"
    )
    if "</body>" in html:
        html = html.replace("</body>", tail, 1)
    return html
