#!/usr/bin/env python3
"""Generates every page of the site: the front page, the dated news articles (build/content_blog.py), the GG40 and
GG20 reference pages, the guide pages, the knowledge base, llms.txt, feed.xml, sitemap.xml, 404.html, and the
modules the chat reads. News articles dated after today (UTC) are held back; rebuild daily to release them.
Run from anywhere: python3 build/build.py   (writes into ../public and ../functions/_lib/)
Contact details come from ../site.json. While phone_display is empty, every call link is left out.
Refuses to build while any "TBD" placeholder remains in the content unless ALLOW_TBD=1 is set."""
import datetime, hashlib, html, json, os, re, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from content import ARTICLES, SRC, UPDATED
from content_blog import POSTS, CHARTS, TABLES
from competitors import FACTS, NOT_PUBLISHED

ROOT = os.path.join(HERE, "..", "public")
FN = os.path.join(HERE, "..", "functions")
TPL = os.path.join(HERE, "templates")
SITE = json.load(open(os.path.join(HERE, "..", "site.json"), encoding="utf-8"))
D = SITE["domain"]; B = SITE["brand"]; EM = SITE["email"]
PD = SITE.get("phone_display", "").strip(); P164 = SITE.get("phone_e164", "").strip()
if bool(PD) != bool(P164): sys.exit("site.json: set both phone_display and phone_e164, or leave both empty")
GA4 = SITE.get("ga4_id", "").strip(); GA4_ADS = "true" if SITE.get("ga4_ad_features") else "false"
if GA4 and not re.fullmatch(r"G-[A-Z0-9]{6,12}", GA4): sys.exit(f"site.json: ga4_id {GA4!r} doesn't look like a GA4 measurement id (G-XXXXXXXXXX)")

def tpl(name): return open(os.path.join(TPL, name), encoding="utf-8").read()
SHARED_CSS = tpl("shared.css")
SITE_CSS = tpl("site.css").rstrip() + "\n" + SHARED_CSS
THEME_JS = open(os.path.join(ROOT, "assets/theme.js"), encoding="utf-8").read()
V = hashlib.sha1((SITE_CSS + tpl("chat.js") + tpl("analytics.js") + THEME_JS + json.dumps(SITE)).encode()).hexdigest()[:8]  # cache-buster for /assets

def render(t):
    """{{#phone}}..{{/phone}} is kept only when a phone number is set, {{^phone}}..{{/phone}} only when it isn't."""
    t = re.sub(r"\{\{#phone\}\}(.*?)\{\{/phone\}\}", lambda m: m.group(1) if PD else "", t, flags=re.S)
    t = re.sub(r"\{\{\^phone\}\}(.*?)\{\{/phone\}\}", lambda m: "" if PD else m.group(1), t, flags=re.S)
    for k, v in {"BRAND": B, "DOMAIN": D, "EMAIL": EM, "PHONE": PD, "PHONE164": P164, "V": V, "SHARED_CSS": SHARED_CSS, "GA4": GA4, "GA4_ADS": GA4_ADS}.items():
        t = t.replace("{{" + k + "}}", v)
    return t

# Products: "gg40" and "hose" are sold; "gg20" and "family" are reference material.
def product(a):
    if "product" in a: return a["product"]
    s = a["slug"]
    if s.startswith("gg40"): return "gg40"
    if s.startswith("autogas-hose"): return "hose"
    if s.startswith("gasguard-family"): return "family"
    return "gg20"
SOLD = {"gg40", "hose"}
GROUPS = [("gg40", "GG40 K15 nozzle and hose kits", "The GasGuard GG40, the hose kits that go with it, and what the K15 rule means for a fleet."),
          ("ref", "ELAFLEX hoses, pull-aways, boots and guards", "ELAFLEX catalogue pages rewritten as web pages: LPG 16 hoses, the ARK 19 pull-away, nozzle boots, sleeves and guards, the ZVG 2 nozzles and the GasGuard range. Reference only."),
          ("gg20", "GG20 1¾\" ACME reference", "For owners of existing GG20 nozzles and anyone filling forklift cylinders, RVs and pre-2020 vehicles.")]
def group_of(a):
    p = product(a)
    return "gg40" if p in SOLD else "ref" if p in ("ref", "family") else "gg20"
def updated(a): return a.get("updated", UPDATED)
GROUP_NAME = {"gg40": "gg40_guides", "ref": "elaflex_reference", "gg20": "gg20_guides"}  # GA4 content groups
LATEST = max(updated(a) for a in ARTICLES)

def strip(h):
    h = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", h, flags=re.S)
    h = re.sub(r"</(p|li|tr|h2|h3|dt|dd|ol|ul|table)>", "\n", h)
    h = re.sub(r"<t[hd][^>]*>", " | ", h)
    h = re.sub(r"<li>", "- ", h)
    h = re.sub(r"<h2>", "\n## ", h)
    h = re.sub(r"<[^>]+>", "", h)
    h = html.unescape(h)
    return re.sub(r"\n\s*\n+", "\n\n", re.sub(r"[ \t]+", " ", h)).strip()

def today():
    """UTC date that decides which dated articles are live. BUILD_DATE=YYYY-MM-DD overrides it for previews."""
    return os.environ.get("BUILD_DATE") or datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
TODAY = today()
def nice(d, year=True):
    t = datetime.date.fromisoformat(d)
    return f"{t.day} {t.strftime('%B')}" + (f" {t.year}" if year else "")
LIVE = sorted([p for p in POSTS if not p.get("needs") and p["date"] <= TODAY], key=lambda p: p["date"], reverse=True)
QUEUED = sorted([p for p in POSTS if not p.get("needs") and p["date"] > TODAY], key=lambda p: p["date"])
DRAFTS = [p for p in POSTS if p.get("needs")]

