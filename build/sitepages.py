"""Hub (index.html) and Systems course landing (systems.html)."""
import html
import json

from lib import CSS, ICONS, FAVICON, SITE_URL, LOGO_SVG, icon, rail, rail_button
from syscatalog import TRACKS

HERE_JS = {}


def _read(name):
    import os
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name), encoding="utf-8") as f:
        return f.read()


def head(title, desc, url, og_title=None):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}"><meta name="theme-color" content="#0f172a">
<meta property="og:type" content="website"><meta property="og:site_name" content="Dry Run"><meta property="og:title" content="{html.escape(og_title or title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}"><meta property="og:url" content="{url}">
<link rel="icon" href="{FAVICON}">
<style>{CSS}</style></head>"""


def crumbs_html(items):
    """items: [(label, href or None)]; the last one is the current page."""
    out = []
    for k, (label, href) in enumerate(items):
        if k:
            out.append(icon("right"))
        if k == len(items) - 1:
            out.append(f'<span class="cur">{html.escape(label)}</span>')
        elif href:
            out.append(f'<a href="{href}">{html.escape(label)}</a>')
        else:
            out.append(f"<span>{html.escape(label)}</span>")
    return '<nav class="crumbs" aria-label="Breadcrumb">' + "".join(out) + "</nav>"


def topbar(brand_logo, brand_name, section_href, extra="", crumbs=None):
    mid = crumbs_html(crumbs) if crumbs else ""
    return (f'<header class="bar"><div class="bar-in">{rail_button()}<a class="brand" href="index.html" aria-label="Dry Run home"><span class="logo" aria-hidden="true">{LOGO_SVG}</span>'
            f'<b>Dry Run</b></a>{mid}<span style="margin-right:auto"></span>{extra}'
            f'<button class="btn" data-share>{icon("share")}<span class="t-long">Share</span></button>'
            f'<button id="b-theme" class="iconbtn" title="Toggle light / dark" aria-label="Toggle light or dark theme">{icon("theme")}</button></div></header>')


def scripts(catalog_json, extra_catalogs="", js="", body_js=""):
    return (f'<script>{extra_catalogs}window.DSA_TOPICS={catalog_json};</script>\n'
            f'<script>(function(){{var IC={json.dumps(ICONS, separators=(",", ":"))};\n{js}\n{_read("rail.js")}\n}})();</script>')


def finder_data():
    """Pattern cues for the home page 'find the pattern' box (name, cues, decide, template, complexity, links)."""
    from amazon_data import build as amz_build
    from amazon_patterns import P, TOPICS
    n = {}
    for q in amz_build():
        n[q["pattern"]] = n.get(q["pattern"], 0) + 1
    rows = [dict(k=k, name=p["name"], cues=p["cues"], decide=p["decide"], tpl=p["approach"], cx=p["cx"], f=TOPICS[p["topic"]][0], tn=TOPICS[p["topic"]][1], n=n.get(k, 0))
            for k, p in P.items() if n.get(k)]
    return json.dumps(rows, separators=(",", ":"))



def course_art(kind):
    """Small diagram at the top of each course card. Drawn from theme tokens so it follows light and dark."""
    def n(x, y, d, on=False):
        return f'<circle class="pl" style="--d:{d}s" cx="{x}" cy="{y}" r="6.5" fill="var(--surf)" stroke="var({"--acc" if on else "--faint"})" stroke-width="1.8"/>'
    if kind == "dsa":
        e = [(160,24,100,58,1),(160,24,220,58,0),(100,58,70,90,0),(100,58,130,90,1),(220,58,190,90,0),(220,58,250,90,0)]
        g = "".join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="var({"--acc" if on else "--line"})" stroke-width="{2 if on else 1.5}"/>' for a,b,c,d,on in e)
        nodes = n(160,24,0,True)+n(100,58,.4,True)+n(220,58,.8)+n(70,90,1.2)+n(130,90,1.6,True)+n(190,90,2.0)+n(250,90,2.4)
        body = g + nodes
    elif kind == "sd":
        box = lambda x,y,w,h,t,on=False: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="7" fill="var(--surf)" stroke="var({"--acc" if on else "--line"})" stroke-width="1.6"/>'
                                          f'<text x="{x+w/2}" y="{y+h/2+4}" text-anchor="middle" font-size="10.5" font-weight="600" fill="var(--mut)">{t}</text>')
        ln = lambda a,b,c,d: f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="var(--line)" stroke-width="1.6"/>'
        body = (ln(62,52,92,52)+ln(150,52,176,24)+ln(150,52,176,52)+ln(150,52,176,80)+ln(222,24,250,52)+ln(222,52,250,52)+ln(222,80,250,52)
                + box(10,38,52,28,"users")+box(92,38,58,28,"balancer",True)+box(176,12,46,24,"app")+box(176,40,46,24,"app")+box(176,68,46,24,"app")+box(250,38,58,28,"data"))
        body += '<circle class="pl" style="--d:0s" cx="77" cy="52" r="3.4" fill="var(--acc)"/><circle class="pl" style="--d:1s" cx="163" cy="52" r="3.4" fill="var(--acc)"/><circle class="pl" style="--d:2s" cx="236" cy="52" r="3.4" fill="var(--acc)"/>'
    elif kind == "sys":
        rows = [(22,"--bad",150),(52,"--warn",210),(82,"--ok",120)]
        body = "".join(f'<circle class="pl" style="--d:{i*.7}s" cx="40" cy="{y}" r="6" fill="var({c})"/><rect x="62" y="{y-5}" width="{w}" height="10" rx="5" fill="var(--line)"/><rect x="62" y="{y-5}" width="{w*0.45:.0f}" height="10" rx="5" fill="var(--faint)" opacity=".55"/>' for i,(y,c,w) in enumerate(rows))
        body += '<rect class="pl" style="--d:0s" x="62" y="78" width="3" height="8" rx="1.5" fill="var(--acc)" transform="translate(130 0)"/>'
    else:
        bars = [(40,58),(88,46),(136,34),(184,22),(232,10)]
        body = "".join(f'<rect class="pl" style="--d:{i*.35}s" x="{x}" y="{y}" width="40" height="{98-y-6}" rx="6" fill="{"var(--acc)" if i==3 else "var(--soft)"}" stroke="var({"--acc" if i==3 else "--line"})" stroke-width="1.4"/>' for i,(x,y) in enumerate(bars))
    return f'<div class="c-art" aria-hidden="true"><svg viewBox="0 0 320 104" preserveAspectRatio="xMidYMid meet" focusable="false">{body}</svg></div>'

def hub_html(dsa, sysc):
    """dsa and sysc: dicts with counts and catalog json."""
    desc = "Free, practical study courses for engineers: data structures and algorithms, and Linux, Git, troubleshooting and system design. Works offline."
    live = sysc["live"]
    def card(href, ic, title, lead, bullets, stats, cta, pid, extra=""):
        li = "".join(f"<li>{html.escape(b)}</li>" for b in bullets)
        st = "".join(f'<span class="stat"><b>{n}</b> {html.escape(l)}</span>' for n, l in stats)
        return (f'<article class="ccard" data-course="{pid}">{course_art(pid)}<div class="tcard-h"><span class="no">{icon(ic)}</span><h2>{html.escape(title)}</h2><span class="st" id="st-{pid}">Not started</span></div>'
                f'<div class="tcard-b"><p>{html.escape(lead)}</p>{extra}<ul class="ticks">{li}</ul><div class="stats" style="margin:0">{st}</div>'
                f'<div><div class="meter" aria-hidden="true"><i id="m-{pid}"></i></div><div class="meta" style="margin-top:6px"><span id="t-{pid}">Not started</span></div></div>'
                f'<div class="act"><a class="btn pri lg" id="open-{pid}" href="{href}"><span>{cta}</span>{icon("arr-r")}</a><a class="btn lg" id="cont-{pid}" href="#" hidden><span>Continue</span>{icon("arr-r")}</a></div></div></article>')
    road = '<ol class="road" aria-label="Learning path">' + "".join(
        f'<li><b>{html.escape(n)}</b><span>Topics {lo:02d} to {hi:02d}</span></li>' for n, lo, hi in dsa["phases"]) + "</ol>"
    c1 = card("dsa.html", "code", "Algorithms", "Pattern-based data structures and algorithms for coding interviews, in Java and Python, with a ladder of LeetCode problems for every topic.",
              ["Nineteen topics, arrays to dynamic programming", "Every pattern animated one step at a time", "A planner that fits the weeks you have"],
              [(dsa["topics"], "topics"), (dsa["problems"], "problems")], "Open Algorithms", "dsa", extra=road)
    c2 = card("toolkit/index.html", "server", "Linux and systems", "Linux, Git, networking and debugging, told as a night shift at a small shop. Each of the fourteen chapters starts with something that broke and puts the commands, their recorded output and the interview questions on one page.",
              ["Five parts, fourteen chapters", "Commands run for real, output recorded", "Runbooks, SLOs and outage case files"],
              [(f"{live} of {sysc['total']}", "modules ready"), (sysc["labs"], "labs")], "Open Linux and systems", "sys")
    c3 = (f'<article class="ccard" data-course="sd">{course_art("sd")}<div class="tcard-h"><span class="no">{icon("layers")}</span><h2>System Design</h2><span class="st">New</span></div>'
          f'<div class="tcard-b"><p>Follow a small shop as it grows from one server to millions of customers. Then work through the classic whiteboard problems, each with an experiment and a model answer.</p>'
          f'<ul class="ticks"><li>Nine chapters, each opening with something that broke</li><li>Ten problems, from a URL shortener to booking and payments</li><li>Questions candidates report from large companies, with answers</li></ul>'
          f'<div class="stats" style="margin:0"><span class="stat"><b>9</b> chapters</span><span class="stat"><b>10</b> problems</span><span class="stat"><b>1</b> playbook</span></div>'
          f'<div class="act"><a class="btn pri lg" href="design/index.html"><span>Open System Design</span>{icon("arr-r")}</a></div></div></article>')
    c4 = (f'<article class="ccard" data-course="co">{course_art("co")}<div class="tcard-h"><span class="no">{icon("stairs")}</span><h2>Company sheets</h2><span class="st">New</span></div>'
          f'<div class="tcard-b"><p>Prepare for one company: the questions candidates report most, grouped by the pattern that solves them, with the cue that gives each one away.</p>'
          f'<ul class="ticks"><li>Amazon: 400 questions from the last three months</li><li>A cue finder: what the question says, what to reach for</li><li>An input and output checklist for every pattern</li></ul>'
          f'<div class="stats" style="margin:0"><span class="stat"><b>400</b> questions</span><span class="stat"><b>40</b> patterns</span></div>'
          f'<div class="act"><a class="btn pri lg" href="amazon.html"><span>Open Amazon sheet</span>{icon("arr-r")}</a></div></div></article>')
    hub_js = _read("hub.js")
    return (head("Dry Run: free study courses for engineers", desc, SITE_URL)
            + f"""
