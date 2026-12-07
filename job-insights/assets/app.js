/* 보안채용 인덱스 — 화면 로직
   data/insights_data.js 의 window.JOB_INSIGHTS 만 읽어 화면을 그린다. 서버 호출 없음. */
(function () {
  "use strict";

  var DATA = window.JOB_INSIGHTS;
  var DIM = DATA && DATA.dimensions;
  var PALETTE = ["#3182f6", "#5b9bf8", "#7fb3fa", "#a5c9fb", "#c9defc", "#e0ecfe", "#d5dde6", "#c2ccd8", "#b0b8c1", "#9aa4af"];
  var EXP_COLORS = ["#1b64da", "#3182f6", "#5b9bf8", "#8ddcf0", "#b0b8c1", "#d5dde6"];

  var state = { scope: "active", cat: -1, exp: -1, reg: -1, kind: "all", view: "dash" };

  function $(sel, root) { return (root || document).querySelector(sel); }
  function fmt(n) { return Number(n).toLocaleString("ko-KR"); }
  function share(n, total) { return total ? Math.round((n / total) * 1000) / 10 : 0; }
  function has(mask, i) { return ((mask >> i) & 1) === 1; }

  function el(tag, cls, text) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (text !== undefined && text !== null) node.textContent = text;
    return node;
  }

  function clear(node) { while (node.firstChild) node.removeChild(node.firstChild); }

  function emptyBox(msg) {
    var p = el("p", "card__empty", msg);
    p.style.padding = "18px 0";
    p.style.fontSize = "13px";
    p.style.color = "#8b95a1";
    return p;
  }

  /* ---------------- 필터 ---------------- */
  function filtered() {
    return DATA.postings.filter(function (p) {
      if (state.scope === "active" && !p.a) return false;
      if (state.cat >= 0 && !has(p.c, state.cat)) return false;
      if (state.exp >= 0 && p.e !== state.exp) return false;
      if (state.reg >= 0 && p.r !== state.reg) return false;
      return true;
    });
  }

  function activeRows() { return DATA.postings.filter(function (p) { return p.a; }); }

  function countList(rows, list, match) {
    var counts = list.map(function () { return 0; });
    rows.forEach(function (p) {
      for (var i = 0; i < list.length; i++) {
        if (match(p, i)) counts[i] += 1;
      }
    });
    return counts;
  }

  function withShare(list, counts, total) {
    return list.map(function (item, i) {
      return { id: item.id, label: item.label, count: counts[i], pct: share(counts[i], total), kind: item.kind };
    });
  }

  function sortDesc(items) {
    return items.slice().sort(function (a, b) { return b.count - a.count || a.label.localeCompare(b.label); });
  }

  /* ---------------- 공통 조각 ---------------- */
  function barRow(item, max, total, muted) {
    var row = el("div", "bar" + (muted ? " bar--muted" : ""));
    row.appendChild(el("span", "bar__label", item.label));
    var val = el("span", "bar__value", fmt(item.count));
    if (total) {
      var small = el("span", null, item.pct + "%");
      val.appendChild(small);
    }
    row.appendChild(val);
    var track = el("span", "bar__track");
    var fill = el("span", "bar__fill");
    fill.style.width = (max ? Math.max(item.count / max * 100, item.count ? 2 : 0) : 0) + "%";
    track.appendChild(fill);
    row.appendChild(track);
    return row;
  }

  function donut(items, total, centerLabel) {
    var wrap = el("div", "donut-wrap");
    var box = el("div", "donut");
    var size = 148, r = 60, cx = 74, cy = 74, circ = 2 * Math.PI * r;
    var svgNS = "http://www.w3.org/2000/svg";
    var svg = document.createElementNS(svgNS, "svg");
    svg.setAttribute("viewBox", "0 0 " + size + " " + size);
    svg.setAttribute("role", "img");
    svg.setAttribute("aria-label", centerLabel + " 구성: " + items.map(function (i) { return i.label + " " + i.count + "건"; }).join(", "));

    var bg = document.createElementNS(svgNS, "circle");
    bg.setAttribute("cx", cx); bg.setAttribute("cy", cy); bg.setAttribute("r", r);
    bg.setAttribute("fill", "none"); bg.setAttribute("stroke", "#f2f4f6"); bg.setAttribute("stroke-width", "16");
    svg.appendChild(bg);

    var offset = 0;
    items.forEach(function (item, i) {
      if (!item.count) return;
      var seg = document.createElementNS(svgNS, "circle");
      var len = total ? (item.count / total) * circ : 0;
      seg.setAttribute("cx", cx); seg.setAttribute("cy", cy); seg.setAttribute("r", r);
      seg.setAttribute("fill", "none");
      seg.setAttribute("stroke", item.color || PALETTE[i % PALETTE.length]);
      seg.setAttribute("stroke-width", "16");
      seg.setAttribute("stroke-dasharray", len + " " + (circ - len));
      seg.setAttribute("stroke-dashoffset", String(-offset));
      seg.setAttribute("stroke-linecap", "butt");
      svg.appendChild(seg);
      offset += len;
    });

    box.appendChild(svg);
    var mid = el("div", "donut__mid");
    mid.appendChild(el("span", "donut__num", fmt(total)));
    mid.appendChild(el("span", "donut__cap", centerLabel));
    box.appendChild(mid);
    wrap.appendChild(box);

    var legend = el("div", "legend");
    items.forEach(function (item, i) {
      if (!item.count) return;
      var row = el("div", "legend__row");
      var dot = el("span", "legend__dot");
      dot.style.background = "#" + (item.color ? item.color.replace("#", "") : PALETTE[i % PALETTE.length].replace("#", ""));
      row.appendChild(dot);
      row.appendChild(el("span", "legend__label", item.label));
      var v = el("span", "legend__val", fmt(item.count));
      v.appendChild(el("span", null, item.pct + "%"));
      row.appendChild(v);
      legend.appendChild(row);
    });
    wrap.appendChild(legend);
    return wrap;
  }

  /* ---------------- KPI·인사이트 ---------------- */
  function renderFilterCount(rows) {
    var total = state.scope === "active" ? DATA.meta.active : DATA.meta.total;
    var label = state.scope === "active" ? "활성 공고" : "누적 수집 공고";
    var box = $("#filter-count");
    clear(box);
    if (rows.length === total) {
      box.appendChild(document.createTextNode(label + " " + fmt(total) + "건 전체 표시 중"));
    } else {
      box.appendChild(document.createTextNode(label + " " + fmt(total) + "건 중 "));
      box.appendChild(el("b", null, fmt(rows.length) + "건"));
      box.appendChild(document.createTextNode(" 표시 중"));
    }
    var f = [];
    if (state.cat >= 0) f.push(DIM.categories[state.cat].label);
    if (state.exp >= 0) f.push(DIM.experience[state.exp].label);
    if (state.reg >= 0) f.push(DIM.regions[state.reg].label);
    if (f.length) box.appendChild(document.createTextNode(" · " + f.join(" / ")));
  }

  function renderKpis(rows) {
    var box = $("#kpis");
    clear(box);
    var companies = {};
    var dueSoon = 0, junior = 0;
    rows.forEach(function (p) {
      if (state.scope === "all" || p.a) companies[p.co] = 1;
      if (p.a && p.n >= 0 && p.n <= 3) dueSoon += 1;
      if (p.e <= 1) junior += 1;
    });
    var total = rows.length;
    var cards = [
      { label: state.scope === "active" ? "현재 활성 공고" : "누적 수집 공고", value: total, unit: "건", note: state.scope === "active" ? "마감 전·상시 포함" : (DATA.meta.collected_from ? DATA.meta.collected_from.slice(5).replace("-", ".") + " 수집 시작 이후" : "") },
      { label: "3일 내 마감", value: dueSoon, unit: "건", note: !total ? "표시 중인 공고 없음" : (state.scope === "all" ? "활성 공고 기준 · 표시 중 " + fmt(dueSoon) + "건" : "활성 기준 · 표시 중 " + share(dueSoon, total) + "%") },
      { label: "신입·주니어 공고", value: junior, unit: "건", note: total ? "1~3년 이하 요구 " + share(junior, total) + "%" : "-" },
      { label: "모집 기업", value: Object.keys(companies).length, unit: "곳", note: state.scope === "all" ? "누적 공고 기준 중복 제거" : "활성 공고 기준 중복 제거" }
    ];
    cards.forEach(function (c) {
      var card = el("div", "kpi");
      card.appendChild(el("p", "kpi__label", c.label));
      var v = el("p", "kpi__value", fmt(c.value));
      v.appendChild(el("small", null, c.unit));
      card.appendChild(v);
      card.appendChild(el("p", "kpi__note", c.note));
      box.appendChild(card);
    });
  }

  function renderInsights(rows) {
    var box = $("#insights");
    clear(box);
    var total = rows.length;
    if (!total) {
      var li0 = el("li", "insight");
      li0.appendChild(el("p", "insight__k", "조건"));
      li0.appendChild(el("p", "insight__t", "선택한 조건에 맞는 공고가 없습니다. 필터를 초기화해 보세요."));
      box.appendChild(li0);
      return;
    }

    var catCounts = countList(rows, DIM.categories, function (p, i) { return has(p.c, i); });
    var general = idxOf(DIM.categories, "general");
    var topCat = 0;
    catCounts.forEach(function (c, i) {
      if (i === general) return;
      if (catCounts[topCat] < c) topCat = i;
    });

    var multi = rows.filter(function (p) {
      var bits = 0, n = p.p;
      while (n) { bits += n & 1; n >>= 1; }
      return bits >= 2;
    }).length;

    var always = rows.filter(function (p) { return p.d === idxOf(DIM.deadlines, "always"); }).length;
    var expCounts = countList(rows, DIM.experience, function (p, i) { return p.e === i; });
    var topExp = 0;
    expCounts.forEach(function (c, i) { if (c > expCounts[topExp]) topExp = i; });

    var items = [
      { k: "직무 집중", html: "<b>" + DIM.categories[topCat].label + "</b>이 " + fmt(catCounts[topCat]) + "건(" + share(catCounts[topCat], total) + "%)으로 가장 많습니다." },
      { k: "채널 중복", html: "표시 중인 공고 <b>" + fmt(multi) + "건(" + share(multi, total) + "%)</b>이 2개 이상 플랫폼에 같은 공고로 올라와 있습니다." },
      { k: "경력 무게중심", html: "<b>" + DIM.experience[topExp].label + "</b> 요구가 " + share(expCounts[topExp], total) + "%로 가장 두껍고, 상시·채용시 공고는 " + share(always, total) + "%입니다." }
    ];

    items.forEach(function (it) {
      var li = el("li", "insight");
      li.appendChild(el("p", "insight__k", it.k));
      var t = el("p", "insight__t");
      t.innerHTML = it.html;
      li.appendChild(t);
      box.appendChild(li);
    });
  }

  function idxOf(list, id) {
    for (var i = 0; i < list.length; i++) if (list[i].id === id) return i;
    return -1;
  }

  /* ---------------- 카드 ---------------- */
  function renderChannel(rows) {
    var box = $("#chart-channel");
    clear(box);
    var total = rows.length;
    var counts = countList(rows, DIM.platforms.map(function (name, i) { return { id: name, label: name }; }), function (p, i) { return has(p.p, i); });
    var items = DIM.platforms.map(function (name, i) {
      return { id: name, label: name, count: counts[i], pct: share(counts[i], total) };
    }).sort(function (a, b) { return b.count - a.count; });
    var max = items[0] ? items[0].count : 0;
    var foot = $("#channel-foot");
    if (!total) {
      box.appendChild(emptyBox("조건에 맞는 공고가 없습니다."));
      foot.textContent = "";
      return;
    }
    items.forEach(function (it) { box.appendChild(barRow(it, max, total, it.count === 0)); });
    var live = DIM.platforms.filter(function (n, i) { return counts[i] > 0; }).length;
    var multiSum = 0, multiCount = 0;
    rows.forEach(function (p) {
      var bits = 0, n = p.p;
      while (n) { bits += n & 1; n >>= 1; }
      multiSum += bits;
      if (bits >= 2) multiCount += 1;
    });
    foot.textContent = "수집 대상 11곳 가운데 " + live + "곳에 공고가 있습니다. 공고 1건이 평균 " +
      (total ? Math.round(multiSum / total * 10) / 10 : 0) + "개 채널에 게시되며, 2개 이상 채널 동시 게시는 " +
      fmt(multiCount) + "건(" + share(multiCount, total) + "%)입니다.";
  }

  function renderCategories(rows) {
    var box = $("#chart-cat");
    clear(box);
    var total = rows.length;
    if (!total) { box.appendChild(emptyBox("조건에 맞는 공고가 없습니다.")); return; }
    var counts = countList(rows, DIM.categories, function (p, i) { return has(p.c, i); });
    var items = DIM.categories.map(function (c, i) {
      return { id: c.id, label: c.label, count: counts[i], pct: share(counts[i], total) };
    }).filter(function (c) { return c.count > 0; }).sort(function (a, b) { return b.count - a.count; });
    var max = items[0] ? items[0].count : 0;
    items.forEach(function (it) {
      var muted = it.id === "general";
      var row = barRow(it, max, total, muted);
      if (muted) row.title = "다른 직무 신호가 없는 일반 보안 공고";
      if (muted) {
        var note = el("span", "bar__tag", "일반");
        note.style.fontSize = "10px";
        note.style.color = "#b0b8c1";
        note.style.marginLeft = "6px";
        row.querySelector(".bar__label").appendChild(note);
      }
      box.appendChild(row);
    });
  }

  function renderSkills(rows) {
    var box = $("#chart-skill");
    clear(box);
    var total = rows.length;
    var foot = $("#skill-foot");
    if (!total) {
      box.appendChild(emptyBox("조건에 맞는 공고가 없습니다."));
      foot.textContent = "";
      return;
    }
    var counts = countList(rows, DIM.skills, function (p, i) {
      return p.s.indexOf(i) >= 0;
    });
    var items = DIM.skills.map(function (s, i) {
      return { id: s.id, label: s.label, kind: s.kind, count: counts[i], pct: share(counts[i], total) };
    }).filter(function (s) {
      if (state.kind !== "all" && s.kind !== state.kind) return false;
      return s.count > 0;
    }).sort(function (a, b) { return b.count - a.count; }).slice(0, 10);

    if (!items.length) {
      box.appendChild(emptyBox(state.kind === "cert" ? "선택 조건에서 자격증 언급이 없습니다." : "선택 조건에서 도구·기술 언급이 없습니다."));
      foot.textContent = "";
      return;
    }
    var max = items[0].count;
    items.forEach(function (it) {
      var row = barRow(it, max, total, false);
      var tag = el("span", "bar__tag", it.kind === "cert" ? "자격" : "기술");
      tag.style.fontSize = "10px";
      tag.style.color = "#8b95a1";
      tag.style.marginLeft = "6px";
      row.querySelector(".bar__label").appendChild(tag);
      box.appendChild(row);
    });

    if (state.kind === "cert") {
      var zero = DIM.skills.filter(function (s, i) { return s.kind === "cert" && counts[i] === 0; })
        .map(function (s) { return s.label; });
      if (zero.length) {
        var zeroBox = el("p", "skill-zero");
        zeroBox.appendChild(el("span", "skill-zero__k", "0건 "));
        zeroBox.appendChild(document.createTextNode(zero.join(" · ")));
        box.appendChild(zeroBox);
      }
    }

    var withSkill = rows.filter(function (p) { return p.s.length > 0; }).length;
    foot.textContent = "표시 중인 " + fmt(total) + "건 가운데 역량 신호가 적힌 공고는 " + fmt(withSkill) + "건(" + share(withSkill, total) + "%)입니다. 원문 공고 전문을 보관하지 않아 실제 요구사항보다 적게 잡히는 하한선입니다.";
  }

  function renderExperience(rows) {
    var box = $("#chart-exp");
    clear(box);
    var total = rows.length;
    if (!total) { box.appendChild(emptyBox("조건에 맞는 공고가 없습니다.")); return; }
    var counts = countList(rows, DIM.experience, function (p, i) { return p.e === i; });
    var items = DIM.experience.map(function (e, i) {
      return { label: e.label, count: counts[i], pct: share(counts[i], total), color: EXP_COLORS[i % EXP_COLORS.length] };
    }).filter(function (i) { return i.count > 0; });
    box.appendChild(donut(items, total, "공고"));
  }

  function renderRegions(rows) {
    var box = $("#chart-reg");
    clear(box);
    var total = rows.length;
    if (!total) { box.appendChild(emptyBox("조건에 맞는 공고가 없습니다.")); return; }
    var counts = countList(rows, DIM.regions, function (p, i) { return p.r === i; });
    var items = DIM.regions.map(function (r, i) {
      return { id: r.id, label: r.label, count: counts[i], pct: share(counts[i], total) };
    }).filter(function (r) { return r.count > 0; }).sort(function (a, b) { return b.count - a.count; });
    var max = items[0] ? items[0].count : 0;
    items.forEach(function (it) { box.appendChild(barRow(it, max, total, it.id === "unknown")); });
  }

  function renderDue() {
    var box = $("#chart-due");
    clear(box);
    var series = DATA.series.due;
    var max = 0;
    series.forEach(function (d) { if (d.count > max) max = d.count; });

    var bars = el("div", "due__bars");
    var axis = el("div", "due__axis");
    series.forEach(function (d, i) {
      var col = el("div", "due__col" + (d.count === 0 ? " due__col--zero" : "") + (i === 0 && d.count > 0 ? " due__col--today" : ""));
      col.appendChild(el("span", "due__count", d.count ? fmt(d.count) : ""));
      var bar = el("span", "due__bar");
      var pct = max ? (d.count / max) * 100 : 0;
      bar.style.height = (d.count ? Math.max(pct, 3) : 2) + "%";
      col.appendChild(bar);
      bars.appendChild(col);
      var label = i === 0 ? "오늘" : d.date.slice(5).replace("-", "/");
      axis.appendChild(el("span", null, label));
    });

    var stats = el("dl", "due__foot");
    var rows = activeRows();
    var byBucket = {};
    DIM.deadlines.forEach(function (d) { byBucket[d.id] = 0; });
    rows.forEach(function (p) { byBucket[DIM.deadlines[p.d].id] += 1; });
    var entries = [
      { t: "상시·채용시", v: byBucket.always },
      { t: "3일 내 마감", v: byBucket.dday + byBucket.d3 },
      { t: "2주 내 마감", v: byBucket.dday + byBucket.d3 + byBucket.d7 + byBucket.d14 },
      { t: "30일 이후", v: byBucket.later }
    ];
    entries.forEach(function (e) {
      var wrap = el("div", "due__stat");
      wrap.appendChild(el("dt", null, e.t));
      var dd = el("dd", null, fmt(e.v));
      dd.appendChild(el("span", null, "건"));
      wrap.appendChild(dd);
      stats.appendChild(wrap);
    });

    var main = el("div", "due__main");
    main.appendChild(bars);
    main.appendChild(axis);
    box.appendChild(main);
    box.appendChild(stats);
  }

  function renderTreatments(rows) {
    var box = $("#chart-treat");
    clear(box);
    var total = rows.length;
    var counts = countList(rows, DIM.treatments, function (p, i) { return has(p.t, i); });
    var items = DIM.treatments.map(function (t, i) {
      return { id: t.id, label: t.label, count: counts[i], pct: share(counts[i], total) };
    }).filter(function (t) { return t.count > 0; }).sort(function (a, b) { return b.count - a.count; });
    var foot = $("#treat-foot");
    if (!items.length) {
      box.appendChild(emptyBox("선택 조건에서 채용 형태 표기가 없습니다."));
      foot.textContent = "";
      return;
    }
    var max = items[0].count;
    items.forEach(function (it) { box.appendChild(barRow(it, max, total, it.id === "salary")); });
    var salary = counts[idxOf(DIM.treatments, "salary")];
    foot.textContent = salary
      ? "연봉·처우를 요약에 명시한 공고는 " + fmt(salary) + "건입니다. 연봉 벤치마크는 원문 상세 수집과 연계한 다음 단계 과제입니다."
      : "연봉·처우를 요약에 명시한 공고는 표시 범위에서 0건입니다. 연봉 벤치마크는 원문 상세 수집과 연계한 다음 단계 과제입니다.";
  }

  function renderHeat(rows) {
    var box = $("#chart-heat");
    clear(box);
    var total = rows.length;
    if (!total) { box.appendChild(emptyBox("조건에 맞는 공고가 없습니다.")); return; }

    var wide = window.innerWidth >= 560;
    var catCounts = countList(rows, DIM.categories, function (p, i) { return has(p.c, i); });
    var cats = DIM.categories.map(function (c, i) { return { c: c, i: i, n: catCounts[i] }; })
      .sort(function (a, b) { return b.n - a.n; });
    var expList = DIM.experience;

    var head = el("div", "heat__row heat__row--head");
    head.appendChild(el("span", "heat__head", "직무"));
    expList.forEach(function (e) { head.appendChild(el("span", "heat__head", e.short || e.label)); });
    box.appendChild(head);

    var maxCell = 0;
    var grid = cats.map(function (c) {
      return expList.map(function (e, ei) {
        return rows.filter(function (p) { return has(p.c, c.i) && p.e === ei; }).length;
      });
    });
    grid.forEach(function (line) { line.forEach(function (n) { if (n > maxCell) maxCell = n; }); });

    cats.forEach(function (c, ci) {
      var row = el("div", "heat__row");
      row.appendChild(el("span", "heat__label", wide ? c.c.label : (c.c.short || c.c.label)));
      expList.forEach(function (e, ei) {
        var n = grid[ci][ei];
        var lv = n === 0 ? 0 : Math.min(5, Math.ceil((n / maxCell) * 5));
        var cell = el("span", "heat__cell" + (lv ? " h" + lv : " heat__cell--0"), n ? fmt(n) : "–");
        row.appendChild(cell);
      });
      box.appendChild(row);
    });

    var scale = el("div", "heat__scale");
    scale.appendChild(document.createTextNode("적음"));
    [0, 1, 2, 3, 4, 5].forEach(function (lv) {
      var i = el("i");
      i.style.background = lv === 0 ? "#fafbfc" : ["#eef4ff", "#dbe8ff", "#bed5fb", "#8fb7f4", "#3182f6"][lv - 1];
      scale.appendChild(i);
    });
    scale.appendChild(document.createTextNode("많음 · 최대 " + fmt(maxCell) + "건"));
    box.appendChild(scale);
  }

  function renderCoverage() {
    var box = $("#coverage");
    clear(box);
    var m = DATA.meta;
    var base = m.coverage_base;
    var items = [
      { label: "경력 표기", v: m.coverage.experience },
      { label: "근무지 표기", v: m.coverage.location },
      { label: "마감일 표기", v: m.coverage.deadline },
      { label: "역량 신호", v: m.coverage.skill },
      { label: "채용 형태·처우 신호", v: m.coverage.treatment }
    ];
    items.forEach(function (it) {
      var pctv = share(it.v, base);
      var wrap = el("p", "coverage__item");
      wrap.appendChild(el("span", null, it.label));
      var bar = el("span", "coverage__bar");
      var fill = el("span", "coverage__fill");
      fill.style.width = Math.max(pctv, it.v ? 2 : 0) + "%";
      bar.appendChild(fill);
      wrap.appendChild(bar);
      wrap.appendChild(el("b", null, pctv + "%"));
      box.appendChild(wrap);
    });
    $("#coverage-foot").textContent = "활성 공고 " + fmt(base) + "건 기준. 비어 있는 항목은 원문 상세(요구사항·연봉) 수집을 붙이면 채워지는 다음 단계 과제입니다.";
  }

  /* ---------------- 전체 렌더 ---------------- */
  function render() {
    var rows = filtered();
    renderFilterCount(rows);
    renderKpis(rows);
    renderInsights(rows);
    renderChannel(rows);
    renderCategories(rows);
    renderSkills(rows);
    renderExperience(rows);
    renderRegions(rows);
    renderDue();
    renderTreatments(rows);
    renderHeat(rows);
  }

  /* ---------------- 필터 UI ---------------- */
  function fillSelect(sel, items, allLabel) {
    clear(sel);
    var all = document.createElement("option");
    all.value = "-1";
    all.textContent = allLabel;
    sel.appendChild(all);
    items.forEach(function (item, i) {
      var o = document.createElement("option");
      o.value = String(i);
      o.textContent = item.label;
      sel.appendChild(o);
    });
  }

  function bindFilters() {
    fillSelect($("#f-cat"), DIM.categories, "전체 직무");
    fillSelect($("#f-exp"), DIM.experience, "전체 경력");
    fillSelect($("#f-reg"), DIM.regions, "전체 지역");

    $("#f-cat").addEventListener("change", function (e) { state.cat = parseInt(e.target.value, 10); render(); });
    $("#f-exp").addEventListener("change", function (e) { state.exp = parseInt(e.target.value, 10); render(); });
    $("#f-reg").addEventListener("change", function (e) { state.reg = parseInt(e.target.value, 10); render(); });

    $("#reset-btn").addEventListener("click", function () {
      state.cat = -1; state.exp = -1; state.reg = -1;
      $("#f-cat").value = "-1"; $("#f-exp").value = "-1"; $("#f-reg").value = "-1";
      render();
    });

    Array.prototype.forEach.call(document.querySelectorAll(".seg__btn"), function (btn) {
      btn.addEventListener("click", function () {
        state.scope = btn.getAttribute("data-scope");
        Array.prototype.forEach.call(document.querySelectorAll(".seg__btn"), function (b) {
          var on = b === btn;
          b.classList.toggle("is-on", on);
          b.setAttribute("aria-pressed", on ? "true" : "false");
        });
        $("#scope-note").textContent = state.scope === "active" ? "현재 열려 있는 공고만" : "수집 시작 이후 누적 공고";
        render();
      });
    });

    Array.prototype.forEach.call(document.querySelectorAll("#skill-tabs .tab"), function (tab) {
      tab.addEventListener("click", function () {
        state.kind = tab.getAttribute("data-kind");
        Array.prototype.forEach.call(document.querySelectorAll("#skill-tabs .tab"), function (t) {
          var on = t === tab;
          t.classList.toggle("is-on", on);
          t.setAttribute("aria-pressed", on ? "true" : "false");
        });
        renderSkills(filtered());
      });
    });
  }

  /* ---------------- CSV ---------------- */
  function csvCell(v) {
    var s = String(v);
    if (/[",\n]/.test(s)) return '"' + s.replace(/"/g, '""') + '"';
    return s;
  }

  function buildCsv(rows) {
    var total = rows.length;
    var lines = [["구분", "항목", "건수", "비중(%)"].join(",")];
    function add(section, label, count, pctv) {
      lines.push([csvCell(section), csvCell(label), count, pctv].join(","));
    }
    add("조건", "집계 범위", state.scope === "active" ? "활성 공고" : "누적 전체", "");
    add("조건", "직무 필터", state.cat >= 0 ? DIM.categories[state.cat].label : "전체", "");
    add("조건", "경력 필터", state.exp >= 0 ? DIM.experience[state.exp].label : "전체", "");
    add("조건", "지역 필터", state.reg >= 0 ? DIM.regions[state.reg].label : "전체", "");
    add("조건", "집계 시각", DATA.meta.generated_at, "");
    add("요약", "표시 공고", total, total ? 100 : 0);
    add("요약", "3일 내 마감", rows.filter(function (p) { return p.a && p.n >= 0 && p.n <= 3; }).length, "");
    add("요약", "신입·주니어 공고", rows.filter(function (p) { return p.e <= 1; }).length, "");

    var pCounts = countList(rows, DIM.platforms.map(function (n) { return { id: n, label: n }; }), function (p, i) { return has(p.p, i); });
    DIM.platforms.forEach(function (n, i) { add("채널", n, pCounts[i], share(pCounts[i], total)); });

    var cCounts = countList(rows, DIM.categories, function (p, i) { return has(p.c, i); });
    DIM.categories.forEach(function (c, i) { add("직무", c.label, cCounts[i], share(cCounts[i], total)); });

    var sCounts = countList(rows, DIM.skills, function (p, i) { return p.s.indexOf(i) >= 0; });
    DIM.skills.forEach(function (s, i) {
      if (sCounts[i]) add("역량", s.label + "(" + (s.kind === "cert" ? "자격" : "기술") + ")", sCounts[i], share(sCounts[i], total));
    });

    var eCounts = countList(rows, DIM.experience, function (p, i) { return p.e === i; });
    DIM.experience.forEach(function (e, i) { add("경력", e.label, eCounts[i], share(eCounts[i], total)); });

    var rCounts = countList(rows, DIM.regions, function (p, i) { return p.r === i; });
    DIM.regions.forEach(function (r, i) { add("지역", r.label, rCounts[i], share(rCounts[i], total)); });

    var active = rows.filter(function (p) { return p.a; });
    var dCounts = countList(active, DIM.deadlines, function (p, i) { return p.d === i; });
    DIM.deadlines.forEach(function (d, i) { add("마감", d.label, dCounts[i], share(dCounts[i], active.length)); });

    var tCounts = countList(rows, DIM.treatments, function (p, i) { return has(p.t, i); });
    DIM.treatments.forEach(function (t, i) { add("채용형태", t.label, tCounts[i], share(tCounts[i], total)); });

    return "\ufeff" + lines.join("\r\n");
  }

  function downloadCsv() {
    var rows = filtered();
    var csv = buildCsv(rows);
    var blob = new Blob([csv], { type: "text/csv;charset=utf-8" });
    var url = URL.createObjectURL(blob);
    var a = document.createElement("a");
    a.href = url;
    a.download = "security-hiring-index_" + DATA.meta.today + "_" + (state.scope === "active" ? "active" : "all") + ".csv";
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 1500);
    var btn = $("#csv-btn");
    var label = btn.textContent;
    btn.textContent = "내보냈습니다 (" + fmt(rows.length) + "건 기준)";
    setTimeout(function () { btn.textContent = label; }, 2200);
  }

  /* ---------------- 화면 전환·신청 ---------------- */
  function go(view) {
    state.view = view;
    ["dash", "pricing", "report"].forEach(function (v) {
      var sec = document.getElementById("view-" + v);
      if (sec) sec.hidden = v !== view;
    });
    Array.prototype.forEach.call(document.querySelectorAll(".nav__btn"), function (b) {
      var on = b.getAttribute("data-view") === view;
      b.classList.toggle("is-on", on);
      if (on) b.setAttribute("aria-current", "page");
      else b.removeAttribute("aria-current");
    });
    window.scrollTo(0, 0);
  }

  function bindNav() {
    Array.prototype.forEach.call(document.querySelectorAll("[data-view]"), function (b) {
      b.addEventListener("click", function (e) {
        if (b.tagName === "A") e.preventDefault();
        go(b.getAttribute("data-view"));
      });
    });
    Array.prototype.forEach.call(document.querySelectorAll(".plan__cta"), function (b) {
      b.addEventListener("click", function () {
        $("#r-plan").value = b.getAttribute("data-plan");
        if (!$("#report-done").hidden) {
          $("#report-done").hidden = true;
          $("#report-form").hidden = false;
        }
        go("report");
      });
    });
  }

  function bindReport() {
    var form = $("#report-form");
    var catSel = $("#r-cat");
    DIM.categories.forEach(function (c) {
      var o = document.createElement("option");
      o.value = c.label;
      o.textContent = c.label;
      catSel.appendChild(o);
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var company = $("#r-company").value.trim();
      var email = $("#r-email").value.trim();
      var err = $("#form-error");
      var msg = "";
      if (!company) msg = "회사·팀 이름을 적어 주세요.";
      else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) msg = "이메일 주소 형식을 확인해 주세요.";
      if (msg) {
        err.textContent = msg;
        err.hidden = false;
        (company ? $("#r-email") : $("#r-company")).focus();
        return;
      }
      err.hidden = true;

      var needs = [];
      Array.prototype.forEach.call(form.querySelectorAll('input[name="need"]:checked'), function (c) { needs.push(c.value); });
      var entry = {
        company: company,
        email: email,
        plan: $("#r-plan").value,
        category: catSel.value,
        needs: needs,
        memo: $("#r-memo").value.trim(),
        at: new Date().toISOString()
      };
      try {
        var prev = JSON.parse(localStorage.getItem("shi.reports") || "[]");
        prev.push(entry);
        localStorage.setItem("shi.reports", JSON.stringify(prev));
      } catch (ignore) { /* 저장 실패해도 화면은 진행 */ }

      showDone(entry);
    });

    $("#report-edit").addEventListener("click", function () {
      $("#report-done").hidden = true;
      form.hidden = false;
    });
    $("#report-again").addEventListener("click", function () {
      form.reset();
      $("#report-done").hidden = true;
      form.hidden = false;
      $("#r-company").focus();
    });
  }

  function showDone(entry) {
    var list = $("#report-done-list");
    clear(list);
    var rows = [
      ["회사·팀", entry.company],
      ["이메일", entry.email],
      ["요금제", entry.plan],
      ["관심 직무", entry.category],
      ["필요 지표", entry.needs.length ? entry.needs.join(", ") : "선택 없음"],
      ["요청 사항", entry.memo || "없음"]
    ];
    rows.forEach(function (r) {
      list.appendChild(el("dt", null, r[0]));
      list.appendChild(el("dd", null, r[1]));
    });
    $("#report-form").hidden = true;
    $("#report-done").hidden = false;
    $("#report-done").scrollIntoView({ block: "center", behavior: "smooth" });
  }

  /* ---------------- 초기화 ---------------- */
  function initMeta() {
    var m = DATA.meta;
    $("#topbar-meta").textContent = m.generated_at + " 기준 · 활성 " + fmt(m.active) + "건";
    $("#foot-source").textContent = m.source_updated_at + " (archive.db)";
    $("#foot-built").textContent = m.generated_at;
    $("#foot-total").textContent = "활성 " + fmt(m.active) + "건 / 누적 " + fmt(m.total) + "건";
    $("#method-source").textContent =
      "11개 채용 플랫폼에서 수집한 archive.db(읽기 전용)를 집계했습니다. " +
      "활성 공고 " + fmt(m.active) + "건, 누적 " + fmt(m.total) + "건. DB 갱신 " + m.source_updated_at + ".";
  }

  function init() {
    if (!DATA || !DIM) {
      var main = $("#main");
      main.textContent = "집계 데이터를 불러오지 못했습니다. data/insights_data.js 파일을 확인해 주세요.";
      return;
    }
    initMeta();
    bindNav();
    bindFilters();
    bindReport();
    $("#csv-btn").addEventListener("click", downloadCsv);
    render();
    renderCoverage();

    var resizeTimer = null;
    window.addEventListener("resize", function () {
      clearTimeout(resizeTimer);
      resizeTimer = setTimeout(function () {
        renderHeat(filtered());
      }, 180);
    });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