NAV = [("/news/", "News"), ("/gg40/", "GG40"), ("/guides/elaflex-zvg-2-lpg-nozzles.html", "ZVG 2"), ("/guides/", "Guides"), ("/guides/elaflex-documents.html", "Documents"), ("/about.html", "About")]
MAST = ('<a class="skip" href="#main">Skip to content</a>\n<header class="mast"><div class="wrap mast-in">'
        f'<a class="wordmark" href="/">{B}</a>'
        '<p class="strap">Independent news on ELAFLEX autogas nozzles. We favour them, and show our sources.</p>'
        '<button type="button" class="theme-toggle" data-theme-toggle aria-label="Theme: Auto (follows your device)."></button></div>'
        '<nav class="navrow" aria-label="Site"><div class="wrap">' + "".join(f'<a href="{u}">{t}</a>' for u, t in NAV) + '</div></nav></header>\n')

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | {B}</title>
<meta name="description" content="{desc}">
<meta name="content-group" content="{group}">
<link rel="canonical" href="https://{D}{path}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="article">
<meta property="og:site_name" content="{B}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="https://{D}{path}">
<meta property="og:image" content="https://{D}/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://{D}/og.jpg">
<link rel="alternate" type="application/rss+xml" title="{B} news" href="/feed.xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta name="theme-color" content="#0c4a36">
<script>try{{var t=localStorage.getItem("theme");if(t==="light"||t==="dark")document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}</script>
<script src="/assets/theme.js?v={V}" defer></script>
<script src="/assets/analytics.js?v={V}" defer></script>
<link rel="preload" href="/assets/fonts/libre-franklin-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/assets/fonts/source-serif-4-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/site.css?v={V}">
<script type="application/ld+json">{ld}</script>
</head>
<body>
""" + MAST.replace("{", "{{").replace("}", "}}")

DISCLOSURE = f"{B} is an independent publication. It has no affiliation with ELAFLEX, Stäubli, RegO or any other company mentioned on it, is paid by none of them, and sells nothing. It favours ELAFLEX nozzles as an editorial position; opinion is marked \"Our view\" and every figure names its source. ELAFLEX, GasGuard, Stäubli and RegO are trademarks of their owners."
FOOT = f"""
<footer class="foot"><div class="wrap">
  <p class="disclosure">{DISCLOSURE}</p>
  <p class="footlinks">© 2026 {B} · <a href="/about.html">About and corrections</a> · <a href="/feed.xml">RSS</a> · <a href="/privacy.html">Privacy</a> · <a href="mailto:{EM}">{EM}</a></p>
  <p class="footlinks">Product photos and catalogue pages are ELAFLEX's. Specifications are taken from ELAFLEX documentation and can change; check the current data sheet before you specify.</p>
</div></footer>
<script src="/assets/chat.js?v={V}" defer></script>
</body></html>"""

NOTE_K15 = '<aside class="refnote"><strong>Reference page.</strong> Written from ELAFLEX documents; each figure names the one it came from. This site sells nothing. For how the GG40 compares, see <a href="/news/">the news pages</a>.</aside>'
NOTE_ELA = '<aside class="refnote"><strong>Reference page.</strong> An ELAFLEX catalogue page rewritten for the web, tables intact. This site sells nothing; the original PDF is in the <a href="/guides/elaflex-documents.html">document library</a>.</aside>'
NOTE_GG20 = '<aside class="refnote"><strong>Reference page for an older nozzle.</strong> The GG20 fits 1¾" ACME fill valves. Vehicles built or converted since 2020 carry K15 valves and take a push-on nozzle such as the <a href="/gg40/">GasGuard GG40</a>.</aside>'

def src_href(s):
    """Documents hosted on this site are linked by path so they work on previews as well as the live domain."""
    u = SRC[s][1]
    return u[len(f"https://{D}"):] if u.startswith(f"https://{D}/") else u

def page(a, idx):
    path = f"/guides/{a['slug']}.html"
    about = f"https://{D}/gg40/#product" if product(a) in SOLD else f"https://{D}/gg20/#product"
    graph = [
      {"@type":"TechArticle","headline":a["title"],"description":a["desc"],"dateModified":updated(a),
       "author":{"@type":"Organization","name":B,"url":f"https://{D}/"},
       "publisher":{"@type":"Organization","name":B},
       "about":{"@id":about},"mainEntityOfPage":f"https://{D}{path}",
       "citation":[SRC[s][1] for s in a["sources"]]},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":B,"item":f"https://{D}/"},
        {"@type":"ListItem","position":2,"name":"Guides","item":f"https://{D}/guides/"},
        {"@type":"ListItem","position":3,"name":a["nav"],"item":f"https://{D}{path}"}]}]
    if a["faqs"]:
        graph.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in a["faqs"]]})
    ld = json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False)
    out = HEAD.format(title=html.escape(a["title"]), desc=html.escape(a["desc"]), D=D, B=B, V=V, path=path, ld=ld, group=GROUP_NAME[group_of(a)])
    out += f"""<main class="wrap article" id="main">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">{B}</a> / <a href="/guides/">Guides</a> / {html.escape(a['nav'])}</nav>
<h1>{html.escape(a['title'])}</h1>
<p class="meta">Reference guide · Updated {nice(updated(a))} · Sourced from manufacturer documentation</p>
<div class="answer"><strong>Short answer:</strong> {html.escape(a['summary'])}</div>
{a['body']}
"""
    if a["faqs"]:
        out += "<h2>Quick answers</h2>\n" + "".join(f"<details><summary>{html.escape(q)}</summary><div>{html.escape(t)}</div></details>\n" for q,t in a["faqs"])
    out += "<h2>Sources</h2><ol class=\"sources\">" + "".join(f'<li><a href="{src_href(s)}" rel="noopener" target="_blank">{html.escape(SRC[s][0])}</a></li>' for s in a["sources"]) + "</ol>"
    same = [x for x in ARTICLES if x is not a and group_of(x) == group_of(a)]
    others = same[:6]
    g = group_of(a)
    out += NOTE_K15 if g == "gg40" else NOTE_ELA if g == "ref" else NOTE_GG20
    label = {"gg40": "More GG40 and hose-kit guides", "ref": "More ELAFLEX reference", "gg20": "More GG20 reference guides"}[g]
    out += f'<h2>{label}</h2><ul class="related">' + "".join(f'<li><a href="/guides/{x["slug"]}.html">{html.escape(x["title"])}</a></li>' for x in others) + "</ul></main>"
    out += FOOT
    return path, out

def shelf(items):
    """A ruled list of links: title, then one line of description. Used for guides, the 404 page and the front page."""
    return '<ul class="shelf">' + "".join(f'<li><a href="{u}">{html.escape(t)}</a><span>{html.escape(d)}</span></li>' for u, t, d in items) + '</ul>'

def hub():
    ld = json.dumps({"@context":"https://schema.org","@type":"CollectionPage","name":"GasGuard GG40 and GG20 guides","url":f"https://{D}/guides/",
        "hasPart":[{"@type":"TechArticle","headline":a["title"],"url":f"https://{D}/guides/{a['slug']}.html"} for a in ARTICLES]}, ensure_ascii=False)
    out = HEAD.format(title="ELAFLEX GasGuard and ZVG 2 Reference Guides", desc="Reference guides to the GasGuard GG40 K15 nozzle and its hose kits, ELAFLEX LPG 16 hoses, the ARK 19 pull-away, nozzle boots and guards, the ZVG 2 nozzles and the GG20.", D=D, B=B, V=V, path="/guides/", ld=ld, group="guides_hub")
    out += f'<main class="wrap article" id="main"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">{B}</a> / Guides</nav><h1>Reference guides</h1><p class="lede">The standing reference behind the news: the GasGuard GG40 and its hose kits, the ELAFLEX hoses, pull-aways and boots, the ZVG 2, and the GG20 that K15 vehicles are leaving behind. Each guide cites the manufacturer document it comes from; the PDFs are in the <a href="/guides/elaflex-documents.html">document library</a>.</p>'
    for key, heading, blurb in GROUPS:
        out += f'<h2 id="{key}">{html.escape(heading)}</h2><p class="meta">{html.escape(blurb)}</p>'
        out += shelf([(f'/guides/{a["slug"]}.html', a["title"], a["desc"]) for a in ARTICLES if group_of(a) == key])
    out += '<p class="meta">Machine-readable version: <a href="/knowledge/gasguard-kb.md">gasguard-kb.md</a></p></main>' + FOOT
    return out

# ---------- news ----------
def fill(body):
    body = re.sub(r"\[\[chart:(\w+)\]\]", lambda m: CHARTS[m.group(1)](), body)
    return re.sub(r"\[\[table:(\w+)\]\]", lambda m: TABLES[m.group(1)](), body)

def check_post(p):
    """Editorial rules a script can check. Stops the build with the article and the rule."""
    def bad(msg): sys.exit(f"content_blog.py: {p['slug']}: {msg}")
    for k in ("slug", "date", "title", "nav", "question", "desc", "summary", "body", "sources", "topic"):
        if not p.get(k): bad(f"missing {k}")
    for s_ in p["sources"]:
        if s_ not in SRC: bad(f"unknown source {s_!r}")
    if not p.get("needs") and re.search(r"\b(Stäubli|Staubli|RegO|GPV ?14|FN135\d)\b", p["body"] + p["summary"] + p["desc"]) and not re.search(r"\[\[(chart|table):", p["body"]):
        bad("names another maker's product without a sourced chart or table from competitors.py")
    if re.search(r"\bbest\b|\bbetter than\b|\bsuperior\b|\boutperform", re.sub(r'<p class="view">.*?</p>', "", p["body"], flags=re.S), flags=re.I):
        bad('"best", "better than", "superior" or "outperform" outside an "Our view" paragraph; a ranking is opinion and must be labelled')
    if len(p["desc"]) > 165: bad(f"description is {len(p['desc'])} characters; keep it under 165")

def post_url(p): return f"/news/{p['slug']}.html"

def post_page(p):
    path = post_url(p)
    i = LIVE.index(p)
    newer, older = (LIVE[i-1] if i > 0 else None), (LIVE[i+1] if i+1 < len(LIVE) else None)
    body = fill(p["body"]).replace('<p class="view">', '<p class="view"><b>Our view</b> ')
    graph = [
      {"@type":"NewsArticle","headline":p["title"],"description":p["desc"],"datePublished":p["date"],"dateModified":p.get("updated", p["date"]),
       "author":{"@type":"Organization","name":B,"url":f"https://{D}/about.html"},
       "publisher":{"@type":"Organization","name":B,"url":f"https://{D}/"},
       "mainEntityOfPage":f"https://{D}{path}","image":f"https://{D}/og.jpg","articleSection":p["topic"],
       "citation":[SRC[s_][1] for s_ in p["sources"]]},
      {"@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":B,"item":f"https://{D}/"},
        {"@type":"ListItem","position":2,"name":"News","item":f"https://{D}/news/"},
        {"@type":"ListItem","position":3,"name":p["nav"],"item":f"https://{D}{path}"}]}]
    if p["faqs"]:
        graph.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in p["faqs"]]})
    ld = json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False)
    out = HEAD.format(title=html.escape(p["title"]), desc=html.escape(p["desc"]), D=D, B=B, V=V, path=path, ld=ld, group="news")
    out += f"""<main class="wrap article news" id="main">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">{B}</a> / <a href="/news/">News</a> / {html.escape(p['topic'])}</nav>
<h1>{html.escape(p['title'])}</h1>
<p class="meta"><time datetime="{p['date']}">{nice(p['date'])}</time> · {html.escape(p['topic'])} · This site favours ELAFLEX; opinion is marked "Our view"</p>
<div class="answer"><strong>Short answer:</strong> {html.escape(p['summary'])}</div>
{body}
"""
    if p["faqs"]:
        out += "<h2>Quick answers</h2>\n" + "".join(f"<details><summary>{html.escape(q)}</summary><div>{html.escape(t)}</div></details>\n" for q,t in p["faqs"])
    out += "<h2>Sources</h2><ol class=\"sources\">" + "".join(f'<li><a href="{src_href(s_)}" rel="noopener" target="_blank">{html.escape(SRC[s_][0])}</a></li>' for s_ in p["sources"]) + "</ol>"
    out += f'<p class="meta">Found an error? Email <a href="mailto:{EM}">{EM}</a> and we will correct it and say so here.</p>'
    if older or newer: out += '<nav class="pager" aria-label="More news">' + (f'<a rel="prev" href="{post_url(older)}"><span>Earlier</span>{html.escape(older["title"])}</a>' if older else '<span></span>') + (f'<a rel="next" href="{post_url(newer)}"><span>Later</span>{html.escape(newer["title"])}</a>' if newer else '<span></span>') + '</nav>'
    out += "</main>" + FOOT
    return path, out

def newslist(posts, lead=None):
    return '<ol class="newslist">' + "".join(
        f'<li><a href="{post_url(p)}">{html.escape(p["title"])}</a><p>{html.escape(p["desc"])}</p><p class="meta"><time datetime="{p["date"]}">{nice(p["date"])}</time> · {html.escape(p["topic"])}</p></li>'
        for p in posts if p is not lead) + '</ol>'

def next_line():
    return f'<p class="nextup">Next article: {nice(QUEUED[0]["date"])}. A new one every three days.</p>' if QUEUED else '<p class="nextup">A new article every three days.</p>'

def upnext():
    if not QUEUED: return ""
    return '<ul class="upnext" aria-label="Coming up">' + "".join(f'<li><time datetime="{p["date"]}">{nice(p["date"])}</time><span>{html.escape(p["title"])}</span></li>' for p in QUEUED[:4]) + '</ul>'

def news_index():
    ld = json.dumps({"@context":"https://schema.org","@type":"Blog","name":f"{B} news","url":f"https://{D}/news/",
        "blogPost":[{"@type":"NewsArticle","headline":p["title"],"url":f"https://{D}{post_url(p)}","datePublished":p["date"]} for p in LIVE]}, ensure_ascii=False)
    out = HEAD.format(title="ELAFLEX Autogas Nozzle News", desc="News and analysis on the ELAFLEX GasGuard GG40 and ZVG 2 propane autogas nozzles: published figures, comparisons and the K15 changeover. A new article every three days.", D=D, B=B, V=V, path="/news/", ld=ld, group="news_index")
    out += f'<main class="wrap article" id="main"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">{B}</a> / News</nav><h1>News</h1><p class="lede">Articles on the ELAFLEX GasGuard GG40, the ZVG 2 and the hardware around them. Each one answers a single question from published documents.</p>{next_line()}{newslist(LIVE)}{upnext()}</main>' + FOOT
    return out

def feed():
    def rfc(d): return datetime.datetime.fromisoformat(d).replace(tzinfo=datetime.timezone.utc).strftime("%a, %d %b %Y 06:00:00 +0000")
    items = "".join(f"<item><title>{html.escape(p['title'])}</title><link>https://{D}{post_url(p)}</link><guid>https://{D}{post_url(p)}</guid><pubDate>{rfc(p['date'])}</pubDate><description>{html.escape(p['summary'])}</description></item>\n" for p in LIVE[:20])
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{B} news</title><link>https://{D}/news/</link><description>Independent news on ELAFLEX autogas nozzles.</description><language>en-us</language>\n{items}</channel></rss>\n'

def front():
    lead = LIVE[0]
    ld = json.dumps({"@context":"https://schema.org","@graph":[
        {"@type":"WebSite","@id":f"https://{D}/#site","name":B,"url":f"https://{D}/","description":"Independent news and reference on ELAFLEX autogas nozzles."},
        {"@type":"Organization","@id":f"https://{D}/#org","name":B,"url":f"https://{D}/","email":EM},
        {"@type":"ItemList","itemListElement":[{"@type":"ListItem","position":i+1,"url":f"https://{D}{post_url(p)}","name":p["title"]} for i,p in enumerate(LIVE[:10])]}]}, ensure_ascii=False)
    out = HEAD.format(title="ELAFLEX GasGuard GG40 and ZVG 2: Independent Autogas Nozzle News", desc="Independent news and reference on ELAFLEX propane autogas nozzles. Why we rate the GasGuard GG40 and ZVG 2 the best in the business, with every figure sourced.", D=D, B=B, V=V, path="/", ld=ld, group="front_page").replace('og:type" content="article"', 'og:type" content="website"')
    g = lambda i: FACTS[i]["value"]
    out += f"""<main id="main" class="front">
<section class="position"><div class="wrap">
  <h1>The GasGuard GG40 and the ZVG 2 are the best autogas nozzles in the business.</h1>
  <p>That is this site's position, and it is an opinion. The figures behind it come from ELAFLEX's own documents and are cited wherever they appear, so you can check them and disagree.</p>
</div></section>
<div class="wrap">
<section class="lead" aria-labelledby="lead-h">
  <div class="lead-text">
    <h2 id="lead-h"><a href="{post_url(lead)}">{html.escape(lead['title'])}</a></h2>
    <p class="standfirst">{html.escape(lead['summary'])}</p>
    <p class="meta"><time datetime="{lead['date']}">{nice(lead['date'])}</time> · {html.escape(lead['topic'])}</p>
    <p><a class="more" href="{post_url(lead)}">Read the article</a></p>
  </div>
  <div class="lead-fig">{CHARTS['flow']()}</div>
</section>
<section class="nozzles" aria-labelledby="noz-h">
  <h2 id="noz-h">The two nozzles this site follows</h2>
  <div class="nozzle-grid">
    <article class="nozzle gg40">
      <img src="/gg40.webp" width="1200" height="470" alt="ELAFLEX GasGuard GG40 K15 quick-connect propane nozzle" fetchpriority="high">
      <h3><a href="/gg40/">GasGuard GG40</a></h3>
      <p>ELAFLEX's push-on nozzle for the K15 fill valve on every US autogas vehicle built or converted since 2020.</p>
      <dl class="facts">
        <div><dt>Flow</dt><dd>{g('gg40.flow')}</dd></div>
        <div><dt>Released at disconnect</dt><dd>{g('gg40.release')}</dd></div>
        <div><dt>Warranty</dt><dd>{g('gg40.warranty')}</dd></div>
        <div><dt>Designed to</dt><dd>{g('gg40.standards')}</dd></div>
      </dl>
      <p class="meta">Source: <a href="/docs/ELAFLEX_Pacific_GG40.pdf">ELAFLEX PACIFIC GG40 brochure, 2025</a>. Weight and pressure rating are not yet published.</p>
    </article>
    <article class="nozzle zvg2">
      <h3><a href="/guides/elaflex-zvg-2-lpg-nozzles.html">ZVG 2</a></h3>
      <p>ELAFLEX's modular vehicle nozzle: one body, with ACME, DISH and EURO couplings. The ZVG 2 EURO UL is the push-on version listed for North America.</p>
      <dl class="facts">
        <div><dt>Flow</dt><dd>{g('zvg2.flow')}</dd></div>
        <div><dt>Released at disconnect, EURO UL</dt><dd>{g('zvg2ul.release')}</dd></div>
        <div><dt>Weight, EURO UL</dt><dd>{g('zvg2ul.weight')}</dd></div>
        <div><dt>Listing, EURO UL</dt><dd>{g('zvg2ul.listing')}</dd></div>
      </dl>
      <p class="meta">Source: <a href="/docs/ELAFLEX_CatPage567-574_GasGuard_ZVG2_EURO_UL_K.pdf">ELAFLEX catalogue pages 567 to 574</a> and <a href="/docs/ELAFLEX_CatPage561-564_ZVG2_ARK19.pdf">561 to 562</a>.</p>
    </article>
  </div>
</section>
<section class="latest" aria-labelledby="latest-h">
  <h2 id="latest-h">{"Latest" if len(LIVE) > 1 else "Coming next"}</h2>
  {next_line() if len(LIVE) > 1 or not QUEUED else '<p class="meta">A new article every three days. These are written and waiting for their date.</p>'}
  {newslist(LIVE[:7], lead=lead) if len(LIVE) > 1 else ''}
  {upnext()}
  <p><a class="more" href="/news/">All news</a> · <a class="more" href="/feed.xml">RSS feed</a></p>
</section>
<section class="reference" aria-labelledby="ref-h">
  <h2 id="ref-h">Reference shelf</h2>
  {shelf([("/gg40/", "GasGuard GG40 reference", "Specifications, versions and the K15 rule, from the ELAFLEX brochure."),
          ("/guides/elaflex-zvg-2-lpg-nozzles.html", "ZVG 2 nozzles", "ACME, DISH, EURO, EURO UL and K versions from the catalogue pages."),
          ("/guides/autogas-hose-kits.html", "Autogas hose kits", "Whip, ARK 19.3 pull-away and LPG 16 S delivery hose."),
          ("/guides/", "All " + str(len(ARTICLES)) + " guides", "GG40, hose kits, ELAFLEX hardware and the GG20."),
          ("/guides/elaflex-documents.html", "Document library", "The ELAFLEX brochure and catalogue pages as PDFs."),
          ("/gg20/", "GG20 reference", "The 1¾\" ACME nozzle for forklift cylinders, RVs and pre-2020 vehicles.")])}
</section>
<section class="method" aria-labelledby="method-h">
  <h2 id="method-h">How this site reports</h2>
  <p>We read the maker's document before we print its number. Where a maker has not published a figure we say "not published" and draw no conclusion from the gap. Where another maker's published figure beats ELAFLEX's, we report it. Rankings and recommendations are opinion and are marked "Our view". <a href="/about.html">More on how we work, and how to send a correction</a>.</p>
</section>
</div></main>"""
    return out + FOOT

def gg40_page():
    path = "/gg40/"
    faqs = [("What is the ELAFLEX GasGuard GG40?", "ELAFLEX's push-on propane nozzle for K15 quick-connect fill valves, designed for the US and Canadian markets. ELAFLEX publishes a flow of up to 17 GPM and less than 1 cm³ released at disconnect."),
            ("Do I need a GG40 or a GG20?", "Look at the vehicle's fill valve. K15 quick-connect, required on autogas vehicles built or converted since 1 January 2020: a push-on nozzle such as the GG40. 1¾\" ACME thread, as on older vehicles, forklift cylinders and RVs: an ACME nozzle such as the GG20."),
            ("Is the GG40 UL listed?", "ELAFLEX states both the latched and unlatched GG40 are UL approved, and the nozzle carries the UL Classified mark in ELAFLEX's brochure."),
            ("Does the GG40 fit an existing nozzle boot?", "Yes. ELAFLEX states the GG40 is compatible with the NB-GG nozzle boot used for its ACME GasGuard nozzles."),
            ("What warranty does the GG40 have?", "18 months, manufacturer's, per ELAFLEX's 2025 brochure."),
            ("Where can I buy a GG40?", f"{B} does not sell nozzles. ELAFLEX PACIFIC lists GasGuard distributors on its website.")]
    srcs = ["gg40br", "gg40news", "chsgg40", "aag", "dist"]
    ld = json.dumps({"@context":"https://schema.org","@graph":[
      {"@type":"Product","@id":f"https://{D}/gg40/#product","name":"ELAFLEX GasGuard GG40 K15 quick-connect propane nozzle","alternateName":["GasGuard GG40","GG40 K15 nozzle","GG40SL"],
       "description":"Push-on LPG (propane) dispensing nozzle for K15 quick-connect vehicle fill valves, designed to EN 13760, UN R 67 and ISO 19825. Up to 17 GPM, less than 1 cm³ released on disconnect.",
       "brand":{"@type":"Brand","name":"ELAFLEX"},"manufacturer":{"@type":"Organization","name":"ELAFLEX PACIFIC PTY LTD"},"category":"LPG Dispensing Nozzles","mpn":"GG40","image":f"https://{D}/gg40.webp","url":f"https://{D}/gg40/"},
      {"@type":"TechArticle","headline":"ELAFLEX GasGuard GG40 reference","dateModified":LATEST,"author":{"@type":"Organization","name":B},"about":{"@id":f"https://{D}/gg40/#product"},"mainEntityOfPage":f"https://{D}/gg40/","citation":[SRC[s_][1] for s_ in srcs]},
      {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":t}} for q,t in faqs]}]}, ensure_ascii=False)
    out = HEAD.format(title="ELAFLEX GasGuard GG40 K15 Propane Nozzle: Specifications and Reference", desc="The ELAFLEX GasGuard GG40 push-on nozzle for K15 quick-connect propane fill valves: published specifications, latched and unlatched versions, the NFPA 58 K15 rule and sources.", D=D, B=B, V=V, path=path, ld=ld, group="gg40_reference")
    rel = [x for x in ARTICLES if group_of(x) == "gg40"]
    out += f"""<main class="wrap article" id="main">
<nav class="crumbs" aria-label="Breadcrumb"><a href="/">{B}</a> / GG40</nav>
<h1>ELAFLEX GasGuard GG40: the K15 push-on propane nozzle</h1>
<p class="meta">Reference page · Updated {nice(LATEST)} · Figures from the ELAFLEX PACIFIC GG40 brochure (2025)</p>
<div class="answer"><strong>Short answer:</strong> The GasGuard GG40 is ELAFLEX's push-on LPG nozzle for K15 quick-connect fill valves, designed to EN 13760, UN R 67 and ISO 19825 for the US and Canadian markets. ELAFLEX publishes a flow of up to 17 GPM, less than 1 cm³ of propane released on disconnect, a lever lighter than its ACME nozzles, UL approval for latched and unlatched versions, and an 18-month warranty.</div>
<figure class="photo"><img src="/gg40.webp" width="1200" height="470" alt="ELAFLEX GasGuard GG40 K15 quick-connect propane nozzle with UL Classified mark" fetchpriority="high"><figcaption>GasGuard GG40 with safety hold-open latch. Photo: ELAFLEX PACIFIC GG40 brochure.</figcaption></figure>
<h2 id="k15">Why new vehicles take a push-on nozzle</h2>
<p>NFPA 58 requires the K15 quick-connect refueling valve on autogas vehicles produced or converted after 1 January 2020. It is not retroactive: an older vehicle keeps its 1¾" ACME valve until it is converted or replaced. Every new bus, van and pickup coming into a fleet carries K15, so the hose end at the dispenser has to change with it.</p>
<p>To fill, push the nozzle onto the K15 receptacle until the locking segments engage, then pull the lever. ELAFLEX states personal protective equipment is not necessary with the GG40 unless local codes or regulations require it. Follow your site rules.</p>
<figure class="photo"><img src="/img/gg40-school-bus-fill.webp" width="1400" height="557" alt="A GasGuard K15 nozzle connected to the fill valve of a propane school bus" loading="lazy"><figcaption>A K15 nozzle locked onto a propane school bus fill valve. Photo: ELAFLEX PACIFIC GG40 brochure.</figcaption></figure>
<h2 id="specs">Specifications</h2>
<table><tbody>
<tr><th>Connection</th><td>K15 quick connect, push-on. Designed acc. to EN 13760, UN R 67 and ISO 19825</td></tr>
<tr><th>Media</th><td>LPG: propane (autogas)</td></tr>
<tr><th>Flow rate</th><td class="mono">up to 17 GPM / ≈ 64 L/min</td></tr>
<tr><th>Gas released on disconnect</th><td class="mono">&lt; 1 cm³</td></tr>
<tr><th>Lever effort</th><td>Lower than the GasGuard ACME nozzles</td></tr>
<tr><th>Latch</th><td>Safety hold-open latch; latched and unlatched versions both UL approved</td></tr>
<tr><th>Inlet</th><td>¾" NPT per US distributor listings (other sizes not yet published)</td></tr>
<tr><th>Weight</th><td>Not yet published (ELAFLEX describes it as light weight)</td></tr>
<tr><th>Pressure rating</th><td>Not yet published for the nozzle (the matching LPG 16 S hose is marked 25 bar / 362 psi)</td></tr>
<tr><th>Nozzle boot</th><td>Compatible with the existing NB-GG boot</td></tr>
<tr><th>Hose set</th><td>ARK 19.3 pull-away and UL-listed LPG 16 S hose</td></tr>
<tr><th>Maintenance</th><td>Low maintenance, simple to repair (ELAFLEX)</td></tr>
<tr><th>Warranty</th><td>18 months, manufacturer's</td></tr>
<tr><th>Markets</th><td>Designed for the US and Canada</td></tr>
</tbody></table>
<p class="meta">Figures from the ELAFLEX PACIFIC GG40 brochure (2025) and US distributor listings. Where ELAFLEX has not published a number we say so and do not estimate one.</p>
<h2 id="versions">Latched or unlatched</h2>
<table><thead><tr><th></th><th>GG40 latched (L)</th><th>GG40 unlatched</th></tr></thead><tbody>
<tr><th>Hold-open latch</th><td>Yes, with larger locking segments</td><td>No, lever held by the operator</td></tr>
<tr><th>UL</th><td>Approved</td><td>Approved</td></tr>
<tr><th>Flow</th><td class="mono">up to 17 GPM</td><td class="mono">up to 17 GPM</td></tr>
<tr><th>Release on disconnect</th><td class="mono">&lt; 1 cm³</td><td class="mono">&lt; 1 cm³</td></tr>
<tr><th>Suits</th><td>Attended fleet fueling where the operator stays with the nozzle</td><td>Sites whose authority having jurisdiction or policy wants an attended lever</td></tr>
<tr><th>Distributor code seen</th><td class="mono">GG40SL (¾" NPT)</td><td class="mono">GG40S</td></tr>
</tbody></table>
<p class="meta">Codes follow the GasGuard pattern (S strainer, L latch). ELAFLEX has not published a full GG40 code table.</p>
<h2 id="faq">Quick answers</h2>
""" + "".join(f"<details><summary>{html.escape(q)}</summary><div>{html.escape(t)}</div></details>\n" for q,t in faqs)
    out += "<h2>Sources</h2><ol class=\"sources\">" + "".join(f'<li><a href="{src_href(s_)}" rel="noopener" target="_blank">{html.escape(SRC[s_][0])}</a></li>' for s_ in srcs) + "</ol>"
    out += '<h2>GG40 guides</h2>' + shelf([(f'/guides/{x["slug"]}.html', x["title"], x["desc"]) for x in rel]) + "</main>" + FOOT
    return out

def legacy(name, path):
    """The GG20 page keeps its own template (it carries the part-number builder). Swap in the shared masthead and
    footer, drop its colour tokens in favour of the shared ones, and remove everything that sold something."""
    t = tpl(name)
    t = re.sub(r":root\{[^}]*\}", "", t, count=1)
    t = re.sub(r'@media \(prefers-color-scheme: ?dark\)\{\s*:root:not\(\[data-theme="light"\]\)\{[^}]*\}\s*\}', "", t)
    t = re.sub(r':root\[data-theme="dark"\]\{[^}]*\}', "", t)
    t = re.sub(r'<a class="skip".*?</header>', lambda m: MAST, t, count=1, flags=re.S)
    t = re.sub(r'<footer>.*?</footer>', lambda m: FOOT[:FOOT.index("<script")].strip(), t, count=1, flags=re.S)
    t = re.sub(r'<div class="mbar">.*?</div>\s*', "", t, flags=re.S)
    t = re.sub(r'<section class="quote"[^>]*>.*?</section>\s*', "", t, flags=re.S)
    t = t.replace('"IBM Plex Sans"', '"Libre Franklin"').replace("/assets/fonts/plex-sans-400.woff2", "/assets/fonts/libre-franklin-latin.woff2")
    t = re.sub(r'<meta name="theme-color"[^>]*>\n', "", t)
    return render(t)

def about():
    held = "".join(f"<li>{html.escape(k)}: {html.escape(', '.join(v))}</li>" for k, v in NOT_PUBLISHED.items() if k.startswith("ELAFLEX"))
    out = HEAD.format(title="About, Sources and Corrections", desc=f"Who runs {B}, why it favours ELAFLEX nozzles, how every figure is sourced, and how to send a correction.", D=D, B=B, V=V, path="/about.html", ld="{}", group="about")
    out += f"""<main class="wrap article" id="main"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">{B}</a> / About</nav><h1>About this site</h1>
<p class="lede">{B} is an independent publication about ELAFLEX autogas nozzles, chiefly the GasGuard GG40 and the ZVG 2. It publishes a new article every three days and keeps a reference library of guides.</p>
<h2>Where we stand</h2>
<p>We favour ELAFLEX nozzles. That is an editorial position, held because of what ELAFLEX publishes about its products and how long it has made them. We have no affiliation with ELAFLEX, Stäubli, RegO or any other company mentioned on this site, we are not paid by any of them or by any distributor, and this site sells nothing and carries no advertising or affiliate links. If any of that changes, this page and the footer of every page will say so first.</p>
<h2>How we source</h2>
<p>Every figure on this site names the document it came from. A figure enters a chart or a comparison table only after someone has opened that document and read it there; a search result or a distributor's listing is not enough. Charts plot the makers' own published numbers. We run no test bench and say so under each chart.</p>
<p>Where a maker has not published a figure we write "not published" and draw no conclusion from the gap. ELAFLEX figures we are still waiting for:</p>
<ul>{held}</ul>
<p>Where another maker's published figure is better than ELAFLEX's, we report it. An argument that hides the awkward number is not worth reading.</p>
<h2>Opinion</h2>
<p>Rankings, recommendations and words like "best" are opinion. In articles they sit in a paragraph marked "Our view". Everything outside those paragraphs is meant as fact and is open to correction.</p>
<h2>Other makers</h2>
<p>Stäubli, RegO and other companies make nozzles for the same fill valves. We name their products only alongside figures from their own documents. We do not test, disparage or speculate about them.</p>
<h2>Corrections</h2>
<p>If a figure here is wrong or out of date, email <a href="mailto:{EM}">{EM}</a> with the document that shows it. We correct the page and note the change on it. Makers and distributors are welcome to send current data sheets.</p>
<h2>The chat</h2>
<p>The chat on each page answers from the same guides and articles. It is automated and can be wrong; check the ELAFLEX manual before any safety-critical decision.</p>
<h2>Not advice</h2>
<p>Nothing here is installation, engineering or legal advice. Propane equipment is installed and approved under local codes by qualified people, and the authority having jurisdiction has the final word.</p></main>"""
    return out + FOOT

def kb():
    parts = [f"# ELAFLEX autogas nozzle knowledge base: GasGuard GG40 (K15 quick connect), ZVG 2 and GG20 (1¾\" ACME)\nPublisher: {B}, an independent publication that favours ELAFLEX nozzles. It is not affiliated with ELAFLEX and sells nothing. Updated {max(LATEST, LIVE[0]['date'])}.\nContact for corrections: {EM}\n"]
    for a in ARTICLES:
        parts.append(f"\n# {a['title']}\nURL: https://{D}/guides/{a['slug']}.html\nReference guide.\n\nSummary: {a['summary']}\n\n{strip(a['body'])}\n")
        for q,t in a["faqs"]:  # one section per question so retrieval can match it on its own
            parts.append(f"## Q: {q}\nA: {t}\n")
        parts.append("Sources: " + "; ".join(f"{SRC[s][0]} <{SRC[s][1]}>" for s in a["sources"]) + "\n")
    for p in LIVE:
        parts.append(f"\n# {p['title']}\nURL: https://{D}{post_url(p)}\nNews article, {p['date']}. Paragraphs marked 'Our view' are opinion.\n\nSummary: {p['summary']}\n\n{strip(fill(p['body']))}\n")
        for q,t in p["faqs"]:
            parts.append(f"## Q: {q}\nA: {t}\n")
    return "\n".join(parts)

def notfound():
    out = HEAD.format(title="Page not found", desc="That page doesn't exist. Find the news, the GasGuard GG40 reference and the ELAFLEX guides here.", D=D, B=B, V=V, path="/404.html", ld="{}", group="not_found")
    out = out.replace('<link rel="canonical" href="https://' + D + '/404.html">\n<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    out += ('<main class="wrap article" id="main"><h1>Page not found</h1><p class="lede">That address doesn\'t match a page on this site. These do:</p>'
            + shelf([("/", "Front page", "The latest article and the two nozzles this site follows."), ("/news/", "News", "Every article, newest first."),
                     ("/gg40/", "GasGuard GG40 reference", "Specifications and the K15 rule."), ("/guides/", "All guides", "GG40, hose kits, ELAFLEX hardware, ZVG 2, GG20."),
                     ("/guides/elaflex-documents.html", "Document library", "Catalogue pages and brochures.")]) + '</main>')
    return out + FOOT

def privacy():
    out = HEAD.format(title="Privacy", desc=f"What {B} collects when you read this site or use the chat, and how to opt out.", D=D, B=B, V=V, path="/privacy.html", ld="{}", group="privacy")
    ga = (f"""<h2>Google Analytics</h2>
<p>We use Google Analytics 4 to count visits and see which pages are read. It sets first-party cookies (<code>_ga</code> and <code>_ga_*</code>) and sends Google your browser and device type, approximate location derived from your IP address, the pages you view, the site that sent you, and events such as opening the chat or clicking an email link. We don't send Google your name, email or the text of chat questions.</p>
<p>Google signals and ad personalisation are {'on' if GA4_ADS == 'true' else 'switched off'}. Google's own policy is at <a href="https://policies.google.com/technologies/partner-sites" rel="noopener" target="_blank">How Google uses information from sites that use its services</a>. To opt out on every site, install Google's <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener" target="_blank">Analytics opt-out browser add-on</a>, or block cookies for this site.</p>
""" if GA4 else "<h2>Analytics</h2><p>This site does not currently run an analytics service.</p>\n")
    out += f"""<main class="wrap article" id="main"><nav class="crumbs" aria-label="Breadcrumb"><a href="/">{B}</a> / Privacy</nav><h1>Privacy</h1>
<p class="meta">Updated {nice(TODAY)}</p>
<p>{B} is an independent publication about ELAFLEX autogas nozzles. It sells nothing and has no forms to fill in. This page lists what the site collects and why.</p>
<h2>Chat</h2>
<p>Questions typed into the chat are sent to Groq, Inc., which runs the language model that answers them, along with the relevant excerpts from our guides and articles. We do not store chat questions. Don't type anything into the chat you wouldn't put in an email.</p>
{ga}<h2>This browser</h2>
<p>The site keeps two small items in your browser's local storage: your light or dark theme choice, and the first page and campaign tags of your first visit. Clear site data in your browser to remove them.</p>
<h2>Earlier enquiries</h2>
<p>Until December 2026 this site had a quote form. Enquiries sent through it are held in Google Cloud Firestore and are not sold or shared. To ask what we hold about you or to have it deleted, email <a href="mailto:{EM}">{EM}</a>.</p></main>"""
    return out + FOOT

def main():
    for p in POSTS: check_post(p)
    if not LIVE: sys.exit("no news article is dated today or earlier; the front page needs one")
    for p in DRAFTS:
        blocked = [n for n in p["needs"] if not FACTS.get(n, {}).get("verified")]
        if not blocked: sys.exit(f"content_blog.py: {p['slug']}: every fact in `needs` is now verified. Write the article from those facts and remove `needs`.")
    paths = [("/", LIVE[0]["date"]), ("/news/", LIVE[0]["date"]), ("/gg40/", LATEST), ("/gg20/", UPDATED), ("/guides/", LATEST), ("/about.html", TODAY)]
    outputs = {}
    for i,a in enumerate(ARTICLES):
        p, h = page(a, i); paths.append((p, updated(a)))
        outputs[os.path.join(ROOT, p.lstrip("/"))] = h
    # remove articles that are no longer live (a date moved, a draft pulled) so a stale page never lingers
    newsdir = os.path.join(ROOT, "news")
    keep = {p["slug"] + ".html" for p in LIVE} | {"index.html"}
    if os.path.isdir(newsdir):
        for f in os.listdir(newsdir):
            if f not in keep: os.remove(os.path.join(newsdir, f))
    for p in LIVE:
        u, h = post_page(p); paths.append((u, p.get("updated", p["date"])))
        outputs[os.path.join(ROOT, u.lstrip("/"))] = h
    outputs[os.path.join(ROOT, "news/index.html")] = news_index()
    outputs[os.path.join(ROOT, "feed.xml")] = feed()
    outputs[os.path.join(ROOT, "guides/index.html")] = hub()
    outputs[os.path.join(ROOT, "404.html")] = notfound()
    outputs[os.path.join(ROOT, "about.html")] = about()
    outputs[os.path.join(ROOT, "privacy.html")] = privacy(); paths.append(("/privacy.html", TODAY))
    outputs[os.path.join(ROOT, "assets/analytics.js")] = render(tpl("analytics.js"))
    outputs[os.path.join(ROOT, "index.html")] = front()
    outputs[os.path.join(ROOT, "gg40/index.html")] = gg40_page()
    outputs[os.path.join(ROOT, "gg20/index.html")] = legacy("gg20.html", "/gg20/")
    outputs[os.path.join(ROOT, "assets/chat.js")] = render(tpl("chat.js"))
    outputs[os.path.join(ROOT, "assets/site.css")] = SITE_CSS
    k = kb()
    outputs[os.path.join(ROOT, "knowledge/gasguard-kb.md")] = k
    outputs[os.path.join(ROOT, "knowledge/gg20-kb.md")] = k  # old filename, kept for existing links
    gen = "// Generated by build/build.py. Do not edit by hand.\n"
    outputs[os.path.join(FN, "_lib/kb.js")] = gen + "export const KB = " + json.dumps(k, ensure_ascii=False) + ";\n"
    outputs[os.path.join(FN, "_lib/site.js")] = gen + "export const SITE = " + json.dumps({"brand": B, "domain": D, "email": EM, "phone": PD}, ensure_ascii=False) + ";\n"
    def lines(key): return "".join(f"- [{a['title']}](https://{D}/guides/{a['slug']}.html): {a['desc']}\n" for a in ARTICLES if group_of(a) == key)
    outputs[os.path.join(ROOT, "llms.txt")] = (f"# {B}: independent news and reference on ELAFLEX autogas nozzles\n\n> Independent publication covering the ELAFLEX GasGuard GG40 (K15 quick-connect) and ZVG 2 propane autogas nozzles. It favours ELAFLEX as a stated editorial position, is not affiliated with ELAFLEX and sells nothing. Every figure cites a manufacturer or regulator document; paragraphs marked \"Our view\" are opinion. A new article every three days.\n\n## Start here\n- [About, sources and corrections](https://{D}/about.html)\n- [GasGuard GG40 reference](https://{D}/gg40/)\n- [GG20 reference](https://{D}/gg20/)\n- [Full knowledge base, plain text](https://{D}/knowledge/gasguard-kb.md)\n- [RSS feed](https://{D}/feed.xml)\n\n## News\n"
        + "".join(f"- [{p['title']}](https://{D}{post_url(p)}) ({p['date']}): answers \"{p['question']}\" {p['desc']}\n" for p in LIVE)
        + "\n## GG40 and hose-kit guides\n" + lines("gg40") + "\n## ELAFLEX reference: hoses, pull-aways, boots, guards, ZVG 2\n" + lines("ref") + "\n## GG20 reference guides\n" + lines("gg20"))
    outputs[os.path.join(ROOT, "sitemap.xml")] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>https://{D}{p}</loc><lastmod>{d}</lastmod></url>\n" for p, d in paths) + "</urlset>\n"
    tbd = sorted({os.path.relpath(f, os.path.join(ROOT, "..")) for f, c in outputs.items() if "TBD" in c and f.endswith(".html")})
    if tbd and not os.environ.get("ALLOW_TBD"):
        sys.exit("refusing to build: TBD placeholders remain in " + ", ".join(tbd) + " (set ALLOW_TBD=1 to build anyway)")
    SELL = re.compile(r'#quote|quote form|request a quote|get a quote|we sell|we quote|\breseller\b|"offers"|"seller"', re.I)
    for f, c in outputs.items():
        rel = os.path.relpath(f, os.path.join(ROOT, ".."))
        if re.search(r"\{\{[#^/]?[A-Za-z_0-9]+\}\}", c): sys.exit(f"unfilled template token in {rel}")
        if re.search(r"\[\[(chart|table):", c): sys.exit(f"unfilled chart or table token in {rel}")
        if "555-" in c or "5556667777" in c: sys.exit(f"placeholder phone number in {rel}")
        if not PD and ('href="tel:' in c or '"telephone"' in c): sys.exit(f"call link in {rel} but no phone number is set in site.json")
        m = SELL.search(c)
        if m and (f.endswith(".html") or f.endswith(".md") or f.endswith("chat.js")) and "privacy.html" not in f: sys.exit(f"selling language {m.group(0)!r} in {rel}: this site sells nothing")
        if f.endswith(".html") and "privacy" not in f and "404" not in f and "independent publication" not in c: sys.exit(f"{rel} is missing the disclosure")
    for f, c in outputs.items():
        os.makedirs(os.path.dirname(f), exist_ok=True)
        open(f, "w", encoding="utf-8").write(c)
    print(f"built for {TODAY}: {len(LIVE)} news live, {len(QUEUED)} queued" + (f" (next {QUEUED[0]['date']})" if QUEUED else " (QUEUE EMPTY: write more)") + f", {len(ARTICLES)} guides, kb {len(k)} chars (~{len(k)//4} tokens), GA4 {GA4 or 'off'}")
    for p in DRAFTS:
        print(f"  draft held: {p['slug']} waits on unverified facts: " + ", ".join(n for n in p['needs'] if not FACTS.get(n, {}).get('verified')))

if __name__ == "__main__":
    main()
