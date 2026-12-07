/* 문제공방(ExamBank) — 문항 생성·채점 엔진
   브라우저(window.ExamEngine)와 Node(module.exports)에서 같이 씁니다.
   붙여 넣은 설명문에서 "A는 B이다" 형태의 개념 정의를 찾아
   4지선다·빈칸·주관식 초안을 만들고, 응시 결과를 배점 기준으로 채점합니다. */
(function (root, factory) {
  var api = factory();
  if (typeof module === 'object' && module.exports) module.exports = api;
  if (root) root.ExamEngine = api;
})(typeof window !== 'undefined' ? window : globalThis, function () {
  'use strict';

  var POINTS = { '하': 3, '중': 4, '상': 5 };
  var MAX_TERM = 24;
  var MAX_DEF = 160;

  /* 문장 첫머리에 와도 개념어가 아닌 일반 주어들 */
  var GENERIC = [
    '사용자', '공격자', '서버', '브라우저', '기업', '조직', '관리자', '사람', '학생', '강사',
    '담당자', '참가자', '응시자', '회원', '고객', '운영자', '개발자', '우리', '이것', '그것',
    '누구', '서비스 이용자', '정보주체' /* 정보주체는 정의문의 주어로 자주 쓰여 제외 */
  ];

  var ENDING = '(?:이다|입니다|한다|된다|라고\\s*한다|라고\\s*말한다|를\\s*말한다|을\\s*말한다|을\\s*의미한다|를\\s*의미한다)';
  var CONCEPT_RE = new RegExp('^(.{2,' + MAX_TERM + '}?)(?:은|는|이란|란)\\s+(.{6,' + MAX_DEF + '}?)' + ENDING + '\\.?$');
  var BAD_TERM = /(하는|되는|있다|없다|한다|이며|하고|해서|경우|때문|것$)/;
  var BAD_DEF = /(때문에|그러므로|따라서)/;

  function normSpace(s) {
    return String(s == null ? '' : s).replace(/\u00a0/g, ' ').replace(/[ \t]+/g, ' ').trim();
  }

  function cleanLine(line) {
    return normSpace(String(line || '')
      .replace(/^\s*(?:[-•*·▪◦]|\d{1,3}[.)]|[①-⑳]|[가-힣][.)])\s*/, '')
      .replace(/^["'“”‘’]+|["'“”‘’]+$/g, ''));
  }

  function splitSentences(text) {
    return String(text == null ? '' : text)
      .replace(/\r/g, '')
      .split(/\n+/)
      .map(cleanLine)
      .reduce(function (acc, line) {
        if (!line) return acc;
        line.split(/(?<=[.!?。])\s+/).forEach(function (s) {
          var clean = cleanLine(s);
          if (clean.length >= 12 && clean.length <= 320) acc.push(clean);
        });
        return acc;
      }, []);
  }

  function normalizeAnswer(s) {
    return String(s == null ? '' : s)
      .toLowerCase()
      .replace(/\s+/g, '')
      .replace(/[.,'"“”‘’()\[\]{}<>:;!?~\/\\·\-_=+]/g, '');
  }

  function hashSeed(str) {
    var h = 2166136261 >>> 0;
    var s = String(str);
    for (var i = 0; i < s.length; i++) {
      h ^= s.charCodeAt(i);
      h = Math.imul(h, 16777619);
    }
    return h >>> 0;
  }

  function rng(seed) {
    var a = seed >>> 0;
    return function () {
      a = (a + 0x6D2B79F5) >>> 0;
      var t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }

  function shuffle(list, seedText) {
    var arr = list.slice();
    var rand = rng(hashSeed(seedText));
    for (var i = arr.length - 1; i > 0; i--) {
      var j = Math.floor(rand() * (i + 1));
      var tmp = arr[i];
      arr[i] = arr[j];
      arr[j] = tmp;
    }
    return arr;
  }

  function isGenericTerm(term) {
    var t = normalizeAnswer(term);
    if (!t || t.length < 2) return true;
    if (BAD_TERM.test(term)) return true;
    if (term.split(/\s+/).length > 4) return true;
    for (var i = 0; i < GENERIC.length; i++) {
      if (t === normalizeAnswer(GENERIC[i])) return true;
    }
    return false;
  }

  /** 설명문 → 개념 목록 [{term, definition, sentence}] */
  function extractConcepts(text) {
    var sentences = splitSentences(text);
    var found = [];
    var seen = {};
    sentences.forEach(function (sentence) {
      var m = sentence.match(CONCEPT_RE);
      if (!m) return;
      var term = normSpace(m[1]).replace(/^["'“”‘’]+|["'“”‘’]+$/g, '');
      var definition = normSpace(m[2]);
      if (isGenericTerm(term)) return;
      if (definition.length < 8 || definition.length > MAX_DEF) return;
      if (BAD_DEF.test(definition)) return;
      if (!sentence.replace(/\s/g, '').includes(term.replace(/\s/g, ''))) return;
      var key = normalizeAnswer(term);
      if (seen[key]) {
        if (definition.length > seen[key].definition.length) seen[key].definition = definition;
        return;
      }
      var item = { term: term, definition: definition, sentence: sentence };
      seen[key] = item;
      found.push(item);
    });
    return found;
  }

  function pickOthers(pool, exclude, count, seed) {
    var usable = pool.filter(function (x) {
      return normalizeAnswer(x) !== normalizeAnswer(exclude);
    });
    var unique = [];
    var seen = {};
    usable.forEach(function (x) {
      var k = normalizeAnswer(x);
      if (seen[k]) return;
      seen[k] = 1;
      unique.push(x);
    });
    return shuffle(unique, seed).slice(0, count);
  }

  function optionSet(correct, distractors, seed) {
    var opts = shuffle([correct].concat(distractors), seed);
    return { options: opts, answer: opts.indexOf(correct) };
  }

  function baseQuestion(concept, unit, difficulty) {
    return {
      type: 'choice',
      unit: unit,
      prompt: '',
      options: [],
      answer: 0,
      answerText: '',
      explanation: '“' + concept.term + '” — ' + concept.definition + '.',
      difficulty: difficulty,
      points: POINTS[difficulty] || POINTS['중'],
      origin: 'generated'
    };
  }

  function makeChoice(concept, concepts, unit, difficulty, seed) {
    var q = baseQuestion(concept, unit, difficulty);
    var others = pickOthers(concepts.map(function (c) { return c.definition; }), concept.definition, 3, seed + 'def');
    if (others.length < 3) return null;
    var set = optionSet(concept.definition, others, seed + 'opt');
    q.type = 'choice';
    q.prompt = '다음 중 ‘' + concept.term + '’에 대한 설명으로 옳은 것은?';
    q.options = set.options;
    q.answer = set.answer;
    return q;
  }

  function makeBlank(concept, concepts, unit, difficulty, seed) {
    var sentence = concept.sentence;
    var idx = sentence.indexOf(concept.term);
    if (idx < 0) return null;
    var blanked = sentence.slice(0, idx) + '（　）' + sentence.slice(idx + concept.term.length);
    var others = pickOthers(concepts.map(function (c) { return c.term; }), concept.term, 3, seed + 'term');
    if (others.length < 3) return null;
    var set = optionSet(concept.term, others, seed + 'bopt');
    var q = baseQuestion(concept, unit, difficulty);
    q.type = 'blank';
    q.prompt = '다음 빈칸에 들어갈 용어로 가장 알맞은 것은?\n\n' + blanked;
    q.options = set.options;
    q.answer = set.answer;
    return q;
  }

  function makeConcept(concept, unit, difficulty) {
    var q = baseQuestion(concept, unit, difficulty);
    q.type = 'concept';
    q.prompt = '다음 설명에 해당하는 용어를 쓰시오.\n\n' + concept.definition;
    q.options = [];
    q.answer = null;
    q.answerText = concept.term;
    return q;
  }

  /**
   * text → {concepts, drafts, warnings}
   * opts: {unit, difficulty, max}
   */
  function generateDrafts(text, opts) {
    opts = opts || {};
    var unit = normSpace(opts.unit) || '1단원';
    var difficulty = POINTS[opts.difficulty] ? opts.difficulty : '중';
    var max = Math.max(1, Math.min(60, opts.max || 18));
    var concepts = extractConcepts(text);
    var warnings = [];
    var drafts = [];

    if (concepts.length === 0) {
      warnings.push('설명형 문장을 찾지 못했습니다. “A는 B이다.”처럼 용어와 설명이 한 문장에 들어간 글을 붙여 넣어 주세요.');
      return { concepts: concepts, drafts: drafts, warnings: warnings };
    }
    if (concepts.length < 4) {
      warnings.push('개념이 ' + concepts.length + '개뿐이라 보기를 4개씩 채우지 못했습니다. 문장을 조금 더 넣으면 4지선다·빈칸 문항도 함께 만들어집니다.');
    }

    for (var i = 0; i < concepts.length && drafts.length < max; i++) {
      var c = concepts[i];
      var seed = hashSeed(unit + '|' + c.term + '|' + i);
      var makers = [makeChoice, makeBlank, makeConcept];
      for (var m = 0; m < makers.length && drafts.length < max; m++) {
        var q;
        if (makers[m] === makeConcept) q = makeConcept(c, unit, difficulty);
        else if (makers[m] === makeChoice) q = makeChoice(c, concepts, unit, difficulty, seed + m);
        else q = makeBlank(c, concepts, unit, difficulty, seed + m);
        if (q) drafts.push(q);
      }
    }

    if (!drafts.some(function (q) { return q.type !== 'concept'; })) {
      warnings.push('4지선다·빈칸을 만들려면 서로 다른 개념이 4개 이상 필요합니다. 지금은 주관식 초안만 생성했습니다.');
    }
    return { concepts: concepts, drafts: drafts, warnings: warnings };
  }

  function isAnswerCorrect(q, response) {
    if (!q) return false;
    if (q.type === 'concept') {
      if (response == null) return false;
      var given = normalizeAnswer(response);
      var answer = normalizeAnswer(q.answerText);
      if (!given || !answer) return false;
      if (given === answer) return true;
      if (given.includes(answer)) return true;
      if (answer.includes(given) && given.length >= Math.ceil(answer.length * 0.7)) return true;
      return false;
    }
    if (response === null || response === undefined || response === '') return false;
    var idx = Number(response);
    return Number.isInteger(idx) && idx === Number(q.answer);
  }

  function gradeExam(exam, responses) {
    var questions = (exam && exam.questions) || [];
    responses = responses || {};
    var totalPoints = 0;
    var earned = 0;
    var correctCount = 0;
    var units = [];
    var unitIndex = {};

    var items = questions.map(function (q) {
      var response = Object.prototype.hasOwnProperty.call(responses, q.id) ? responses[q.id] : null;
      var correct = isAnswerCorrect(q, response);
      var points = Number(q.points) || 0;
      totalPoints += points;
      if (correct) {
        earned += points;
        correctCount++;
      }
      var key = q.unit || '기본';
      if (!unitIndex[key]) {
        unitIndex[key] = { unit: key, points: 0, earned: 0, total: 0, correct: 0 };
        units.push(unitIndex[key]);
      }
      var u = unitIndex[key];
      u.points += points;
      u.total += 1;
      if (correct) { u.earned += points; u.correct += 1; }
      return { qid: q.id, correct: correct, response: response, earned: correct ? points : 0 };
    });

    var percent = totalPoints > 0 ? Math.round((earned / totalPoints) * 100) : 0;
    var cutoff = Number(exam && exam.cutoff) || 60;
    return {
      totalPoints: totalPoints,
      earned: earned,
      percent: percent,
      cutoff: cutoff,
      passed: percent >= cutoff,
      correctCount: correctCount,
      wrongCount: questions.length - correctCount,
      unanswered: items.filter(function (it) { return it.response === null || it.response === ''; }).length,
      byUnit: units,
      items: items
    };
  }

  function validateQuestion(q) {
    var errors = [];
    if (!q) return ['문항 정보가 없습니다.'];
    if (!normSpace(q.unit)) errors.push('단원 이름을 입력해 주세요.');
    if (normSpace(q.prompt).length < 5) errors.push('문제 지문을 5자 이상 입력해 주세요.');
    var points = Number(q.points);
    if (!Number.isFinite(points) || points < 1 || points > 100) errors.push('배점은 1~100 사이 숫자여야 합니다.');
    if (['choice', 'blank'].indexOf(q.type) >= 0) {
      var opts = (q.options || []).map(normSpace);
      if (opts.length !== 4 || opts.some(function (o) { return !o; })) errors.push('보기 4개를 모두 채워 주세요.');
      if (new Set(opts.map(normalizeAnswer)).size !== 4) errors.push('보기가 서로 달라야 합니다.');
      var idx = Number(q.answer);
      if (!Number.isInteger(idx) || idx < 0 || idx > 3) errors.push('정답 보기를 선택해 주세요.');
    } else if (q.type === 'concept') {
      if (normSpace(q.answerText).length < 1) errors.push('주관식 정답(용어)을 입력해 주세요.');
    } else {
      errors.push('문항 유형이 올바르지 않습니다.');
    }
    return errors;
  }

  return {
    POINTS: POINTS,
    splitSentences: splitSentences,
    extractConcepts: extractConcepts,
    generateDrafts: generateDrafts,
    isAnswerCorrect: isAnswerCorrect,
    gradeExam: gradeExam,
    validateQuestion: validateQuestion,
    normalizeAnswer: normalizeAnswer,
    hashSeed: hashSeed
  };
});
