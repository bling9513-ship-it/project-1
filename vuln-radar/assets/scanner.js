/* VulnRadar 스캔 엔진
 * 의존성 파일 텍스트를 파싱해 내장 피드(kev_feed.json)와 대조한다.
 * 브라우저와 Node 양쪽에서 쓸 수 있도록 DOMParser/fetch에 의존하지 않는다.
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.VRScanner = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  // 해시·커밋처럼 숫자로 시작하는 긴 문자열을 버전으로 오인하지 않도록 점(.) 구조를 요구한다.
  var VERSION_RE = /^\d+(?:\.\d+){0,5}(?:[._+-][0-9A-Za-z]+)*$/;
  var GENERIC_WORDS = { server: 1, runtime: 1, prime: 1, fleet: 1, contrast: 1, nebula: 1, hfs: 1 };

  /* ---------- 버전 비교 ---------- */

  function versionTokens(v) {
    var s = String(v).trim().toLowerCase().replace(/^v/, "");
    var raw = s.match(/\d+|[a-z]+/g);
    return raw || null;
  }

  function tokenRank(t) {
    var ranks = { dev: 0, a: 1, alpha: 1, b: 2, beta: 2, m: 2, rc: 3, pre: 3, preview: 3, snapshot: 3, lts: 5, sp: 6, final: 6, release: 6, ga: 6 };
    return Object.prototype.hasOwnProperty.call(ranks, t) ? ranks[t] : 4;
  }

  function cmpVersion(a, b) {
    if (a == null || b == null) return null;
    var ta = versionTokens(a);
    var tb = versionTokens(b);
    if (!ta || !tb) return null;
    var n = Math.min(ta.length, tb.length);
    for (var i = 0; i < n; i++) {
      var x = ta[i];
      var y = tb[i];
      var xn = /^\d+$/.test(x);
      var yn = /^\d+$/.test(y);
      var d;
      if (xn && yn) d = parseInt(x, 10) - parseInt(y, 10);
      else if (xn !== yn) d = xn ? 1 : -1;
      else d = tokenRank(x) - tokenRank(y) || (x < y ? -1 : x > y ? 1 : 0);
      if (d !== 0) return d > 0 ? 1 : -1;
    }
    if (ta.length === tb.length) return 0;
    var longer = ta.length > tb.length ? ta : tb;
    var rest = longer.slice(n);
    var allRelease = rest.every(function (t) {
      return /^\d+$/.test(t) ? parseInt(t, 10) === 0 : tokenRank(t) >= 5;
    });
    if (allRelease) return 0;
    return ta.length > tb.length ? 1 : -1;
  }

  function isVersion(v) {
    if (!v || typeof v !== "string") return false;
    if (!VERSION_RE.test(v.trim())) return false;
    return /\d/.test(v);
  }

  /* ---------- 영향 범위 문자열 파싱 ---------- */

  function parseAffected(text) {
    var result = { ok: false, ranges: [], exacts: [], bounds: [], raw: text || "" };
    if (!text) return result;

    var s = String(text);
    var open = s.lastIndexOf("(");
    var body = open >= 0 && s.trim().endsWith(")") ? s.slice(open + 1, s.lastIndexOf(")")) : s;
    body = body.replace(/외\s*$/, "").trim();
    if (!body) return result;

    var parts = body.split(",");
    var ranges = [];
    var exacts = [];
    var bounds = [];
    var pendingLo = null;
    var bad = false;

    parts.forEach(function (rawPart) {
      var part = rawPart.trim();
      if (!part) return;
      var m = part.match(/^(>=|>|<=|<|=)\s*(.+)$/);
      var op = null;
      var ver = part;
      if (m) {
        op = m[1];
        ver = m[2].trim();
        if (GENERIC_WORDS[ver.toLowerCase()]) bad = true;
        if (!isVersion(ver)) bad = true;
        if (bad) return;
      }
      if (bad) return;

      if (op === ">=" || op === ">") {
        pendingLo = { v: ver, inc: op === ">=" };
        return;
      }
      if (op === "<" || op === "<=") {
        ranges.push({ lo: pendingLo, hi: { v: ver, inc: op === "<=" } });
        bounds.push(ver);
        pendingLo = null;
        return;
      }
      if (op === "=") {
        exacts.push(ver);
        return;
      }
      // 연산자 없는 토큰도 버전 형식이어야 한다. 제품명·해시뿐이면 범위 해석 불가로 본다.
      if (!isVersion(ver)) {
        bad = true;
        return;
      }
      exacts.push(ver);
    });

    if (pendingLo) ranges.push({ lo: pendingLo, hi: null });
    if (bad) return result;

    // "< 12.10.0, 12.10.0" 처럼 경계값을 다시 적은 경우는 수정 버전 표기이므로 제외
    exacts = exacts.filter(function (v) {
      return !bounds.some(function (b) {
        return cmpVersion(v, b) === 0;
      });
    });
    if (!ranges.length && !exacts.length) return result;

    result.ok = true;
    result.ranges = ranges;
    result.exacts = exacts;
    result.bounds = bounds;
    return result;
  }

  function inRange(version, range) {
    if (range.lo) {
      var c1 = cmpVersion(version, range.lo.v);
      if (c1 == null) return null;
      if (range.lo.inc ? c1 < 0 : c1 <= 0) return false;
    }
    if (range.hi) {
      var c2 = cmpVersion(version, range.hi.v);
      if (c2 == null) return null;
      if (range.hi.inc ? c2 > 0 : c2 >= 0) return false;
    }
    return true;
  }

  /* ---------- 패키지 파싱 ---------- */

  function cleanVersionRange(v) {
    if (v == null) return null;
    var s = String(v).trim();
    if (!s) return null;
    if (/^(latest|next|\*|x)$/i.test(s)) return null;
    if (/^(git|github|file|link|workspace|https?):/i.test(s) || /^[a-z]+:\/\//i.test(s)) return null;
    s = s.replace(/^[\^~>=<\s]+/, "").trim();
    s = s.replace(/^v(?=\d)/i, "");
    if (!isVersion(s)) return null;
    return s;
  }

  function detectFormat(text, filename) {
    var name = (filename || "").toLowerCase();
    var t = (text || "").trim();
    if (/package\.json$/.test(name)) return "npm";
    if (/requirements.*\.txt$/.test(name) || /\.txt$/.test(name)) return "pip";
    if (/pom\.xml$/.test(name) || /\.xml$/.test(name)) return "maven";
    if (t.charAt(0) === "{") return "npm";
    if (/<project[\s>]/.test(t)) return "maven";
    return "pip";
  }

  function parsePackageJson(text) {
    var data;
    try {
      data = JSON.parse(text);
    } catch (e) {
      return { ok: false, eco: "npm", error: "package.json 형식이 아닙니다. 중괄호와 쉼표를 확인해 주세요." };
    }
    if (!data || typeof data !== "object") {
      return { ok: false, eco: "npm", error: "package.json 내용을 읽을 수 없습니다." };
    }
    var packages = [];
    var groups = [
      ["dependencies", "dependencies"],
      ["devDependencies", "devDependencies"],
      ["optionalDependencies", "optionalDependencies"],
      ["peerDependencies", "peerDependencies"]
    ];
    groups.forEach(function (g) {
      var deps = data[g[0]];
      if (!deps || typeof deps !== "object") return;
      Object.keys(deps).forEach(function (name) {
        packages.push({
          name: name,
          version: cleanVersionRange(deps[name]),
          declared: String(deps[name]),
          scope: g[1],
          approx: false
        });
      });
    });
    if (typeof data.packageManager === "string" && data.packageManager.indexOf("@") > 0) {
      var pm = data.packageManager.split("@");
      var pmName = pm[0];
      var pmVer = pm[1] ? pm[1].split("+")[0] : null;
      packages.push({
        name: pmName,
        version: cleanVersionRange(pmVer),
        declared: data.packageManager,
        scope: "packageManager",
        approx: false
      });
    }
    if (!packages.length) {
      return { ok: false, eco: "npm", error: "dependencies 항목을 찾지 못했습니다." };
    }
    return {
      ok: true,
      eco: "npm",
      label: "package.json",
      project: data.name || "",
      packages: packages,
      notes: []
    };
  }

  function parseRequirements(text) {
    var packages = [];
    var notes = [];
    var lines = String(text).replace(/\\\r?\n/g, " ").split(/\r?\n/);
    lines.forEach(function (raw) {
      var line = raw.split("#")[0].trim();
      if (!line) return;
      if (/^(-r|--requirement|-c|--constraint|--index-url|--extra-index-url|-i|--find-links|-f|--trusted-host|--no-binary|--only-binary|--hash)\b/.test(line)) {
        notes.push(line.split(/\s+/)[0] + " 은(는) 확인하지 않았습니다.");
        return;
      }
      if (line.indexOf("://") >= 0) {
        notes.push("URL·로컬 경로 의존성 1건은 확인하지 않았습니다.");
        return;
      }
      if (/^-e\b/.test(line)) {
        notes.push("편집 가능(editable) 설치 1건은 확인하지 않았습니다.");
        return;
      }
      var m = line.match(/^([A-Za-z0-9][A-Za-z0-9._-]*)\s*(\[[^\]]*\])?\s*(.*)$/);
      if (!m) return;
      var name = m[1];
      var spec = (m[3] || "").replace(/\s+/g, "");
      var version = null;
      var approx = false;
      var eq = spec.match(/===?\s*([0-9][\w.+-]*)/);
      if (eq) {
        version = cleanVersionRange(eq[1]);
      } else {
        var lower = spec.match(/>=?\s*([0-9][\w.+-]*)/);
        var tilde = spec.match(/~=\s*([0-9][\w.+-]*)/);
        if (tilde) {
          version = cleanVersionRange(tilde[1]);
          approx = true;
        } else if (lower) {
          version = cleanVersionRange(lower[1]);
          approx = true;
        }
      }
      packages.push({
        name: name,
        version: version,
        declared: spec || "",
        scope: spec ? "pinned" : "unpinned",
        approx: approx
      });
    });
    if (!packages.length) {
      return { ok: false, eco: "pip", error: "requirements.txt에서 패키지 줄을 찾지 못했습니다." };
    }
    return { ok: true, eco: "pip", label: "requirements.txt", project: "", packages: packages, notes: notes };
  }

  function decodeXml(s) {
    return s
      .replace(/&lt;/g, "<")
      .replace(/&gt;/g, ">")
      .replace(/&amp;/g, "&")
      .replace(/&quot;/g, '"')
      .replace(/&#39;/g, "'");
  }

  function tagText(block, tag) {
    var m = block.match(new RegExp("<" + tag + "(?:\\s[^>]*)?>([\\s\\S]*?)</" + tag + ">"));
    return m ? decodeXml(m[1].trim()) : "";
  }

  function parsePom(text) {
    var xml = String(text).replace(/<!--[\s\S]*?-->/g, "");
    var props = {};
    var propBlock = xml.match(/<properties>([\s\S]*?)<\/properties>/);
    if (propBlock) {
      var re = /<([A-Za-z0-9_.-]+)>([^<]*)<\/\1>/g;
      var pm;
      while ((pm = re.exec(propBlock[1]))) props[pm[1]] = decodeXml(pm[2].trim());
    }
    var projectVersion = tagText(xml, "version");
    var resolve = function (value) {
      if (!value) return "";
      var guard = 0;
      while (/\$\{([^}]+)\}/.test(value) && guard < 5) {
        value = value.replace(/\$\{([^}]+)\}/g, function (_, key) {
          if (key === "project.version") return projectVersion;
          return Object.prototype.hasOwnProperty.call(props, key) ? props[key] : "${" + key + "}";
        });
        guard++;
      }
      return value;
    };

    var packages = [];
    var unknown = 0;
    var re = /<dependency>([\s\S]*?)<\/dependency>/g;
    var m;
    while ((m = re.exec(xml))) {
      var block = m[1];
      var groupId = resolve(tagText(block, "groupId"));
      var artifactId = resolve(tagText(block, "artifactId"));
      if (!groupId || !artifactId) continue;
      var rawVersion = resolve(tagText(block, "version"));
      var scope = tagText(block, "scope") || "compile";
      var version = cleanVersionRange(rawVersion);
      if (!version) unknown++;
      packages.push({
        name: groupId + ":" + artifactId,
        groupId: groupId,
        artifactId: artifactId,
        version: version,
        declared: rawVersion || "",
        scope: scope,
        approx: false
      });
    }
    if (!packages.length) {
      return { ok: false, eco: "maven", error: "pom.xml에서 <dependency> 항목을 찾지 못했습니다." };
    }
    var notes = [];
    if (unknown) notes.push("버전을 읽지 못한 의존성 " + unknown + "건은 관리 BOM 값을 확인해야 합니다.");
    return { ok: true, eco: "maven", label: "pom.xml", project: "", packages: packages, notes: notes };
  }

  function parse(text, filename) {
    var t = (text || "").trim();
    if (!t) return { ok: false, eco: null, error: "파일 내용이나 텍스트를 먼저 넣어 주세요." };
    var eco = detectFormat(t, filename);
    var parsed = eco === "npm" ? parsePackageJson(t) : eco === "maven" ? parsePom(t) : parseRequirements(t);
    if (!parsed.ok) return parsed;
    var seen = {};
    parsed.packages = parsed.packages.filter(function (p) {
      var key = normalizeName(parsed.eco, p.name) + "@" + (p.version || "");
      if (seen[key]) return false;
      seen[key] = 1;
      return true;
    });
    return parsed;
  }

  /* ---------- 매칭 ---------- */

  function normalizeName(eco, name) {
    var n = String(name || "").trim().toLowerCase();
    if (eco === "pip") return n.replace(/[-_.]+/g, "-");
    if (eco === "npm") return n;
    return n;
  }

  function buildIndex(items) {
    var exact = {};
    var prefix = [];
    items.forEach(function (item) {
      var seenKey = {};
      (item.pkg || []).forEach(function (rule) {
        var key = rule.eco + ":" + normalizeName(rule.eco, rule.name);
        if (rule.mode === "prefix") {
          if (seenKey[key]) return;
          seenKey[key] = 1;
          prefix.push({ eco: rule.eco, prefix: key, item: item });
        } else {
          if (seenKey[key]) return;
          seenKey[key] = 1;
          if (!exact[key]) exact[key] = [];
          exact[key].push(item);
        }
      });
    });
    return { exact: exact, prefix: prefix };
  }

  function entryCandidates(pkg, eco, index) {
    var key = eco + ":" + normalizeName(eco, pkg.name);
    var found = (index.exact[key] || []).slice();
    index.prefix.forEach(function (rule) {
      if (rule.eco !== eco) return;
      if (key.indexOf(rule.prefix) === 0 && found.indexOf(rule.item) < 0) found.push(rule.item);
    });
    var seen = {};
    return found.filter(function (item) {
      if (seen[item.id]) return false;
      seen[item.id] = 1;
      return true;
    });
  }

  function evaluate(entry, pkg) {
    var version = pkg.version;
    var affected = entry.affected || [];
    var parsed = [];
    var okAll = false;
    affected.forEach(function (a) {
      var p = parseAffected(a);
      parsed.push(p);
      if (p.ok) okAll = true;
    });
    var bounds = [];
    parsed.forEach(function (p) {
      p.bounds.forEach(function (b) {
        if (isVersion(b)) bounds.push(b);
      });
    });

    var fixed = null;
    var candidates = [];
    bounds.forEach(function (b) {
      if (version && cmpVersion(b, version) > 0) candidates.push(b);
    });
    candidates.sort(cmpVersion);
    fixed = candidates.length ? candidates[0] : null;

    if (!version) {
      return {
        state: "unknown",
        reason: pkg.declared ? "선언된 버전(" + pkg.declared + ")을 해석할 수 없습니다." : "버전이 적혀 있지 않습니다.",
        fixed: fixed
      };
    }
    if (pkg.approx) {
      return {
        state: "unknown",
        reason: "requirements.txt에 범위(" + pkg.declared + ")만 적혀 있어 설치된 버전을 확정할 수 없습니다.",
        fixed: fixed
      };
    }
    if (!affected.length) {
      return { state: "unknown", reason: "공개된 영향 버전 정보가 없습니다.", fixed: fixed };
    }
    if (!okAll) {
      return { state: "unknown", reason: "영향 범위가 버전 비교 형식이 아니어서 직접 확인이 필요합니다.", fixed: fixed };
    }

    var hit = false;
    parsed.forEach(function (p) {
      if (!p.ok) return;
      p.exacts.forEach(function (v) {
        if (cmpVersion(version, v) === 0) hit = true;
      });
      p.ranges.forEach(function (r) {
        if (inRange(version, r) === true) hit = true;
      });
    });
    return { state: hit ? "affected" : "clear", reason: hit ? "" : "영향 범위 밖 버전입니다.", fixed: fixed };
  }

  function severityOf(entry) {
    if (entry.kev) return "immediate";
    if (entry.poc > 0 || (entry.cvss || 0) >= 7) return "warning";
    return "safe";
  }

  function commandFor(eco, pkg, fixed) {
    if (!fixed) return null;
    if (eco === "npm") {
      if (pkg.scope === "packageManager") return "corepack use " + pkg.name + "@" + fixed;
      return "npm install " + pkg.name + "@" + fixed;
    }
    if (eco === "pip") return 'pip install -U "' + pkg.name + ">=" + fixed + '"';
    if (eco === "maven") {
      return (
        "mvn versions:use-dep-version -Dincludes=" + pkg.name + " -DdepVersion=" + fixed + " -DforceVersion=true"
      );
    }
    return null;
  }

  function scan(parsed, feed) {
    var items = feed && feed.items ? feed.items : [];
    var index = buildIndex(items);
    var matched = [];
    var safe = [];
    var mappable = items.filter(function (i) {
      return (i.pkg || []).length;
    }).length;

    parsed.packages.forEach(function (pkg) {
      var cands = entryCandidates(pkg, parsed.eco, index);
      if (!cands.length) {
        safe.push({ pkg: pkg, reason: "내장 피드에 이 패키지의 KEV·고위험 CVE가 없습니다." });
        return;
      }
      var hits = [];
      var clears = [];
      cands.forEach(function (entry) {
        var ev = evaluate(entry, pkg);
        if (ev.state === "affected" || ev.state === "unknown") {
          hits.push({ entry: entry, eval: ev });
        } else {
          clears.push({ entry: entry, eval: ev });
        }
      });
      if (!hits.length) {
        safe.push({
          pkg: pkg,
          reason: "영향 범위 밖 버전입니다 (" + clears.map(function (c) { return c.entry.id; }).join(", ") + ")"
        });
        return;
      }
      var verdict = "warning";
      if (hits.some(function (h) { return h.entry.kev; })) verdict = "immediate";
      else if (hits.some(function (h) { return h.entry.poc > 0 || (h.entry.cvss || 0) >= 7; })) verdict = "warning";
      else verdict = "low";

      var fixed = null;
      hits.forEach(function (h) {
        if (h.eval.fixed && (!fixed || cmpVersion(h.eval.fixed, fixed) > 0)) fixed = h.eval.fixed;
      });
      var worst = hits.slice().sort(function (a, b) {
        return (
          (b.entry.kev ? 1 : 0) - (a.entry.kev ? 1 : 0) ||
          (b.entry.cvss || 0) - (a.entry.cvss || 0) ||
          (b.entry.poc || 0) - (a.entry.poc || 0)
        );
      })[0];

      matched.push({
        eco: parsed.eco,
        name: pkg.name,
        version: pkg.version,
        declared: pkg.declared,
        scope: pkg.scope,
        verdict: verdict,
        cves: hits.map(function (h) {
          return { entry: h.entry, eval: h.eval, severity: severityOf(h.entry) };
        }),
        worst: worst.entry,
        fixed: fixed,
        command: commandFor(parsed.eco, pkg, fixed),
        clears: clears.length
      });
    });

    var order = { immediate: 0, warning: 1, low: 2 };
    matched.sort(function (a, b) {
      return (
        order[a.verdict] - order[b.verdict] ||
        (b.worst.kev ? 1 : 0) - (a.worst.kev ? 1 : 0) ||
        String(a.worst.kevDue || "9999").localeCompare(String(b.worst.kevDue || "9999")) ||
        (b.worst.cvss || 0) - (a.worst.cvss || 0) ||
        a.name.localeCompare(b.name)
      );
    });
    safe.sort(function (a, b) {
      return a.pkg.name.localeCompare(b.pkg.name);
    });

    var counts = { immediate: 0, warning: 0, low: 0, safe: safe.length, cves: 0 };
    matched.forEach(function (m) {
      counts[m.verdict] = (counts[m.verdict] || 0) + 1;
      counts.cves += m.cves.length;
    });

    return {
      eco: parsed.eco,
      label: parsed.label,
      project: parsed.project || "",
      packages: parsed.packages.length,
      matched: matched,
      safe: safe,
      notes: parsed.notes || [],
      counts: counts,
      mappable: mappable,
      feedTotal: items.length
    };
  }

  return {
    parse: parse,
    scan: scan,
    detectFormat: detectFormat,
    parseAffected: parseAffected,
    cmpVersion: cmpVersion,
    isVersion: isVersion,
    buildIndex: buildIndex,
    normalizeName: normalizeName
  };
});
