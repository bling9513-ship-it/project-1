/* VulnRadar UI */
(function () {
  "use strict";

  var scanner = window.VRScanner;
  var SAMPLES = window.VR_SAMPLES;
  var state = {
    feed: null,
    scan: null,
    filter: "all",
    view: "scan",
    alertTab: "card",
    applyEditing: false
  };

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };

  var LS = {
    alert: "vr.alertSettings",
    apply: "vr.applications"
  };

  function store(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); } catch (e) { /* 저장 불가 시 무시 */ }
  }
  function load(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      return raw ? JSON.parse(raw) : fallback;
    } catch (e) {
      return fallback;
    }
  }

  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function fmtCvss(v) { return v == null ? "미평가" : Number(v).toFixed(1); }
  function fmtEpss(v) { return v == null ? null : (Number(v) * 100).toFixed(1) + "%"; }
  function fmtNum(n) { return Number(n).toLocaleString("ko-KR"); }

  function today() {
    var d = new Date();
    return new Date(d.getFullYear(), d.getMonth(), d.getDate());
  }
  function daysUntil(dateStr) {
    if (!dateStr) return null;
    var m = String(dateStr).match(/^(\d{4})-(\d{2})-(\d{2})/);
    if (!m) return null;
    var due = new Date(Number(m[1]), Number(m[2]) - 1, Number(m[3]));
    return Math.round((due - today()) / 86400000);
  }
  function ddayLabel(dateStr) {
    var d = daysUntil(dateStr);
    if (d == null) return null;
    if (d === 0) return "오늘 마감";
    if (d > 0) return "D-" + d;
    return -d + "일 초과";
  }
  function stampNow() {
    var d = new Date();
    var p = function (n) { return String(n).padStart(2, "0"); };
    return d.getFullYear() + "-" + p(d.getMonth() + 1) + "-" + p(d.getDate()) + " " + p(d.getHours()) + ":" + p(d.getMinutes());
  }

  /* ---------------- 토스트 ---------------- */
  var toastTimer = null;
  function toast(msg) {
    var el = $("#toast");
    el.textContent = msg;
    el.classList.add("is-show");
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { el.classList.remove("is-show"); }, 2200);
  }

  function copyText(text, label) {
    var done = function () { toast(label || "복사했습니다."); };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () { fallbackCopy(text, done); });
    } else {
      fallbackCopy(text, done);
    }
  }
  function fallbackCopy(text, done) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); done(); } catch (e) { toast("복사에 실패했습니다. 직접 선택해 주세요."); }
    document.body.removeChild(ta);
  }

  /* ---------------- 화면 전환 ---------------- */
  function go(view) {
    if (["scan", "alerts", "pricing", "apply"].indexOf(view) < 0) view = "scan";
    state.view = view;
    $$(".view").forEach(function (el) { el.hidden = el.id !== "view-" + view; });
    $$(".tab").forEach(function (el) {
      var on = el.getAttribute("data-go") === view;
      el.setAttribute("aria-selected", on ? "true" : "false");
      el.tabIndex = on ? 0 : -1;
    });
    $$(".tabbar__btn").forEach(function (el) {
      var on = el.getAttribute("data-go") === view;
      if (on) el.setAttribute("aria-current", "true");
      else el.removeAttribute("aria-current");
    });
    if (location.hash !== "#" + view) {
      try { history.replaceState(null, "", "#" + view); } catch (e) { /* file:// */ }
    }
    window.scrollTo({ top: 0, behavior: "auto" });
    if (view === "alerts") renderAlerts();
    if (view === "apply") syncApplyView();
  }

  /* ---------------- 피드 ---------------- */
  function loadFeed() {
    if (window.VULN_RADAR_FEED) {
      boot(window.VULN_RADAR_FEED);
      return;
    }
    fetch("vuln-radar/data/kev_feed.json")
      .then(function (r) { return r.json(); })
      .then(boot)
      .catch(function () {
        $("#result-empty").innerHTML =
          '<p class="result-empty__title">피드를 읽지 못했습니다</p>' +
          '<p class="result-empty__body">vuln-radar/data/kev_feed.json 을 같은 폴더 구조로 두고 다시 열어 주세요.</p>';
      });
  }

  function boot(feed) {
    state.feed = feed;
    var meta = feed.meta || {};
    $("#stat-total").textContent = fmtNum(meta.total || feed.items.length);
    $("#stat-kev").textContent = fmtNum(meta.kevCount || 0);
    $("#stat-poc").textContent = fmtNum(meta.pocCount || 0);
    $("#topbar-feed-count").textContent = "KEV " + fmtNum(meta.kevCount || 0) + "건 반영";
    $("#feed-stamp").textContent = "기준 " + (meta.sourceCollectedAt || meta.builtAt || "—") + " · 출처 " + ((meta.sources || []).length) + "곳";
    var feedline = $("#hero-feedline");
    if (feedline) {
      feedline.textContent = "CVE " + fmtNum(meta.total || 0) + "건 · KEV " + fmtNum(meta.kevCount || 0) +
        "건 · PoC " + fmtNum(meta.pocCount || 0) + "건 · 기준 " + (meta.sourceCollectedAt || "—");
    }
    $("#footer-built").textContent = "피드 빌드 " + (meta.builtAt || "—");
    $("#footer-source").textContent = "수집 " + (meta.sourceCollectedAt || "—");
    renderDueList();
    renderSamples();
  }

  function renderDueList() {
    var host = $("#due-list");
    if (!state.feed) return;
    var items = state.feed.items
      .filter(function (i) { return i.kev && i.kevDue; })
      .map(function (i) { return { item: i, d: daysUntil(i.kevDue) }; })
      .filter(function (x) { return x.d != null && x.d >= 0; })
      .sort(function (a, b) { return a.d - b.d || (b.item.cvss || 0) - (a.item.cvss || 0); })
      .slice(0, 4);
    if (!items.length) {
      host.innerHTML = '<p class="micro">기한이 남은 KEV 항목이 없습니다.</p>';
      return;
    }
    host.innerHTML = items
      .map(function (x) {
        var cls = x.d === 0 ? "due-item__dday" : "due-item__dday";
        return (
          '<div class="due-item">' +
          '<span class="due-item__date">' + esc(x.item.kevDue) + "</span>" +
          '<span class="due-item__id">' + esc(x.item.id) + "</span>" +
          '<span class="' + cls + '" style="' + (x.d > 0 ? "color:var(--ink-3)" : "") + '">' + esc(ddayLabel(x.item.kevDue)) + "</span>" +
          "</div>"
        );
      })
      .join("");
  }

  /* ---------------- 샘플 ---------------- */
  function renderSamples() {
    var host = $("#sample-list");
    if (!SAMPLES) return;
    host.innerHTML = SAMPLES.list
      .map(function (s) {
        return (
          '<button class="sample" type="button" data-sample="' + esc(s.key) + '">' +
          '<span class="sample__eco">' + esc(s.key.toUpperCase()) + "</span>" +
          '<span class="sample__body"><span class="sample__name">' + esc(s.label) + "</span>" +
          '<span class="sample__hint">' + esc(s.hint) + "</span></span>" +
          "</button>"
        );
      })
      .join("");
  }

  function runSample(key) {
    var s = SAMPLES.list.filter(function (x) { return x.key === key; })[0];
    if (!s) return;
    $("#dep-text").value = s.text;
    hideError();
    $$(".sample").forEach(function (el) { el.classList.toggle("is-active", el.getAttribute("data-sample") === key); });
    doScan(s.file);
  }

  function hideError() {
    var el = $("#parse-error");
    el.hidden = true;
    el.textContent = "";
  }
  function showError(msg) {
    var el = $("#parse-error");
    el.textContent = msg;
    el.hidden = false;
  }

  /* ---------------- 스캔 ---------------- */
  function doScan(filename) {
    hideError();
    if (!state.feed) {
      showError("피드를 아직 읽지 못했습니다. 잠시 후 다시 시도해 주세요.");
      return;
    }
    var text = $("#dep-text").value;
    var parsed = scanner.parse(text, filename || "");
    if (!parsed.ok) {
      showError(parsed.error || "파일을 해석하지 못했습니다.");
      state.scan = null;
      return;
    }
    var result = scanner.scan(parsed, state.feed);
    result.scannedAt = stampNow();
    result.sourceName = filename || parsed.label;
    state.scan = result;
    state.filter = "all";
    renderResult();
    if (window.innerWidth < 1024) {
      var panel = $("#result-panel");
      if (panel) panel.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function bucketOf(m) {
    if (m.verdict === "immediate") return "immediate";
    return "caution";
  }

  function resultBuckets() {
    var res = state.scan;
    var immediate = res.matched.filter(function (m) { return m.verdict === "immediate"; });
    var caution = res.matched.filter(function (m) { return m.verdict !== "immediate"; });
    return { immediate: immediate, caution: caution, safe: res.safe };
  }

  function renderResult() {
    var res = state.scan;
    if (!res) return;
    var buckets = resultBuckets();
    $("#result-empty").hidden = true;
    $("#result-body").hidden = false;

    $("#result-title").textContent = res.project ? res.project : "스캔 결과";
    var eco = $("#result-eco");
    eco.hidden = false;
    eco.innerHTML = '<span class="result-badge__eco">' + esc(res.eco.toUpperCase()) + '</span><span class="result-badge__file"> · ' + esc(res.sourceName) + "</span>";

    $("#result-meta").textContent =
      "패키지 " + res.packages + "개 · 취약점 " + res.counts.cves + "건 · " + res.scannedAt;

    $("#summary").innerHTML =
      '<button class="tile tile--critical' + (state.filter === "immediate" ? " is-active" : "") + '" data-filter="immediate">' +
      '<span class="tile__value">' + buckets.immediate.length + "</span><span class=\"tile__label\">즉시 패치</span></button>" +
      '<button class="tile tile--warning' + (state.filter === "caution" ? " is-active" : "") + '" data-filter="caution">' +
      '<span class="tile__value">' + buckets.caution.length + "</span><span class=\"tile__label\">주의</span></button>" +
      '<button class="tile tile--safe' + (state.filter === "safe" ? " is-active" : "") + '" data-filter="safe">' +
      '<span class="tile__value">' + buckets.safe.length + "</span><span class=\"tile__label\">안전</span></button>" +
      '<div class="tile"><span class="tile__value">' + res.packages + "</span><span class=\"tile__label\">검사한 패키지</span></div>";

    var filters = [
      ["all", "전체", buckets.immediate.length + buckets.caution.length],
      ["immediate", "즉시 패치", buckets.immediate.length],
      ["caution", "주의", buckets.caution.length],
      ["safe", "안전", buckets.safe.length]
    ];
    $("#filters").innerHTML = filters
      .map(function (f) {
        return (
          '<button class="filter" role="tab" data-filter="' + f[0] + '" aria-selected="' + (state.filter === f[0]) + '">' +
          esc(f[1]) + " " + f[2] + "</button>"
        );
      })
      .join("");

    renderFindings(buckets);

    $("#result-foot").innerHTML =
      "내장 피드 " + res.feedTotal + "건 가운데 의존성 파일로 대조할 수 있는 항목은 " + res.mappable + "건입니다. " +
      "대조표에 없는 제품은 패키지 이름만으로 판정하지 않습니다. " +
      (res.notes && res.notes.length ? res.notes.join(" ") : "") +
      " 근거: CISA KEV · NVD · FIRST EPSS · GitHub 공개 PoC.";
  }

  function verdictBadge(m) {
    if (m.verdict === "immediate") return '<span class="badge badge--immediate">즉시 패치</span>';
    if (m.verdict === "low") return '<span class="badge badge--low">낮은 위험</span>';
    return '<span class="badge badge--warning">주의</span>';
  }

  function renderFindings(buckets) {
    var host = $("#findings");
    var list =
      state.filter === "immediate" ? buckets.immediate :
      state.filter === "caution" ? buckets.caution :
      state.filter === "safe" ? [] :
      buckets.immediate.concat(buckets.caution);

    if (!list.length) {
      host.innerHTML = state.filter === "safe"
        ? ""
        : '<div class="result-empty" style="padding:32px 0 24px"><p class="result-empty__title">이 등급에 해당하는 항목이 없습니다</p>' +
          '<p class="result-empty__body">다른 등급을 눌러 전체 결과를 확인해 보세요.</p></div>';
    } else {
      host.innerHTML = list.map(findingHTML).join("");
    }

    var safeHost = $("#safe-list");
    var showSafe = state.filter === "all" || state.filter === "safe";
    safeHost.hidden = !showSafe;
    if (showSafe) {
      safeHost.innerHTML = buckets.safe.length
        ? '<p class="micro" style="margin-bottom:2px">대조했지만 지금 조치할 항목이 없는 패키지</p>' +
          buckets.safe.map(safeRowHTML).join("")
        : '<p class="micro">대조한 패키지 중 남은 항목이 없습니다.</p>';
    }
  }

  function safeRowHTML(s) {
    var v = s.pkg.version ? '<span class="safe-row__ver">' + esc(s.pkg.version) + "</span>" : "";
    var clean = s.reason.indexOf("영향 범위 밖") === 0;
    return (
      '<div class="safe-row"><span class="safe-row__name">' + esc(s.pkg.name) + "</span>" + v +
      '<span class="safe-row__note' + (clean ? " ok" : "") + '">' + esc(s.reason) + "</span></div>"
    );
  }

  function checkCommand(eco, name) {
    if (eco === "npm") return "npm ls " + name;
    if (eco === "pip") return "pip show " + name;
    if (eco === "maven") return "mvn dependency:tree -Dincludes=" + name;
    return null;
  }

  function findingHTML(m) {
    var w = m.worst;
    var due = w.kevDue ? daysUntil(w.kevDue) : null;
    var dueLabel = w.kevDue ? ddayLabel(w.kevDue) : null;
    var dueClass = due != null && due < 0 ? "overdue" : due != null && due <= 3 ? "duesoon" : "";
    var titleSuffix = m.cves.length > 1 ? " 외 " + (m.cves.length - 1) + "건" : "";
    var epss = fmtEpss(w.epss);
    var meta = [];
    meta.push("<span><b>CVSS</b> " + fmtCvss(w.cvss) + "</span>");
    if (epss) meta.push("<span><b>EPSS</b> " + epss + "</span>");
    if (w.kevDue) meta.push('<span class="' + dueClass + '"><b>CISA 마감</b> ' + esc(w.kevDue) + " · " + esc(dueLabel) + "</span>");
    if (w.poc) meta.push("<span><b>PoC</b> " + w.poc + "건 공개</span>");
    if (m.scope === "devDependencies") meta.push("<span>devDependency</span>");

    var kevTag = m.cves.some(function (c) { return c.entry.kev; }) ? '<span class="tag tag--kev">KEV 실제 악용</span>' : "";
    var checkTag = m.cves.some(function (c) { return c.eval.state === "unknown"; }) ? '<span class="tag">버전 확인 필요</span>' : "";

    var cmdHTML = "";
    if (m.command) {
      cmdHTML = '<div class="cmd"><code>' + esc(m.command) + '</code><button class="copy" data-copy="' + esc(m.command) + '">복사</button></div>';
    } else {
      var check = checkCommand(m.eco, m.name);
      if (check) {
        cmdHTML = '<div class="cmd"><code>' + esc(check) + '</code><button class="copy" data-copy="' + esc(check) + '">복사</button></div>';
      }
    }

    var noFix = m.cves.filter(function (c) { return !c.eval.fixed; });
    var notes = [];
    if (noFix.length && m.command) {
      notes.push(
        "<b>" + noFix.map(function (c) { return c.entry.id; }).join(", ") + "</b>은(는) 공개된 수정 버전이 없어 명령만으로 끝나지 않습니다. 완화 조치를 함께 적용하세요."
      );
    }
    if (!m.command) {
      notes.push("<b>수정 버전 미확인</b> — 위 확인 명령으로 설치 버전을 본 뒤 벤더 공지의 영향 범위와 대조하세요. 자동 패치 명령은 만들지 않았습니다.");
    }
    if (m.cves.some(function (c) { return c.eval.state === "unknown"; }) && m.command) {
      notes.push("일부 항목은 영향 범위가 버전 비교 형식이 아니어서, 설치 버전이 실제로 영향받는지 공지로 확인해야 합니다.");
    }

    return (
      '<article class="finding finding--' + esc(m.verdict) + '">' +
      '<div class="finding__top">' + verdictBadge(m) + kevTag + checkTag +
      '<span class="finding__pkg"><span class="name">' + esc(m.name) + "</span> " + esc(m.version || "버전 미기재") + "</span></div>" +
      '<h3 class="finding__title">' + esc(w.title) + titleSuffix + "</h3>" +
      '<p class="finding__line">' + esc(w.line) + "</p>" +
      '<div class="finding__meta">' + meta.join("") + "</div>" +
      cmdHTML +
      (notes.length ? '<p class="cmd-note">' + notes.join("<br>") + "</p>" : "") +
      '<button class="detail-toggle" aria-expanded="false" data-detail="' + esc(m.name) + '"><span class="detail-toggle__label">상세·근거 보기</span>' +
      '<svg width="12" height="12" viewBox="0 0 12 12" aria-hidden="true"><path d="M2 4.5 6 8.5 10 4.5" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg></button>' +
      '<div class="detail" hidden>' + m.cves.map(cveBlockHTML).join("") + "</div>" +
      "</article>"
    );
  }

  function cveBlockHTML(c) {
    var e = c.entry;
    var flags = [];
    if (e.kev) flags.push('<span class="tag tag--kev">KEV</span>');
    if (e.poc) flags.push('<span class="tag">PoC ' + e.poc + "</span>");
    flags.push('<span class="tag">CVSS ' + fmtCvss(e.cvss) + "</span>");
    if (c.eval.state === "unknown") flags.push('<span class="tag">확인 필요</span>');

    var affected = (e.affected || []).slice(0, 3).map(function (a) {
      return "· " + a;
    }).join("<br>");
    var refs = (e.refs || []).slice(0, 2).map(function (r) {
      var label = r.t || r.u.replace(/^https?:\/\//, "").split("/")[0];
      return '<a class="link" href="' + esc(r.u) + '" target="_blank" rel="noopener noreferrer">' + esc(label) + "</a>";
    }).join(" ");

    return (
      '<div class="cve-block">' +
      '<div class="cve-block__head"><span class="cve-block__id">' + esc(e.id) + "</span>" + flags.join("") + "</div>" +
      '<div class="cve-block__title">' + esc(e.title) + "</div>" +
      '<p class="cve-block__row"><span class="cve-block__label">영향</span>' + esc(e.impact || e.line) + "</p>" +
      '<p class="cve-block__row"><span class="cve-block__label">조치</span>' + esc(e.fix) + "</p>" +
      (c.eval.state === "unknown" ? '<p class="cve-block__row"><span class="cve-block__label">판정</span>' + esc(c.eval.reason) + "</p>" : "") +
      (affected ? '<p class="cve-block__row"><span class="cve-block__label">영향 버전</span><br>' + esc(affected).replace(/&lt;br&gt;/g, "<br>") + "</p>" : "") +
      '<p class="cve-block__row"><span class="cve-block__label">발표</span>' + esc(e.published || "—") +
      (e.kevDue ? ' · <span class="cve-block__label">KEV 마감</span>' + esc(e.kevDue) : "") + "</p>" +
      (refs ? '<p class="cve-block__row"><span class="cve-block__label">근거</span>' + refs + "</p>" : "") +
      "</div>"
    );
  }

  /* ---------------- 알림 ---------------- */
  function alertFindings() {
    if (!state.scan) return [];
    var onlyImmediate = $("#only-immediate") ? $("#only-immediate").checked : true;
    var list = state.scan.matched.filter(function (m) {
      return onlyImmediate ? m.verdict === "immediate" : m.verdict !== "safe";
    });
    return list.slice(0, 3);
  }

  function buildSlackPayload() {
    var res = state.scan;
    var buckets = resultBuckets();
    var project = res.project || res.sourceName || "우리 서비스";
    var items = alertFindings();
    var blocks = [
      { type: "header", text: { type: "plain_text", text: "취약점 레이더 · " + project, emoji: false } },
      {
        type: "context",
        elements: [
          {
            type: "mrkdwn",
            text: "*" + res.scannedAt + "* 기준 · " + res.eco.toUpperCase() + " 의존성 " + res.packages + "개 대조 · 즉시 패치 *" +
              buckets.immediate.length + "건* · 주의 *" + buckets.caution.length + "건*"
          }
        ]
      },
      { type: "divider" }
    ];
    items.forEach(function (m) {
      var w = m.worst;
      var line = "*" + w.id + "* " + w.title + "\nCVSS " + fmtCvss(w.cvss) +
        (w.kevDue ? " · KEV 마감 " + w.kevDue + " (" + ddayLabel(w.kevDue) + ")" : "") +
        "\n`" + (m.command || " 벤더 공지 확인 필요 ") + "`";
      blocks.push({ type: "section", text: { type: "mrkdwn", text: line } });
    });
    if (!items.length) {
      blocks.push({ type: "section", text: { type: "mrkdwn", text: "오늘 바로 조치할 KEV·고위험 항목이 없습니다." } });
    }
    blocks.push({
      type: "actions",
      elements: [
        { type: "button", text: { type: "plain_text", text: "스캔 상세 보기", emoji: false }, style: "primary", url: "https://vulnradar.example/scan" },
        { type: "button", text: { type: "plain_text", text: "조치 가이드", emoji: false }, url: "https://vulnradar.example/guide" }
      ]
    });
    return {
      channel: ($("#channel-name") && $("#channel-name").value) || "#security-alerts",
      username: "취약점 레이더",
      text: project + " 취약점 스캔 결과: 즉시 패치 " + buckets.immediate.length + "건",
      blocks: blocks
    };
  }

  function renderAlerts() {
    var has = !!state.scan;
    $("#alert-empty").hidden = has;
    $("#alert-body").hidden = !has;
    if (!has) return;

    var res = state.scan;
    var buckets = resultBuckets();
    var items = alertFindings();
    var project = res.project || res.sourceName || "우리 서비스";

    $("#slack-preview").innerHTML =
      '<div class="slack__head">' +
      '<span class="slack__avatar">VR</span>' +
      '<span class="slack__app">취약점 레이더<span>APP</span></span>' +
      '<span class="slack__time">' + esc(res.scannedAt.split(" ")[1] || "") + "</span>" +
      "</div>" +
      '<div class="slack__body">' +
      '<p class="slack__title">취약점 레이더 · ' + esc(project) + "</p>" +
      '<div class="slack__counts">' +
      '<span class="slack__count">' + esc(res.eco.toUpperCase()) + " " + res.packages + "개 대조</span>" +
      '<span class="slack__count slack__count--red">즉시 패치 ' + buckets.immediate.length + "</span>" +
      '<span class="slack__count slack__count--amber">주의 ' + buckets.caution.length + "</span>" +
      "</div>" +
      '<div class="slack__divider"></div>' +
      (items.length
        ? items.map(function (m) {
            var w = m.worst;
            return '<div class="slack__item"><b>' + esc(w.id) + " " + esc(w.title) + "</b><br>" +
              "CVSS " + fmtCvss(w.cvss) +
              (w.kevDue ? " · KEV 마감 " + esc(w.kevDue) + " (" + esc(ddayLabel(w.kevDue)) + ")" : "") +
              "<br><code>" + esc(m.command || "벤더 공지 확인 필요") + "</code></div>";
          }).join("")
        : '<div class="slack__item">오늘 바로 조치할 KEV·고위험 항목이 없습니다.</div>') +
      '<div class="slack__actions">' +
      '<span class="slack__btn slack__btn--primary">스캔 상세 보기</span>' +
      '<span class="slack__btn">조치 가이드</span>' +
      "</div></div>" +
      '<p class="slack__foot">' + esc(($("#channel-name") && $("#channel-name").value) || "#security-alerts") + " · 테스트 발송은 시뮬레이션입니다.</p>";

    $("#slack-json").textContent = JSON.stringify(buildSlackPayload(), null, 2);
  }

  function slackText() {
    var res = state.scan;
    if (!res) return "";
    var b = resultBuckets();
    var head = "취약점 레이더 · " + (res.project || res.sourceName || "우리 서비스") +
      "\n" + res.scannedAt + " 기준 · " + res.eco.toUpperCase() + " 의존성 " + res.packages +
      "개 대조 · 즉시 패치 " + b.immediate.length + "건 · 주의 " + b.caution.length + "건";
    var lines = alertFindings().map(function (m) {
      var w = m.worst;
      return "\n\n" + w.id + " " + w.title + "\nCVSS " + fmtCvss(w.cvss) +
        (w.kevDue ? " · KEV 마감 " + w.kevDue + " (" + ddayLabel(w.kevDue) + ")" : "") +
        "\n" + (m.command || "벤더 공지 확인 필요");
    });
    return head + lines.join("");
  }

  function initAlertSettings() {
    var saved = load(LS.alert, {});
    if (saved.webhook) $("#webhook-url").value = saved.webhook;
    if (saved.channel) $("#channel-name").value = saved.channel;
    if (typeof saved.onlyImmediate === "boolean") $("#only-immediate").checked = saved.onlyImmediate;
    if (typeof saved.dailyDigest === "boolean") $("#daily-digest").checked = saved.dailyDigest;
  }

  function saveAlertSettings() {
    store(LS.alert, {
      webhook: $("#webhook-url").value.trim(),
      channel: $("#channel-name").value.trim(),
      onlyImmediate: $("#only-immediate").checked,
      dailyDigest: $("#daily-digest").checked
    });
  }

  /* ---------------- 신청 폼 ---------------- */
  function applyData() {
    return {
      team: $("#apply-team").value.trim(),
      email: $("#apply-email").value.trim(),
      size: $("#apply-size").value,
      plan: $("#apply-plan").value,
      note: $("#apply-note").value.trim()
    };
  }

  function saveApply(data) {
    var list = load(LS.apply, []);
    var entry = Object.assign({}, data, { savedAt: new Date().toISOString() });
    var idx = list.findIndex(function (x) { return x.email === entry.email; });
    if (idx >= 0) list[idx] = entry;
    else list.push(entry);
    store(LS.apply, list);
    return list;
  }

  function syncApplyView() {
    var list = load(LS.apply, []);
    if (!list.length || state.applyEditing) {
      $("#apply-form").hidden = false;
      $("#apply-done").hidden = true;
      return;
    }
    var last = list[list.length - 1];
    $("#apply-form").hidden = true;
    $("#apply-done").hidden = false;
    $("#done-details").innerHTML =
      '<div class="kv"><dt>팀·회사</dt><dd>' + esc(last.team) + "</dd></div>" +
      '<div class="kv"><dt>이메일</dt><dd>' + esc(last.email) + "</dd></div>" +
      '<div class="kv"><dt>팀 규모</dt><dd>' + esc(last.size) + "</dd></div>" +
      '<div class="kv"><dt>관심 요금제</dt><dd>' + esc(last.plan) + "</dd></div>" +
      (last.note ? '<div class="kv"><dt>급한 것</dt><dd>' + esc(last.note) + "</dd></div>" : "");
    $("#done-title").textContent = last.team ? last.team + " 신청을 저장했습니다" : "신청을 저장했습니다";
  }

  /* ---------------- 초기화 ---------------- */
  function bind() {
    document.addEventListener("click", function (ev) {
      var goEl = ev.target.closest("[data-go]");
      if (goEl) {
        ev.preventDefault();
        go(goEl.getAttribute("data-go"));
        return;
      }

      var sample = ev.target.closest("[data-sample]");
      if (sample) {
        runSample(sample.getAttribute("data-sample"));
        return;
      }

      var filter = ev.target.closest("[data-filter]");
      if (filter) {
        state.filter = filter.getAttribute("data-filter");
        renderResult();
        return;
      }

      var detail = ev.target.closest("[data-detail]");
      if (detail) {
        var panel = detail.parentNode.querySelector(".detail");
        var open = detail.getAttribute("aria-expanded") === "true";
        detail.setAttribute("aria-expanded", open ? "false" : "true");
        var label = detail.querySelector(".detail-toggle__label");
        if (label) label.textContent = open ? "상세·근거 보기" : "상세 접기";
        if (panel) panel.hidden = open;
        return;
      }

      var copy = ev.target.closest("[data-copy]");
      if (copy) {
        copyText(copy.getAttribute("data-copy"), "명령어를 복사했습니다.");
        return;
      }

      var plan = ev.target.closest("[data-plan]");
      if (plan) {
        $("#apply-plan").value = plan.getAttribute("data-plan");
        state.applyEditing = true;
        go("apply");
        $("#apply-team").focus();
        return;
      }

      var faq = ev.target.closest(".faq__q");
      if (faq) {
        var expanded = faq.getAttribute("aria-expanded") === "true";
        faq.setAttribute("aria-expanded", expanded ? "false" : "true");
        faq.nextElementSibling.hidden = expanded;
        return;
      }
    });

    $("#scan-btn").addEventListener("click", function () { doScan(""); });
    $("#reset-btn").addEventListener("click", function () {
      $("#dep-text").value = "";
      $$(".sample").forEach(function (el) { el.classList.remove("is-active"); });
      hideError();
      state.scan = null;
      $("#result-body").hidden = true;
      $("#result-empty").hidden = false;
      $("#result-title").textContent = "스캔 결과";
      $("#result-eco").hidden = true;
      $("#result-meta").textContent = "아직 대조한 프로젝트가 없습니다.";
      toast("입력을 지웠습니다.");
    });

    $("#dep-text").addEventListener("input", hideError);

    $("#file-input").addEventListener("change", function (ev) {
      var file = ev.target.files && ev.target.files[0];
      if (!file) return;
      var reader = new FileReader();
      reader.onload = function () {
        $("#dep-text").value = String(reader.result || "");
        $$(".sample").forEach(function (el) { el.classList.remove("is-active"); });
        doScan(file.name);
        toast(file.name + " 을(를) 대조했습니다.");
      };
      reader.readAsText(file);
    });

    var dz = $("#dropzone");
    ["dragenter", "dragover"].forEach(function (t) {
      dz.addEventListener(t, function (ev) { ev.preventDefault(); dz.classList.add("is-over"); });
    });
    ["dragleave", "drop"].forEach(function (t) {
      dz.addEventListener(t, function (ev) { ev.preventDefault(); dz.classList.remove("is-over"); });
    });
    dz.addEventListener("drop", function (ev) {
      var file = ev.dataTransfer && ev.dataTransfer.files && ev.dataTransfer.files[0];
      if (!file) return;
      var reader = new FileReader();
      reader.onload = function () {
        $("#dep-text").value = String(reader.result || "");
        doScan(file.name);
      };
      reader.readAsText(file);
    });

    $("#copy-json").addEventListener("click", function () {
      copyText($("#slack-json").textContent, "Block Kit JSON을 복사했습니다.");
    });

    var copyCard = $("#copy-card");
    if (copyCard) {
      copyCard.addEventListener("click", function () {
        copyText(slackText(), "Slack 카드 문구를 복사했습니다.");
      });
    }

    ["webhook-url", "channel-name", "only-immediate", "daily-digest"].forEach(function (id) {
      var el = document.getElementById(id);
      if (!el) return;
      el.addEventListener("change", function () {
        saveAlertSettings();
        if (state.scan) renderAlerts();
      });
      el.addEventListener("blur", saveAlertSettings);
    });

    $("#test-send").addEventListener("click", function () {
      var btn = this;
      if (!state.scan) return;
      btn.disabled = true;
      var original = btn.textContent;
      btn.textContent = "발송 중…";
      setTimeout(function () {
        btn.disabled = false;
        btn.textContent = original;
        var box = $("#sim-result");
        var hook = $("#webhook-url").value.trim();
        box.hidden = false;
        box.textContent = hook
          ? "웹훅 응답 200을 가정한 시뮬레이션입니다. 프로토타입이라 실제 요청은 보내지 않았습니다. 위 카드의 문구와 명령을 그대로 복사해 쓸 수 있습니다."
          : "웹훅 URL이 비어 있어 보낼 곳이 없습니다. 프로토타입이라 실제 요청은 보내지 않았습니다. 위 카드를 복사해 실제 웹훅 테스트에 사용하세요.";
      }, 900);
    });

    $("#apply-form").addEventListener("submit", function (ev) {
      ev.preventDefault();
      var data = applyData();
      var err = $("#apply-error");
      if (!data.team) {
        err.textContent = "팀·회사 이름을 적어 주세요.";
        err.hidden = false;
        $("#apply-team").focus();
        return;
      }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(data.email)) {
        err.textContent = "이메일 주소를 확인해 주세요.";
        err.hidden = false;
        $("#apply-email").focus();
        return;
      }
      err.hidden = true;
      saveApply(data);
      state.applyEditing = false;
      syncApplyView();
      toast("신청을 저장했습니다. 이 브라우저에만 남습니다.");
    });

    $("#apply-edit").addEventListener("click", function () {
      var list = load(LS.apply, []);
      var last = list[list.length - 1];
      if (last) {
        $("#apply-team").value = last.team || "";
        $("#apply-email").value = last.email || "";
        $("#apply-size").value = last.size || "4~10명";
        $("#apply-plan").value = last.plan || "Team";
        $("#apply-note").value = last.note || "";
      }
      state.applyEditing = true;
      syncApplyView();
    });

    document.addEventListener("keydown", function (ev) {
      if (ev.key !== "Enter" && ev.key !== " ") return;
      var label = ev.target.closest && ev.target.closest('label[for="file-input"]');
      if (label) {
        ev.preventDefault();
        $("#file-input").click();
      }
    });
  }

  function init() {
    bind();
    initAlertSettings();
    var hash = (location.hash || "").replace("#", "");
    state.view = ["scan", "alerts", "pricing", "apply"].indexOf(hash) >= 0 ? hash : "scan";
    go(state.view);
    loadFeed();
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