<body class="has-rail" data-hub="1">
<a class="skip" href="#content">Skip to content</a>
{rail("home")}
{topbar("M", "Mastery", "index.html", f'<a class="btn" href="plan.html">{icon("cal")}<span class="t-long">DSA planner</span></a><a class="btn" href="https://github.com/nithin988/dsa-mastery" target="_blank" rel="noopener">{icon("ext")}<span class="t-long">GitHub</span></a>', [("Home", None)])}
<main id="content" class="home">
<section class="finder-hero"><div class="fh-copy"><h1>Recognise the pattern, then solve it.</h1>
<p class="lead">Describe an interview question in your own words. Dry Run names the pattern behind it and shows the template to write.</p></div>
<figure class="trace" id="trace" data-found role="group" aria-label="A dry run of two pointers on a sorted array, looking for two numbers that add up to 9"><figcaption><span>Dry run</span><span class="tr-k">target = 9</span></figcaption><div class="tr-arr" aria-hidden="true"><span class="tr-p l" style="--p:0">l</span><span class="tr-c on" style="left:0">2</span><span class="tr-c on" style="left:64px">7</span><span class="tr-c" style="left:128px">11</span><span class="tr-c" style="left:192px">15</span><span class="tr-p r" style="--p:1">r</span></div><p class="tr-s" aria-live="off">2 + 7 = 9: <b>found</b></p></figure>
<form class="finder" id="finder" role="search"><label class="f-in">{icon("search")}<input id="f-q" type="text" placeholder="Longest substring without repeating characters" autocomplete="off" aria-label="Describe the interview question"></label><button class="btn pri lg" type="submit">Find the pattern</button></form>
<div class="f-ex" id="f-ex"><span>Try</span></div>
<div class="f-out" id="f-out" aria-live="polite"></div>
<p class="f-foot">Searches the {dsa["topics"]} topics and the 40 patterns behind Amazon's {dsa.get("amz", 400)} most reported questions. Runs in your browser and works offline.</p></section>
<div class="sec-h"><h2>Courses</h2><span>Progress is saved in this browser only.</span></div>
<div class="courses">{c1}{c3}{c2}{c4}</div>
</main>
<footer class="site-foot"><span>Dry Run: free, open study sheets. Progress is saved in your browser only. <a href="https://github.com/nithin988/dsa-mastery/blob/main/ROADMAP.md">Roadmap</a></span><span><a href="https://github.com/nithin988/dsa-mastery" target="_blank" rel="noopener">GitHub</a></span></footer>
{scripts("[]", f"window.HUB_DSA={dsa['catalog']};window.HUB_SYS={sysc['catalog']};window.HUB_PAT={finder_data()};", hub_js)}
</body></html>
""")


def systems_html(rows, catalog_json, stats):
    """rows: list of dicts {num, slug, title, blurb, track, module (or None), lessons, labs, sims}."""
    desc = "Linux, Git, troubleshooting and system design for engineers and interviews, with real command output, hands-on labs and design walkthroughs."
    sections = []
    for ti, (tname, tdesc) in enumerate(TRACKS, 1):
        cards = []
        for r in rows:
            if r["track"] != ti:
                continue
            if r["module"]:
                f = r["slug"]
                n = r["lessons"] + r["labs"] + 1
                cards.append(
                    f'<article class="tcard" data-file="{f}" data-num="{r["num"]}" data-title="{html.escape(r["title"], quote=True)}" data-blurb="{html.escape(r["blurb"], quote=True)}" data-status="new">'
                    f'<div class="tcard-h"><span class="no">{r["num"]}</span><h3>{html.escape(r["title"])}</h3><span class="st">Not started</span></div>'
                    f'<div class="tcard-b"><p>{html.escape(r["blurb"])}</p>'
                    f'<div class="meta"><span>{icon("layers")}{r["lessons"]} lessons</span><span>{icon("flask")}{r["labs"]} labs</span><span>{icon("film")}{r["sims"]} animations</span></div>'
                    f'<div><div class="meter" aria-hidden="true"><i></i></div><div class="meta" style="margin-top:6px"><span class="solved">0 / {n} done</span></div></div>'
                    f'<div class="act"><a class="btn pri" href="systems/{f}.html">Open{icon("arr-r")}</a>'
                    f'<a class="btn" href="systems/{f}.html" download="{f}.html" title="Save this module as a standalone HTML file">{icon("down")}Download</a></div></div></article>')
            else:
                cards.append(
                    f'<article class="tcard planned" data-file="" data-num="{r["num"]}" data-title="{html.escape(r["title"], quote=True)}" data-blurb="{html.escape(r["blurb"], quote=True)}" data-status="planned">'
                    f'<div class="tcard-h"><span class="no">{r["num"]}</span><h3>{html.escape(r["title"])}</h3><span class="st">Planned</span></div>'
                    f'<div class="tcard-b"><p>{html.escape(r["blurb"])}</p></div></article>')
        sections.append(
            f'<section class="phase" id="track-{ti}" aria-labelledby="tr-{ti}"><div class="phase-h"><span class="ph">Track {ti}</span>'
            f'<h2 id="tr-{ti}">{html.escape(tname)}</h2><span>{html.escape(tdesc)}</span></div><div class="grid">{"".join(cards)}</div></section>')
    first = next(r for r in rows if r["module"])
    home_js = _read("home.js")
    return (head("Dry Run Systems: Linux, Git, troubleshooting and system design", desc, SITE_URL + "systems.html", "Dry Run Systems")
            + f"""
