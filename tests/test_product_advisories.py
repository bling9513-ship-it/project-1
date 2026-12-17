#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""제품·런타임·OS·DB 공식 보안 공지 수집 회귀 테스트 (2026-12-17).

배경
  CVE 수집이 CISA KEV·NVD·CIRCL·경보/뉴스에만 의존해, 벤더가 먼저 공지하고 NVD 레코드가
  늦게 등록되는 제품(WEB/WAS·런타임·OS·DB) 취약점이 리포트에 늦게 들어왔다. 사용자가 승인한
  17개 공식 출처를 cve_crawler.py 에 붙이면서, 각 사이트의 실제 응답 형식이 바뀌어도
  파서가 조용히 0건이 되지 않도록 형식별 회귀 검사를 남긴다.

검증
  1) 출처 설정 — 모든 kind 에 파서가 있고 이름이 겹치지 않는다.
  2) 형식별 파서 — HTTPD·Tomcat·NGINX·GitHub 권고·OpenSSL·Node.js·Python·Kubernetes·
     OpenJDK·Ubuntu USN·Red Hat·Debian DSA·PostgreSQL·Oracle CPU
  3) 실패 격리 — 한 출처가 예외를 내도 빈 목록으로 넘어간다.
  4) 후보 정렬 — CVE 경보 후보는 순위 → 최신 발행순, 날짜 없는 공지는 뒤로, 이미 DB 에 있는 CVE 는 제외.

실행: python3 tests/test_product_advisories.py
"""
import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import cve_crawler as cc  # noqa: E402

failures = []


def check(name, cond, detail=""):
    if cond:
        print("  [통과] %s" % name)
    else:
        failures.append("%s%s" % (name, (" — %s" % detail) if detail else ""))
        print("  [실패] %s%s" % (name, (" — %s" % detail) if detail else ""))


def source(kind, **kw):
    base = {"name": "테스트", "kind": kind, "url": "https://example.test/", "days": 3650,
            "rank": 2, "cap": 50}
    base.update(kw)
    return base


def real_source(name, **kw):
    """실제 설정값(URL·days·rank·cap)을 그대로 쓰되 테스트용으로 일부만 덮어쓴다."""
    base = next(dict(s) for s in cc.PRODUCT_ADVISORY_SOURCES if s["name"] == name)
    base.update(kw)
    return base


class serve_text:
    """파서가 여는 URL 을 픽스처로 바꿔 끼운다(부분 일치 우선순위 = dict 순서)."""

    def __init__(self, mapping):
        self.mapping = mapping

    def __enter__(self):
        self.old = cc.http_text

        def fake(url, timeout=45, accept=None, ua=None):
            for key, value in self.mapping.items():
                if key in url:
                    return value
            raise AssertionError("예상하지 못한 URL: %s" % url)

        cc.http_text = fake
        return self

    def __exit__(self, *exc):
        cc.http_text = self.old
        return False


class serve_json:
    """JSON API 응답을 픽스처로 바꾸고 마지막 호출 URL 을 남긴다."""

    def __init__(self, payload):
        self.payload = payload
        self.urls = []

    def __enter__(self):
        self.old = cc.http_json

        def fake(url, *a, **kw):
            self.urls.append(url)
            return self.payload

        cc.http_json = fake
        return self

    def __exit__(self, *exc):
        cc.http_json = self.old
        return False


# ---------------------------------------------------------------------------
# 실제 응답에서 가져온 형식 축약본
# ---------------------------------------------------------------------------
HTTPD_HTML = """
<h1 id="2.4.66">Fixed in Apache HTTP Server 2.4.66</h1>
<p class="cve-summary">Released <time datetime="2025-12-04">2025-12-04</time> &middot; <strong>2 CVEs</strong></p>
<dl class="cve-list">
<dt><h3 id="CVE-2025-58098"><a href="https://www.cve.org/CVERecord?id=CVE-2025-58098">CVE-2025-58098</a> (moderate): <name name="CVE-2025-58098">Apache HTTP Server: SSI adds query string to #exec cmd</name>
<a class="headerlink" href="#CVE-2025-58098" title="Permanent link">&para;</a></h3></dt>
<dd><p>This issue affects Apache HTTP Server before 2.4.66.</p></dd>
<dt><h3 id="CVE-2025-66200"><a href="https://www.cve.org/CVERecord?id=CVE-2025-66200">CVE-2025-66200</a> (low): <name name="CVE-2025-66200">Apache HTTP Server: mod_userdir bypass</name>
<a class="headerlink" href="#CVE-2025-66200" title="Permanent link">&para;</a></h3></dt>
</dl>
"""

TOMCAT_HTML = """
<h3 id="Fixed_in_Apache_Tomcat_10.1.63"><span class="pull-right">2026-12-09</span> Fixed in Apache Tomcat 10.1.63</h3><div class="text">
<p><strong>Important: TLS-mode cluster accepts unauthenticated channel messages over UDP</strong>
   <a href="http://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-140028" rel="nofollow">CVE-2026-140028</a></p>
<p>Improper enforcement of message integrity during transmission.</p>
<p><strong>Low: Trailing slash on WebDAV PUT bypasses constraints</strong>
   <a href="http://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-138046" rel="nofollow">CVE-2026-138046</a></p>
</div>
<h3 id="Fixed_in_Apache_Tomcat_10.1.62"><span class="pull-right">2026-11-16</span> Fixed in Apache Tomcat 10.1.62</h3><div class="text">
<p><strong>Moderate: Old issue</strong>
   <a href="http://cve.mitre.org/cgi-bin/cvename.cgi?name=CVE-2026-100001" rel="nofollow">CVE-2026-100001</a></p>
