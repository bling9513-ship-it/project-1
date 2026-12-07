/* 프라이버시 3분 점검 — 화면 동작
   인라인 스크립트·인라인 이벤트 없이 DOM API로만 동작합니다. */

(function () {
  "use strict";

  var D = window.PC_DATA;
  var STORE_KEY = "privacyCheck.v1";
  var APPLY_KEY = "privacyCheck.applications.v1";
  var SVGNS = "http://www.w3.org/2000/svg";

  var state = {
    tab: "diagnose",
    typeId: null,
    answers: {},
    doc: "policy",
    form: null,
  };

  var dom = {};

  /* ── 유틸 ──────────────────────────────────────────────────── */

  function $(id) {
    return document.getElementById(id);
  }

  function make(tag, className, text) {
    var node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  function icon(name, size) {
    var svg = document.createElementNS(SVGNS, "svg");
    svg.setAttribute("width", size || 16);
    svg.setAttribute("height", size || 16);
    svg.setAttribute("aria-hidden", "true");
    var use = document.createElementNS(SVGNS, "use");
    use.setAttribute("href", "#" + name);
    svg.appendChild(use);
    return svg;
  }

  function byId(list, id) {
    for (var i = 0; i < list.length; i += 1) if (list[i].id === id) return list[i];
    return null;
  }

  function typeOf(id) {
    return byId(D.TYPES, id);
  }

  function questionOf(id) {
    return byId(D.QUESTIONS, id);
  }

  function fillClass(pct) {
    var q = Math.round((pct || 0) / 5) * 5;
    if (q < 0) q = 0;
    if (q > 100) q = 100;
    return "fill-" + q;
  }

  function readStore() {
    try {
      var raw = window.localStorage.getItem(STORE_KEY);
      return raw ? JSON.parse(raw) : null;
    } catch (err) {
      return null;
    }
  }

  function writeStore() {
    try {
      window.localStorage.setItem(
        STORE_KEY,
        JSON.stringify({ typeId: state.typeId, answers: state.answers, savedAt: new Date().toISOString() })
      );
    } catch (err) {
      /* 저장이 막힌 브라우저에서는 조용히 넘어갑니다. */
    }
  }

  var toastTimer = null;

  function toast(message) {
    if (!dom.toast) return;
    dom.toast.textContent = message;
    dom.toast.classList.add("is-on");
    if (toastTimer) window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      dom.toast.classList.remove("is-on");
    }, 2600);
  }

  /* ── 탭 ────────────────────────────────────────────────────── */

  function setTab(id, opts) {
    if (!byId(D.TYPES, id) && ["diagnose", "template", "pricing"].indexOf(id) === -1) return;
    state.tab = id;

    ["diagnose", "template", "pricing"].forEach(function (key) {
      var panel = $("panel-" + key);
      var btn = $("tabBtn" + key.charAt(0).toUpperCase() + key.slice(1));
      if (!panel || !btn) return;
      var on = key === id;
      panel.hidden = !on;
      panel.classList.toggle("is-active", on);
      btn.classList.toggle("is-active", on);
      btn.setAttribute("aria-selected", on ? "true" : "false");
    });

    document.body.classList.toggle("has-fixed-bar", id === "diagnose");

    if (window.location.hash !== "#" + id) {
      try {
        window.history.replaceState(null, "", "#" + id);
      } catch (err) {
        window.location.hash = id;
      }
    }

    if (!opts || !opts.silent) {
      var top = $("main");
      if (top) {
        var smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
        window.scrollTo({ top: 0, behavior: smooth ? "smooth" : "auto" });
      }
    }
  }

  /* ── 사업자 유형 ───────────────────────────────────────────── */

  var TYPE_ICONS = { shop: "ic-store", saas: "ic-app", booking: "ic-calendar", content: "ic-mail" };

  function renderTypes() {
    dom.typeGrid.innerHTML = "";
    D.TYPES.forEach(function (type) {
      var btn = make("button", "type-btn");
      btn.type = "button";
      btn.setAttribute("role", "radio");
      btn.setAttribute("aria-checked", state.typeId === type.id ? "true" : "false");
      btn.dataset.type = type.id;

      var box = make("span", "type-icon");
      box.appendChild(icon(TYPE_ICONS[type.id], 18));

      var text = make("span", "type-text");
      text.appendChild(make("strong", null, type.name));
      text.appendChild(make("span", null, type.example));

      var check = make("span", "type-check");
      check.appendChild(icon("ic-check", 11));

      btn.appendChild(box);
      btn.appendChild(text);
      btn.appendChild(check);

      btn.addEventListener("click", function () {
        selectType(type.id);
      });

      dom.typeGrid.appendChild(btn);
    });
    syncTypes();
  }

  function syncTypes() {
    var buttons = dom.typeGrid.querySelectorAll(".type-btn");
    for (var i = 0; i < buttons.length; i += 1) {
      var on = buttons[i].dataset.type === state.typeId;
      buttons[i].classList.toggle("is-on", on);
      buttons[i].setAttribute("aria-checked", on ? "true" : "false");
    }
  }

  function selectType(id) {
    if (state.typeId === id) return;
    state.typeId = id;
    syncTypes();
    updateProgress();
    writeStore();
  }

  /* ── 문항 ──────────────────────────────────────────────────── */

  function renderQuestions() {
    dom.questionList.innerHTML = "";
    var counter = 0;

    D.GROUPS.forEach(function (group) {
      var block = make("div", "q-group");
      var head = make("div", "q-group-head");
      head.appendChild(make("h3", null, group.label));
      head.appendChild(make("span", null, group.desc));
      block.appendChild(head);

      group.qids.forEach(function (qid) {
        var q = questionOf(qid);
        if (!q) return;
        counter += 1;
        block.appendChild(renderQuestion(q, counter));
      });

      dom.questionList.appendChild(block);
    });
  }

  function renderQuestion(q, number) {
    var wrap = make("div", "q-item");
    wrap.dataset.qid = q.id;

    var head = make("div", "q-head");
    var num = make("span", "q-num", String(number));
    var titleRow = make("div", "q-title-row");

    var title = make("p", "q-title", q.title);
    titleRow.appendChild(title);

    var hintBtn = make("button", "hint-btn");
    hintBtn.type = "button";
    hintBtn.setAttribute("aria-expanded", "false");
    hintBtn.appendChild(make("span", null, "왜 필요한가요"));
    hintBtn.appendChild(icon("ic-chevron", 13));

    var hint = make("p", "q-hint", q.hint);
    hint.hidden = true;

    hintBtn.addEventListener("click", function () {
      var open = hint.hidden;
      hint.hidden = !open;
      hintBtn.classList.toggle("is-open", open);
      hintBtn.setAttribute("aria-expanded", open ? "true" : "false");
    });

    titleRow.appendChild(hintBtn);
    titleRow.appendChild(hint);

    head.appendChild(num);
    head.appendChild(titleRow);
    wrap.appendChild(head);

    var opts = make("div", "q-options");
    opts.setAttribute("role", "group");
    opts.setAttribute("aria-label", q.title);

    q.options.forEach(function (opt) {
      var btn = make("button", "opt-btn", opt.label);
      btn.type = "button";
      btn.dataset.value = opt.key;
      btn.setAttribute("aria-pressed", "false");
      btn.addEventListener("click", function () {
        answer(q.id, opt.key);
      });
      opts.appendChild(btn);
    });

    wrap.appendChild(opts);
    return wrap;
  }

  function answer(qid, key) {
    state.answers[qid] = key;
    var item = dom.questionList.querySelector('[data-qid="' + qid + '"]');
    if (item) {
      item.classList.add("is-answered");
      var buttons = item.querySelectorAll(".opt-btn");
      for (var i = 0; i < buttons.length; i += 1) {
        var on = buttons[i].dataset.value === key;
        buttons[i].classList.toggle("is-on", on);
        buttons[i].setAttribute("aria-pressed", on ? "true" : "false");
      }
    }
    updateProgress();
    writeStore();
  }

  function answerValue(qid) {
    var q = questionOf(qid);
    var key = state.answers[qid];
    if (!q || !key) return undefined;
    for (var i = 0; i < q.options.length; i += 1) {
      if (q.options[i].key === key) return q.options[i].value;
    }
    return undefined;
  }

  function answerLabel(qid) {
    var q = questionOf(qid);
    var key = state.answers[qid];
    if (!q || !key) return "응답 없음";
    for (var i = 0; i < q.options.length; i += 1) if (q.options[i].key === key) return q.options[i].label;
    return "응답 없음";
  }

  function answeredCount() {
    var n = 0;
    D.QUESTIONS.forEach(function (q) {
      if (state.answers[q.id]) n += 1;
    });
    return n;
  }

  function computeScore() {
    var total = 0;
    var weight = 0;
    var na = 0;
    D.QUESTIONS.forEach(function (q) {
      var v = answerValue(q.id);
      if (v === null) {
        na += 1;
        return;
      }
      if (typeof v !== "number") return;
      total += q.weight * v;
      weight += q.weight;
    });
    return {
      score: weight > 0 ? Math.round((total / weight) * 100) : 0,
      na: na,
      weight: weight,
    };
  }

  function gradeFor(score) {
    for (var i = 0; i < D.GRADES.length; i += 1) if (score >= D.GRADES[i].min) return D.GRADES[i];
    return D.GRADES[D.GRADES.length - 1];
  }

  function updateProgress() {
    var n = answeredCount();
    dom.answeredCount.textContent = n + " / " + D.QUESTIONS.length;
    dom.progressFill.className = "progress-fill " + fillClass((n / D.QUESTIONS.length) * 100);
    var bar = dom.progressFill.parentNode;
    if (bar) bar.setAttribute("aria-valuenow", String(n));

    if (!state.typeId) {
      dom.panelHint.textContent = "사업자 유형을 먼저 선택해 주세요.";
    } else if (n === 0) {
      dom.panelHint.textContent = "첫 문항부터 답하면 점수가 바로 계산됩니다.";
    } else if (n < D.QUESTIONS.length) {
      dom.panelHint.textContent = D.QUESTIONS.length - n + "문항이 남았어요. 3분이면 충분합니다.";
    } else {
      dom.panelHint.textContent = "준비됐어요. 결과에서 우선 조치와 리스크를 확인하세요.";
    }

    dom.btnResult.disabled = !state.typeId || n !== D.QUESTIONS.length;
  }

  /* ── 결과 ──────────────────────────────────────────────────── */

  function showResult() {
    var result = computeScore();
    var grade = gradeFor(result.score);

    dom.scoreValue.textContent = String(result.score);
    dom.gaugeFill.className = "gauge-fill " + fillClass(result.score);
    dom.scoreBlock.className = "score-block r-" + grade.key;
    dom.gradeChip.className = "grade-chip grade-" + grade.key;
    dom.gradeChip.textContent = grade.label;
    dom.gradeHeadline.textContent = grade.headline;
    dom.gradeDesc.textContent = grade.desc;

    dom.resultMeta.innerHTML = "";
    dom.resultMeta.appendChild(make("span", "pill", "응답 " + D.QUESTIONS.length + "문항"));
    if (result.na > 0) dom.resultMeta.appendChild(make("span", "pill", "해당 없음 " + result.na));
    var failing = D.QUESTIONS.filter(function (q) {
      var v = answerValue(q.id);
      return typeof v === "number" && v < 1;
    }).length;
    dom.resultMeta.appendChild(make("span", "pill", "보완할 항목 " + failing + "개"));

    renderGroups();
    renderTop(failing);
    renderRisks(failing);
    renderAnswers();

    dom.resultView.hidden = false;
    dom.diagnoseSetup.hidden = true;
    var hero = $("hero");
    if (hero) hero.hidden = true;

    var target = dom.gradeHeadline;
    target.setAttribute("tabindex", "-1");
    try {
      target.focus({ preventScroll: true });
    } catch (err) {
      target.focus();
    }
    var smooth = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    dom.resultView.scrollIntoView({ behavior: smooth ? "smooth" : "auto", block: "start" });
  }

  function hideResult() {
    dom.resultView.hidden = true;
    dom.diagnoseSetup.hidden = false;
    var hero = $("hero");
    if (hero) {
      hero.hidden = false;
      hero.scrollIntoView({ behavior: "auto", block: "start" });
    }
  }

  function renderGroups() {
    dom.groupBars.innerHTML = "";
    D.GROUPS.forEach(function (group) {
      var total = 0;
      var weight = 0;
      group.qids.forEach(function (qid) {
        var q = questionOf(qid);
        if (!q) return;
        var v = answerValue(qid);
        if (typeof v !== "number") return;
        total += q.weight * v;
        weight += q.weight;
      });
      var pct = weight > 0 ? Math.round((total / weight) * 100) : 0;

      var row = make("div", "group-row");
      row.appendChild(make("strong", null, group.label));
      row.appendChild(make("em", null, weight > 0 ? pct + "점" : "–"));
      var bar = make("div", "progress");
      bar.appendChild(make("div", "progress-fill " + fillClass(pct)));
      row.appendChild(bar);
      row.appendChild(make("span", "group-desc", group.desc));
      dom.groupBars.appendChild(row);
    });
  }

  function renderTop(failing) {
    dom.topActions.innerHTML = "";
    var candidates = [];
    D.QUESTIONS.forEach(function (q) {
      var v = answerValue(q.id);
      if (typeof v !== "number" || v >= 1) return;
      candidates.push({ q: q, v: v, gap: q.weight * (1 - v) });
    });
    candidates.sort(function (a, b) {
      return b.gap - a.gap;
    });
    var top = candidates.slice(0, 3);

    dom.topSub.textContent =
      failing > 0
        ? "점수를 가장 많이 올릴 수 있는 순서입니다. 위에서부터 처리해 보세요."
        : "지금 응답 기준으로는 급한 항목이 없습니다.";

    if (top.length === 0) {
      var empty = make("div", "top-empty");
      empty.appendChild(icon("ic-check", 18));
      empty.appendChild(make("span", null, "기본 의무를 모두 갖추고 있어요. 6개월 뒤 다시 점검해 보세요."));
      dom.topActions.appendChild(empty);
      return;
    }

    top.forEach(function (entry, idx) {
      var item = make("div", "top-item");
      item.appendChild(make("span", "top-rank", String(idx + 1)));

      var body = make("div", "top-body");
      body.appendChild(make("strong", null, entry.q.fix.action));
      body.appendChild(make("p", null, "현재 응답: " + answerLabel(entry.q.id)));

      var ref = make("div", "top-ref");
      var tag = make("span", "risk-tag t-" + tagClass(entry.q.risk.tag), entry.q.risk.tag);
      ref.appendChild(tag);
      if (entry.q.fix.template) {
        var link = make("button", "link-btn");
        link.type = "button";
        link.appendChild(make("span", null, "템플릿에 반영"));
        link.appendChild(icon("ic-arrow", 12));
        link.addEventListener("click", function () {
          goTemplate();
        });
        ref.appendChild(link);
      } else {
        ref.appendChild(make("span", "risk-tag", entry.q.risk.article));
      }
      body.appendChild(ref);

      item.appendChild(body);
      dom.topActions.appendChild(item);
    });
  }

  function tagClass(tag) {
    if (tag === "형사") return "crim";
    if (tag === "과징금") return "penalty";
    return "fine";
  }

  function renderRisks(failing) {
    dom.riskList.innerHTML = "";
    var rows = D.QUESTIONS.filter(function (q) {
      var v = answerValue(q.id);
      return typeof v === "number" && v < 1;
    }).sort(function (a, b) {
      return b.weight - a.weight;
    });

    if (rows.length === 0) {
      dom.riskIntro.textContent = "현재 응답 기준으로 법령상 의무를 놓친 항목이 확인되지 않았습니다.";
      var none = make("div", "risk-empty", "다만 응답하지 않은 사실이 실제와 다를 수 있으니, 처리방침과 실제 처리 내용을 한 번 대조해 보세요.");
      dom.riskList.appendChild(none);
      return;
    }

    dom.riskIntro.textContent =
      "법령상 의무를 다하지 못한 항목이 " +
      rows.length +
      "개입니다. 2026년 9월 11일부터 반복적이거나 중대한 위반에는 전체 매출액의 최대 10% 과징금이 적용될 수 있습니다.";

    rows.forEach(function (q) {
      var row = make("div", "risk-row");
      row.appendChild(make("span", "risk-tag t-" + tagClass(q.risk.tag), q.risk.tag));
      var body = make("div", "risk-body");
      body.appendChild(make("strong", null, q.risk.title));
      body.appendChild(make("p", null, q.risk.penalty));
      body.appendChild(make("p", "risk-law", q.risk.article));
      row.appendChild(body);
      dom.riskList.appendChild(row);
    });
  }

  function renderAnswers() {
    dom.answerSummary.innerHTML = "";
    D.QUESTIONS.forEach(function (q, idx) {
      var v = answerValue(q.id);
      var row = make("div", "answer-row");
      row.appendChild(make("span", null, idx + 1 + ". " + q.title));
      var b = make("b", null, answerLabel(q.id));
      if (v === 0) b.className = "a-no";
      else if (v === 0.5) b.className = "a-part";
      else if (v === null) b.className = "a-na";
      row.appendChild(b);
      dom.answerSummary.appendChild(row);
    });
  }

  /* ── 템플릿 ────────────────────────────────────────────────── */

  function defaultForm(typeId) {
    var t = typeOf(typeId) || D.TYPES[0];
    return {
      name: t.defaultName,
      service: t.defaultService,
      type: t.id,
      officer: "",
      phone: t.defaultPhone,
      email: t.defaultEmail,
      homepage: t.defaultHomepage,
      items: t.defaultItems.slice(),
      vendors: t.defaultVendors.slice(),
      retention: t.defaultRetention || "withdraw",
      marketing: t.defaultMarketing,
      cookies: t.defaultCookies,
      effectiveDate: D.META.updated,
    };
  }

  function availableItems(typeId) {
    var t = typeOf(typeId);
    var ids = t ? (t.formItems || t.defaultItems).slice() : [];
    return ids
      .map(function (id) {
        return byId(D.ITEMS, id);
      })
      .filter(Boolean);
  }

  function orderedVendors(typeId) {
    var t = typeOf(typeId);
    var first = t ? t.defaultVendors.slice() : [];
    var rest = D.VENDORS.filter(function (v) {
      return first.indexOf(v.id) === -1;
    });
    return first
      .map(function (id) {
        return byId(D.VENDORS, id);
      })
      .filter(Boolean)
      .concat(rest);
  }

  function initTemplateForm() {
    var t = typeOf(state.typeId) || D.TYPES[0];
    state.form = defaultForm(t.id);

    var typeSelect = $("fType");
    typeSelect.innerHTML = "";
    D.TYPES.forEach(function (type) {
      var opt = make("option", null, type.name);
      opt.value = type.id;
      typeSelect.appendChild(opt);
    });
    typeSelect.value = t.id;

    var ret = $("fRetention");
    ret.innerHTML = "";
    [
      ["withdraw", "탈퇴·이용 종료 시까지 (권장)"],
      ["1y", "마지막 이용 후 1년"],
      ["3y", "마지막 이용 후 3년"],
    ].forEach(function (pair) {
      var opt = make("option", null, pair[1]);
      opt.value = pair[0];
      ret.appendChild(opt);
    });
    ret.value = state.form.retention;

    $("fName").value = state.form.name;
    $("fService").value = state.form.service;
    $("fPhone").value = state.form.phone;
    $("fEmail").value = state.form.email;
    $("fHomepage").value = state.form.homepage;
    $("fOfficer").value = state.form.officer;
    $("fMarketing").checked = state.form.marketing;
    $("fCookies").checked = state.form.cookies;

    renderItemChips();
    renderVendorChips();
    renderDoc();
  }

  function renderItemChips() {
    var box = $("itemChips");
    box.innerHTML = "";
    availableItems(state.form.type).forEach(function (item) {
      var chip = make("button", "chip");
      chip.type = "button";
      chip.setAttribute("aria-pressed", state.form.items.indexOf(item.id) !== -1 ? "true" : "false");
      chip.classList.toggle("is-on", state.form.items.indexOf(item.id) !== -1);
      chip.appendChild(make("span", null, item.label));
      chip.appendChild(make("small", null, item.required ? "필수" : "선택"));
      chip.addEventListener("click", function () {
        var idx = state.form.items.indexOf(item.id);
        if (idx === -1) state.form.items.push(item.id);
        else state.form.items.splice(idx, 1);
        renderItemChips();
        renderDoc();
      });
      box.appendChild(chip);
    });
  }

  function renderVendorChips() {
    var box = $("vendorChips");
    box.innerHTML = "";
    orderedVendors(state.form.type).forEach(function (vendor) {
      var on = state.form.vendors.indexOf(vendor.id) !== -1;
      var chip = make("button", "chip");
      chip.type = "button";
      chip.setAttribute("aria-pressed", on ? "true" : "false");
      chip.classList.toggle("is-on", on);
      chip.appendChild(make("span", null, vendor.name));
      chip.addEventListener("click", function () {
        var idx = state.form.vendors.indexOf(vendor.id);
        if (idx === -1) state.form.vendors.push(vendor.id);
        else state.form.vendors.splice(idx, 1);
        renderVendorChips();
        renderDoc();
      });
      box.appendChild(chip);
    });
  }

  function syncFormFromInputs() {
    state.form.name = $("fName").value;
    state.form.service = $("fService").value;
    state.form.officer = $("fOfficer").value;
    state.form.phone = $("fPhone").value;
    state.form.email = $("fEmail").value;
    state.form.homepage = $("fHomepage").value;
    state.form.retention = $("fRetention").value;
    state.form.marketing = $("fMarketing").checked;
    state.form.cookies = $("fCookies").checked;
    state.form.type = $("fType").value;
  }

  function onTypeChange() {
    var next = $("fType").value;
    var prevDefaults = defaultForm(state.form.type);
    var nextDefaults = defaultForm(next);
    syncFormFromInputs();

    /* 사용자가 직접 고친 값은 유지하고, 예시 기본값만 새 유형에 맞게 바꿉니다. */
    ["name", "service", "phone", "email", "homepage"].forEach(function (key) {
      var input = $("f" + key.charAt(0).toUpperCase() + key.slice(1));
      if (!input) return;
      if (!input.value || input.value === prevDefaults[key]) {
        input.value = nextDefaults[key];
        state.form[key] = nextDefaults[key];
      }
    });

    state.form.type = next;
    state.form.items = nextDefaults.items.slice();
    state.form.vendors = nextDefaults.vendors.slice();
    state.form.marketing = nextDefaults.marketing;
    state.form.cookies = nextDefaults.cookies;
    $("fRetention").value = state.form.retention;
    $("fMarketing").checked = state.form.marketing;
    $("fCookies").checked = state.form.cookies;

    renderItemChips();
    renderVendorChips();
    renderDoc();
    toast("유형에 맞게 항목과 업체를 다시 골랐어요.");
  }

  function renderDoc() {
    if (!state.form) return;
    var cfg = {
      name: state.form.name.trim(),
      service: state.form.service.trim(),
      type: state.form.type,
      officer: state.form.officer.trim(),
      phone: state.form.phone.trim(),
      email: state.form.email.trim(),
      homepage: state.form.homepage.trim(),
      items: state.form.items,
      vendors: state.form.vendors,
      retention: state.form.retention,
      marketing: state.form.marketing,
      cookies: state.form.cookies,
      effectiveDate: state.form.effectiveDate,
    };

    var doc = state.doc === "policy" ? D.buildPolicy(cfg) : D.buildConsent(cfg);
    var paper = dom.docPreview;
    paper.innerHTML = "";

    var head = make("div", "paper-head");
    head.appendChild(make("h1", "paper-title", doc.title));
    head.appendChild(make("div", "paper-meta", doc.meta));
    paper.appendChild(head);

    doc.sections.forEach(function (section) {
      var sec = make("section", "paper-section");
      if (section.h) sec.appendChild(make("h3", null, section.h));

      (section.paras || []).forEach(function (text) {
        if (text) sec.appendChild(make("p", null, text));
      });

      if (section.bullets) {
        var ul = make("ul");
        section.bullets.forEach(function (text) {
          ul.appendChild(make("li", null, text));
        });
        sec.appendChild(ul);
      }

      if (section.inline) {
        var iu = make("ul");
        section.inline.forEach(function (text) {
          iu.appendChild(make("li", null, text));
        });
        sec.appendChild(iu);
      }

      if (section.table) {
        var table = make("table");
        if (section.table.widths) {
          var colgroup = make("colgroup");
          section.table.widths.forEach(function (w) {
            var col = make("col");
            col.setAttribute("span", "1");
            colgroup.appendChild(col);
            col.className = "w";
            col.style.width = w;
          });
          table.appendChild(colgroup);
        }
        var thead = make("thead");
        var tr = make("tr");
        section.table.head.forEach(function (text) {
          tr.appendChild(make("th", null, text));
        });
        thead.appendChild(tr);
        table.appendChild(thead);
        var tbody = make("tbody");
        section.table.rows.forEach(function (cells) {
          var row = make("tr");
          cells.forEach(function (text) {
            row.appendChild(make("td", null, text));
          });
          tbody.appendChild(row);
        });
        table.appendChild(tbody);
        sec.appendChild(table);
      }

      if (section.checkboxes) {
        var box = make("div", "check-group");
        section.checkboxes.forEach(function (text) {
          var line = make("div", "check-line");
          line.appendChild(make("span", "checkbox"));
          line.appendChild(make("span", null, text));
          box.appendChild(line);
        });
        sec.appendChild(box);
      }

      (section.after || []).forEach(function (text) {
        sec.appendChild(make("p", null, text));
      });

      paper.appendChild(sec);
    });

    if (doc.notice) paper.appendChild(make("p", "paper-notice", doc.notice));

    var count = D.documentToText(doc).replace(/\s+/g, " ").length;
    $("previewNote").textContent =
      "약 " + count.toLocaleString("ko-KR") + "자 · 문서 기준일 " + D.META.updated + " · 초안이므로 실제 처리 내용과 대조해 주세요.";
  }

  function docText() {
    var cfg = {
      name: state.form.name.trim(),
      service: state.form.service.trim(),
      type: state.form.type,
      officer: state.form.officer.trim(),
      phone: state.form.phone.trim(),
      email: state.form.email.trim(),
      homepage: state.form.homepage.trim(),
      items: state.form.items,
      vendors: state.form.vendors,
      retention: state.form.retention,
      marketing: state.form.marketing,
      cookies: state.form.cookies,
      effectiveDate: state.form.effectiveDate,
    };
    return D.documentToText(state.doc === "policy" ? D.buildPolicy(cfg) : D.buildConsent(cfg));
  }

  function copyText(text, done) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done, function () {
        fallbackCopy(text, done);
      });
    } else {
      fallbackCopy(text, done);
    }
  }

  function fallbackCopy(text, done) {
    var area = document.createElement("textarea");
    area.value = text;
    area.setAttribute("readonly", "");
    area.style.position = "fixed";
    area.style.left = "-9999px";
    document.body.appendChild(area);
    area.select();
    var ok = false;
    try {
      ok = document.execCommand("copy");
    } catch (err) {
      ok = false;
    }
    document.body.removeChild(area);
    if (ok) done();
    else toast("복사가 막혀 있어요. txt 저장을 이용해 주세요.");
  }

  function safeName(text) {
    return (text || "문서").replace(/[\\/:*?"<>|\s]+/g, "_").slice(0, 40);
  }

  function downloadDoc() {
    var name = state.doc === "policy" ? "개인정보처리방침" : "개인정보_수집이용_동의서";
    var blob = new Blob(["\ufeff" + docText()], { type: "text/plain;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = safeName((state.form.name || "서비스") + "_" + name) + ".txt";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.setTimeout(function () {
      URL.revokeObjectURL(url);
    }, 1500);
    toast("txt 파일로 저장했어요.");
  }

  function printDoc() {
    document.body.classList.add("print-doc");
    window.print();
    window.setTimeout(function () {
      document.body.classList.remove("print-doc");
    }, 800);
  }

  function printResult() {
    document.body.classList.add("print-result");
    window.print();
    window.setTimeout(function () {
      document.body.classList.remove("print-result");
    }, 800);
  }

  function setDoc(kind) {
    state.doc = kind;
    $("docTabPolicy").classList.toggle("is-active", kind === "policy");
    $("docTabConsent").classList.toggle("is-active", kind === "consent");
    $("docTabPolicy").setAttribute("aria-selected", kind === "policy" ? "true" : "false");
    $("docTabConsent").setAttribute("aria-selected", kind === "consent" ? "true" : "false");
    renderDoc();
  }

  function goTemplate() {
    if (state.typeId && state.form && state.form.type !== state.typeId) {
      $("fType").value = state.typeId;
      onTypeChange();
    }
    setTab("template");
    toast("진단한 유형으로 초안을 준비했어요.");
  }

  /* ── 요금제 ────────────────────────────────────────────────── */

  function renderPlans() {
    dom.planGrid.innerHTML = "";
    D.PLANS.forEach(function (plan) {
      var card = make("article", "plan-card" + (plan.highlight ? " is-featured" : ""));
      if (plan.highlight) card.appendChild(make("span", "plan-badge", "추천"));
      card.appendChild(make("span", "plan-name", plan.name));
      card.appendChild(make("div", "plan-price", plan.price));
      card.appendChild(make("span", "plan-unit", plan.unit));
      card.appendChild(make("p", "plan-desc", plan.desc));

      var ul = make("ul", "plan-features");
      plan.features.forEach(function (text) {
        var li = make("li");
        li.appendChild(icon("ic-check", 14));
        li.appendChild(make("span", null, text));
        ul.appendChild(li);
      });
      card.appendChild(ul);

      var cta = make("button", "btn " + (plan.highlight ? "btn-primary" : "btn-ghost"), plan.cta);
      cta.type = "button";
      cta.addEventListener("click", function () {
        if (plan.id === "free") {
          setTab("diagnose");
          return;
        }
        var select = $("aPlan");
        if (select) select.value = plan.id;
        var target = $("applyForm");
        if (target) {
          target.scrollIntoView({
            behavior: window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth",
            block: "center",
          });
          var nameInput = $("aName");
          if (nameInput) nameInput.focus({ preventScroll: true });
        }
        if (plan.id !== "free") toast(plan.name + " 신청서를 열었어요.");
      });
      card.appendChild(cta);

      dom.planGrid.appendChild(card);
    });
  }

  function renderCompare() {
    var body = $("compareBody");
    body.innerHTML = "";
    D.COMPARE.forEach(function (row) {
      var tr = make("tr");
      tr.appendChild(make("td", null, row.label));
      ["free", "standard", "audit"].forEach(function (key) {
        var td = make("td");
        var value = row[key];
        if (value === true) {
          var yes = make("span", "yes");
          yes.appendChild(icon("ic-check", 12));
          td.appendChild(yes);
        } else if (value === false) {
          td.appendChild(make("span", "no", "–"));
        } else {
          td.appendChild(make("span", "txt", String(value)));
        }
        tr.appendChild(td);
      });
      body.appendChild(tr);
    });
  }

  function initApplyForm() {
    var typeSelect = $("aType");
    typeSelect.innerHTML = "";
    D.TYPES.forEach(function (type) {
      var opt = make("option", null, type.name);
      opt.value = type.id;
      typeSelect.appendChild(opt);
    });
    typeSelect.value = state.typeId || D.TYPES[0].id;

    var planSelect = $("aPlan");
    planSelect.innerHTML = "";
    D.PLANS.forEach(function (plan) {
      var opt = make("option", null, plan.name + " · " + plan.price);
      opt.value = plan.id;
      planSelect.appendChild(opt);
    });
    planSelect.value = "standard";
  }

  function validateApply() {
    var name = $("aName").value.trim();
    var phone = $("aPhone").value.replace(/[^0-9]/g, "");
    var email = $("aEmail").value.trim();
    if (name.length < 2) return "이름을 입력해 주세요.";
    if (phone.length < 9) return "연락처를 정확히 입력해 주세요.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return "이메일 주소를 확인해 주세요.";
    if (!$("aAgree").checked) return "신청 응대를 위한 정보 수집에 동의해 주세요.";
    return "";
  }

  function submitApply(event) {
    event.preventDefault();
    var error = validateApply();
    var box = $("applyError");
    if (error) {
      box.textContent = error;
      box.hidden = false;
      return;
    }
    box.hidden = true;

    var plan = byId(D.PLANS, $("aPlan").value);
    var type = typeOf($("aType").value);
    var now = new Date();
    var receipt =
      "PC-" +
      now.getFullYear() +
      String(now.getMonth() + 1).padStart(2, "0") +
      String(now.getDate()).padStart(2, "0") +
      "-" +
      String(Math.floor(Math.random() * 9000) + 1000);

    var record = {
      receipt: receipt,
      name: $("aName").value.trim(),
      phone: $("aPhone").value.trim(),
      email: $("aEmail").value.trim(),
      type: type ? type.name : "",
      plan: plan ? plan.name : "",
      message: $("aMessage").value.trim(),
      at: now.toISOString(),
    };

    try {
      var list = JSON.parse(window.localStorage.getItem(APPLY_KEY) || "[]");
      if (!Array.isArray(list)) list = [];
      list.push(record);
      window.localStorage.setItem(APPLY_KEY, JSON.stringify(list.slice(-20)));
    } catch (err) {
      /* 저장이 막힌 브라우저에서는 조용히 넘어갑니다. */
    }

    $("applyDoneMsg").textContent =
      record.name + "님, " + (plan ? plan.name : "상담") + " 신청이 접수됐습니다. 영업일 1일 안에 " + record.email + "로 안내드릴게요.";
    var meta = $("applyDoneMeta");
    meta.innerHTML = "";
    [
      ["접수번호", receipt],
      ["사업자 유형", record.type],
      ["희망 플랜", record.plan],
      ["연락처", record.phone],
    ].forEach(function (pair) {
      var row = make("div");
      row.appendChild(make("span", null, pair[0]));
      row.appendChild(make("b", null, pair[1]));
      meta.appendChild(row);
    });

    $("applyForm").hidden = true;
    $("applyDone").hidden = false;
    toast("접수번호 " + receipt + "로 접수했어요.");
  }

  function resetApply() {
    $("applyDone").hidden = true;
    $("applyForm").hidden = false;
    $("aMessage").value = "";
    $("aAgree").checked = false;
    $("aName").focus();
  }

  function renderFaq() {
    dom.faqList.innerHTML = "";
    D.FAQ.forEach(function (item) {
      var details = make("details", "faq-item");
      var summary = make("summary");
      summary.appendChild(make("span", null, item.q));
      summary.appendChild(icon("ic-chevron", 18));
      details.appendChild(summary);
      details.appendChild(make("p", null, item.a));
      dom.faqList.appendChild(details);
    });
  }

  function renderLaws() {
    dom.lawLinks.innerHTML = "";
    D.LAWS.forEach(function (law) {
      var a = make("a");
      a.href = law.url;
      a.target = "_blank";
      a.rel = "noopener noreferrer";
      a.appendChild(make("span", null, law.name));
      var note = make("span", null, law.note);
      a.appendChild(note);
      dom.lawLinks.appendChild(a);
    });
  }

  /* ── 초기화 ────────────────────────────────────────────────── */

  function cacheDom() {
    dom.toast = $("toast");
    dom.typeGrid = $("typeGrid");
    dom.questionList = $("questionList");
    dom.answeredCount = $("answeredCount");
    dom.progressFill = $("progressFill");
    dom.panelHint = $("panelHint");
    dom.btnResult = $("btnResult");
    dom.resultView = $("resultView");
    dom.diagnoseSetup = $("diagnoseSetup");
    dom.scoreValue = $("scoreValue");
    dom.gaugeFill = $("gaugeFill");
    dom.scoreBlock = $("scoreBlock");
    dom.gradeChip = $("gradeChip");
    dom.gradeHeadline = $("gradeHeadline");
    dom.gradeDesc = $("gradeDesc");
    dom.resultMeta = $("resultMeta");
    dom.groupBars = $("groupBars");
    dom.topActions = $("topActions");
    dom.topSub = $("topSub");
    dom.riskIntro = $("riskIntro");
    dom.riskList = $("riskList");
    dom.answerSummary = $("answerSummary");
    dom.docPreview = $("docPreview");
    dom.planGrid = $("planGrid");
    dom.faqList = $("faqList");
    dom.lawLinks = $("lawLinks");
  }

  function restore() {
    var saved = readStore();
    if (saved && saved.answers && typeof saved.answers === "object") {
      var typeOk = saved.typeId && typeOf(saved.typeId);
      state.typeId = typeOk ? saved.typeId : null;
      state.answers = {};
      D.QUESTIONS.forEach(function (q) {
        var key = saved.answers[q.id];
        if (!key) return;
        for (var i = 0; i < q.options.length; i += 1) {
          if (q.options[i].key === key) {
            state.answers[q.id] = key;
            return;
          }
        }
      });
    }
  }

  function applyRestoredUI() {
    if (!state.typeId) return;
    syncTypes();
    Object.keys(state.answers).forEach(function (qid) {
      var item = dom.questionList.querySelector('[data-qid="' + qid + '"]');
      if (!item) return;
      var key = state.answers[qid];
      item.classList.add("is-answered");
      var buttons = item.querySelectorAll(".opt-btn");
      for (var i = 0; i < buttons.length; i += 1) {
        var on = buttons[i].dataset.value === key;
        buttons[i].classList.toggle("is-on", on);
        buttons[i].setAttribute("aria-pressed", on ? "true" : "false");
      }
    });
    updateProgress();
    if (answeredCount() > 0) toast("이전에 하던 응답을 불러왔어요.");
  }

  function bindTabs() {
    var tabs = document.querySelectorAll(".tab");
    for (var i = 0; i < tabs.length; i += 1) {
      tabs[i].addEventListener("click", function () {
        setTab(this.dataset.tab);
      });
    }

    var goButtons = document.querySelectorAll("[data-go]");
    for (var g = 0; g < goButtons.length; g += 1) {
      goButtons[g].addEventListener("click", function () {
        setTab(this.dataset.go);
      });
    }

    $("brandLink").addEventListener("click", function (e) {
      if (state.tab === "diagnose") {
        e.preventDefault();
        window.scrollTo({ top: 0, behavior: "smooth" });
      }
    });
  }

  function bindTemplate() {
    var inputs = ["fName", "fService", "fOfficer", "fPhone", "fEmail", "fHomepage"];
    inputs.forEach(function (id) {
      var el = $(id);
      el.addEventListener("input", function () {
        syncFormFromInputs();
        renderDoc();
      });
    });

    $("fRetention").addEventListener("change", function () {
      syncFormFromInputs();
      renderDoc();
    });

    $("fMarketing").addEventListener("change", function () {
      syncFormFromInputs();
      renderDoc();
    });

    $("fCookies").addEventListener("change", function () {
      syncFormFromInputs();
      renderDoc();
    });

    $("fType").addEventListener("change", onTypeChange);

    $("btnResetItems").addEventListener("click", function () {
      state.form.items = (typeOf(state.form.type) || D.TYPES[0]).defaultItems.slice();
      renderItemChips();
      renderDoc();
      toast("수집 항목을 기본값으로 돌렸어요.");
    });

    $("btnResetVendors").addEventListener("click", function () {
      state.form.vendors = (typeOf(state.form.type) || D.TYPES[0]).defaultVendors.slice();
      renderVendorChips();
      renderDoc();
      toast("위탁 업체를 기본값으로 돌렸어요.");
    });

    $("docTabPolicy").addEventListener("click", function () {
      setDoc("policy");
    });
    $("docTabConsent").addEventListener("click", function () {
      setDoc("consent");
    });

    $("btnCopyDoc").addEventListener("click", function () {
      copyText(docText(), function () {
        toast("문서를 복사했어요.");
      });
    });

    $("btnDownloadDoc").addEventListener("click", downloadDoc);
    $("btnPrintDoc").addEventListener("click", printDoc);
  }

  function bindResult() {
    dom.btnResult.addEventListener("click", showResult);
    $("btnRetry").addEventListener("click", hideResult);
    $("btnToTemplate").addEventListener("click", goTemplate);
    $("btnPrintResult").addEventListener("click", printResult);
  }

  function bindApply() {
    $("applyForm").addEventListener("submit", submitApply);
    $("btnApplyAgain").addEventListener("click", resetApply);
  }

  function init() {
    cacheDom();
    restore();
    renderTypes();
    renderQuestions();
    bindTabs();
    bindTemplate();
    bindResult();
    bindApply();
    renderPlans();
    renderCompare();
    renderFaq();
    renderLaws();
    initApplyForm();
    initTemplateForm();
    applyRestoredUI();

    var hash = (window.location.hash || "").replace("#", "");
    var initial = ["diagnose", "template", "pricing"].indexOf(hash) !== -1 ? hash : "diagnose";
    setTab(initial, { silent: true });
    updateProgress();

    window.addEventListener("hashchange", function () {
      var next = window.location.hash.replace("#", "");
      if (["diagnose", "template", "pricing"].indexOf(next) !== -1 && next !== state.tab) {
        setTab(next, { silent: true });
      }
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