<body class="has-rail" data-store="sys-progress" data-last="sys-last" data-dir="systems/" data-word="done" data-unit="steps" data-noun="modules">
<a class="skip" href="#content">Skip to content</a>
{rail("systems")}
{topbar("SYS", "Dry Run Systems", "systems.html", "", [("Home", "index.html"), ("Reference library", None)])}
<main id="content" class="home">
<section class="home-hero">
<div class="hero"><div class="eyebrow"><span class="tag">Course 2</span>Linux, Git, troubleshooting, system design</div>
<h1>Be the engineer people call when things break</h1>
<p class="lead">Practical systems skills, taught from first principles: every command with real output, labs that break things on purpose, troubleshooting playbooks, real outages, and system design with numbers. Written for engineering interviews at large companies and for the job itself.</p>
<div class="cta"><a id="cta-start" class="btn pri lg" href="systems/{first['slug']}.html"><span>Start with {first['num']}</span>{icon("arr-r")}</a>
<a id="cta-continue" class="btn lg" href="#" hidden><span>Continue</span>{icon("arr-r")}</a>
<a class="btn lg" href="revise.html">{icon("check")}<span>Quick revision</span></a><button class="btn lg" data-share>{icon("share")}<span>Share with friends</span></button></div></div>
<div class="kpis"><div class="kpi"><b>{stats['live']} / {stats['total']}</b><span>modules ready</span></div><div class="kpi"><b>{stats['lessons']}</b><span>lessons</span></div>
<div class="kpi"><b>{stats['labs']}</b><span>hands-on labs</span></div><div class="kpi"><b>{stats['questions']}</b><span>interview questions</span></div>
<div class="kpi wide"><span>Your progress</span><b id="k-pct">0%</b><div class="meter" id="k-meter" role="progressbar" aria-label="Overall progress" aria-valuemin="0" aria-valuemax="100" aria-valuenow="0"><i id="k-bar"></i></div>
<span id="k-txt" style="margin-top:8px">0 steps done (saved in this browser)</span><span id="k-topics" style="margin-top:2px"></span></div></div>
</section>
<section class="how" aria-label="How the course works">
<div><b><span class="no">1</span>Learn the pieces</b>Every building block explained from the inside: the problem it solves, how it works step by step, a flow diagram, and real tools with every line of output explained.</div>
<div><b><span class="no">2</span>Solve whole problems</b>From a URL shortener to payments: requirements, numbers, API, data, architecture, deep dives and trade-offs, worked end to end.</div>
<div><b><span class="no">3</span>Explain it out loud</b>Worked interview scenarios with the reasoning shown, what to clarify, follow-ups and common slips, plus a quick revision space.</div></section>
<div class="tools"><h2 id="path">All modules</h2><span class="muted" id="count" aria-live="polite"></span>
<label class="search">{icon("search")}<input id="q" type="search" placeholder="Search modules" aria-label="Search modules"></label>
<span class="filters" role="group" aria-label="Filter by progress"><button data-f="all" aria-pressed="true">All</button><button data-f="new" aria-pressed="false">Not started</button><button data-f="doing" aria-pressed="false">In progress</button><button data-f="done" aria-pressed="false">Done</button></span></div>
{"".join(sections)}
<p class="empty" id="empty" hidden>No modules match your search or filter.</p>
</main>
<footer class="site-foot"><span>Systems Dry Run: free, open study sheets. Progress is saved in your browser only. <a href="https://github.com/nithin988/dsa-mastery/blob/main/docs/COURSE2_PLAN.md">Course plan</a></span><span><a href="https://github.com/nithin988/dsa-mastery" target="_blank" rel="noopener">GitHub</a></span></footer>
{scripts(catalog_json, "", home_js)}
</body></html>
""")