</div>
"""

NGINX_HTML = """
<ul>
<li><p>Use-after-free when discarding request body<br><a href="https://my.f5.com/manage/s/article/K000163952">Advisory</a><br><a href="https://www.cve.org/CVERecord?id=CVE-2026-137663">CVE-2026-137663</a><br>Not vulnerable: 1.31.11+, 1.30.9+<br>Vulnerable: 0.8.21-1.31.10</p></li>
<li><p>Buffer overflow in the ngx_http_mp4_module<br><a href="https://my.f5.com/manage/s/article/K000163958">Advisory</a><br><a href="https://www.cve.org/CVERecord?id=CVE-2026-141138">CVE-2026-141138</a><br>Not vulnerable: 1.31.11+</p></li>
</ul>
"""

GHSA_JSON = [
    {"ghsa_id": "GHSA-qc22-rmgc-vg94", "cve_id": "CVE-2026-133968", "summary": "MONAILabel path traversal",
     "severity": "critical", "published_at": "2026-12-16T21:47:55Z",
     "html_url": "https://github.com/advisories/GHSA-qc22-rmgc-vg94",
     "identifiers": [{"type": "GHSA", "value": "GHSA-qc22-rmgc-vg94"}, {"type": "CVE", "value": "CVE-2026-133968"}],
     "vulnerabilities": [{"package": {"ecosystem": "pip", "name": "monailabel"}}]},
    {"ghsa_id": "GHSA-aaaa-bbbb-cccc", "cve_id": None, "summary": "CVE 없는 GHSA 단독 권고",
     "severity": "low", "published_at": "2026-12-15T00:00:00Z", "html_url": "https://github.com/advisories/GHSA-aaaa-bbbb-cccc",
     "identifiers": [{"type": "GHSA", "value": "GHSA-aaaa-bbbb-cccc"}], "vulnerabilities": []},
]

OPENSSL_HTML = """
<h2 id="2026">2026</h2>
<h3 id="CVE-2026-120665">CVE-2026-120665</h3>
<div class="grid grid-cols-6 gap-2">
  <div><span class="font-semibold">Severity</span></div><div class="col-span-5">Moderate</div>
  <div><span class="font-semibold">Published at</span></div><div class="col-span-5">1 December 2026</div>
  <div><span class="font-semibold">Title</span></div><div class="col-span-5">ECH Server Name Verification Bypass</div>
</div>
"""

NODE_RSS = """<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0"><channel><title>Node.js Blog: Vulnerability Reports</title>
<item><title><![CDATA[Wednesday, December 9, 2026 Security Releases]]></title>
<link>https://nodejs.org/en/blog/vulnerability/december-2026-security-releases</link>
<pubDate>Wed, 09 Dec 2026 00:00:00 GMT</pubDate></item>
<item><title><![CDATA[Wednesday, November 11, 2026 Security Releases]]></title>
<link>https://nodejs.org/en/blog/vulnerability/november-2026-security-releases</link>
<pubDate>Wed, 11 Nov 2026 00:00:00 GMT</pubDate></item>
</channel></rss>"""

NODE_BLOG = """
<h3 id="http2-uaf"><a href="#http2-uaf">HTTP/2: use-after-free of in-flight file read (CVE-2026-143941) - (high)</a></h3>
<p>A use-after-free in Node.js HTTP/2 file responses lets a remote client crash a server.</p>
<h3 id="crypto-dos"><a href="#crypto-dos">Crypto: timing oracle (CVE-2026-143942) - (medium)</a></h3>
<p>A timing side channel in the crypto module.</p>
"""

PYTHON_HTML = """
<ul>
<li class="toctree-l2"><a class="reference internal" href="vuln/expat-billion-laughs.html">CVE-2013-0340 Billion Laughs fixed in Expat 2.4.0</a></li>
<li class="toctree-l2"><a class="reference internal" href="vuln/urllib-100-continue-loop.html">CVE-2021-3737: urllib HTTP client possible infinite loop</a></li>
<li class="toctree-l2"><a class="reference internal" href="vuln/urllib_parse_newline_tabs.html">urllib.parse should sanitize urls</a></li>
</ul>
"""

K8S_JSON = {"items": [
    {"id": "CVE-2026-153332", "summary": "client-node auth provider bypass",
     "date_published": "2026-12-16T21:38:38Z", "url": "https://github.com/kubernetes/kubernetes/issues/145015",
     "content_text": "A security issue was discovered... assigned **CVE-2026-153332**."},
]}

OPENJDK_INDEX = """<ul><li><a href="2026-11-17">2026/11/17 (latest)</a></li>
<li><a href="2026-10-21">2026/10/21</a></li></ul>"""

OPENJDK_PAGE = """
<h1>OpenJDK Vulnerability Advisory: 2026/11/17</h1>
<table class="risk-matrix"><tr><th>CVE ID</th><th>Component</th><th>CVSSv3.1</th></tr>
<tr><td nowrap="nowrap"><a href="https://nvd.nist.gov/vuln/detail/CVE-2026-114938">CVE-2026-114938</a></td><td nowrap="nowrap">hotspot/<br />compiler</td><td>8.1<br />NHNNUHHH</td><td></td></tr>
<tr><td nowrap="nowrap"><a href="https://nvd.nist.gov/vuln/detail/CVE-2026-114939">CVE-2026-114939</a></td><td nowrap="nowrap">security-libs/<br />org.ietf.jgss</td><td>7.4<br />NHNNUHHN</td><td></td></tr>
</table>
"""

UBUNTU_JSON = {"notices": [
    {"id": "USN-9878-1", "title": "GStreamer vulnerability", "published": "2026-12-17T02:34:09.141826",
     "description": "It was discovered that GStreamer did not limit recursion.",
     "cves": [{"id": "CVE-2026-145199", "notices_ids": ["USN-9878-1"]}],
     "release_packages": {"jammy": [{"name": "gstreamer1.0", "is_source": True}]}},
    {"id": "USN-9877-1", "title": "CVE 없는 공지", "published": "2026-12-16T00:00:00",
     "cves": [], "release_packages": {}},
]}

REDHAT_JSON = [
    {"CVE": "CVE-2026-154626", "severity": "moderate", "public_date": "2026-12-16T21:42:15Z",
     "bugzilla_description": "shim: ignored StartImage uninstall error causes signed-chain boot UAF",
     "cvss3_score": "4.7"},
    {"CVE": "not-a-cve", "severity": "low", "public_date": "2026-12-16T00:00:00Z"},
]

DEBIAN_RDF = """<?xml version="1.0" encoding="UTF-8" ?>
<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#" xmlns="http://purl.org/rss/1.0/" xmlns:dc="http://purl.org/dc/elements/1.1/">
<channel rdf:about="https://www.debian.org/security/dsa.rdf"><title>Debian Security</title></channel>
<item rdf:about="https://lists.debian.org/debian-security-announce/2026/msg00641.html">
<title>DSA-6718-1 ark - security update</title>
<link>https://lists.debian.org/debian-security-announce/2026/msg00641.html</link>
<dc:date>2026-12-16</dc:date>
<description>missing validation in the Ark archive utility.</description>
</item>
</rdf:RDF>"""

DEBIAN_TRACKER = "<html><body><h1>DSA-6718-1</h1><a href='/tracker/CVE-2026-131961'>CVE-2026-131961</a></body></html>"

POSTGRES_HTML = """
<table class="table"><tr><th>Reference</th><th>Affected</th><th>Fixed</th><th>Component</th><th>Description</th></tr>
<tr>
  <td><span class="nobr"><a href="/support/security/CVE-2026-120154/">CVE-2026-120154</a></span><br/>
      <a href="/about/news/postgresql-187-released-3442/">Announcement</a><br/></td>
  <td>18, 17, 16, 15</td>
  <td>18.7, 17.12, 16.16, 15.20</td>
  <td>core server<br/><a href="#">4.3</a></td>
  <td>PostgreSQL INSERT ... ON CONFLICT can read rows despite row security policies</td>
