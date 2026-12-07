/* 문제공방(ExamBank) — 화면 상태·저장·응시·리포트
   서버 없이 localStorage에만 저장합니다. 모든 클릭 처리는 data-* 위임으로 연결합니다. */
(function () {
  'use strict';

  var E = window.ExamEngine;
  var SAMPLES = window.EXAM_SAMPLES || [];
  var KEY = 'exambank.v1';
  var LIMITS = { free: 30, pro: 500, team: 2000 };
  var PLAN_NAMES = { free: 'Free', pro: '강사 Pro', team: '아카데미 Team' };
  var TYPE_NAME = { choice: '4지선다', blank: '빈칸', concept: '주관식' };
  var SIZE_NAME = { '1-3': '강사 1~3명', '4-10': '강사 4~10명', '11+': '강사 11명 이상', corp: '기업 교육팀' };

  var currentView = 'author';
  var seq = 0;

  var ui = {
    drafts: new Set(),
    picks: new Set(),
    sampleKey: null,
    live: null,
    answers: {},
    index: 0,
    endsAt: 0,
    remaining: 0,
    timer: null,
    selectedAttempt: null,
    lastSaved: 0,
    editing: null,
    pendingDelete: null,
    editingInquiry: false,
    toastTimer: null
  };

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $$(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function esc(s) {
    return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }

  function defaultState() {
    return {
      v: 1,
      plan: 'free',
      bank: [],
      drafts: [],
      concepts: [],
      conceptDefs: [],
      exam: { title: '보안 기초 모의고사', minutes: 30, cutoff: 70, mode: 'one' },
      attempts: [],
      inquiry: null,
      selectedAttempt: null,
      updatedAt: null
    };
  }

  function loadState() {
    var base = defaultState();
    try {
      var raw = localStorage.getItem(KEY);
      if (!raw) return base;
      var data = JSON.parse(raw);
      if (!data || typeof data !== 'object') return base;
      var merged = Object.assign(base, data);
      merged.exam = Object.assign(defaultState().exam, data.exam || {});
      merged.bank = Array.isArray(data.bank) ? data.bank : [];
      merged.drafts = Array.isArray(data.drafts) ? data.drafts : [];
      merged.concepts = Array.isArray(data.concepts) ? data.concepts : [];
      merged.conceptDefs = Array.isArray(data.conceptDefs) ? data.conceptDefs : [];
      merged.attempts = Array.isArray(data.attempts) ? data.attempts : [];
      if (!LIMITS[merged.plan]) merged.plan = 'free';
      return merged;
    } catch (err) {
      return base;
    }
  }

  var state = loadState();

  function save() {
    state.updatedAt = new Date().toISOString();
    try {
      localStorage.setItem(KEY, JSON.stringify(state));
    } catch (err) {
      toast('브라우저 저장 공간이 부족해 저장하지 못했습니다.');
    }
  }

  function newId(prefix) {
    seq += 1;
    return prefix + Date.now().toString(36) + seq.toString(36);
  }

  /* ---------------- 공통 UI ---------------- */
  function toast(message) {
    var el = $('#toast');
    el.textContent = message;
    el.classList.add('is-show');
    clearTimeout(ui.toastTimer);
    ui.toastTimer = setTimeout(function () { el.classList.remove('is-show'); }, 2600);
  }

  function showModal(id) {
    $$('.modal').forEach(function (m) { m.hidden = true; });
    var el = document.getElementById(id);
    if (el) el.hidden = false;
  }

  function closeModals() {
    $$('.modal').forEach(function (m) { m.hidden = true; });
  }

  function showView(name) {
    currentView = name;
    ['author', 'build', 'report', 'pricing', 'paper', 'exam'].forEach(function (v) {
      var el = document.getElementById('view-' + v);
      if (el) el.hidden = v !== name;
    });
    $$('[data-nav]').forEach(function (btn) {
      if (btn.dataset.nav === name) btn.setAttribute('aria-current', 'page');
      else btn.removeAttribute('aria-current');
    });
    document.body.classList.toggle('is-exam', name === 'exam');
    if (name === 'report') renderReport();
    if (name === 'build') renderPicker();
    window.scrollTo(0, 0);
  }

  function note(message, isError) {
    var el = $('#gen-note');
    if (!message) {
      el.hidden = true;
      el.textContent = '';
      return;
    }
    el.hidden = false;
    el.className = isError ? 'form-error' : 'form-note';
    el.textContent = message;
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard.writeText(text).then(function () { return true; }).catch(function () { return legacyCopy(text); });
    }
    return Promise.resolve(legacyCopy(text));
  }

  function legacyCopy(text) {
    var ta = document.createElement('textarea');
    ta.value = text;
    ta.setAttribute('readonly', '');
    ta.className = 'sr-only';
    document.body.appendChild(ta);
    ta.select();
    var ok = false;
    try { ok = document.execCommand('copy'); } catch (err) { ok = false; }
    document.body.removeChild(ta);
    return ok;
  }

  function formatElapsed(seconds) {
    var s = Math.max(0, Math.round(seconds || 0));
    var m = Math.floor(s / 60);
    return m + ':' + String(s % 60).padStart(2, '0');
  }

  function formatDate(iso) {
    var d = new Date(iso);
    if (isNaN(d.getTime())) return '';
    var mm = String(d.getMonth() + 1).padStart(2, '0');
    var dd = String(d.getDate()).padStart(2, '0');
    var hh = String(d.getHours()).padStart(2, '0');
    var mi = String(d.getMinutes()).padStart(2, '0');
    return d.getFullYear() + '-' + mm + '-' + dd + ' ' + hh + ':' + mi;
  }

  function unitList() {
    var seen = {};
    var list = [];
    state.bank.forEach(function (q) {
      var u = (q.unit || '기본').trim();
      if (!u || seen[u]) return;
      seen[u] = 1;
      list.push(u);
    });
    return list;
  }

  function fillUnitSelect(select, current) {
    var units = unitList();
    var value = current || select.value || 'all';
    select.innerHTML = '<option value="all">모든 단원</option>' + units.map(function (u) {
      return '<option value="' + esc(u) + '">' + esc(u) + '</option>';
    }).join('');
    select.value = units.indexOf(value) >= 0 ? value : 'all';
  }

  /* ---------------- 사이드바·플랜 ---------------- */
  function renderChrome() {
    var limit = LIMITS[state.plan] || LIMITS.free;
    var used = state.bank.length;
    var pct = Math.min(100, Math.round((used / limit) * 100));

    $('#plan-chip').textContent = PLAN_NAMES[state.plan];
    $('#side-plan').textContent = PLAN_NAMES[state.plan];
    $('#side-count').textContent = String(used);
    $('#side-limit').textContent = '/ ' + limit;
    var fill = $('#side-fill');
    fill.style.width = pct + '%';
    fill.classList.toggle('is-full', pct >= 100);
    $('#side-note').textContent = state.plan === 'free'
      ? (used >= limit ? '무료 한도에 도달했습니다' : '무료 체험 한도')
      : PLAN_NAMES[state.plan] + ' 한도';
  }

  /* ---------------- 샘플 ---------------- */
  function loadSample(key) {
    var sample = SAMPLES.filter(function (s) { return s.key === key; })[0];
    if (!sample) return;
    ui.sampleKey = key;
    $('#source-text').value = sample.text;
    $('#unit-name').value = sample.unit;
    $('#file-note').textContent = '샘플: ' + sample.name;
    $$('.sample').forEach(function (btn) {
      btn.classList.toggle('is-active', btn.dataset.sample === key);
    });
    note('');
    $('#generate-btn').focus();
  }

  /* ---------------- 문항 생성 ---------------- */
  function generate() {
    var text = $('#source-text').value.trim();
    if (text.length < 20) {
      note('강의 노트를 20자 이상 붙여 넣어 주세요. 샘플 버튼으로도 바로 확인할 수 있습니다.', true);
      return;
    }
    var unit = $('#unit-name').value.trim() || '1단원';
    var difficulty = $('#difficulty').value;
    var res = E.generateDrafts(text, { unit: unit, difficulty: difficulty, max: 18 });

    state.concepts = res.concepts.map(function (c) { return c.term; });
    state.conceptDefs = res.concepts.map(function (c) { return { term: c.term, definition: c.definition }; });

    if (!res.drafts.length) {
      state.drafts = [];
      save();
      renderDrafts();
      note(res.warnings[0] || '문항을 만들지 못했습니다.', true);
      return;
    }

    ui.lastSaved = 0;
    state.drafts = res.drafts.map(function (q, i) {
      return Object.assign({}, q, {
        id: newId('d'),
        origin: 'generated',
        createdAt: new Date().toISOString()
      });
    });
    ui.drafts = new Set(state.drafts.map(function (d) { return d.id; }));
    save();
    renderDrafts();
    renderChrome();
    note(res.warnings.join(' '), false);
    if (!res.warnings.length) toast(state.drafts.length + '개 초안을 만들었습니다. 검토하고 은행에 담으세요.');
    if (window.innerWidth < 1024) {
      var el = $('#gen-body');
      if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }

  function optionListHtml(q) {
    if (q.type === 'concept') {
      return '<p class="draft__answer"><b>정답</b> · ' + esc(q.answerText || '') + '</p>';
    }
    return '<ol class="opts opts--compact">' + (q.options || []).map(function (opt, i) {
      var isAnswer = Number(q.answer) === i;
      return '<li class="' + (isAnswer ? 'is-answer' : '') + '"><span class="opt__mark">' + (i + 1) + '</span><span>' + esc(opt) + (isAnswer ? ' <span class="tag tag--choice">정답</span>' : '') + '</span></li>';
    }).join('') + '</ol>';
  }

  function renderDrafts() {
    var list = $('#draft-list');
    var count = state.drafts.length;
    $('#draft-count').textContent = String(count);
    var justSaved = count === 0 && ui.lastSaved > 0 && state.bank.length > 0;
    $('#gen-empty').hidden = count > 0 || justSaved;
    $('#gen-saved').hidden = !justSaved;
    if (justSaved) {
      $('#gen-saved-title').textContent = ui.lastSaved + '개 문항을 은행에 담았습니다';
    }
    $('#gen-body').hidden = count === 0;
    $('#draft-note').textContent = count ? count + '개 초안 · 최대 18개' : '최대 18개 초안';

    if (count === 0) {
      list.innerHTML = '';
      $('#concept-chips').innerHTML = '';
      $('#concept-count').textContent = '0';
      $('#concept-defs').hidden = true;
      $('#concept-def-list').innerHTML = '';
      return;
    }

    $('#concept-count').textContent = String(state.concepts.length);
    $('#concept-chips').innerHTML = state.concepts.map(function (term) {
      return '<span class="chip">' + esc(term) + '</span>';
    }).join('');

    var defs = state.conceptDefs || [];
    $('#concept-defs').hidden = defs.length === 0;
    $('#concept-def-list').innerHTML = defs.map(function (d) {
      return '<div><dt>' + esc(d.term) + '</dt><dd>' + esc(d.definition) + '</dd></div>';
    }).join('');

    list.innerHTML = state.drafts.map(function (q) {
      var picked = ui.drafts.has(q.id);
      return '<article class="draft' + (picked ? '' : ' is-off') + '" data-draft="' + esc(q.id) + '">'
        + '<div class="draft__top">'
        + '<label class="check"><input type="checkbox" data-draft-check="' + esc(q.id) + '"' + (picked ? ' checked' : '') + '><span class="sr-only">이 문항 선택</span></label>'
        + '<span class="tag tag--' + q.type + '">' + TYPE_NAME[q.type] + '</span>'
        + '<span class="tag">' + esc(q.difficulty) + '</span>'
        + '<span class="tag">' + q.points + '점</span>'
        + '<span class="draft__unit">' + esc(q.unit) + '</span>'
        + '</div>'
        + '<p class="draft__prompt">' + esc(q.prompt) + '</p>'
        + optionListHtml(q)
        + '<details><summary>해설</summary><p class="draft__explain">' + esc(q.explanation || '해설 없음') + '</p></details>'
        + '<div class="draft__actions"><button class="linkbtn" type="button" data-edit-draft="' + esc(q.id) + '">수정</button></div>'
        + '</article>';
    }).join('');

    updateDraftSelection();
  }

  function updateDraftSelection() {
    var selected = state.drafts.filter(function (d) { return ui.drafts.has(d.id); }).length;
    $('#draft-selected').textContent = selected + '개 선택';
    var all = $('#draft-all');
    all.checked = state.drafts.length > 0 && selected === state.drafts.length;
    all.indeterminate = selected > 0 && selected < state.drafts.length;
  }

  function saveDrafts() {
    var selected = state.drafts.filter(function (d) { return ui.drafts.has(d.id); });
    if (!selected.length) {
      toast('은행에 담을 문항을 선택하세요.');
      return;
    }
    var limit = LIMITS[state.plan] || LIMITS.free;
    var room = Math.max(0, limit - state.bank.length);
    if (room === 0) {
      note('문항 한도(' + limit + '개)를 모두 채웠습니다. 요금제에서 플랜을 바꾸면 한도가 늘어납니다.', true);
      toast('문항 한도에 도달했습니다. 요금제를 확인해 주세요.');
      return;
    }
    var take = selected.slice(0, room);
    ui.lastSaved = take.length;
    take.forEach(function (d) {
      var q = Object.assign({}, d, { id: newId('q'), draftedAt: d.createdAt || new Date().toISOString() });
      delete q.createdAt;
      state.bank.push(q);
    });
    var taken = new Set(take.map(function (d) { return d.id; }));
    state.drafts = state.drafts.filter(function (d) { return !taken.has(d.id); });
    ui.drafts = new Set(state.drafts.map(function (d) { return d.id; }));
    save();
    renderDrafts();
    renderBank();
    renderPicker();
    renderChrome();
    note('');
    if (take.length < selected.length) {
      toast('한도 ' + limit + '개까지 ' + take.length + '개만 담았습니다. 나머지는 초안으로 남겨 두었습니다.');
    } else {
      toast(take.length + '개 문항을 은행에 담았습니다.');
    }
  }

  function discardDrafts() {
    if (!state.drafts.length) return;
    ui.lastSaved = 0;
    state.drafts = [];
    state.concepts = [];
    state.conceptDefs = [];
    ui.drafts.clear();
    save();
    renderDrafts();
    note('');
    toast('초안을 비웠습니다.');
  }

  /* ---------------- 문항 은행 ---------------- */
  function answerLabel(q) {
    if (q.type === 'concept') return q.answerText || '미지정';
    var idx = Number(q.answer);
    return Number.isInteger(idx) ? (idx + 1) + '번' : '미지정';
  }

  function filteredBank() {
    var type = $('#bank-type').value;
    var unit = $('#bank-unit').value;
    return state.bank.filter(function (q) {
      if (type !== 'all' && q.type !== type) return false;
      if (unit !== 'all' && (q.unit || '기본') !== unit) return false;
      return true;
    });
  }

  function renderBank() {
    fillUnitSelect($('#bank-unit'), $('#bank-unit').value);
    var list = filteredBank();
    $('#bank-count').textContent = String(state.bank.length);
    $('#bank-filtered').textContent = list.length + '문항';
    $('#bank-empty').hidden = state.bank.length > 0;
    $('#bank-list').hidden = state.bank.length === 0;

    $('#bank-list').innerHTML = list.map(function (q) {
      var pending = ui.pendingDelete === q.id;
      return '<li class="bank-row" data-bank="' + esc(q.id) + '">'
        + '<div class="bank-row__main">'
        + '<div class="bank-row__tags"><span class="tag tag--' + q.type + '">' + TYPE_NAME[q.type] + '</span>'
        + '<span class="tag">' + esc(q.difficulty) + '</span><span class="tag tag--unit">' + esc(q.unit) + '</span></div>'
        + '<p class="bank-row__q">' + esc(q.prompt) + '</p>'
        + '<p class="bank-row__meta">정답 <b>' + esc(answerLabel(q)) + '</b> · ' + q.points + '점' + (q.origin === 'manual' ? ' · 직접 추가' : '') + '</p>'
        + '</div>'
        + '<div class="bank-row__actions">'
        + '<button class="linkbtn" type="button" data-edit-bank="' + esc(q.id) + '">수정</button>'
        + '<button class="linkbtn' + (pending ? ' linkbtn--danger' : '') + '" type="button" data-del-bank="' + esc(q.id) + '">' + (pending ? '삭제 확인' : '삭제') + '</button>'
        + '</div></li>';
    }).join('');

    if (state.bank.length && !list.length) {
      $('#bank-list').innerHTML = '<li class="empty empty--bank"><p class="empty__body">이 조건에 맞는 문항이 없습니다. 필터를 바꿔 보세요.</p></li>';
    }
  }

  function requestDelete(id) {
    if (ui.pendingDelete === id) {
      state.bank = state.bank.filter(function (q) { return q.id !== id; });
      ui.picks.delete(id);
      ui.pendingDelete = null;
      save();
      renderBank();
      renderPicker();
      renderChrome();
      toast('문항을 삭제했습니다.');
      return;
    }
    ui.pendingDelete = id;
    renderBank();
    setTimeout(function () {
      if (ui.pendingDelete === id) {
        ui.pendingDelete = null;
        renderBank();
      }
    }, 4000);
  }

  /* ---------------- 시험지 빌더 ---------------- */
  function renderExamSettings() {
    $('#exam-title').value = state.exam.title;
    $('#exam-minutes').value = state.exam.minutes;
    $('#exam-cutoff').value = String(state.exam.cutoff);
    $$('input[name="exam-mode"]').forEach(function (r) {
      r.checked = r.value === state.exam.mode;
    });
  }

  function selectedQuestions() {
    return state.bank.filter(function (q) { return ui.picks.has(q.id); });
  }

  function renderPicker() {
    renderExamSettings();
    fillUnitSelect($('#pick-unit'), $('#pick-unit').value);
    var unit = $('#pick-unit').value;
    var onlyToday = $('#pick-only-unsaved').checked;
    var today = new Date().toDateString();

    $('#pick-total').textContent = String(state.bank.length);
    $('#pick-empty').hidden = state.bank.length > 0;

    var rows = state.bank.filter(function (q) {
      if (unit !== 'all' && (q.unit || '기본') !== unit) return false;
      if (onlyToday && q.draftedAt && new Date(q.draftedAt).toDateString() !== today) return false;
      return true;
    });

    $('#pick-list').innerHTML = rows.map(function (q) {
      var picked = ui.picks.has(q.id);
      return '<li><label class="pick-row' + (picked ? ' is-picked' : '') + '">'
        + '<input type="checkbox" data-pick="' + esc(q.id) + '"' + (picked ? ' checked' : '') + '>'
        + '<span class="pick-row__body">'
        + '<span class="pick-row__q">' + esc(q.prompt) + '</span>'
        + '<span class="pick-row__meta"><span class="tag tag--' + q.type + '">' + TYPE_NAME[q.type] + '</span>'
        + '<span class="tag">' + esc(q.difficulty) + '</span><span class="tag tag--unit">' + esc(q.unit) + '</span></span>'
        + '</span>'
        + '<span class="pick-row__points">' + q.points + '점</span>'
        + '</label></li>';
    }).join('');

    if (state.bank.length && !rows.length) {
      $('#pick-list').innerHTML = '<li class="empty empty--bank"><p class="empty__body">이 조건에 맞는 문항이 없습니다.</p></li>';
    }
    updatePickSummary();
  }

  function updatePickSummary() {
    var picked = selectedQuestions();
    var points = picked.reduce(function (sum, q) { return sum + (Number(q.points) || 0); }, 0);
    var estimate = Math.max(picked.length ? 1 : 0, Math.round(picked.length * 1.2));
    $('#pick-count').textContent = picked.length + '문항';
    $('#pick-points').textContent = points + '점';
    $('#pick-estimate').textContent = estimate + '분';
    $('#start-exam').disabled = picked.length === 0;
    $('#open-paper').disabled = picked.length === 0;
    $('#build-note').textContent = picked.length
      ? picked.length + '문항 · ' + points + '점 · ' + state.exam.minutes + '분 타이머로 시작합니다.'
      : '문항을 1개 이상 선택하세요.';
  }

  function startSelectedExam(questionsOverride) {
    var questions = questionsOverride || selectedQuestions();
    if (!questions.length) {
      toast('먼저 문항을 선택하세요.');
      return;
    }
    var minutes = Math.min(180, Math.max(1, Number($('#exam-minutes').value) || 30));
    var cutoff = Number($('#exam-cutoff').value) || 70;
    var mode = ($('input[name="exam-mode"]:checked') || {}).value || 'one';
    state.exam.minutes = minutes;
    state.exam.cutoff = cutoff;
    state.exam.mode = mode;
    state.exam.title = $('#exam-title').value.trim() || '모의고사';
    save();

    ui.live = {
      title: state.exam.title,
      minutes: minutes,
      cutoff: cutoff,
      mode: mode,
      questions: questions.map(function (q) { return Object.assign({}, q); }),
      startedAt: Date.now()
    };
    ui.answers = {};
    ui.index = 0;
    $('#x-title').textContent = ui.live.title;
    showView('exam');
    renderExam();
    startTimer(minutes * 60);
  }

  /* ---------------- 응시 ---------------- */
  function questionCard(q, number) {
    var body = '';
    if (q.type === 'concept') {
      body = '<input class="answer-input" type="text" data-q="' + esc(q.id) + '" id="ans-' + esc(q.id) + '"'
        + ' value="' + esc(ui.answers[q.id] || '') + '" placeholder="용어를 입력하세요" autocomplete="off">'
        + '<p class="answer-help">주관식 · 띄어쓰기와 문장부호는 무시하고 채점합니다.</p>';
    } else {
      body = '<div class="opts opts--exam">' + (q.options || []).map(function (opt, i) {
        var checked = String(ui.answers[q.id]) === String(i);
        return '<label class="opt">'
          + '<input type="radio" name="ans-' + esc(q.id) + '" value="' + i + '" data-q="' + esc(q.id) + '"' + (checked ? ' checked' : '') + '>'
          + '<span class="opt__mark">' + (i + 1) + '</span>'
          + '<span class="opt__text">' + esc(opt) + '</span>'
          + '</label>';
      }).join('') + '</div>';
    }
    return '<article class="qcard" id="q-' + esc(q.id) + '" data-qcard="' + esc(q.id) + '">'
      + '<div class="qcard__head"><span class="qcard__num">' + number + '.</span>'
      + '<span class="tag tag--' + q.type + '">' + TYPE_NAME[q.type] + '</span>'
      + '<span class="tag tag--unit">' + esc(q.unit) + '</span>'
      + '<span class="qcard__points">' + q.points + '점</span></div>'
      + '<h2 class="qcard__prompt">' + esc(q.prompt) + '</h2>'
      + body
      + '</article>';
  }

  function renderExam() {
    if (!ui.live) return;
    var qs = ui.live.questions;
    var one = ui.live.mode === 'one';
    var body = $('#x-body');

    if (one) {
      ui.index = Math.min(Math.max(0, ui.index), qs.length - 1);
      body.innerHTML = questionCard(qs[ui.index], ui.index + 1);
    } else {
      body.innerHTML = qs.map(function (q, i) { return questionCard(q, i + 1); }).join('');
    }

    var mainEl = $('.exam-main');
    if (mainEl) mainEl.classList.toggle('exam-main--one', one);
    $('#x-prev').hidden = !one;
    $('#x-next').hidden = !one;
    $('#x-prev').disabled = !one || ui.index === 0;
    $('#x-next').disabled = !one || ui.index === qs.length - 1;
    renderPalette();
    updateExamChrome();
  }

  function renderPalette() {
    if (!ui.live) return;
    var qs = ui.live.questions;
    $('#x-palette').innerHTML = qs.map(function (q, i) {
      var done = isAnswered(q);
      var cls = 'palette__btn' + (done ? ' is-done' : '') + (ui.live.mode === 'one' && i === ui.index ? ' is-current' : '');
      return '<button class="' + cls + '" type="button" data-goto="' + i + '" aria-label="' + (i + 1) + '번 문항' + (done ? ' 응답함' : ' 미응답') + '">' + (i + 1) + '</button>';
    }).join('');
  }

  function isAnswered(q) {
    var v = ui.answers[q.id];
    if (v === undefined || v === null) return false;
    if (q.type === 'concept') return String(v).trim().length > 0;
    return v !== '';
  }

  function updateExamChrome() {
    if (!ui.live) return;
    var qs = ui.live.questions;
    var answered = qs.filter(isAnswered).length;
    $('#x-progress').textContent = ui.live.mode === 'one'
      ? (ui.index + 1) + ' / ' + qs.length
      : answered + ' / ' + qs.length + ' 응답';
    $('#x-counter').textContent = answered + ' / ' + qs.length + '문항 응답';
    renderPalette();
  }

  function startTimer(seconds) {
    clearInterval(ui.timer);
    ui.endsAt = Date.now() + seconds * 1000;
    ui.remaining = seconds;
    paintTimer();
    ui.timer = setInterval(function () {
      ui.remaining = Math.max(0, Math.round((ui.endsAt - Date.now()) / 1000));
      paintTimer();
      if (ui.remaining <= 0) {
        clearInterval(ui.timer);
        ui.timer = null;
        finishExam(true);
      }
    }, 250);
  }

  function paintTimer() {
    var m = Math.floor(ui.remaining / 60);
    var s = ui.remaining % 60;
    var el = $('#x-timer');
    el.textContent = String(m).padStart(2, '0') + ':' + String(s).padStart(2, '0');
    el.classList.toggle('is-warn', ui.remaining <= 60);
  }

  function stopTimer() {
    clearInterval(ui.timer);
    ui.timer = null;
  }

  function goTo(index) {
    if (!ui.live) return;
    if (ui.live.mode === 'one') {
      ui.index = Math.min(Math.max(0, index), ui.live.questions.length - 1);
      renderExam();
      var card = $('#x-body .qcard');
      if (card) card.scrollIntoView({ block: 'start' });
    } else {
      var q = ui.live.questions[index];
      var el = q && document.getElementById('q-' + q.id);
      if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }

  function openSubmit() {
    if (!ui.live) return;
    var qs = ui.live.questions;
    var answered = qs.filter(isAnswered).length;
    var blank = qs.length - answered;
    $('#submit-summary').innerHTML = '총 ' + qs.length + '문항 중 <b>' + answered + '문항</b>에 응답했습니다.'
      + (blank ? ' 미응답 <b>' + blank + '문항</b>은 오답으로 채점됩니다.' : ' 모든 문항에 응답했습니다.');
    showModal('submit-modal');
  }

  function finishExam(auto) {
    if (!ui.live) return;
    stopTimer();
    var live = ui.live;
    var result = E.gradeExam(live, ui.answers);
    var attempt = {
      id: newId('a'),
      at: new Date().toISOString(),
      title: live.title,
      minutes: live.minutes,
      cutoff: live.cutoff,
      mode: live.mode,
      elapsed: Math.max(1, Math.round((Date.now() - live.startedAt) / 1000)),
      questions: live.questions,
      responses: ui.answers,
      summary: {
        percent: result.percent,
        earned: result.earned,
        totalPoints: result.totalPoints,
        correctCount: result.correctCount,
        wrongCount: result.wrongCount,
        unanswered: result.unanswered,
        passed: result.passed
      }
    };
    state.attempts.unshift(attempt);
    state.attempts = state.attempts.slice(0, 10);
    state.selectedAttempt = attempt.id;
    ui.live = null;
    ui.answers = {};
    save();
    showView('report');
    renderReport();
    toast(auto ? '시간이 종료되어 자동 제출했습니다.' : '채점이 끝났습니다. 오답 리포트를 확인하세요.');
  }

  function exitExam() {
    stopTimer();
    ui.live = null;
    ui.answers = {};
    showView('build');
  }

  /* ---------------- 리포트 ---------------- */
  function currentAttempt() {
    if (!state.attempts.length) return null;
    var id = state.selectedAttempt || state.attempts[0].id;
    return state.attempts.filter(function (a) { return a.id === id; })[0] || state.attempts[0];
  }

  function describeAnswer(q, response) {
    if (response === undefined || response === null || response === '') return '미응답';
    if (q.type === 'concept') return String(response);
    var i = Number(response);
    if (q.options && q.options[i] != null) return (i + 1) + '번 · ' + q.options[i];
    return String(response);
  }

  function correctAnswerText(q) {
    if (q.type === 'concept') return q.answerText || '미지정';
    var i = Number(q.answer);
    if (q.options && q.options[i] != null) return (i + 1) + '번 · ' + q.options[i];
    return '미지정';
  }

  function renderReport() {
    var attempt = currentAttempt();
    $('#report-empty').hidden = !!attempt;
    $('#report-main').hidden = !attempt;

    if (!attempt) {
      $('#r-attempts').innerHTML = '';
      $('#r-attempt-count').textContent = '0';
      return;
    }

    var exam = { questions: attempt.questions || [], cutoff: attempt.cutoff || 70 };
    var result = E.gradeExam(exam, attempt.responses || {});

    $('#r-title').textContent = attempt.title;
    $('#r-meta').textContent = formatDate(attempt.at) + ' · ' + (attempt.mode === 'all' ? '전체 보기' : '한 문제씩') + ' · 합격 기준 ' + (attempt.cutoff || 70) + '점';

    var badge = $('#r-badge');
    badge.textContent = result.passed ? '합격' : '불합격';
    badge.className = 'badge ' + (result.passed ? 'badge--ok' : 'badge--fail');

    $('#r-score').textContent = String(result.percent);
    $('#r-scoreline').textContent = result.earned + ' / ' + result.totalPoints + '점 획득 · ' + result.correctCount + '/' + (attempt.questions || []).length + '문항 정답';
    var bar = $('#r-bar');
    bar.style.width = result.percent + '%';
    bar.classList.toggle('is-fail', !result.passed);

    $('#r-correct').textContent = String(result.correctCount);
    $('#r-wrong').textContent = String(result.wrongCount - result.unanswered);
    $('#r-blank').textContent = String(result.unanswered);
    $('#r-time').textContent = formatElapsed(attempt.elapsed);

    $('#r-units-note').textContent = result.byUnit.length + '개 단원';
    $('#r-units').innerHTML = result.byUnit.map(function (u) {
      var pct = u.points ? Math.round((u.earned / u.points) * 100) : 0;
      return '<div class="unit-bar">'
        + '<div class="unit-bar__top"><span class="unit-bar__name">' + esc(u.unit) + '</span>'
        + '<span class="unit-bar__val">' + pct + '%<span>' + u.correct + '/' + u.total + '</span></span></div>'
        + '<div class="unit-bar__track"><span class="' + (pct < 60 ? 'is-low' : '') + '" data-pct="' + pct + '"></span></div>'
        + '</div>';
    }).join('');
    $$('#r-units .unit-bar__track span').forEach(function (el) {
      el.style.width = (el.dataset.pct || 0) + '%';
    });

    var wrongs = result.items.filter(function (it) { return !it.correct; });
    $('#r-wrong-count').textContent = String(wrongs.length);
    $('#r-perfect').hidden = wrongs.length > 0;
    $('#r-wrong-list').innerHTML = wrongs.map(function (it) {
      var q = exam.questions.filter(function (x) { return x.id === it.qid; })[0];
      if (!q) return '';
      var number = exam.questions.indexOf(q) + 1;
      return '<article class="wrong' + (it.response === null || it.response === '' ? ' wrong--blank' : '') + '">'
        + '<div class="wrong__top"><span class="wrong__num">' + number + '번</span>'
        + '<span class="tag tag--' + q.type + '">' + TYPE_NAME[q.type] + '</span>'
        + '<span class="tag tag--unit">' + esc(q.unit) + '</span>'
        + '<span class="tag">' + (it.response === null || it.response === '' ? '미응답' : '오답') + '</span></div>'
        + '<p class="wrong__prompt">' + esc(q.prompt) + '</p>'
        + '<dl class="wrong__grid">'
        + '<div class="wrong__line"><dt>내 답</dt><dd class="is-wrong">' + esc(describeAnswer(q, it.response)) + '</dd></div>'
        + '<div class="wrong__line"><dt>정답</dt><dd class="is-right">' + esc(correctAnswerText(q)) + '</dd></div>'
        + '</dl>'
        + '<p class="wrong__explain">' + esc(q.explanation || '해설이 없습니다. 문항 은행에서 해설을 추가할 수 있습니다.') + '</p>'
        + '</article>';
    }).join('');

    $('#r-attempt-count').textContent = String(state.attempts.length);
    $('#r-attempts').innerHTML = state.attempts.map(function (a) {
      var s = a.summary || {};
      return '<li><button class="attempt-row' + (a.id === attempt.id ? ' is-current' : '') + '" type="button" data-view-attempt="' + esc(a.id) + '">'
        + '<span class="attempt-row__body"><span class="attempt-row__title">' + esc(a.title) + '</span>'
        + '<span class="attempt-row__meta">' + formatDate(a.at) + ' · ' + (s.correctCount || 0) + '/' + (a.questions || []).length + '문항 · ' + (s.passed ? '합격' : '불합격') + '</span></span>'
        + '<span class="attempt-row__score">' + (s.percent || 0) + '<span>점</span></span>'
        + '</button></li>';
    }).join('');
  }

  function retryWrong() {
    var attempt = currentAttempt();
    if (!attempt) return;
    var result = E.gradeExam({ questions: attempt.questions, cutoff: attempt.cutoff }, attempt.responses || {});
    var wrongIds = new Set(result.items.filter(function (it) { return !it.correct; }).map(function (it) { return it.qid; }));
    var questions = (attempt.questions || []).filter(function (q) { return wrongIds.has(q.id); });
    if (!questions.length) {
      toast('이번 응시에는 오답이 없습니다.');
      return;
    }
    state.exam.title = attempt.title + ' · 오답 복습';
    state.exam.minutes = attempt.minutes || state.exam.minutes;
    state.exam.cutoff = attempt.cutoff || state.exam.cutoff;
    state.exam.mode = attempt.mode || 'one';
    renderExamSettings();
    startSelectedExam(questions);
    toast('오답 ' + questions.length + '문항으로 다시 시작합니다.');
  }

  function summaryText() {
    var attempt = currentAttempt();
    if (!attempt) return '';
    var result = E.gradeExam({ questions: attempt.questions, cutoff: attempt.cutoff }, attempt.responses || {});
    var lines = [];
    lines.push('[문제공방] ' + attempt.title);
    lines.push(formatDate(attempt.at) + ' 응시 · ' + (result.passed ? '합격' : '불합격'));
    lines.push(result.percent + '점 (' + result.earned + '/' + result.totalPoints + ') · 정답 ' + result.correctCount + ' · 오답 ' + (result.wrongCount - result.unanswered) + ' · 미응답 ' + result.unanswered);
    result.byUnit.forEach(function (u) {
      var pct = u.points ? Math.round((u.earned / u.points) * 100) : 0;
      lines.push('- ' + u.unit + ': ' + pct + '% (' + u.correct + '/' + u.total + ')');
    });
    var wrongs = result.items.filter(function (it) { return !it.correct; }).slice(0, 5);
    if (wrongs.length) {
      lines.push('주요 오답');
      wrongs.forEach(function (it) {
        var q = attempt.questions.filter(function (x) { return x.id === it.qid; })[0];
        if (!q) return;
        lines.push('· ' + q.prompt.split('\n')[0].slice(0, 48) + ' → 정답 ' + correctAnswerText(q));
      });
    }
    return lines.join('\n');
  }

  /* ---------------- JSON ---------------- */
  function openJson() {
    var payload = {
      app: 'exam-bank',
      version: 1,
      exportedAt: new Date().toISOString(),
      plan: state.plan,
      exam: state.exam,
      bank: state.bank,
      attempts: state.attempts
    };
    $('#json-text').innerHTML = '';
    $('#json-text').value = JSON.stringify(payload, null, 2);
    $('#json-error').hidden = true;
    showModal('json-modal');
  }

  function downloadJson() {
    var text = $('#json-text').value;
    var blob = new Blob([text], { type: 'application/json' });
    var url = URL.createObjectURL(blob);
    var d = new Date();
    var name = 'exam-bank-' + d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0') + '.json';
    var a = document.createElement('a');
    a.href = url;
    a.download = name;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
    toast('JSON 파일을 저장했습니다.');
  }

  function importJsonFile(file) {
    var reader = new FileReader();
    reader.onload = function () {
      try {
        var data = JSON.parse(String(reader.result || ''));
        if (!data || !Array.isArray(data.bank)) throw new Error('shape');
        var added = 0;
        var ids = new Set(state.bank.map(function (q) { return q.id; }));
        data.bank.forEach(function (q) {
          if (!q || !q.prompt || !TYPE_NAME[q.type]) return;
          var copy = Object.assign({}, q);
          if (!copy.id || ids.has(copy.id)) copy.id = newId('q');
          ids.add(copy.id);
          state.bank.push(copy);
          added += 1;
        });
        var attemptsAdded = 0;
        var aids = new Set(state.attempts.map(function (a) { return a.id; }));
        (Array.isArray(data.attempts) ? data.attempts : []).forEach(function (a) {
          if (!a || !a.id || aids.has(a.id) || !Array.isArray(a.questions)) return;
          aids.add(a.id);
          state.attempts.push(a);
          attemptsAdded += 1;
        });
        state.attempts = state.attempts.slice(0, 10);
        save();
        renderBank();
        renderPicker();
        renderReport();
        renderChrome();
        toast('문항 ' + added + '개' + (attemptsAdded ? ' · 기록 ' + attemptsAdded + '건' : '') + '을 불러왔습니다.');
      } catch (err) {
        toast('JSON을 읽지 못했습니다. 문제공방에서 내보낸 파일인지 확인하세요.');
      }
    };
    reader.readAsText(file);
  }

  /* ---------------- 시험지 ---------------- */
  function renderPaper() {
    var questions = selectedQuestions();
    if (!questions.length) {
      toast('먼저 시험지에 넣을 문항을 선택하세요.');
      return;
    }
    var points = questions.reduce(function (s, q) { return s + (Number(q.points) || 0); }, 0);
    $('#paper-title').textContent = state.exam.title || '모의고사';
    $('#paper-count').textContent = questions.length + '문항';
    $('#paper-time').textContent = state.exam.minutes + '분';
    $('#paper-points').textContent = points + '점';
    $('#paper-cutoff').textContent = state.exam.cutoff + '점';

    $('#paper-questions').innerHTML = questions.map(function (q, i) {
      var body = '';
      if (q.type === 'concept') {
        body = '<div class="paper-q__write"></div>';
      } else {
        body = '<ol class="paper-q__opts">' + (q.options || []).map(function (opt, oi) {
          return '<li><span class="opt__mark">' + (oi + 1) + '</span><span>' + esc(opt) + '</span></li>';
        }).join('') + '</ol>';
      }
      return '<li class="paper-q"><div class="paper-q__head"><span class="paper-q__num">' + (i + 1) + '.</span>'
        + '<span class="paper-q__prompt">' + esc(q.prompt) + '</span></div>' + body
        + '<p class="paper-q__answer">(' + q.points + '점)</p></li>';
    }).join('');

    var withAnswers = $('#paper-answers').checked;
    $('#paper-key').hidden = !withAnswers;
    $('#paper-key-list').innerHTML = withAnswers ? questions.map(function (q, i) {
      return '<li><b>' + (i + 1) + '. ' + esc(correctAnswerText(q)) + '</b> — ' + esc(q.explanation || '') + '</li>';
    }).join('') : '';
    showView('paper');
  }

  /* ---------------- 요금제·문의 ---------------- */
  function renderPricing() {
    ['free', 'pro', 'team'].forEach(function (p) {
      var badge = document.getElementById('plan-badge-' + p);
      var card = document.getElementById('plan-' + p);
      if (badge) badge.hidden = state.plan !== p;
      if (card) card.classList.toggle('is-current', state.plan === p);
      var btn = card ? card.querySelector('[data-plan]') : null;
      if (btn) {
        var label = btn.dataset.defaultLabel || btn.textContent;
        if (!btn.dataset.defaultLabel) btn.dataset.defaultLabel = label;
        btn.disabled = state.plan === p;
        btn.textContent = state.plan === p ? '현재 플랜' : (p === 'free' ? '무료로 내리기' : label);
      }
    });
    $('#pricing-note').textContent = state.plan === 'free'
      ? '무료 플랜은 문항 30개까지 보관합니다. 체험판에서는 결제가 일어나지 않고 한도만 바뀝니다.'
      : PLAN_NAMES[state.plan] + ' 플랜으로 체험 중입니다. 체험판에서는 결제가 일어나지 않고 한도만 바뀝니다.';
    renderInquiry();
  }

  function switchPlan(plan) {
    if (!LIMITS[plan]) return;
    var prev = state.plan;
    state.plan = plan;
    save();
    renderChrome();
    renderPricing();
    renderPicker();
    if (prev !== plan) {
      toast(PLAN_NAMES[plan] + ' 플랜으로 바꿨습니다. 결제 없는 체험입니다.');
    } else {
      toast('이미 ' + PLAN_NAMES[plan] + ' 플랜입니다.');
    }
    var limit = LIMITS[plan];
    if (state.bank.length > limit) {
      toast('플랜 한도(' + limit + '개)보다 문항이 많습니다. 기존 문항은 지워지지 않지만 새로 담을 수는 없습니다.');
    }
  }

  function renderInquiry() {
    var q = state.inquiry;
    var showDone = !!q && !ui.editingInquiry;
    $('#inq-form').hidden = showDone;
    $('#inq-done').hidden = !showDone;
    if (showDone) {
      $('#inq-done-name').textContent = q.name;
      $('#inq-done-org').textContent = q.org;
      $('#inq-done-email').textContent = q.email;
      $('#inq-done-size').textContent = SIZE_NAME[q.size] || q.size;
      $('#inq-done-message').textContent = q.message;
    } else if (q) {
      $('#inq-name').value = q.name || '';
      $('#inq-org').value = q.org || '';
      $('#inq-email').value = q.email || '';
      $('#inq-size').value = q.size || '1-3';
      $('#inq-message').value = q.message || '';
    }
  }

  function submitInquiry(e) {
    e.preventDefault();
    var name = $('#inq-name').value.trim();
    var org = $('#inq-org').value.trim();
    var email = $('#inq-email').value.trim();
    var size = $('#inq-size').value;
    var message = $('#inq-message').value.trim();
    var errors = [];
    if (name.length < 2) errors.push('이름을 2자 이상 입력해 주세요.');
    if (org.length < 2) errors.push('소속이나 학원 이름을 입력해 주세요.');
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) errors.push('이메일 형식을 확인해 주세요.');
    if (message.length < 5) errors.push('어떤 시험을 운영하시는지 5자 이상 적어 주세요.');
    var box = $('#inq-error');
    if (errors.length) {
      box.hidden = false;
      box.textContent = errors.join(' ');
      return;
    }
    box.hidden = true;
    state.inquiry = { name: name, org: org, email: email, size: size, message: message, at: new Date().toISOString() };
    ui.editingInquiry = false;
    save();
    renderInquiry();
    toast('도입 문의를 저장했습니다. 체험판이라 실제 전송은 되지 않습니다.');
  }

  /* ---------------- 편집 모달 ---------------- */
  function setEditorType(type) {
    $('#ed-options-group').hidden = type === 'concept';
    $('#ed-answer-text-group').hidden = type !== 'concept';
  }

  function openEditor(kind, id) {
    var q;
    if (kind === 'draft') q = state.drafts.filter(function (d) { return d.id === id; })[0];
    if (kind === 'bank') q = state.bank.filter(function (b) { return b.id === id; })[0];
    if (kind === 'new') {
      var diff = $('#difficulty').value || '중';
      q = {
        type: 'choice',
        unit: $('#unit-name').value.trim() || '1단원',
        difficulty: diff,
        points: E.POINTS[diff] || 4,
        prompt: '',
        options: ['', '', '', ''],
        answer: 0,
        answerText: '',
        explanation: ''
      };
    }
    if (!q) return;
    ui.editing = { kind: kind, id: id || null };
    $('#ed-heading').textContent = kind === 'new' ? '문항 직접 추가' : '문항 편집';
    $('#ed-type').value = q.type;
    $('#ed-difficulty').value = q.difficulty || '중';
    $('#ed-unit').value = q.unit || '';
    $('#ed-points').value = q.points || 4;
    $('#ed-prompt').value = q.prompt || '';
    var opts = (q.options || []).concat(['', '', '', '']).slice(0, 4);
    opts.forEach(function (opt, i) { $('#ed-opt-' + i).value = opt; });
    var ans = Number(q.answer);
    if (!Number.isInteger(ans) || ans < 0 || ans > 3) ans = 0;
    var radio = $('#ed-ans-' + ans);
    if (radio) radio.checked = true;
    $('#ed-answer-text').value = q.answerText || '';
    $('#ed-explanation').value = q.explanation || '';
    $('#ed-error').hidden = true;
    setEditorType(q.type);
    showModal('editor-modal');
    if (kind === 'new') $('#ed-prompt').focus();
  }

  function saveEditor() {
    var type = $('#ed-type').value;
    var checked = $('input[name="ed-answer"]:checked');
    var q = {
      type: type,
      unit: $('#ed-unit').value.trim(),
      difficulty: $('#ed-difficulty').value,
      points: Number($('#ed-points').value),
      prompt: $('#ed-prompt').value.trim(),
      options: type === 'concept' ? [] : [0, 1, 2, 3].map(function (i) { return $('#ed-opt-' + i).value.trim(); }),
      answer: type === 'concept' ? null : Number(checked ? checked.value : 0),
      answerText: type === 'concept' ? $('#ed-answer-text').value.trim() : '',
      explanation: $('#ed-explanation').value.trim()
    };
    var errors = E.validateQuestion(q);
    if (errors.length) {
      var box = $('#ed-error');
      box.hidden = false;
      box.textContent = errors.join(' ');
      return;
    }
    var ed = ui.editing || {};

    if (ed.kind === 'new') {
      var limit = LIMITS[state.plan] || LIMITS.free;
      if (state.bank.length >= limit) {
        $('#ed-error').hidden = false;
        $('#ed-error').textContent = '문항 한도(' + limit + '개)를 모두 채웠습니다. 요금제에서 플랜을 바꾸면 더 담을 수 있습니다.';
        return;
      }
      state.bank.push(Object.assign({}, q, {
        id: newId('q'),
        origin: 'manual',
        draftedAt: new Date().toISOString()
      }));
    } else if (ed.kind === 'draft') {
      var draft = state.drafts.filter(function (d) { return d.id === ed.id; })[0];
      if (draft) Object.assign(draft, q);
    } else if (ed.kind === 'bank') {
      var bank = state.bank.filter(function (b) { return b.id === ed.id; })[0];
      if (bank) Object.assign(bank, q);
    }
    save();
    closeModals();
    renderDrafts();
    renderBank();
    renderPicker();
    renderChrome();
    toast('문항을 저장했습니다.');
  }

  /* ---------------- 이벤트 ---------------- */
  function bind() {
    document.addEventListener('click', function (e) {
      var nav = e.target.closest('[data-nav]');
      if (nav) {
        showView(nav.dataset.nav);
        return;
      }
      var sample = e.target.closest('[data-sample]');
      if (sample) {
        loadSample(sample.dataset.sample);
        return;
      }
      var plan = e.target.closest('[data-plan]');
      if (plan && !plan.disabled) {
        switchPlan(plan.dataset.plan);
        return;
      }
      var draftEdit = e.target.closest('[data-edit-draft]');
      if (draftEdit) {
        openEditor('draft', draftEdit.dataset.editDraft);
        return;
      }
      var bankEdit = e.target.closest('[data-edit-bank]');
      if (bankEdit) {
        openEditor('bank', bankEdit.dataset.editBank);
        return;
      }
      var del = e.target.closest('[data-del-bank]');
      if (del) {
        requestDelete(del.dataset.delBank);
        return;
      }
      var attempt = e.target.closest('[data-view-attempt]');
      if (attempt) {
        ui.selectedAttempt = attempt.dataset.viewAttempt;
        state.selectedAttempt = ui.selectedAttempt;
        save();
        renderReport();
        window.scrollTo({ top: 0, behavior: 'smooth' });
        return;
      }
      var goto = e.target.closest('[data-goto]');
      if (goto) {
        goTo(Number(goto.dataset.goto));
        return;
      }
      var action = e.target.closest('[data-action]');
      if (!action) return;
      var name = action.dataset.action;
      if (name === 'save-drafts') saveDrafts();
      else if (name === 'discard-drafts') discardDrafts();
      else if (name === 'manual-add') openEditor('new');
      else if (name === 'close-editor') closeModals();
      else if (name === 'save-editor') saveEditor();
      else if (name === 'export-json') openJson();
      else if (name === 'import-json') $('#json-file').click();
      else if (name === 'close-json') closeModals();
      else if (name === 'copy-json') {
        copyText($('#json-text').value).then(function (ok) {
          toast(ok ? 'JSON을 복사했습니다.' : '복사하지 못했습니다.');
        });
      } else if (name === 'download-json') downloadJson();
      else if (name === 'copy-summary') {
        copyText(summaryText()).then(function (ok) { toast(ok ? '리포트 요약을 복사했습니다.' : '복사하지 못했습니다.'); });
      } else if (name === 'retry-wrong') retryWrong();
      else if (name === 'keep-solving') closeModals();
      else if (name === 'confirm-submit') { closeModals(); finishExam(false); }
      else if (name === 'confirm-exit') { closeModals(); exitExam(); }
      else if (name === 'cancel-exit') closeModals();
      else if (name === 'inq-edit') { ui.editingInquiry = true; renderInquiry(); $('#inq-name').focus(); }
      else if (name === 'inq-clear') {
        state.inquiry = null;
        ui.editingInquiry = false;
        save();
        ['#inq-name', '#inq-org', '#inq-email', '#inq-message'].forEach(function (s) { $(s).value = ''; });
        $('#inq-size').value = '1-3';
        $('#inq-error').hidden = true;
        renderInquiry();
      } else if (name === 'go-pricing') showView('pricing');
      else if (name === 'goto-bank') {
        var bankEl = $('#bank-list');
        if (bankEl) bankEl.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });

    $('#generate-btn').addEventListener('click', generate);

    $('#source-text').addEventListener('keydown', function (e) {
      if ((e.metaKey || e.ctrlKey) && e.key === 'Enter') generate();
    });

    $('#file-input').addEventListener('change', function (e) {
      var file = e.target.files && e.target.files[0];
      if (!file) return;
      if (file.size > 200 * 1024) {
        note('파일은 200KB 이하만 읽습니다. 내용을 나눠 붙여 넣어 주세요.', true);
        e.target.value = '';
        return;
      }
      var reader = new FileReader();
      reader.onload = function () {
        $('#source-text').value = String(reader.result || '');
        $('#file-note').textContent = file.name;
        var unitField = $('#unit-name');
        if (!unitField.value.trim() || unitField.value.trim() === '1단원') {
          unitField.value = file.name.replace(/\.(txt|md|markdown)$/i, '').slice(0, 40);
        }
        note('');
        toast('파일을 불러왔습니다. 문항 초안 만들기를 눌러 주세요.');
      };
      reader.readAsText(file);
      e.target.value = '';
    });

    $('#draft-all').addEventListener('change', function (e) {
      if (e.target.checked) state.drafts.forEach(function (d) { ui.drafts.add(d.id); });
      else ui.drafts.clear();
      renderDrafts();
    });

    document.addEventListener('change', function (e) {
      var t = e.target;
      if (t.matches('[data-draft-check]')) {
        var id = t.dataset.draftCheck;
        if (t.checked) ui.drafts.add(id);
        else ui.drafts.delete(id);
        var card = t.closest('.draft');
        if (card) card.classList.toggle('is-off', !t.checked);
        updateDraftSelection();
        return;
      }
      if (t.matches('[data-pick]')) {
        var qid = t.dataset.pick;
        if (t.checked) ui.picks.add(qid);
        else ui.picks.delete(qid);
        var row = t.closest('.pick-row');
        if (row) row.classList.toggle('is-picked', t.checked);
        updatePickSummary();
        return;
      }
      if (t.matches('[data-q]') && ui.live && t.type === 'radio') {
        ui.answers[t.dataset.q] = Number(t.value);
        updateExamChrome();
        return;
      }
      if (t.id === 'bank-type' || t.id === 'bank-unit') {
        renderBank();
        return;
      }
      if (t.id === 'pick-unit' || t.id === 'pick-only-unsaved') {
        renderPicker();
        return;
      }
      if (t.id === 'ed-type') {
        setEditorType(t.value);
        return;
      }
      if (t.id === 'exam-cutoff' || t.id === 'exam-minutes' || t.id === 'exam-title') {
        state.exam.cutoff = Number($('#exam-cutoff').value) || 70;
        state.exam.minutes = Math.min(180, Math.max(1, Number($('#exam-minutes').value) || 30));
        state.exam.title = $('#exam-title').value.trim() || '모의고사';
        save();
        updatePickSummary();
        return;
      }
      if (t.name === 'exam-mode') {
        state.exam.mode = t.value;
        save();
        updatePickSummary();
      }
    });

    document.addEventListener('input', function (e) {
      var t = e.target;
      if (t.matches('[data-q]') && ui.live && t.type === 'text') {
        ui.answers[t.dataset.q] = t.value;
        updateExamChrome();
      }
    });

    $('#pick-all').addEventListener('click', function () {
      var unit = $('#pick-unit').value;
      state.bank.forEach(function (q) {
        if (unit === 'all' || (q.unit || '기본') === unit) ui.picks.add(q.id);
      });
      renderPicker();
    });
    $('#pick-none').addEventListener('click', function () {
      ui.picks.clear();
      renderPicker();
    });

    $('#start-exam').addEventListener('click', function () { startSelectedExam(); });
    $('#open-paper').addEventListener('click', renderPaper);
    $('#paper-print').addEventListener('click', function () { window.print(); });

    $('#x-prev').addEventListener('click', function () { goTo(ui.index - 1); });
    $('#x-next').addEventListener('click', function () { goTo(ui.index + 1); });
    $('#x-submit').addEventListener('click', openSubmit);
    $('#x-exit').addEventListener('click', function () { showModal('exit-modal'); });

    $('#inq-form').addEventListener('submit', submitInquiry);
    $('#json-file').addEventListener('change', function (e) {
      var file = e.target.files && e.target.files[0];
      if (file) importJsonFile(file);
      e.target.value = '';
    });

    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') closeModals();
    });

    $$('.modal').forEach(function (modal) {
      modal.addEventListener('click', function (e) {
        if (e.target === modal) closeModals();
      });
    });
  }

  /* ---------------- 초기화 ---------------- */
  function init() {
    state.drafts.forEach(function (d) { ui.drafts.add(d.id); });
    ui.selectedAttempt = state.selectedAttempt || (state.attempts[0] ? state.attempts[0].id : null);
    bind();
    renderChrome();
    renderDrafts();
    renderBank();
    renderPicker();
    renderReport();
    renderPricing();
    renderExamSettings();
    showView('author');
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
