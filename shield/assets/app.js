/* 사기방패 — 화면 전환, 판독 결과 표시, 챌린지 진행, 기록 저장 */

(function () {
  "use strict";

  var DATA = window.SHIELD_DATA;
  var Engine = window.SmishEngine;

  var $ = function (sel) {
    return document.querySelector(sel);
  };
  var $$ = function (sel) {
    return Array.prototype.slice.call(document.querySelectorAll(sel));
  };

  var STORAGE_KEY = "smishingShield.stats.v1";

  var screens = {
    home: { el: $("#screen-home"), cta: $("#ctaHome"), title: "사기방패", back: false },
    result: { el: $("#screen-result"), cta: $("#ctaResult"), title: "판독 결과", back: true },
    "challenge-intro": {
      el: $("#screen-challenge-intro"),
      cta: $("#ctaChallengeIntro"),
      title: "피싱 감별 챌린지",
      back: true
    },
    "challenge-play": {
      el: $("#screen-challenge-play"),
      cta: null,
      title: "문제 풀이",
      back: true
    },
    "challenge-result": {
      el: $("#screen-challenge-result"),
      cta: $("#ctaChallengeResult"),
      title: "챌린지 결과",
      back: true
    }
  };

  var current = "home";
  var result = null;
  var play = null;
  var toastTimer = 0;
  var scanTimers = [];
  var stats = loadStats();

  /* ── 저장 ─────────────────────────────────────────────────── */

  function defaultStats() {
    return { bestScore: 0, bestStreak: 0, plays: 0, lastScore: 0, lastPlayedAt: "" };
  }

  function loadStats() {
    try {
      var raw = window.localStorage.getItem(STORAGE_KEY);
      if (!raw) return defaultStats();
      var parsed = JSON.parse(raw);
      return {
        bestScore: Number(parsed.bestScore) || 0,
        bestStreak: Number(parsed.bestStreak) || 0,
        plays: Number(parsed.plays) || 0,
        lastScore: Number(parsed.lastScore) || 0,
        lastPlayedAt: typeof parsed.lastPlayedAt === "string" ? parsed.lastPlayedAt : ""
      };
    } catch (e) {
      return defaultStats();
    }
  }

  function saveStats() {
    try {
      window.localStorage.setItem(STORAGE_KEY, JSON.stringify(stats));
    } catch (e) {
      /* 저장소를 쓸 수 없는 환경(시크릿 모드 등)에서는 기록만 건너뜁니다. */
    }
  }

  function renderStats() {
    var pairs = [
      ["#statBestScore", stats.bestScore ? stats.bestScore + "/10" : "—"],
      ["#statBestStreak", stats.bestStreak ? stats.bestStreak + "문제" : "—"],
      ["#statPlays", String(stats.plays)],
      ["#statBestScore2", stats.bestScore ? stats.bestScore + "/10" : "—"],
      ["#statBestStreak2", stats.bestStreak ? stats.bestStreak + "문제" : "—"],
      ["#statPlays2", String(stats.plays)]
    ];
    pairs.forEach(function (p) {
      var el = document.querySelector(p[0]);
      if (el) el.textContent = p[1];
    });
  }

  /* ── 화면 전환 ────────────────────────────────────────────── */

  function go(name, opts) {
    opts = opts || {};
    var target = screens[name];
    if (!target) return;
    if (!opts.fromHistory && name !== current) {
      try {
        window.history.pushState({ screen: name }, "");
      } catch (e) {
        /* file:// 등에서 히스토리를 못 쓰면 화면 전환만 합니다. */
      }
    }
    if (opts.fromHistory) {
      try {
        window.history.replaceState({ screen: name }, "");
      } catch (e) {
        /* 무시 */
      }
    }
    Object.keys(screens).forEach(function (key) {
      var s = screens[key];
      s.el.classList.toggle("is-active", key === name);
      if (s.cta) s.cta.classList.toggle("is-on", key === name);
    });
    current = name;
    $("#navTitle").textContent = target.title;
    $("#navBack").classList.toggle("is-on", !!target.back);
    var body = target.el.querySelector(".screen-body");
    if (body && !opts.keepScroll) body.scrollTop = 0;
    if (name === "challenge-play") {
      var playBody = target.el.querySelector(".play-body");
      if (playBody) playBody.scrollTop = 0;
    }
    if (name === "home") {
      updateHomeState();
    }
  }

  window.addEventListener("popstate", function (e) {
    var target = (e.state && e.state.screen) || "home";
    if (target === "challenge-play") {
      // 진행 중이거나 끝난 문제 화면으로 되돌아오면 라운드를 정리하고 인트로로 보냅니다.
      stopTimer();
      play = null;
      target = "challenge-intro";
    }
    go(target, { fromHistory: true });
  });

  $("#navBack").addEventListener("click", function () {
    if (window.history.length > 1) {
      window.history.back();
    } else {
      go("home", { fromHistory: true });
    }
  });

  $("#navClose").addEventListener("click", function () {
    toast("실제 앱에서는 이 버튼으로 미니앱이 닫힙니다.");
  });

  $("#navShare").addEventListener("click", function () {
    shareCurrent();
  });

  /* ── 홈: 입력 ─────────────────────────────────────────────── */

  var input = $("#smsInput");
  var btnAnalyze = $("#btnAnalyze");
  var btnClear = $("#btnClear");
  var charCount = $("#charCount");
  var chipsWrap = $("#sampleChips");

  DATA.samples.forEach(function (sample) {
    var btn = document.createElement("button");
    btn.type = "button";
    btn.className = "chip";
    btn.textContent = sample.label;
    btn.setAttribute("data-sample", sample.id);
    btn.addEventListener("click", function () {
      input.value = sample.text;
      input.dispatchEvent(new Event("input"));
      input.focus();
      try {
        input.setSelectionRange(input.value.length, input.value.length);
      } catch (e) {
        /* 선택을 지원하지 않는 환경은 무시합니다. */
      }
      input.scrollIntoView({ block: "center", behavior: "smooth" });
    });
    chipsWrap.appendChild(btn);
  });

  function updateHomeState() {
    var value = input.value;
    charCount.textContent = value.length + " / 1000";
    btnAnalyze.disabled = value.trim().length === 0;
    btnClear.disabled = value.length === 0;
    var activeId = "";
    DATA.samples.forEach(function (s) {
      if (s.text === value) activeId = s.id;
    });
    $$(".chip").forEach(function (chip) {
      chip.classList.toggle("is-on", !!activeId && chip.getAttribute("data-sample") === activeId);
    });
  }

  input.addEventListener("input", updateHomeState);

  input.addEventListener("keydown", function (e) {
    if ((e.metaKey || e.ctrlKey) && e.key === "Enter") {
      e.preventDefault();
      if (!btnAnalyze.disabled) startAnalyze();
    }
  });

  $("#btnClear").addEventListener("click", function () {
    input.value = "";
    input.dispatchEvent(new Event("input"));
    input.focus();
  });

  $("#btnPaste").addEventListener("click", function () {
    if (navigator.clipboard && navigator.clipboard.readText) {
      navigator.clipboard
        .readText()
        .then(function (text) {
          if (!text) {
            toast("클립보드에 복사된 내용이 없어요.");
            return;
          }
          input.value = text.slice(0, 1000);
          input.dispatchEvent(new Event("input"));
          toast("붙여넣었어요. 위험도를 확인해 보세요.");
        })
        .catch(function () {
          toast("붙여넣기 권한이 없어요. 입력창을 길게 눌러 붙여넣어 주세요.");
        });
    } else {
      toast("입력창을 길게 눌러 붙여넣어 주세요.");
    }
  });

  /* ── 분석 실행 ────────────────────────────────────────────── */

  function startAnalyze() {
    var text = input.value;
    if (!text.trim()) {
      toast("판독할 문자를 먼저 입력해 주세요.");
      return;
    }
    var scan = $("#scan");
    if (scan.classList.contains("is-on")) return;
    var steps = $$(".scan-step");
    steps.forEach(function (s) {
      s.classList.remove("is-done");
    });
    scan.classList.add("is-on");
    scanTimers.forEach(clearTimeout);
    scanTimers = [
      setTimeout(function () {
        steps[0] && steps[0].classList.add("is-done");
      }, 180),
      setTimeout(function () {
        steps[1] && steps[1].classList.add("is-done");
      }, 400),
      setTimeout(function () {
        steps[2] && steps[2].classList.add("is-done");
      }, 600)
    ];

    setTimeout(function () {
      scan.classList.remove("is-on");
      result = Engine.analyze(text);
      if (!result) {
        toast("판독할 문자를 먼저 입력해 주세요.");
        return;
      }
      renderResult(result);
      go("result");
      setTimeout(checkOriginOverflow, 60);
    }, 760);
  }

  function checkOriginOverflow() {
    var origin = $("#originText");
    var more = $("#btnOriginMore");
    if (origin.classList.contains("is-open")) {
      more.hidden = false;
      return;
    }
    more.hidden = origin.scrollHeight <= origin.clientHeight + 4;
  }

  $("#btnAnalyze").addEventListener("click", startAnalyze);

  /* ── 결과 렌더링 ──────────────────────────────────────────── */

  function levelMeta(level) {
    if (level === "danger") {
      return { text: "위험", cls: "level-danger", color: "#f04452", icon: "#ic-alert" };
    }
    if (level === "caution") {
      return { text: "주의", cls: "level-caution", color: "#d97706", icon: "#ic-alert" };
    }
    return { text: "안전", cls: "level-safe", color: "#0f9e63", icon: "#ic-shield-check" };
  }

  function weightMeta(w) {
    if (w >= 22) return { text: "높음", cls: "weight-high" };
    if (w >= 14) return { text: "보통", cls: "weight-mid" };
    return { text: "낮음", cls: "weight-low" };
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function renderResult(data) {
    var meta = levelMeta(data.level);
    var chip = $("#levelChip");
    chip.className = "level-chip " + meta.cls;
    chip.querySelector("use").setAttribute("href", meta.icon);
    $("#levelText").textContent = meta.text;

    $("#signalCount").textContent = "감지 신호 " + data.counts.signals + "개";

    animateNumber($("#scoreValue"), data.score);
    $("#scoreValue").style.color = data.score > 0 ? meta.color : "var(--text)";
    $("#scoreLine").textContent = data.summary;

    var fill = $("#gaugeFill");
    fill.style.background = meta.color;
    fill.style.width = "0%";
    requestAnimationFrame(function () {
      fill.style.width = Math.max(2, data.score) + "%";
    });

    $("#originText").textContent = data.text;
    $("#originText").classList.remove("is-open");
    $("#originLen").textContent = data.counts.chars + "자";
    var origin = $("#originText");
    var more = $("#btnOriginMore");
    more.hidden = false;
    more.textContent = "전체 보기";

    var list = $("#reasonList");
    list.innerHTML = "";
    if (!data.signals.length) {
      var empty = document.createElement("div");
      empty.className = "reason";
      empty.innerHTML =
        '<span class="reason-rank">✓</span>' +
        '<div class="reason-main">' +
        '<p class="reason-title">뚜렷한 위험 신호가 없어요</p>' +
        '<p class="reason-detail">사칭 도메인, 단축 링크, 개인정보·송금 요구 패턴이 발견되지 않았어요.</p>' +
        "</div>";
      list.appendChild(empty);
    } else {
      data.topSignals.forEach(function (sig, idx) {
        var w = weightMeta(sig.weight);
        var row = document.createElement("div");
        row.className = "reason";
        row.innerHTML =
          '<span class="reason-rank">' +
          (idx + 1) +
          "</span>" +
          '<div class="reason-main">' +
          '<p class="reason-title">' +
          escapeHtml(sig.title) +
          "</p>" +
          '<p class="reason-detail">' +
          sig.detail +
          "</p>" +
          "</div>" +
          '<span class="weight-badge ' +
          w.cls +
          '">' +
          w.text +
          "</span>";
        list.appendChild(row);
      });
    }

    var allBtn = $("#btnAllSignals");
    if (data.signals.length > 3) {
      allBtn.hidden = false;
      allBtn.textContent = "감지된 신호 모두 보기 (" + data.signals.length + ")";
    } else {
      allBtn.hidden = true;
    }

    $("#reasonCount").textContent = data.signals.length
      ? "가장 큰 신호 " + Math.min(3, data.signals.length) + "개"
      : "특이 신호 없음";

    var actions = $("#actionList");
    actions.innerHTML = "";
    data.actions.forEach(function (action, idx) {
      var row = document.createElement("div");
      row.className = "action";
      row.innerHTML =
        '<span class="action-num">' +
        (idx + 1) +
        "</span>" +
        "<div>" +
        '<p class="action-title">' +
        escapeHtml(action.title) +
        "</p>" +
        '<p class="action-desc">' +
        escapeHtml(action.desc) +
        "</p>" +
        "</div>";
      actions.appendChild(row);
    });

    renderReportList();
  }

  function renderReportList() {
    var rows = [
      { num: "118", name: "한국인터넷진흥원 · 스미싱 신고" },
      { num: "112", name: "경찰 · 보이스피싱 신고" },
      { num: "1332", name: "금융감독원 · 불법금융 신고" }
    ];
    var wrap = $("#reportList");
    wrap.innerHTML = "";
    rows.forEach(function (r) {
      var row = document.createElement("div");
      row.className = "report-row";
      row.innerHTML =
        '<span class="report-num">' +
        r.num +
        "</span>" +
        '<span class="report-name">' +
        r.name +
        "</span>" +
        '<button class="report-copy" type="button" data-copy="' +
        r.num +
        '">복사</button>';
      wrap.appendChild(row);
    });
  }

  $("#reportList").addEventListener("click", function (e) {
    var btn = e.target.closest("[data-copy]");
    if (!btn) return;
    copyText(btn.getAttribute("data-copy")).then(function (ok) {
      toast(ok ? btn.getAttribute("data-copy") + "을(를) 복사했어요." : "복사하지 못했어요.");
    });
  });

  $("#btnOriginMore").addEventListener("click", function () {
    var origin = $("#originText");
    var open = origin.classList.toggle("is-open");
    this.textContent = open ? "접기" : "전체 보기";
    if (!open) origin.scrollIntoView({ block: "nearest" });
  });

  $("#btnAllSignals").addEventListener("click", function () {
    if (result) openSignalsSheet(result);
  });

  function openSignalsSheet(data) {
    var html =
      '<p>이 문자에서 감지된 신호를 모두 보여드려요. 위에 있을수록 위험도에 크게 반영됐어요.</p>' +
      '<div class="reason-list">';
    data.signals.forEach(function (sig, idx) {
      var w = weightMeta(sig.weight);
      html +=
        '<div class="reason">' +
        '<span class="reason-rank">' +
        (idx + 1) +
        "</span>" +
        '<div class="reason-main">' +
        '<p class="reason-title">' +
        escapeHtml(sig.title) +
        "</p>" +
        '<p class="reason-detail">' +
        sig.detail +
        "</p>" +
        "</div>" +
        '<span class="weight-badge ' +
        w.cls +
        '">' +
        w.text +
        "</span>" +
        "</div>";
    });
    html += "</div>";
    openSheet("감지된 신호 " + data.signals.length + "개", html);
  }

  $("#btnBlockGuide").addEventListener("click", function () {
    openSheet(
      "발신 번호 차단 방법",
      "<p>문자를 지우는 것만으로는 같은 번호의 문자가 계속 올 수 있어요. 번호를 차단해 주세요.</p>" +
        "<h4>안드로이드</h4>" +
        "<ul><li>메시지 앱에서 해당 문자를 길게 누릅니다.</li>" +
        "<li>차단 또는 스팸 신고를 선택합니다.</li>" +
        "<li>같은 번호의 문자와 전화가 함께 차단됩니다.</li></ul>" +
        "<h4>아이폰</h4>" +
        "<ul><li>메시지에서 발신자 이름을 누릅니다.</li>" +
        "<li>정보 → 발신자 차단을 선택합니다.</li></ul>" +
        "<h4>신고까지 함께 하기</h4>" +
        "<p>받은 문자를 <code>118</code>로 전달하면 스미싱 신고가 접수돼요. 이미 링크를 눌렀거나 앱을 설치했다면 <code>118</code>과 <code>112</code>에 바로 상담하세요.</p>"
    );
  });

  $("#btnCriteria").addEventListener("click", function () {
    openSheet(
      "판독 기준과 한계",
      "<p>사기방패는 문자 안의 표현과 링크 주소를 규칙에 따라 대조해 위험도를 계산해요. 입력한 내용은 서버로 보내지 않고 이 기기 안에서만 확인합니다.</p>" +
        "<h4>무엇을 보나요</h4>" +
        "<ul>" +
        "<li>링크: 단축 주소, 공식 도메인과 비슷한 주소, IP 주소, 위험 최상위 도메인, http 여부</li>" +
        "<li>사칭: 은행·택배·수사기관·정부기관 이름과 링크가 맞지 않는 경우</li>" +
        "<li>요구: 인증번호·개인정보 입력, 원격제어 앱 설치, 송금·납부 요구</li>" +
        "<li>압박: 오늘까지·즉시·계좌 정지·압류 같은 표현</li>" +
        "</ul>" +
        "<h4>점수 구간</h4>" +
        "<ul><li>0~27점 안전: 뚜렷한 위험 신호가 적어요.</li>" +
        "<li>28~59점 주의: 한두 가지 신호가 있어요. 링크·송금은 보류하세요.</li>" +
        "<li>60~100점 위험: 여러 신호가 겹쳤어요. 링크를 열지 말고 신고하세요.</li></ul>" +
        "<h4>한계</h4>" +
        "<ul>" +
        "<li>패턴 대조 방식이라 처음 보는 수법은 놓칠 수 있어요. 점수가 낮아도 안전을 보장하지는 않습니다.</li>" +
        "<li>링크를 실제로 열어 확인하지 않아요. 그래서 링크를 누르지 않아도 판독할 수 있습니다.</li>" +
        "<li>판독한 문자는 저장하지 않아요. 챌린지 최고 기록만 기기에 남습니다.</li>" +
        "</ul>"
    );
  });

  $("#btnShareResult").addEventListener("click", function () {
    if (!result) return;
    var meta = levelMeta(result.level);
    var lines = [
      "[사기방패] 문자 판독 결과",
      "위험도 " + result.score + "/100 · " + meta.text,
      result.topSignals.length ? "주요 신호: " + result.topSignals.map(function (sig) { return sig.title; }).join(", ") : "특이 신호 없음",
      "지금 할 행동: " + (result.actions[0] ? result.actions[0].title : "낯선 링크는 열지 마세요."),
      "",
      "수상한 문자는 사기방패에서 10초 만에 확인하세요."
    ];
    shareOrCopy(lines.join("\n"));
  });

  $("#btnAnother").addEventListener("click", function () {
    input.value = "";
    input.dispatchEvent(new Event("input"));
    go("home");
    setTimeout(function () {
      input.focus();
    }, 120);
  });

  /* ── 챌린지 ───────────────────────────────────────────────── */

  var TOTAL = DATA.challenge.questions.length;
  var LIMIT = DATA.challenge.timeLimit;
  var timerId = 0;

  $("#btnGoChallenge").addEventListener("click", function () {
    go("challenge-intro");
  });

  $("#btnStartChallenge").addEventListener("click", function () {
    startRound();
  });

  function startRound() {
    play = {
      index: 0,
      correct: 0,
      streak: 0,
      bestStreak: 0,
      answered: false,
      answers: [],
      timeLeft: LIMIT,
      finished: false,
      outcome: null
    };
    stopTimer();
    renderQuestion();
    go("challenge-play");
    startTimer();
  }

  function startTimer() {
    stopTimer();
    var last = Date.now();
    timerId = window.setInterval(function () {
      if (!play || play.finished || play.answered) {
        last = Date.now();
        return;
      }
      var now = Date.now();
      var delta = (now - last) / 1000;
      last = now;
      play.timeLeft = Math.max(0, play.timeLeft - delta);
      updateTimer();
      if (play.timeLeft <= 0) {
        finishRound();
      }
    }, 120);
    updateTimer();
  }

  function stopTimer() {
    if (timerId) {
      window.clearInterval(timerId);
      timerId = 0;
    }
  }

  function updateTimer() {
    if (!play) return;
    var left = Math.max(0, play.timeLeft);
    var mm = Math.floor(left / 60);
    var ss = Math.floor(left % 60);
    var text = (mm < 10 ? "0" : "") + mm + ":" + (ss < 10 ? "0" : "") + ss;
    $("#timerText").textContent = text;
    var ratio = left / LIMIT;
    var fill = $("#timerFill");
    fill.style.width = Math.max(0, Math.min(100, ratio * 100)) + "%";
    var urgent = left <= 10;
    fill.classList.toggle("is-urgent", urgent);
    $("#timerBox").classList.toggle("is-urgent", urgent);
  }

  function renderQuestion() {
    var q = DATA.challenge.questions[play.index];
    if (!q) return;
    play.answered = false;
    $("#progressText").textContent = "문제 " + (play.index + 1) + " / " + TOTAL;
    $("#msgAvatar").textContent = q.avatar;
    $("#msgSender").textContent = q.sender;
    $("#msgTime").textContent = q.time;
    $("#msgBody").textContent = q.body;
    var linkEl = $("#msgLink");
    if (q.link) {
      linkEl.hidden = false;
      linkEl.textContent = q.link;
    } else {
      linkEl.hidden = true;
      linkEl.textContent = "";
    }
    $("#btnNormal").disabled = false;
    $("#btnScam").disabled = false;
    $("#btnNormal").style.opacity = "";
    $("#btnScam").style.opacity = "";
    $("#feedback").className = "feedback";
    $("#btnNextQuestion").hidden = true;
    var body = $("#screen-challenge-play").querySelector(".play-body");
    if (body) body.scrollTop = 0;
  }

  $$("#answerRow .answer").forEach(function (btn) {
    btn.addEventListener("click", function () {
      answer(btn.getAttribute("data-answer") === "scam");
    });
  });

  function answer(saidScam) {
    if (!play || play.answered || play.finished) return;
    play.answered = true;
    var q = DATA.challenge.questions[play.index];
    var correct = saidScam === q.isScam;
    if (correct) {
      play.correct += 1;
      play.streak += 1;
      play.bestStreak = Math.max(play.bestStreak, play.streak);
    } else {
      play.streak = 0;
    }
    play.answers.push({ id: q.id, saidScam: saidScam, correct: correct });

    $("#btnNormal").disabled = true;
    $("#btnScam").disabled = true;
    $("#btnNormal").style.opacity = correct && !saidScam ? "1" : "0.45";
    $("#btnScam").style.opacity = correct && saidScam ? "1" : "0.45";

    var fb = $("#feedback");
    fb.className = "feedback is-on " + (correct ? "is-right" : "is-wrong");
    $("#feedbackHead").innerHTML =
      '<svg width="18" height="18" aria-hidden="true"><use href="' +
      (correct ? "#ic-check" : "#ic-x") +
      '" /></svg>' +
      (correct ? "정답이에요" : "아쉬워요");
    $("#feedbackText").innerHTML =
      "<b>" +
      (q.isScam ? "사기 문자였어요." : "정상 문자였어요.") +
      "</b> " +
      escapeHtml(q.reason);

    var next = $("#btnNextQuestion");
    next.hidden = false;
    next.textContent = play.index === TOTAL - 1 ? "결과 보기" : "다음 문제";
  }

  $("#btnNextQuestion").addEventListener("click", function () {
    if (!play) return;
    if (play.index >= TOTAL - 1) {
      finishRound();
      return;
    }
    play.index += 1;
    renderQuestion();
  });

  function finishRound() {
    if (!play || play.finished) return;
    play.finished = true;
    stopTimer();
    if (play.timeLeft <= 0 && play.answers.length < TOTAL) {
      play.outcome = "timeout";
    } else {
      play.outcome = "done";
    }
    var used = Math.max(1, Math.round(LIMIT - play.timeLeft));
    var streakRecord = play.bestStreak > stats.bestStreak;
    var scoreRecord = play.correct > stats.bestScore;

    stats.plays += 1;
    stats.lastScore = play.correct;
    stats.lastPlayedAt = new Date().toISOString();
    stats.bestScore = Math.max(stats.bestScore, play.correct);
    stats.bestStreak = Math.max(stats.bestStreak, play.bestStreak);
    saveStats();
    renderStats();

    renderChallengeResult({
      score: play.correct,
      used: used,
      bestStreak: play.bestStreak,
      streakRecord: streakRecord,
      scoreRecord: scoreRecord,
      answers: play.answers,
      outcome: play.outcome
    });
    go("challenge-result");
  }

  function gradeFor(score, outcome) {
    if (outcome === "timeout") {
      return {
        grade: "시간이 다 됐어요",
        sub: "60초 안에 다 풀지 못했어요. 해설을 읽고 다시 도전해 보세요."
      };
    }
    if (score === 10) return { grade: "사기 감별사", sub: "10문제를 모두 맞혔어요. 이런 문자는 바로 차단하세요." };
    if (score >= 8) return { grade: "노련한 방어자", sub: "대부분의 수법을 알아보고 있어요. 링크 도메인만 한 번 더 확인하세요." };
    if (score >= 6) return { grade: "조금 더 주의가 필요해요", sub: "절반 이상 맞혔어요. 틀린 문제의 공통점을 확인해 보세요." };
    if (score >= 4) return { grade: "스미싱에 노출되기 쉬워요", sub: "링크·송금·인증번호 요구는 일단 의심하는 습관이 필요해요." };
    return { grade: "각별한 주의가 필요해요", sub: "낯선 링크는 열지 말고, 문자만으로 판단하지 마세요." };
  }

  function renderChallengeResult(data) {
    var g = gradeFor(data.score, data.outcome);
    $("#chScore").textContent = String(data.score);
    $("#chGrade").textContent = g.grade;
    $("#chSub").textContent = g.sub;
    $("#chTimeTag").textContent = "소요 시간 " + data.used + "초";
    $("#chStreakTag").textContent = "최고 연속 " + data.bestStreak + "문제";
    var recordTag = $("#chRecordTag");
    var isRecord = data.scoreRecord || data.streakRecord;
    recordTag.hidden = !isRecord;
    recordTag.textContent = data.scoreRecord ? "최고 점수 갱신" : "최고 연속 갱신";

    var now = new Date();
    $("#shareDate").textContent =
      now.getFullYear() + "." + pad(now.getMonth() + 1) + "." + pad(now.getDate());
    $("#shareScoreText").textContent = String(data.score);
    $("#shareCaption").textContent = g.grade + " · " + g.sub;
    $("#shareStreak").textContent = "최고 연속 " + data.bestStreak + "문제";

    var list = $("#reviewList");
    list.innerHTML = "";
    var wrong = data.answers.filter(function (a) {
      return !a.correct;
    }).length;
    $("#reviewSummary").textContent =
      data.outcome === "timeout"
        ? "풀지 못한 문제 " + (TOTAL - data.answers.length) + "개"
        : wrong
        ? "틀린 문제 " + wrong + "개"
        : "모두 정답";

    DATA.challenge.questions.forEach(function (q, idx) {
      var given = data.answers.filter(function (a) {
        return a.id === q.id;
      })[0];
      var status = !given ? "미응답" : given.correct ? "정답" : "오답";
      var cls = !given ? "" : given.correct ? "is-right" : "is-wrong";
      var row = document.createElement("div");
      row.className = "review";
      row.innerHTML =
        '<div class="review-head ' +
        cls +
        '">' +
        '<svg width="14" height="14" aria-hidden="true"><use href="' +
        (given && given.correct ? "#ic-check" : "#ic-x") +
        '" /></svg>' +
        "문제 " +
        (idx + 1) +
        " · " +
        status +
        "</div>" +
        '<div class="review-body">' +
        escapeHtml(q.body.length > 54 ? q.body.slice(0, 54) + "…" : q.body) +
        "</div>" +
        '<div class="review-reason">' +
        escapeHtml(q.reason) +
        "</div>";
      list.appendChild(row);
    });
  }

  function pad(n) {
    return n < 10 ? "0" + n : String(n);
  }

  $("#btnRetry").addEventListener("click", function () {
    openInterstitial(function () {
      startRound();
    });
  });

  $("#btnShareChallenge").addEventListener("click", function () {
    shareChallengeResult();
  });

  function shareChallengeResult() {
    if (!stats.plays) return;
    shareOrCopy(
      "[사기방패] 피싱 감별 챌린지\n" +
        stats.lastScore +
        "/10 · 최고 연속 " +
        stats.bestStreak +
        "문제\n\n수상한 문자는 사기방패에서 10초 만에 확인하세요."
    );
  }

  /* ── 전면 광고 플레이스홀더 ───────────────────────────────── */

  var interstitialCb = null;
  var interstitialTimer = 0;

  function openInterstitial(cb) {
    interstitialCb = cb;
    var layer = $("#interstitial");
    var closeBtn = $("#btnInterstitialClose");
    layer.classList.add("is-on");
    closeBtn.disabled = true;
    var left = 3;
    closeBtn.textContent = left + "초 후 닫기";
    window.clearInterval(interstitialTimer);
    interstitialTimer = window.setInterval(function () {
      left -= 1;
      if (left <= 0) {
        window.clearInterval(interstitialTimer);
        closeBtn.disabled = false;
        closeBtn.textContent = "닫기";
      } else {
        closeBtn.textContent = left + "초 후 닫기";
      }
    }, 1000);
  }

  function closeInterstitial() {
    var layer = $("#interstitial");
    if (!layer.classList.contains("is-on")) return;
    layer.classList.remove("is-on");
    window.clearInterval(interstitialTimer);
    var cb = interstitialCb;
    interstitialCb = null;
    if (cb) cb();
  }

  $("#btnInterstitialClose").addEventListener("click", function () {
    if (this.disabled) return;
    closeInterstitial();
  });

  /* ── 시트 ─────────────────────────────────────────────────── */

  function openSheet(title, html) {
    $("#sheetTitle").textContent = title;
    $("#sheetBody").innerHTML = html;
    $("#sheetLayer").classList.add("is-on");
    $("#sheetBody").scrollTop = 0;
  }

  function closeSheet() {
    $("#sheetLayer").classList.remove("is-on");
  }

  $("#sheetClose").addEventListener("click", closeSheet);
  $("#sheetBackdrop").addEventListener("click", closeSheet);

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
      if ($("#sheetLayer").classList.contains("is-on")) closeSheet();
      else if ($("#interstitial").classList.contains("is-on")) closeInterstitial();
    }
  });

  /* ── 토스트 / 클립보드 / 공유 ─────────────────────────────── */

  function toast(message) {
    var el = $("#toast");
    el.textContent = message;
    el.classList.add("is-on");
    window.clearTimeout(toastTimer);
    toastTimer = window.setTimeout(function () {
      el.classList.remove("is-on");
    }, 2400);
  }

  function copyText(text) {
    if (navigator.clipboard && navigator.clipboard.writeText) {
      return navigator.clipboard
        .writeText(text)
        .then(function () {
          return true;
        })
        .catch(function () {
          return fallbackCopy(text);
        });
    }
    return Promise.resolve(fallbackCopy(text));
  }

  function fallbackCopy(text) {
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "absolute";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      var ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return ok;
    } catch (e) {
      return false;
    }
  }

  function shareOrCopy(text) {
    if (navigator.share) {
      navigator
        .share({ title: "사기방패", text: text })
        .catch(function () {
          copyText(text).then(function (ok) {
            toast(ok ? "공유 대신 결과를 복사했어요." : "공유하지 못했어요.");
          });
        });
      return;
    }
    copyText(text).then(function (ok) {
      toast(ok ? "결과를 복사했어요. 원하는 곳에 붙여넣으세요." : "복사하지 못했어요.");
    });
  }

  function shareCurrent() {
    if (current === "result" && result) {
      $("#btnShareResult").click();
      return;
    }
    if (current === "challenge-result" && stats.plays) {
      shareChallengeResult();
      return;
    }
    shareOrCopy(
      "[사기방패] 10초 스미싱·피싱 판독기\n수상한 문자와 링크를 붙여넣으면 위험도와 지금 할 행동을 알려드려요."
    );
  }

  /* ── 숫자 애니메이션 ──────────────────────────────────────── */

  function animateNumber(el, target) {
    var start = performance.now();
    var duration = 520;
    function tick(now) {
      var p = Math.min(1, (now - start) / duration);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = String(Math.round(target * eased));
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }

  /* ── 데스크톱 프리뷰 배율 ─────────────────────────────────── */

  function fitPreview() {
    if (window.innerWidth < 900) {
      document.documentElement.style.removeProperty("--pscale");
      return;
    }
    var scale = Math.min(1, (window.innerHeight - 40) / 872);
    document.documentElement.style.setProperty("--pscale", scale.toFixed(3));
  }

  window.addEventListener("resize", fitPreview);
  fitPreview();

  /* ── 초기화 ───────────────────────────────────────────────── */

  renderStats();
  updateHomeState();
  try {
    window.history.replaceState({ screen: "home" }, "");
  } catch (e) {
    /* 히스토리 API를 지원하지 않아도 동작합니다. */
  }
})();