</tr>
</table>
"""

ORACLE_INDEX = """
<a href="/security-alerts/cpuoct2026.html">Oracle Critical Patch Update Advisory - October 2026</a>
<a href="/security-alerts/cpujul2026.html">Oracle Critical Patch Update Advisory - July 2026</a>
"""

ORACLE_CPU = """
<a name="AppendixDB" id="AppendixDB"></a><h3>Oracle Database Server</h3>
<table><tr><td>CVE-2026-75803</td></tr><tr><td>CVE-2026-75804</td></tr></table>
<a name="AppendixJAVA" id="AppendixJAVA"></a><h3>Oracle Java SE</h3>
<table><tr><td>CVE-2026-50001</td></tr></table>
<a name="AppendixMSQL" id="AppendixMSQL"></a><h3>Oracle MySQL</h3>
<table><tr><td>CVE-2026-60001</td></tr></table>
<a name="AppendixEBS" id="AppendixEBS"></a><h3>Oracle E-Business Suite</h3>
<table><tr><td>CVE-2026-99999</td></tr></table>
"""


# ---------------------------------------------------------------------------
# 1) 출처 설정
# ---------------------------------------------------------------------------
def test_sources_config():
    print("\n[1] 출처 설정")
    kinds = {s["kind"] for s in cc.PRODUCT_ADVISORY_SOURCES}
    check("모든 kind 에 파서 존재", kinds <= set(cc._PRODUCT_FETCHERS),
          kinds - set(cc._PRODUCT_FETCHERS))
    names = [s["name"] for s in cc.PRODUCT_ADVISORY_SOURCES]
    check("출처 이름 중복 없음", len(names) == len(set(names)))
    check("모든 출처에 cap 지정", all(s.get("cap") for s in cc.PRODUCT_ADVISORY_SOURCES))
    check("공식 출처 이름 집합 일치", cc.OFFICIAL_SOURCE_NAMES == set(names))
    for need in ("Apache HTTP Server", "NGINX", "PHP", "OpenSSL", "Node.js", "Kubernetes",
                 "OpenJDK", "Ubuntu USN", "Red Hat", "Debian DSA", "PostgreSQL", "Oracle CPU",
                 # 2차 확장 11곳
                 "Cisco PSIRT", "Fortinet FortiGuard", "Palo Alto PSIRT", "GitLab", "Jenkins",
                 "VMware/Broadcom", "Google Chrome", "Android Bulletin", "Apple Security",
                 "Redis", "MariaDB"):
        check("%s 포함" % need, need in names)
    check("출처 28곳", len(names) == 28, len(names))


# ---------------------------------------------------------------------------
# 2) 형식별 파서
# ---------------------------------------------------------------------------
def test_httpd():
    print("\n[2] Apache HTTP Server")
    with serve_text({"httpd.apache.org": HTTPD_HTML}):
        items = cc._fetch_httpd_advisories(real_source("Apache HTTP Server"))
    check("CVE 2건", len(items) == 2, len(items))
    first = items[0]
    check("릴리스 날짜를 발행일로", first["published_at"] == "2025-12-04", first["published_at"])
    check("버전·제목", first["title"].startswith("Apache HTTP Server 2.4.66:"), first["title"])
    check("CVE 지정", first["cve_ids"] == ["CVE-2025-58098"], first["cve_ids"])
    check("위험도 요약", "moderate" in first["summary"], first["summary"])


def test_tomcat():
    print("\n[3] Apache Tomcat")
    with serve_text({"tomcat.apache.org": TOMCAT_HTML}):
        items = cc._fetch_tomcat_advisories(real_source("Apache Tomcat 10"))
    check("CVE 3건", len(items) == 3, len(items))
    check("릴리스 날짜", items[0]["published_at"] == "2026-12-09", items[0]["published_at"])
    check("위험도 접두어 분리", items[0]["title"].startswith("Apache Tomcat 10.1.63: TLS-mode"),
          items[0]["title"])
    check("위험도 요약 유지", "Important" in items[0]["summary"], items[0]["summary"])


def test_nginx():
    print("\n[4] NGINX")
    with serve_text({"nginx.org": NGINX_HTML}):
        items = cc._fetch_nginx_advisories(real_source("NGINX"))
    check("CVE 2건", len(items) == 2, len(items))
    check("제목·CVE", items[0]["title"].startswith("NGINX: Use-after-free") and
          items[0]["cve_ids"] == ["CVE-2026-137663"], items[0])
    check("F5 권고 링크", items[0]["link"].startswith("https://my.f5.com/"), items[0]["link"])


def test_gh_advisories():
    print("\n[5] GitHub Security Advisories")
    with serve_json(GHSA_JSON):
        items = cc._fetch_gh_advisories(real_source("GitHub Security Advisories"))
    check("CVE 있는 권고만", len(items) == 1, len(items))
    check("CVE ID", items[0]["cve_ids"] == ["CVE-2026-133968"], items[0]["cve_ids"])
    check("발행일", items[0]["published_at"] == "2026-12-16", items[0]["published_at"])
    check("패키지 생태계 표기", "pip/monailabel" in items[0]["summary"], items[0]["summary"])


def test_openssl():
    print("\n[6] OpenSSL")
    with serve_text({"openssl-library.org": OPENSSL_HTML}):
        items = cc._fetch_openssl_advisories(real_source("OpenSSL"))
    check("CVE 1건", len(items) == 1, len(items))
    check("영문 날짜 → ISO", items[0]["published_at"] == "2026-12-01", items[0]["published_at"])
    check("제목", "ECH Server Name Verification Bypass" in items[0]["title"], items[0]["title"])


def test_node():
    print("\n[7] Node.js")
    old = cc.http_text

    def fake(url, timeout=45, accept=None):
        return NODE_RSS if url.endswith(".xml") else NODE_BLOG

    cc.http_text = fake
    try:
        items = cc.fetch_product_advisories(real_source("Node.js", days=3650))
    finally:
        cc.http_text = old
    check("피드 2편 × CVE 2건 = 4건", len(items) == 4, len(items))
    check("릴리스 발행일", items[0]["published_at"] == "2026-12-09", items[0]["published_at"])
    check("CVE 절 제목", "HTTP/2" in items[0]["title"], items[0]["title"])
    check("본문 요약", "use-after-free" in items[0]["summary"].lower(), items[0]["summary"])


def test_python():
    print("\n[8] Python")
    with serve_text({"python-security.readthedocs.io": PYTHON_HTML}):
        items = cc._fetch_python_advisories(real_source("Python"))
    check("CVE 제목만 2건", len(items) == 2, [i["title"] for i in items])
    check("CVE ID", items[0]["cve_ids"] == ["CVE-2013-0340"], items[0]["cve_ids"])


def test_kubernetes():
    print("\n[9] Kubernetes")
    with serve_json(K8S_JSON):
        items = cc._fetch_kubernetes_advisories(real_source("Kubernetes"))
    check("CVE 1건", len(items) == 1, len(items))
    check("id 를 CVE 로", items[0]["cve_ids"] == ["CVE-2026-153332"], items[0]["cve_ids"])
    check("발행일", items[0]["published_at"] == "2026-12-16", items[0]["published_at"])


def test_openjdk():
    print("\n[10] OpenJDK")
    old = cc.http_text

    def fake(url, timeout=45, accept=None):
        return OPENJDK_INDEX if url.endswith("advisories/") else OPENJDK_PAGE

    cc.http_text = fake
    try:
        items = cc.fetch_product_advisories(real_source("OpenJDK", days=3650))
    finally:
        cc.http_text = old
    # 픽스처는 두 날짜 모두 같은 권고 본문을 돌려주므로 2편 × CVE 2건 = 4건이 된다.
    # 여기서 확인하려는 것은 cap(항목 상한 30)이 권고 1편의 CVE 를 잘라내지 않는지다.
    check("cap 이 권고 1편의 CVE 를 자르지 않음", len(items) == 4, len(items))
    check("발행일 = 권고 날짜", items[0]["published_at"] == "2026-11-17", items[0]["published_at"])
    check("컴포넌트 요약", "hotspot" in items[0]["summary"], items[0]["summary"])


def test_ubuntu():
    print("\n[11] Ubuntu USN")
    with serve_json(UBUNTU_JSON):
        items = cc._fetch_ubuntu_advisories(real_source("Ubuntu USN"))
    check("CVE 있는 공지 1건", len(items) == 1, len(items))
    check("USN ID + CVE", items[0]["title"].startswith("USN-9878-1") and
          items[0]["cve_ids"] == ["CVE-2026-145199"], items[0]["title"])
    check("패키지 표기", "gstreamer1.0" in items[0]["summary"], items[0]["summary"])


def test_redhat():
    print("\n[12] Red Hat")
    with serve_json(REDHAT_JSON) as api:
        items = cc._fetch_redhat_advisories(real_source("Red Hat"))
    check("조회 시작일 반영", "after=20" in (api.urls[-1] if api.urls else ""), api.urls)
    check("CVE 형식만 1건", len(items) == 1, len(items))
    check("CVSS 표기", "4.7" in items[0]["summary"], items[0]["summary"])


def test_debian():
    print("\n[13] Debian DSA")
    old = cc.http_text

    def fake(url, timeout=45, accept=None):
        return DEBIAN_TRACKER if "security-tracker" in url else DEBIAN_RDF

    cc.http_text = fake
    try:
        items = cc.fetch_product_advisories(real_source("Debian DSA", days=3650))
    finally:
        cc.http_text = old
    check("DSA 1건", len(items) == 1, len(items))
    check("추적 페이지에서 CVE 보강", items[0]["cve_ids"] == ["CVE-2026-131961"], items[0]["cve_ids"])
    check("DSA 제목 유지", items[0]["title"].startswith("DSA-6718-1"), items[0]["title"])


def test_postgres():
    print("\n[14] PostgreSQL")
    with serve_text({"postgresql.org": POSTGRES_HTML}):
        items = cc._fetch_postgres_advisories(real_source("PostgreSQL"))
    check("CVE 1건", len(items) == 1, len(items))
    check("영향·수정 버전 요약", "18.7" in items[0]["summary"], items[0]["summary"])
    check("CVE 상세 링크", items[0]["link"].endswith("/support/security/CVE-2026-120154/"), items[0]["link"])


def test_oracle():
    print("\n[15] Oracle CPU")
    old = cc.http_text

    def fake(url, timeout=45, accept=None):
        return ORACLE_CPU if url.endswith("cpuoct2026.html") else ORACLE_INDEX

    cc.http_text = fake
    try:
        items = cc.fetch_product_advisories(real_source("Oracle CPU"))
    finally:
        cc.http_text = old
    ids = {it["cve_ids"][0] for it in items}
    check("DB·MySQL·Java 부록만", ids == {"CVE-2026-75803", "CVE-2026-75804", "CVE-2026-50001",
                                        "CVE-2026-60001"}, ids)
    check("EBS 부록 제외", "CVE-2026-99999" not in ids)
    check("최신 CPU 선택(OCT 2026)", items[0]["title"].endswith("CPU OCT 2026 (CVE-2026-75803)"),
          items[0]["title"])


# ---------------------------------------------------------------------------
# 2차 확장 11곳(2026-12-17) — 실제 응답에서 가져온 형식 축약본
# ---------------------------------------------------------------------------
CISCO_RSS = """<?xml version="1.0" encoding="utf-8" ?>
<rss version="2.0"><channel><title>Cisco Security Advisory</title>
<item>
  <title>Cisco Secure Firewall ASA Software Remote Code Execution Vulnerability</title>
  <link>https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-asaftd-vpn-rce</link>
  <description>&lt;p&gt;A vulnerability in Cisco Secure Firewall ASA Software could allow an unauthenticated attacker
  to execute arbitrary code as root. This vulnerability is identified by CVE-2026-131524.&lt;/p&gt;</description>
  <pubDate>2026-12-16 16:00:53.0</pubDate>
