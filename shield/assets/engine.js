/* 사기방패 — 문자·링크 위험 패턴 판독 엔진
   전부 브라우저 안에서 계산합니다. 어떤 텍스트도 외부로 전송하지 않습니다.
   결과는 패턴 대조 기반의 참고 지표이며 100% 판정이 아닙니다. */

window.SmishEngine = (function () {
  "use strict";

  /* ── 공식 도메인 사전 ───────────────────────────────────────
     본문에 브랜드·기관 이름이 나오는데 링크가 이 목록 밖이면 사칭 신호로 봅니다. */
  var BRANDS = [
    { name: "토스", tokens: ["토스", "toss"], domains: ["toss.im", "tosspayments.com", "tossbank.com", "tossplace.com"] },
    { name: "KB국민은행", tokens: ["국민은행", "kb국민", "kb"], domains: ["kbstar.com", "kbcard.com", "kbanknow.com", "kbinsure.co.kr"] },
    { name: "신한은행", tokens: ["신한은행", "신한"], domains: ["shinhan.com", "shinhanbank.net"] },
    { name: "우리은행", tokens: ["우리은행"], domains: ["wooribank.com"] },
    { name: "하나은행", tokens: ["하나은행"], domains: ["hanabank.com", "kebhana.com"] },
    { name: "NH농협", tokens: ["농협", "nh농협"], domains: ["nhbank.com", "nonghyup.com", "nh-card.co.kr"] },
    { name: "IBK기업은행", tokens: ["기업은행", "ibk"], domains: ["ibk.co.kr"] },
    { name: "카카오", tokens: ["카카오", "카카오페이", "카카오뱅크"], domains: ["kakao.com", "kakaopay.com", "kakaobank.com", "kakaomobility.com"] },
    { name: "네이버", tokens: ["네이버"], domains: ["naver.com", "naverpay.com"] },
    { name: "쿠팡", tokens: ["쿠팡"], domains: ["coupang.com", "coupangplay.com"] },
    { name: "CJ대한통운", tokens: ["cj대한통운", "대한통운", "cj"], domains: ["cjlogistics.co.kr", "cjlogistics.com"] },
    { name: "우체국", tokens: ["우체국", "우정사업본부"], domains: ["koreapost.go.kr", "epost.go.kr", "koreapost.com"] },
    { name: "한진택배", tokens: ["한진택배", "한진"], domains: ["hanjin.co.kr"] },
    { name: "롯데택배", tokens: ["롯데택배"], domains: ["lotteglogis.com"] },
    { name: "금융감독원", tokens: ["금융감독원", "금감원"], domains: ["fss.or.kr", "fss.go.kr"] },
    { name: "국세청", tokens: ["국세청", "홈택스"], domains: ["nts.go.kr", "hometax.go.kr"] },
    { name: "정부24", tokens: ["정부24", "행정안전부", "민원24"], domains: ["gov.kr", "minwon24.go.kr", "egov.go.kr"] },
    { name: "경찰청", tokens: ["경찰청", "경찰"], domains: ["police.go.kr"] },
    { name: "검찰청", tokens: ["검찰청", "대검찰청", "검찰"], domains: ["spo.go.kr"] },
    { name: "법원", tokens: ["법원", "대법원"], domains: ["scourt.go.kr"] },
    { name: "국민건강보험", tokens: ["건강보험공단", "국민건강보험", "건강보험"], domains: ["nhis.or.kr", "nhis.go.kr"] },
    { name: "한국인터넷진흥원", tokens: ["한국인터넷진흥원", "kisa"], domains: ["kisa.or.kr"] },
    { name: "배달의민족", tokens: ["배달의민족", "배민"], domains: ["baemin.com", "woowahan.com"] },
    { name: "당근", tokens: ["당근마켓", "당근"], domains: ["daangn.com"] }
  ];

  var SHORTENERS = [
    "bit.ly", "bitly.com", "buly.kr", "han.gl", "me2.do", "vo.la", "url.kr", "t.ly",
    "tinyurl.com", "cutt.ly", "is.gd", "ow.ly", "goo.gl", "s.id", "kko.to", "link.kakao.com",
    "abit.ly", "urlz.kr", "zlack.kr"
  ];

  var RISKY_TLDS = [
    "xyz", "top", "click", "site", "online", "shop", "store", "link", "live", "icu",
    "buzz", "cyou", "cfd", "tk", "ml", "ga", "cf", "gq", "vip", "work", "life", "shop",
    "lol", "rest", "monster", "quest", "sbs", "cam", "surf", "skin"
  ];

  var KNOWN_TLDS = [
    "com", "net", "org", "kr", "io", "co", "jp", "cn", "us", "uk", "de", "fr", "vn", "ph",
    "id", "my", "sg", "tw", "ru", "su", "cc", "tv", "me", "ly", "gl", "be", "info", "biz",
    "app", "dev", "pro", "asia", "work", "life", "world", "email", "market", "today",
    "space", "website", "host", "press", "news", "page", "cloud", "one", "xyz", "top",
    "click", "site", "online", "shop", "store", "link", "live", "icu", "buzz", "cyou",
    "cfd", "tk", "ml", "ga", "cf", "gq", "vip", "lol", "rest", "monster", "quest", "sbs",
    "cam", "surf", "skin", "go", "or", "ne", "ac", "re", "pe", "hs", "ms", "es", "sc",
    "kg", "mil", "gov", "edu", "ai", "so", "gg", "to", "ws", "best", "zone", "club",
    "do", "la", "in", "st", "pw", "ro", "ru", "ua", "eu", "nz", "au", "ca", "ch"
  ];

  var SECOND_LEVEL = ["co", "go", "or", "ne", "ac", "re", "pe", "hs", "ms", "es", "sc", "kg", "mil", "edu"];

  var URL_RE = /(?:https?:\/\/|hxxps?:\/\/)?(?:[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?\.)+[a-z]{2,24}(?::\d{2,5})?(?:[/?#][^\s<>"'“”‘’()[\]{}|\\^`]*)?|(?:(?:https?:\/\/|hxxps?:\/\/)?\b\d{1,3}(?:\.\d{1,3}){3}(?::\d{2,5})?(?:[/?#][^\s<>"'“”‘’()[\]{}|\\^`]*)?)/gi;

  /* ── 유틸 ─────────────────────────────────────────────────── */

  function normalizeText(text) {
    return String(text || "")
      .replace(/\u00a0/g, " ")
      .replace(/\r\n?/g, "\n");
  }

  function compact(str) {
    return String(str || "").toLowerCase().replace(/[\s\-_.·]/g, "");
  }

  function levenshtein(a, b) {
    if (a === b) return 0;
    var m = a.length, n = b.length;
    if (!m) return n;
    if (!n) return m;
    var prev = new Array(n + 1);
    var cur = new Array(n + 1);
    for (var j = 0; j <= n; j++) prev[j] = j;
    for (var i = 1; i <= m; i++) {
      cur[0] = i;
      for (var k = 1; k <= n; k++) {
        var cost = a.charAt(i - 1) === b.charAt(k - 1) ? 0 : 1;
        cur[k] = Math.min(prev[k] + 1, cur[k - 1] + 1, prev[k - 1] + cost);
      }
      var tmp = prev;
      prev = cur;
      cur = tmp;
    }
    return prev[n];
  }

  function dehomoglyph(str) {
    return String(str || "")
      .toLowerCase()
      .replace(/rn/g, "m")
      .replace(/vv/g, "w")
      .replace(/[0]/g, "o")
      .replace(/[1|]/g, "l")
      .replace(/[5]/g, "s")
      .replace(/[3]/g, "e")
      .replace(/[4]/g, "a")
      .replace(/[-_.]/g, "");
  }

  function registrableDomain(host) {
    if (!host) return "";
    var parts = host.split(".").filter(Boolean);
    if (parts.length <= 2) return parts.join(".");
    var lastTwo = parts.slice(-2).join(".");
    var tld = parts[parts.length - 1];
    var sld = parts[parts.length - 2];
    if (tld === "kr" && SECOND_LEVEL.indexOf(sld) >= 0) {
      return parts.slice(-3).join(".");
    }
    if (lastTwo.length) return lastTwo;
    return host;
  }

  function parseUrl(raw) {
    var text = String(raw || "").trim();
    if (!text) return null;
    var hasScheme = /^[a-z]+:\/\//i.test(text);
    var protocol = hasScheme ? text.split("://")[0].toLowerCase() : "";
    var withScheme = hasScheme ? text : "http://" + text;
    var host = "";
    var port = "";
    try {
      var u = new URL(withScheme);
      host = u.hostname.toLowerCase().replace(/\.$/, "");
      port = u.port || "";
    } catch (e) {
      var m = withScheme.replace(/^[a-z]+:\/\//i, "").split(/[/?#]/)[0];
      host = m.split(":")[0].toLowerCase();
      port = (m.split(":")[1] || "").replace(/\D/g, "");
    }
    if (!host || host.indexOf(".") < 0) return null;
    var tld = host.split(".").pop();
    return {
      raw: text,
      protocol: protocol,
      host: host,
      port: port,
      registrable: registrableDomain(host),
      tld: tld,
      isIp: /^\d{1,3}(\.\d{1,3}){3}$/.test(host),
      isPunycode: host.indexOf("xn--") >= 0,
      hasAt: text.split("?")[0].indexOf("@") >= 0
    };
  }

  function extractUrls(text) {
    var found = [];
    var seen = {};
    var m;
    URL_RE.lastIndex = 0;
    while ((m = URL_RE.exec(text)) !== null) {
      var raw = m[0].replace(/[.,;:!?)\]}>'"]+$/, "");
      var start = m.index;
      var before = start > 0 ? text.charAt(start - 1) : "";
      if (before === "@" || /[a-z0-9]/i.test(before)) continue;
      var parsed = parseUrl(raw);
      if (!parsed) continue;
      if (!parsed.isIp && KNOWN_TLDS.indexOf(parsed.tld) < 0) continue;
      var key = parsed.registrable;
      if (seen[key]) continue;
      seen[key] = true;
      found.push(parsed);
    }
    return found;
  }

  function officialDomains() {
    var all = [];
    BRANDS.forEach(function (b) {
      b.domains.forEach(function (d) {
        all.push({ brand: b.name, domain: d });
      });
    });
    return all;
  }

  /* ── 신호 정의 ───────────────────────────────────────────── */

  function makeSignal(id, group, weight, title, detail) {
    return { id: id, group: group, weight: weight, title: title, detail: detail };
  }

  function firstMatch(text, re) {
    var m = text.match(re);
    return m ? m[0] : "";
  }

  /* ── 분석 ─────────────────────────────────────────────────── */

  function analyze(input) {
    var text = normalizeText(input);
    var trimmed = text.trim();
    if (!trimmed) {
      return null;
    }

    var lower = trimmed.toLowerCase();
    var flat = lower.replace(/\s+/g, "");
    var urls = extractUrls(trimmed);
    var signals = [];
    var add = function (s) {
      if (!s) return;
      for (var i = 0; i < signals.length; i++) {
        if (signals[i].id === s.id) return;
      }
      signals.push(s);
    };

    var hasLink = urls.length > 0;

    /* 1) 링크 자체 위험 */
    if (hasLink) {
      var shortHit = null;
      var riskyTld = null;
      var httpHit = null;
      var ipHit = null;
      var punyHit = null;
      var atHit = null;
      var portHit = null;
      var officialHit = null;
      var brandDomainHit = null;
      var typoHit = null;

      urls.forEach(function (u) {
        if (SHORTENERS.indexOf(u.registrable) >= 0 && !shortHit) shortHit = u;
        if (RISKY_TLDS.indexOf(u.tld) >= 0 && !riskyTld) riskyTld = u;
        if (u.protocol === "http" && !httpHit) httpHit = u;
        if (u.isIp && !ipHit) ipHit = u;
        if (u.isPunycode && !punyHit) punyHit = u;
        if (u.hasAt && !atHit) atHit = u;
        if (u.port && u.port !== "80" && u.port !== "443" && !portHit) portHit = u;

        var officials = officialDomains();
        for (var i = 0; i < officials.length; i++) {
          var off = officials[i];
          if (u.registrable === off.domain) {
            officialHit = u;
            break;
          }
        }
        if (officialHit === u) return;

        // 브랜드 이름을 넣었지만 공식 도메인이 아닌 경우
        if (!brandDomainHit) {
          for (var b = 0; b < BRANDS.length; b++) {
            var brand = BRANDS[b];
            for (var t = 0; t < brand.domains.length; t++) {
              var part = brand.domains[t].split(".")[0];
              if (part.length < 3 || part === "gov" || part === "epost") continue;
              if (compact(u.registrable).indexOf(compact(part)) >= 0) {
                brandDomainHit = { url: u, brand: brand.name, part: part };
                break;
              }
            }
            if (brandDomainHit) break;
          }
        }

        // 공식 도메인과 한두 글자 차이(오타 유도)
        if (!typoHit) {
          var reg = compact(u.registrable);
          for (var o = 0; o < officials.length; o++) {
            var target = compact(officials[o].domain);
            if (!target || target === reg) continue;
            var dist = levenshtein(reg, target);
            if (dist > 0 && dist <= 2) {
              typoHit = { url: u, target: officials[o].domain, brand: officials[o].brand };
              break;
            }
          }
        }

        // 숫자·글자 바꿔치기(toss -> t0ss 등)
        if (!typoHit) {
          var dReg = dehomoglyph(u.registrable);
          for (var p = 0; p < officials.length; p++) {
            var dTarget = dehomoglyph(officials[p].domain);
            if (dTarget && dReg === dTarget && compact(u.registrable) !== compact(officials[p].domain)) {
              typoHit = { url: u, target: officials[p].domain, brand: officials[p].brand };
              break;
            }
          }
        }
      });

      if (shortHit) {
        add(makeSignal("shortener", "link", 20, "단축 URL로 실제 주소를 숨겼어요",
          "단축 주소 " + code(shortHit.registrable) + " — 어디로 연결되는지 문자만으로는 알 수 없어요."));
      }
      if (ipHit) {
        add(makeSignal("ip_link", "link", 24, "IP 주소로 연결되는 링크예요",
          code(ipHit.host) + " — 정상 서비스는 보통 도메인을 씁니다."));
      }
      if (typoHit) {
        add(makeSignal("typo_domain", "link", 28, "공식 주소와 한두 글자만 다른 주소예요",
          code(typoHit.url.registrable) + " → 공식 주소는 " + code(typoHit.target) + " 입니다."));
      }
      if (brandDomainHit) {
        add(makeSignal("brand_domain", "link", 24, "브랜드 이름을 넣은 다른 주소예요",
          code(brandDomainHit.url.registrable) + " — " + brandDomainHit.brand + " 공식 도메인이 아니에요."));
      }
      if (riskyTld) {
        add(makeSignal("risky_tld", "link", 14, "사기 문자에 자주 쓰이는 주소예요",
          code("." + riskyTld.tld) + " 도메인은 스미싱에 자주 악용돼요."));
      }
      if (punyHit) {
        add(makeSignal("punycode", "link", 18, "알파벳이 섞인 국제 도메인이에요",
          code(punyHit.host) + " — 비슷한 글자로 공식 사이트를 흉내 낼 수 있어요."));
      }
      if (atHit) {
        add(makeSignal("at_in_url", "link", 16, "링크에 @가 있어 실제 주소를 가려요",
          code(atHit.raw.slice(0, 46)) + " — @ 앞부분은 무시되고 뒤 주소로 이동해요."));
      }
      if (portHit) {
        add(makeSignal("port_in_url", "link", 8, "주소에 낯선 포트 번호가 붙어 있어요",
          code(portHit.host + ":" + portHit.port)));
      }
      if (httpHit) {
        add(makeSignal("no_https", "link", 7, "보안 연결이 아닌 링크예요",
          code("http://" + httpHit.host) + " — 주소가 암호화되지 않았어요."));
      }

      /* 2) 본문의 브랜드·기관과 링크 불일치
         (링크 주소 자체에서 이미 브랜드 사칭을 잡았다면 같은 사실을 두 번 세지 않습니다) */
      if (!officialHit && !typoHit) {
        var alreadyFlagged = brandDomainHit ? brandDomainHit.brand : "";
        for (var bi = 0; bi < BRANDS.length; bi++) {
          var brandEntry = BRANDS[bi];
          if (brandEntry.name === alreadyFlagged) continue;
          var mentioned = false;
          for (var tk = 0; tk < brandEntry.tokens.length; tk++) {
            if (flat.indexOf(compact(brandEntry.tokens[tk])) >= 0) {
              mentioned = true;
              break;
            }
          }
          if (!mentioned) continue;
          var officialLinked = urls.some(function (u) {
            return brandEntry.domains.indexOf(u.registrable) >= 0;
          });
          if (!officialLinked) {
            add(makeSignal("official_mismatch", "impersonation", 26,
              "본문의 회사·기관과 링크 주소가 달라요",
              "본문은 " + brandEntry.name + "을(를) 말하지만 링크는 " + code(urls[0].registrable) + " 입니다."));
            break;
          }
        }
      }
    }

    /* 3) 사칭 표현 — 링크나 요구가 함께 있을 때만 사칭으로 봅니다.
          (기관 안내 문자는 기관 이름만으로도 자주 등장하므로) */
    var hasRequest = signals.some(function (s) {
      return s.group === "request" || s.group === "urgency";
    });
    var impersonationGate = hasLink || hasRequest;

    var agencyMatch = impersonationGate ? firstMatch(flat, /(대검찰청|검찰청|검찰|경찰청|경찰|법원|금융감독원|금감원|국세청|홈택스|건강보험공단|국민건강보험|정부24|행정안전부|수사과|수사관|세무서|관세청)/) : "";
    if (agencyMatch) {
      add(makeSignal("agency", "impersonation", 16, "수사·정부 기관을 사칭하는 표현이 있어요",
        "'" + agencyMatch + "' 표현이 본문에 들어 있어요."));
    }

    var deliveryMatch = impersonationGate ? firstMatch(flat, /(택배|배송|운송장|반송|집하|주소불일치|배달)/) : "";
    if (deliveryMatch) {
      add(makeSignal("delivery", "impersonation", 14, "택배·배송을 사칭하는 표현이 있어요",
        "'" + deliveryMatch + "' 표현과 링크가 함께 있으면 택배 사칭을 의심하세요."));
    }

    var obituaryMatch = impersonationGate ? firstMatch(flat, /(부고|청첩장|장례|조문|별세|결혼식)/) : "";
    if (obituaryMatch) {
      add(makeSignal("obituary", "impersonation", 18, "부고·청첩장을 이용한 패턴이에요",
        "'" + obituaryMatch + "' 표현은 가족·지인을 사칭한 스미싱에 자주 쓰여요."));
      if (hasLink) {
        add(makeSignal("obituary_link", "impersonation", 22, "부고 문자에 링크가 붙어 있어요",
          "실제 부고는 링크 대신 직접 연락하거나 장례식장 안내를 문자로만 보내는 경우가 대부분이에요."));
      }
    }

    /* 4) 요구 패턴 */
    var remoteMatch = firstMatch(flat, /(팀뷰어|팀뷰웨어|애니데스크|anydesk|teamviewer|원격제어|원격지원|스마트폰제어|화면공유요청|apk|앱설치|어플설치)/);
    if (remoteMatch) {
      add(makeSignal("remote_app", "request", 34, "원격제어 앱 설치를 유도해요",
        "'" + remoteMatch + "' — 기관·은행은 원격제어 앱을 설치하라고 하지 않아요."));
    }

    var safetyNotice = /(알려\s*주지\s*마|알려주지마|입력하지\s*마|입력하지마|노출하지\s*마|절대\s*알려)/.test(trimmed);

    var credentialMatch = firstMatch(flat, /(인증번호|비밀번호|otp|보안카드|일회용비밀번호)/);
    var requestVerb = /(입력|알려|보내|전달|불러|요청|확인해\s*주|인증해)/.test(lower);
    if (credentialMatch && requestVerb && !safetyNotice) {
      add(makeSignal("credential", "request", 28, "인증번호·비밀번호를 요구해요",
        "'" + credentialMatch + "'를 입력하거나 알려 달라고 요구해요."));
    }

    var personalMatch = firstMatch(flat, /(주민등록번호|주민번호|카드번호|카드정보|cvc|유효기간|계좌비밀번호|가족관계증명서|등본)/);
    var personalRequest = /(입력|보내|알려|제출|첨부|작성|인증)/.test(lower);
    if (personalMatch && personalRequest && !safetyNotice) {
      add(makeSignal("personal_info", "request", 20, "주민번호·카드 정보를 요구해요",
        "'" + personalMatch + "'를 입력하거나 보내 달라고 요구해요."));
    }

    var transferMatch = firstMatch(flat, /(송금|입금|이체|돈을보내|보내줄수|안전계좌|환불|납부|상환|결제요청|결제해)/);
    if (transferMatch) {
      add(makeSignal("transfer", "request", 18, "송금·납부를 요구해요",
        "'" + transferMatch + "' 요구가 본문에 있어요."));
    }

    var accountMatch = firstMatch(trimmed, /\b\d{2,6}-\d{2,6}-\d{4,8}\b/);
    if (accountMatch) {
      add(makeSignal("account_number", "request", 14, "계좌번호가 들어 있어요",
        code(accountMatch) + " — 계좌번호는 송금 요구와 함께 자주 등장해요."));
    }

    var baitMatch = firstMatch(flat, /(대출|지원금|당첨|포상금|환급금|경품|무료상품|최저금리)/);
    if (baitMatch) {
      add(makeSignal("loan_bait", "request", 12, "대출·당첨을 미끼로 내걸어요",
        "'" + baitMatch + "' 표현으로 클릭을 유도해요."));
    }

    /* 5) 압박·협박 */
    var urgencyMatch = firstMatch(flat, /(오늘까지|오늘안에|24시간이내|즉시|지금바로|마감|최종통지|연체료|과태료|긴급|마지막기회|반송예정)/);
    if (urgencyMatch) {
      add(makeSignal("urgency", "urgency", 12, "오늘까지·즉시 같은 압박이 있어요",
        "'" + urgencyMatch + "' — 시간을 재촉해 판단을 흐리게 만들어요."));
    }

    var blockMatch = firstMatch(flat, /(계좌.{0,6}(정지|압류|동결)|(정지|압류|동결).{0,6}계좌|범죄에연루|수사대상)/);
    if (blockMatch) {
      add(makeSignal("account_block", "urgency", 16, "계좌 정지·압류로 겁을 줘요",
        "'" + blockMatch + "' 표현은 대표적인 협박 수법이에요."));
    }

    /* 6) 발신·지인 사칭 */
    var intl = firstMatch(flat, /(국제발신|\+82|006|001|070-)/);
    if (intl && (agencyMatch || /(은행|카드|금융|검찰|경찰)/.test(lower))) {
      add(makeSignal("intl_sender", "sender", 14, "국제발신 번호로 기관을 사칭해요",
        "'" + intl + "' 표시와 기관 이름이 함께 나와요."));
    }

    var agencyMobile = agencyMatch && /\b01[016789]-\d{3,4}-\d{4}\b/.test(trimmed);
    if (agencyMobile) {
      add(makeSignal("agency_mobile", "sender", 28, "기관이 개인 휴대폰 번호를 알려줘요",
        "수사기관·공공기관은 개인 휴대폰 번호로 연락하라고 문자를 보내지 않아요."));
    }

    var newNumber = /(이\s*번호로\s*연락|번호가\s*바뀌|새\s*번호|폰.{0,3}(깨져|고장|액정)|액정이\s*깨)/.test(trimmed);
    if (newNumber && (transferMatch || accountMatch)) {
      add(makeSignal("new_number", "sender", 32, "새 번호로 연락하며 송금을 요구해요",
        "지인 사칭 메신저 피싱의 전형이에요. 원래 번호로 직접 전화해 확인하세요."));
    }

    /* 7) 복합 패턴 — 서로 다른 축의 신호가 겹치면 가중 */
    var groups = {};
    signals.forEach(function (s) {
      groups[s.group] = true;
    });
    var groupCount = Object.keys(groups).length;
    if (groupCount >= 4) {
      add(makeSignal("combo", "combo", 14, "사칭·요구·링크가 한꺼번에 나타났어요",
        "여러 위험 축이 겹치는 문자는 실제 피해로 이어질 가능성이 높아요."));
    } else if (groupCount === 3) {
      add(makeSignal("combo", "combo", 8, "위험 신호가 여러 개 겹쳤어요",
        "한 가지 표현만으로 판단하기 어려운 문자예요."));
    }

    /* 점수 계산 */
    var raw = 0;
    signals.forEach(function (s) {
      raw += s.weight;
    });
    var score = Math.max(0, Math.min(100, Math.round(raw)));

    if (!signals.length) {
      score = 0;
    }

    var level = score >= 60 ? "danger" : score >= 28 ? "caution" : "safe";

    signals.sort(function (a, b) {
      return b.weight - a.weight;
    });

    var has = function (id) {
      return signals.some(function (s) {
        return s.id === id;
      });
    };

    var actions = [];
    if (hasLink) {
      actions.push({
        title: "링크를 누르지 말고 문자를 삭제하세요",
        desc: "링크를 여는 것만으로 악성 앱이 설치되거나 가짜 사이트에 정보를 입력하게 될 수 있어요."
      });
    }
    if (has("remote_app")) {
      actions.push({
        title: "원격제어 앱이 깔려 있다면 즉시 삭제하세요",
        desc: "팀뷰어·애니데스크 같은 앱을 설치했다면 삭제하고 118에 상담하세요."
      });
    }
    if (has("credential") || has("personal_info")) {
      actions.push({
        title: "인증번호·개인정보는 알려주지 마세요",
        desc: "은행과 기관은 어떤 경우에도 인증번호나 비밀번호를 물어보지 않아요."
      });
    }
    if (has("transfer") || has("account_number") || has("new_number")) {
      actions.push({
        title: "이미 송금했다면 은행에 지급정지와 112 신고를 요청하세요",
        desc: "송금 직후일수록 회수 가능성이 높아요. 은행 앱의 지급정지 기능을 먼저 이용하세요."
      });
    }
    actions.push({
      title: "발신 번호를 차단하고 118에 신고하세요",
      desc: "한국인터넷진흥원(118)에 문자를 전달하면 스미싱 신고와 차단을 도와드려요."
    });
    if (level === "safe") {
      actions.push({
        title: "공식 앱이나 대표번호로 직접 확인하세요",
        desc: "문자에 있는 링크 대신 사용 중인 공식 앱에서 조회하는 것이 안전해요."
      });
    } else {
      actions.push({
        title: "가족·지인에게도 같은 문자가 왔는지 알려주세요",
        desc: "같은 번호로 지인에게 문자가 갈 수 있어요. 미리 알리면 피해를 줄일 수 있어요."
      });
    }

    var summary =
      level === "danger"
        ? "지금은 링크를 누르지 말고 문자를 삭제하세요."
        : level === "caution"
        ? "위험 신호가 몇 가지 있어요. 링크·송금은 보류하고 공식 앱에서 확인하세요."
        : "뚜렷한 위험 신호는 없어요. 그래도 모르는 링크는 열지 마세요.";

    return {
      text: trimmed,
      score: score,
      level: level,
      summary: summary,
      signals: signals,
      topSignals: signals.slice(0, 3),
      actions: actions.slice(0, 3),
      urls: urls,
      counts: {
        signals: signals.length,
        urls: urls.length,
        chars: trimmed.length
      }
    };
  }

  function code(str) {
    return "<code>" + escapeHtml(String(str)) + "</code>";
  }

  function escapeHtml(str) {
    return String(str)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  return {
    analyze: analyze,
    extractUrls: extractUrls,
    _brands: BRANDS,
    _shorteners: SHORTENERS
  };
})();