</item>
<item>
  <title>Cisco Event Response: General Security Advisory Without CVE</title>
  <link>https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-event</link>
  <description>&lt;p&gt;No identifier in this notice.&lt;/p&gt;</description>
  <pubDate>2026-12-15 10:00:00.0</pubDate>
</item>
</channel></rss>"""

FORTINET_RSS = """<?xml version='1.0' encoding='UTF-8'?>
<rss version="2.0"><channel><title>FortiGuard Center - IR Advisories</title>
<item><title>Path confusion vulnerability in GUI</title>
<link>https://fortiguard.fortinet.com/psirt/FG-IR-26-280</link>
<description><![CDATA[<p><strong>CVSSv3 Score:</strong> 9.8</p>
<p>A path confusion vulnerability [CWE-22] in FortiWeb may allow an unauthenticated attacker to bypass the GUI
login, tracked as CVE-2026-142383.</p>]]></description>
<pubDate>Wed, 09 Dec 2026 00:00:00 -0700</pubDate></item>
<item><title>Concurrent execution using shared resource</title>
<link>https://fortiguard.fortinet.com/psirt/FG-IR-26-292</link>
<description><![CDATA[<p><strong>CVSSv3 Score:</strong> 7.5</p><p>Race condition in Apache worker handling.</p>]]></description>
<pubDate>Wed, 09 Dec 2026 00:00:00 -0700</pubDate></item>
</channel></rss>"""

PALOALTO_RSS = """<?xml version="1.0" encoding="utf-8" ?><rss version="2.0"><channel>
<item><title>CVE-2026-0342 PAN-OS: Improper Signature Validation Vulnerability (Severity: HIGH)</title>
<pubDate>2026-12-14T04:45:00.000Z</pubDate>
<link>https://security.paloaltonetworks.com/CVE-2026-0342</link></item>
<item><title>CVE-2026-0337 Idira PAM Self-Hosted - PSM: Sensitive Information Disclosure in Deployment Logs (Severity: MEDIUM)</title>
<pubDate>2026-12-15T22:45:00.000Z</pubDate>
<link>https://security.paloaltonetworks.com/CVE-2026-0337</link></item>
</channel></rss>"""

GITLAB_ATOM = """<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom">
<title>GitLab Patch Releases</title>
<entry><title>GitLab Patch Release: 19.6.3, 19.5.10, 19.4.12</title>
<link href="https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-3-released/" rel="alternate"/>
<published>2026-12-09T00:00:00Z</published>
<content type="html"><![CDATA[<p>These versions contain important security fixes.</p>
<p><a href="https://gitlab.com/gitlab-org/gitlab/-/issues/1">CVE-2026-137111</a> Stored XSS in wikis</p>
<p>CVE-2026-137112 Denial of service in GraphQL</p>]]></content></entry>
<entry><title>GitLab Patch Release: 19.6.2</title>
<link href="https://docs.gitlab.com/releases/patches/patch-release-gitlab-19-6-2-released/" rel="alternate"/>
<published>2026-11-25T00:00:00Z</published>
<content type="html"><![CDATA[<p>Bug fixes only, no security identifiers.</p>]]></content></entry>
</feed>"""

JENKINS_INDEX = """<div class='row'><ul>
<li><a href='/security/advisory/2026-12-09/'> Jenkins Security Advisory 2026-12-09 </a><br>
<small><ul><li><span>Affects Plugins:</span> <a href='https://plugins.jenkins.io/git-client'>Git client</a></li></ul></small></li>
<li><a href='/security/advisory/2026-11-25/'> Jenkins Security Advisory 2026-11-25 </a><br>
<small><ul><li>Affects Jenkins Core</li></ul></small></li>
</ul></div>"""

JENKINS_ADV = """<h2> Descriptions </h2>
<h3 id='SECURITY-4266'> OS command injection vulnerability in Git client Plugin </h3>
<strong> SECURITY-4266 / CVE-2026-148490 </strong> <br>
<strong> Severity (CVSS): </strong> <a href='https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N'> High </a> <br>
<strong> Affected plugin: <nobr> <a href='https://plugins.jenkins.io/git-client'> <code>git-client</code> </a> </nobr> </strong> <br>
<strong> Description: </strong> <div class="paragraph"><p>Git client Plugin does not validate the remote URL.</p></div>
<h3 id='SECURITY-4290'> Missing permission check in Generic Webhook Trigger Plugin </h3>
<strong> SECURITY-4290 / CVE-2026-148491 </strong> <br>
<strong> Severity (CVSS): </strong> <a href='https://www.first.org/cvss/calculator/3.1#CVSS:3.1/AV:N'> Medium </a> <br>
<strong> Description: </strong> <div class="paragraph"><p>Missing permission check allows token capture.</p></div>"""

BROADCOM_JSON = {"success": True, "data": {"list": [
    {"affectedCve": "CVE-2026-123890, CVE-2026-123891", "documentId": "VCDSA39495",
     "notificationUrl": "https://support.broadcom.com/web/ecx/support-content-notification/-/external/content/SecurityAdvisories/0/39495",
     "published": "19 November 2026", "severity": "CRITICAL", "supportProducts": "VMware Cloud Foundation",
     "title": "VMSA-2026-0009: VMware vCenter updates address multiple vulnerabilities (CVE-2026-123890, CVE-2026-123891)"},
    {"affectedCve": "", "documentId": "VCDCA12345", "notificationUrl": "https://support.broadcom.com/x",
     "published": "10 November 2026", "severity": "MEDIUM", "supportProducts": "VMware Cloud Foundation",
     "title": "No CVE listed in this advisory"},
], "pageInfo": {"totalCount": 2, "currentPage": 0}}}

CHROME_ATOM = """<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><title type="text">Stable Channel Update for Desktop</title>
<link rel="alternate" type="text/html" href="https://chromereleases.googleblog.com/2026/12/stable-channel-update-for-desktop.html"/>
<published>2026-12-15T00:00:00.000+00:00</published>
<content type="html"><![CDATA[<p>The Stable channel has been updated.</p>
<p>[$5000][1] High CVE-2026-153134: Type Confusion in V8. Reported by A on 2026-12-01</p>
<p>[$3000][2] Medium CVE-2026-153207: Inappropriate implementation in Blink.</p>]]></content></entry>
<entry><title type="text">Chrome for Android Update</title>
<link rel="alternate" type="text/html" href="https://chromereleases.googleblog.com/2026/12/chrome-for-android-update.html"/>
<published>2026-12-16T00:00:00.000+00:00</published>
<content type="html"><![CDATA[<p>No security fixes, only version number.</p>]]></content></entry>
</feed>"""

ANDROID_OVERVIEW = """<table><tr><td><a href="/docs/security/bulletin/2026/2026-12-01">December 2026</a></td>
<td>Translations coming soon</td><td>December 1, 2026</td><td>2026-12-01</td></tr>
<tr><td><a href="/docs/security/bulletin/2026/2026-11-01">November 2026</a></td>
<td>Translations coming soon</td><td>November 2, 2026</td><td>2026-11-01</td></tr></table>"""

ANDROID_BULLETIN = """<h3 id="framework" data-text="Framework">Framework</h3>
<table><tr><th>CVE</th><th>References</th><th>Type</th><th>Severity</th><th>Updated AOSP versions</th></tr>
<tr><td>CVE-2026-58860</td><td><a href="https://android.googlesource.com/x">A-503541238</a></td>
<td>EoP</td><td>High</td><td>14, 15, 16, 17</td></tr></table>
<h3 id="system" data-text="System">System</h3>
<table><tr><td>CVE-2026-58999</td><td><a href="https://android.googlesource.com/y">A-500000001</a></td>
<td>RCE</td><td>Critical</td><td>16, 17</td></tr></table>"""

APPLE_INDEX = """<table class="gb-table"><tbody>
<tr><td><p><a href="https://support.apple.com/en-us/150141">iOS 27.3 and iPadOS 27.3</a></p></td>
<td><p>iPhone 11 and later</p></td><td><p>14 Dec 2026</p></td></tr>
<tr><td><p><a href="https://support.apple.com/en-us/150143">macOS Golden Gate 27.3</a></p></td>
<td><p>macOS Golden Gate</p></td><td><p>14 Dec 2026</p></td></tr>
</tbody></table>"""

APPLE_PAGE = """<h2>iOS 27.3 and iPadOS 27.3</h2>
<h3>Accessibility</h3>
<p>Impact: An app may be able to access sensitive user data</p>
<p>Description: A privacy issue was addressed by moving sensitive data.</p>
<p>CVE-2026-113919: Stanislav Jelezoglo</p>
<h3>Accounts</h3>
<p>Impact: An app may be able to access sensitive user data</p>
<p>CVE-2026-145419: an anonymous researcher</p>"""

MARIADB_MD = """# Security Vulnerabilities (CVE) Fixed in MariaDB Community Server

### 2026

| CVE ID (with cve.org link) | CVE Published | CVSS base score (v3.1) | Community Server Releases |
| --- | --- | --- | --- |
| [CVE-2026-107823](https://www.cve.org/CVERecord?id=CVE-2026-107823) | 2026-10-09 | 7.2 | [12.3.3](https://mariadb.com/docs/x.md) (2026-08-24), [11.8.9](https://mariadb.com/docs/y.md) (2026-08-24) |
| [CVE-2026-101802](https://www.cve.org/CVERecord?id=CVE-2026-101802) | 2026-10-20 | 6.5 | [12.3.4](https://mariadb.com/docs/z.md) (2026-11-16) |
"""


def test_cisco():
    print("\n[18] Cisco PSIRT")
    with serve_text({"cisco.com": CISCO_RSS}):
        items = cc.fetch_product_advisories(real_source("Cisco PSIRT", days=3650))
    check("CVE 있는 공지 1건", len(items) == 1, len(items))
    check("요약문(description) 속 CVE", items[0]["cve_ids"] == ["CVE-2026-131524"], items[0]["cve_ids"])
    check("'YYYY-MM-DD HH:MM:SS.x' pubDate 파싱", items[0]["published_at"] == "2026-12-16",
          items[0]["published_at"])


def test_fortinet():
    print("\n[19] Fortinet FortiGuard")
    with serve_text({"fortiguard.com": FORTINET_RSS}):
        items = cc.fetch_product_advisories(real_source("Fortinet FortiGuard", days=3650))
    check("CVE 있는 공지 1건(CVE 미부여 공지 제외)", len(items) == 1, len(items))
    check("요약문 속 CVE", items[0]["cve_ids"] == ["CVE-2026-142383"], items[0]["cve_ids"])
    check("CVSSv3 Score 파싱", items[0].get("cvss") == 9.8, items[0].get("cvss"))


def test_paloalto():
    print("\n[20] Palo Alto PSIRT")
    with serve_text({"security.paloaltonetworks.com": PALOALTO_RSS}):
        items = cc.fetch_product_advisories(real_source("Palo Alto PSIRT", days=3650))
    check("CVE 있는 공지 2건", len(items) == 2, len(items))
    check("제목 속 CVE", items[0]["cve_ids"] == ["CVE-2026-0342"], items[0]["cve_ids"])
    check("제목의 위험도 값", items[0].get("severity") == "HIGH", items[0].get("severity"))
    check("제목에서 '(Severity: …)' 제거", "Severity:" not in items[0]["title"], items[0]["title"])


def test_gitlab():
    print("\n[21] GitLab")
    with serve_text({"about.gitlab.com": GITLAB_ATOM}):
        items = cc.fetch_product_advisories(real_source("GitLab", days=3650))
    check("CVE 있는 릴리스 1건", len(items) == 1, len(items))
    check("본문 CVE 목록", items[0]["cve_ids"] == ["CVE-2026-137111", "CVE-2026-137112"],
          items[0]["cve_ids"])
    check("건수를 제목에 표기", "CVE 2건" in items[0]["title"], items[0]["title"])


def test_jenkins():
    print("\n[22] Jenkins")
    with serve_text({"security/advisory/2026-12-09": JENKINS_ADV,
                     "security/advisories/": JENKINS_INDEX}):
        items = cc.fetch_product_advisories(real_source("Jenkins", days=3650, pages=1))
    check("권고 1편에서 CVE 2건", len(items) == 2, len(items))
    check("CVE ID", items[0]["cve_ids"] == ["CVE-2026-148490"], items[0]["cve_ids"])
    check("위험도(Severity (CVSS))", items[0].get("severity") == "HIGH", items[0].get("severity"))
    check("발행일 = 권고 날짜", items[0]["published_at"] == "2026-12-09", items[0]["published_at"])
    check("상세 링크에 SECURITY 번호", items[0]["link"].endswith("#SECURITY-4266"), items[0]["link"])


def test_broadcom():
    print("\n[23] VMware/Broadcom")
    calls = []

    def fake_post(url, payload, **kw):
        calls.append(payload)
        if payload.get("segment") != "VC":
            return {"success": True, "data": {"list": [], "pageInfo": {"totalCount": 0}}}
        return BROADCOM_JSON

    old = cc.http_post_json
    cc.http_post_json = fake_post
    try:
        items = cc.fetch_product_advisories(real_source("VMware/Broadcom", days=3650))
    finally:
        cc.http_post_json = old
    check("segment 별로 두 번 조회(VC·VA)", [c.get("segment") for c in calls] == ["VC", "VA"],
          [c.get("segment") for c in calls])
    check("affectedCve 가 빈 공지 제외", len(items) == 1, len(items))
    check("affectedCve → cve_ids", items[0]["cve_ids"] == ["CVE-2026-123890", "CVE-2026-123891"],
          items[0]["cve_ids"])
    check("제목 끝 CVE 괄호 정리", items[0]["title"].startswith("VCDSA39495: VMSA-2026-0009")
          and items[0]["title"].count("CVE-2026-123890") == 1, items[0]["title"])
    check("영문 날짜 → ISO", items[0]["published_at"] == "2026-11-19", items[0]["published_at"])


def test_chrome():
    print("\n[24] Google Chrome")
    seen = {}
    old = cc.http_text

    def fake(url, timeout=45, accept=None, ua=None):
        seen["ua"] = ua
        return CHROME_ATOM

    cc.http_text = fake
    try:
        items = cc.fetch_product_advisories(real_source("Google Chrome", days=3650))
    finally:
        cc.http_text = old
    check("캡차를 피해 브라우저 UA 로 읽음", seen.get("ua") == cc.BROWSER_UA, seen.get("ua"))
    check("CVE 있는 글 1건", len(items) == 1, len(items))
    check("본문 CVE 목록", items[0]["cve_ids"] == ["CVE-2026-153134", "CVE-2026-153207"],
          items[0]["cve_ids"])


def test_android():
    print("\n[25] Android Security Bulletin")
    with serve_text({"asb-overview": ANDROID_OVERVIEW, "2026-12-01": ANDROID_BULLETIN}):
        items = cc.fetch_product_advisories(real_source("Android Bulletin", days=3650, pages=1))
    check("표의 CVE 2건", len(items) == 2, len(items))
    check("CVE ID", items[0]["cve_ids"] == ["CVE-2026-58860"], items[0]["cve_ids"])
    check("섹션 이름", "Framework" in items[0]["title"], items[0]["title"])
    check("유형·심각도 요약", "EoP" in items[0]["summary"] and "High" in items[0]["summary"],
          items[0]["summary"])


def test_apple():
    print("\n[26] Apple Security")
    with serve_text({"support.apple.com/en-us/100100": APPLE_INDEX,
                     "support.apple.com/en-us/150141": APPLE_PAGE}):
        items = cc.fetch_product_advisories(real_source("Apple Security", days=3650, pages=1))
    check("컴포넌트별 CVE 2건", len(items) == 2, len(items))
    check("릴리스·컴포넌트 제목", items[0]["title"].startswith("iOS 27.3 and iPadOS 27.3: Accessibility"),
          items[0]["title"])
    check("Impact 문장 요약", "sensitive user data" in items[0]["summary"], items[0]["summary"])
    check("표의 릴리스 날짜", items[0]["published_at"] == "2026-12-14", items[0]["published_at"])


def test_mariadb():
    print("\n[27] MariaDB")
    with serve_text({"mariadb.com": MARIADB_MD}):
        items = cc.fetch_product_advisories(real_source("MariaDB", days=3650))
    check("CVE 2건", len(items) == 2, len(items))
    check("CVSS 표기", items[0].get("cvss") == 7.2, items[0].get("cvss"))
    check("수정 릴리스(링크 → 버전)", "12.3.3" in items[0]["summary"], items[0]["summary"])
    check("게시일", items[0]["published_at"] == "2026-10-09", items[0]["published_at"])


# ---------------------------------------------------------------------------
# 3) 실패 격리
# ---------------------------------------------------------------------------
def test_failure_isolation():
    print("\n[16] 출처 실패 격리")

    def boom(*a, **kw):
        raise TimeoutError("timeout")

    old = cc.http_text
    cc.http_text = boom
    try:
        items = cc.fetch_product_advisories(real_source("Apache HTTP Server"))
    finally:
        cc.http_text = old
    check("예외 대신 빈 목록", items == [], items)
    check("알 수 없는 kind 도 빈 목록", cc.fetch_product_advisories({"name": "x", "kind": "nope"}) == [])


# ---------------------------------------------------------------------------
# 4) 후보 정렬·제외
# ---------------------------------------------------------------------------
def test_candidate_order():
    print("\n[17] 경보 후보 정렬·기존 CVE 제외")
    clues = {
        "CVE-2026-0001": [{"source": "NGINX", "rank": 2, "title": "", "url": "u1", "published_at": "", "summary": ""}],
        "CVE-2026-0002": [{"source": "Apache HTTP Server", "rank": 2, "title": "", "url": "u2", "published_at": "2026-12-09", "summary": ""}],
        "CVE-2026-0003": [{"source": "CISA Alert", "rank": 0, "title": "", "url": "u3", "published_at": "2026-12-01", "summary": ""}],
        "CVE-2026-0004": [{"source": "CISA Alert", "rank": 0, "title": "", "url": "u4", "published_at": "2026-12-10", "summary": ""}],
        "CVE-2026-0005": [{"source": "Apache HTTP Server", "rank": 2, "title": "", "url": "u5", "published_at": "2026-12-12", "summary": ""}],
    }
    old = cc.build_alert_records.__globals__["fetch_nvd_cve"]
    old_bulk = cc.build_alert_records.__globals__["circl_bulk_records"]
    cc.fetch_nvd_cve = lambda cid: None
    cc.circl_bulk_records = lambda ids, chunk=100: {}
    try:
        recs = cc.build_alert_records(clues, {"CVE-2026-0002"}, limit=4)
    finally:
        cc.fetch_nvd_cve = old
        cc.circl_bulk_records = old_bulk
    order = [r["cve_id"] for r in recs]
    check("기존 DB CVE 제외", "CVE-2026-0002" not in order, order)
    check("CISA 경보 최신순 → 벤더 최신순 → 날짜 없는 공지 마지막",
          order == ["CVE-2026-0004", "CVE-2026-0003", "CVE-2026-0005", "CVE-2026-0001"], order)


def main():
    test_sources_config()
    test_httpd()
    test_tomcat()
    test_nginx()
    test_gh_advisories()
    test_openssl()
    test_node()
    test_python()
    test_kubernetes()
    test_openjdk()
    test_ubuntu()
    test_redhat()
    test_debian()
    test_postgres()
    test_oracle()
    test_cisco()
    test_fortinet()
    test_paloalto()
    test_gitlab()
    test_jenkins()
    test_broadcom()
    test_chrome()
    test_android()
    test_apple()
    test_mariadb()
    test_failure_isolation()
    test_candidate_order()
    print("\n%s" % ("모든 검사 통과" if not failures else "실패 %d건" % len(failures)))
    for f in failures:
        print("  -", f)
    return 0 if not failures else 1


if __name__ == "__main__":
    sys.exit(main())
