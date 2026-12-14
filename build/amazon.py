"""amazon.html: Amazon interview sheet (question bank + pattern finder), built from build/amazon_data.py."""
import html
import json
from collections import Counter, defaultdict

from lib import icon, rail, SITE_URL
import sitepages
from amazon_data import build
from amazon_patterns import P, TOPICS

DIFF_ORDER = {"Easy": 0, "Medium": 1, "Hard": 2}
SOURCE = "https://github.com/snehasishroy/leetcode-companywise-interview-questions/tree/master/amazon"


def esc(s):
    return html.escape(str(s), quote=True)


def stats(qs):
    by_pat = defaultdict(list)
    for q in qs:
        by_pat[q["pattern"]].append(q)
    total_w = sum(q["f3"] for q in qs) or 1
    rows = []
    for key, items in by_pat.items():
        w = sum(q["f3"] for q in items)
        rows.append(dict(key=key, n=len(items), w=w, share=100 * w / total_w,
                         e=sum(q["diff"] == "Easy" for q in items), m=sum(q["diff"] == "Medium" for q in items),
                         h=sum(q["diff"] == "Hard" for q in items), t1=sum(q["tier"] == 1 for q in items)))
    rows.sort(key=lambda r: -r["w"])
    return rows


def topic_rows(qs):
    by = defaultdict(list)
    for q in qs:
        by[q["topic"]].append(q)
    rows = []
    for t, items in by.items():
        rows.append(dict(topic=t, n=len(items), e=sum(q["diff"] == "Easy" for q in items), m=sum(q["diff"] == "Medium" for q in items),
                         h=sum(q["diff"] == "Hard" for q in items), w=sum(q["f3"] for q in items)))
    rows.sort(key=lambda r: -r["w"])
    return rows


CSS_EXTRA = """
.az-wrap{max-width:1240px;margin:0 auto;padding:0 20px 60px}
.az h2{scroll-margin-top:72px;margin:38px 0 6px;font-size:22px;color:var(--fg)}
.az .sub{color:var(--mut);margin:0 0 14px;max-width:80ch}
.az-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:12px;margin:14px 0}
.az-step{background:var(--surf);border:1px solid var(--line);border-radius:var(--r-lg);padding:14px 16px;box-shadow:var(--sh)}
.az-step b{display:block;color:var(--fg);margin-bottom:4px}
.az-step .n{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;background:var(--acc);color:#fff;font-size:12px;margin-right:8px}
.az table{width:100%;border-collapse:collapse;background:var(--surf);border:1px solid var(--line);border-radius:var(--r-lg);overflow:hidden;font-size:14px}
.az th,.az td{padding:8px 10px;border-bottom:1px solid var(--line2);text-align:left;vertical-align:top}
.az th{background:var(--hd);color:var(--fg);font-weight:600;position:sticky;top:0;z-index:1;white-space:nowrap}
.az th.s{cursor:pointer}.az th.s:hover{color:var(--acc)}
.az td.num,.az th.num{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
.az-scroll{overflow-x:auto;border-radius:var(--r-lg)}
.d-Easy{color:var(--ok)}.d-Medium{color:var(--med)}.d-Hard{color:var(--bad)}
.az .chip2{display:inline-block;padding:1px 8px;border-radius:99px;background:var(--acc-soft);border:1px solid var(--acc-line);color:var(--acc);font-size:12px;white-space:nowrap;cursor:pointer}
.az .tier{display:inline-block;min-width:22px;text-align:center;border-radius:4px;font-size:12px;font-weight:700;padding:0 5px}
.tier1{background:var(--bad-soft);color:var(--bad);border:1px solid var(--bad-line)}
.tier2{background:var(--warn-soft);color:var(--warn);border:1px solid var(--warn-line)}
.tier3{background:var(--soft);color:var(--faint);border:1px solid var(--line)}
.fbar{display:inline-block;width:54px;height:7px;background:var(--soft);border-radius:4px;vertical-align:middle;margin-right:6px;overflow:hidden}
.fbar i{display:block;height:100%;background:var(--acc)}
.az-tools{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:10px 0 12px}
.az-tools input[type=search],.az-tools select{padding:7px 10px;border:1px solid var(--line);border-radius:var(--r);background:var(--surf);color:var(--fg);font:inherit;min-height:36px}
.az-tools input[type=search]{min-width:220px}
.az-tools .cnt{color:var(--mut);margin-left:auto}
.az-pat{background:var(--surf);border:1px solid var(--line);border-radius:var(--r-lg);margin:10px 0;box-shadow:var(--sh)}
.az-pat summary{cursor:pointer;padding:12px 16px;display:flex;gap:10px;align-items:center;flex-wrap:wrap;list-style:none}
.az-pat summary::-webkit-details-marker{display:none}
.az-pat summary b{color:var(--fg);font-size:16px}
.az-pat summary .meta{color:var(--mut);font-size:13px;margin-left:auto}
.az-pat .body{padding:2px 16px 14px;display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:10px 22px}
.az-pat .body div b{display:block;color:var(--fg);font-size:12px;text-transform:uppercase;letter-spacing:.05em;margin-bottom:2px}
.az-pat .body .wide{grid-column:1/-1}
.az-pat .act{grid-column:1/-1;display:flex;gap:8px;flex-wrap:wrap}
.az .note{background:var(--info-soft);border:1px solid var(--info-line);border-radius:var(--r-lg);padding:10px 14px;color:var(--txt);margin:12px 0}
.az input[type=checkbox]{width:17px;height:17px;accent-color:var(--done)}
.az tr.done td{opacity:.55}
.az tr.done td:nth-child(3){text-decoration:line-through}
.lock{font-size:12px;color:var(--faint)}
.az .kp{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:16px 0}
.az .kp div{background:var(--surf);border:1px solid var(--line);border-radius:var(--r-lg);padding:10px 14px}
.az .kp b{display:block;font-size:24px;color:var(--fg)}
.az .kp span{color:var(--mut);font-size:13px}
#qb{min-width:1060px}#qb td:nth-child(3){min-width:260px}#qb td:nth-child(4){min-width:200px}
.az-cue td:first-child{width:24%;font-weight:600;color:var(--fg)}
"""

PAGE_JS = r"""
var KEY='amz-progress',prog={};try{prog=JSON.parse(localStorage.getItem(KEY)||'{}')}catch(e){}
function $(s,r){return (r||document).querySelector(s)}function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
var tb=$('#qb tbody'),rows=$$('#qb tbody tr'),F={q:'',d:'',t:'',p:'',s:''};
function refresh(){var shown=0,done=0,tot=rows.length;
 rows.forEach(function(r){var id=r.dataset.id,d=!!prog[id];r.classList.toggle('done',d);$('input',r).checked=d;if(d)done++;
  var txt=r.dataset.txt,ok=(!F.q||txt.indexOf(F.q)>-1)&&(!F.d||r.dataset.d===F.d)&&(!F.t||r.dataset.t===F.t)&&(!F.p||r.dataset.p===F.p)&&(!F.s||(F.s==='todo'?!d:d))&&(F.f==='1'||r.dataset.paid!=='1');
  r.hidden=!ok;if(ok)shown++});
 $('#cnt').textContent=shown+' of '+tot+' shown';
 $('#k-done').textContent=done;$('#k-pct').textContent=Math.round(100*done/tot)+'%';$('#k-bar').style.width=(100*done/tot)+'%'}
tb.addEventListener('change',function(e){var r=e.target.closest('tr');if(!r)return;if(e.target.checked)prog[r.dataset.id]=1;else delete prog[r.dataset.id];try{localStorage.setItem(KEY,JSON.stringify(prog))}catch(x){}refresh()});
$('#f-q').oninput=function(){F.q=this.value.toLowerCase().trim();refresh()};
$('#f-d').onchange=function(){F.d=this.value;refresh()};
$('#f-t').onchange=function(){F.t=this.value;refresh()};
$('#f-p').onchange=function(){F.p=this.value;refresh()};
$('#f-s').onchange=function(){F.s=this.value;refresh()};
$('#f-paid').onchange=function(){F.f=this.checked?'1':'0';refresh()};F.f='1';
$('#f-reset').onclick=function(){['f-q','f-d','f-t','f-p','f-s'].forEach(function(i){$('#'+i).value=''});$('#f-paid').checked=true;F={q:'',d:'',t:'',p:'',s:'',f:'1'};refresh()};
function showPat(p){$('#f-p').value=p;F.p=p;refresh();$('#bank').scrollIntoView({behavior:'smooth'})}
$$('[data-pat]').forEach(function(b){b.onclick=function(e){e.preventDefault();e.stopPropagation();showPat(b.dataset.pat)}});
var sortDir={};
$$('#qb th.s').forEach(function(th){th.onclick=function(){var k=th.dataset.k,dir=sortDir[k]=-(sortDir[k]||-1);
 var num=th.classList.contains('num');
 rows.sort(function(a,b){var x=a.dataset[k],y=b.dataset[k];if(num){x=+x;y=+y}return (x>y?1:x<y?-1:0)*dir*(k==='f3'?-1:1)});
 rows.forEach(function(r){tb.appendChild(r)})}});
$('#f-cue').oninput=function(){var v=this.value.toLowerCase().trim();$$('#cue tbody tr').forEach(function(r){r.hidden=v&&r.textContent.toLowerCase().indexOf(v)<0})};
var pm=/[?&]p=([a-z_0-9]+)/.exec(location.search);if(pm&&$('#f-p option[value="'+pm[1]+'"]')){$('#f-p').value=pm[1];F.p=pm[1]}
refresh();
"""


def render(qs):
    st = stats(qs)
    trows = topic_rows(qs)
    tcount = Counter(q["tier"] for q in qs)
    dcount = Counter(q["diff"] for q in qs)
    free = sum(1 for q in qs if not q["paid"])
    maxw = max(r["w"] for r in st)
    acc, half = 0, 0
    for r in st:
        acc += r["share"]
        half += 1
        if acc >= 50:
            break

    # ---- pattern weight table
    pw = "".join(
        f'<tr><td><a href="#p-{r["key"]}">{esc(P[r["key"]]["name"])}</a></td><td class="num">{r["n"]}</td>'
        f'<td class="num"><span class="fbar"><i style="width:{100 * r["w"] / maxw:.0f}%"></i></span>{r["share"]:.1f}%</td>'
        f'<td class="num">{r["t1"]}</td><td class="num"><span class="d-Easy">{r["e"]}</span> / <span class="d-Medium">{r["m"]}</span> / <span class="d-Hard">{r["h"]}</span></td>'
        f'<td><a href="topics/{TOPICS[P[r["key"]]["topic"]][0]}.html">{esc(TOPICS[P[r["key"]]["topic"]][1])}</a></td></tr>' for r in st)

    # ---- topic table
    tw = "".join(
        f'<tr><td><a href="topics/{TOPICS[r["topic"]][0]}.html">{r["topic"]:02d} {esc(TOPICS[r["topic"]][1])}</a></td><td class="num">{r["n"]}</td>'
        f'<td class="num"><span class="d-Easy">{r["e"]}</span> / <span class="d-Medium">{r["m"]}</span> / <span class="d-Hard">{r["h"]}</span></td></tr>' for r in trows)

    # ---- cue finder
    cue = "".join(
        f'<tr><td><a href="#p-{k}">{esc(p["name"])}</a></td><td>{esc(p["cues"])}</td><td>{esc(p["decide"])}</td><td>{esc(p["cx"])}</td></tr>'
        for k, p in sorted(P.items(), key=lambda kv: -next((r["w"] for r in st if r["key"] == kv[0]), 0)))

    # ---- pattern cards
    cards = []
    for r in st:
        p = P[r["key"]]
        top = [q for q in qs if q["pattern"] == r["key"]][:3]
        tops = ", ".join(esc(q["title"]) for q in top)
        tfile, tname = TOPICS[p["topic"]]
        cards.append(
            f'<details class="az-pat" id="p-{r["key"]}"><summary><b>{esc(p["name"])}</b><span class="chip2">{r["n"]} questions</span>'
            f'<span class="meta">{r["share"]:.1f}% of Amazon weight · most asked: {tops}</span></summary><div class="body">'
            f'<div class="wide"><b>How to spot it</b>{esc(p["cues"])}</div>'
            f'<div><b>Decide</b>{esc(p["decide"])}</div><div><b>Template</b>{esc(p["approach"])}</div>'
            f'<div><b>Say out loud</b>{esc(p["cx"])}</div>'
            f'<div><b>Ask about input and output</b>{esc(p["io"])}</div><div><b>Common trap</b>{esc(p["trap"])}</div>'
            f'<div class="act"><button class="btn" data-pat="{r["key"]}">{icon("list")}Show these {r["n"]} questions</button>'
            f'<a class="btn" href="topics/{tfile}.html">{icon("arr-r")}Learn it: {p["topic"]:02d} {esc(tname)}</a></div></div></details>')

    # ---- question bank
    def bar(v):
        return f'<span class="fbar"><i style="width:{min(v, 100):.0f}%"></i></span>{v:g}%' if v is not None else '<span class="lock">-</span>'
    qrows = []
    for q in qs:
        txt = f'{q["id"]} {q["title"]} {q["pname"]} {" ".join(q["tags"])}'.lower()
        lock = ' <span class="lock" title="LeetCode Premium">premium</span>' if q["paid"] else ""
        tfile, tname = TOPICS[q["topic"]]
        qrows.append(
            f'<tr data-id="{q["id"]}" data-txt="{esc(txt)}" data-d="{q["diff"]}" data-t="{q["tier"]}" data-p="{q["pattern"]}" data-paid="{int(q["paid"])}" '
            f'data-n="{q["id"]}" data-title="{esc(q["title"].lower())}" data-diff="{DIFF_ORDER[q["diff"]]}" data-f3="{q["f3"]}" data-pn="{esc(q["pname"])}">'
            f'<td><input type="checkbox" aria-label="Solved {esc(q["title"])}"></td><td class="num">{q["id"]}</td>'
            f'<td><a href="{esc(q["url"])}" target="_blank" rel="noopener">{esc(q["title"])}</a>{lock}</td>'
            f'<td><span class="chip2" data-pat="{q["pattern"]}" title="Show this pattern">{esc(q["pname"])}</span></td>'
            f'<td><a href="topics/{tfile}.html" title="{esc(tname)}">{q["topic"]:02d}</a></td>'
            f'<td class="d-{q["diff"]}">{q["diff"]}</td><td class="num">{bar(q["f3"])}</td>'
            f'<td class="num">{bar(q["f30"])}</td><td class="num">{bar(q["f6"])}</td><td class="num">{bar(q["fall"])}</td>'
            f'<td><span class="tier tier{q["tier"]}">T{q["tier"]}</span></td></tr>')
    pat_opts = "".join(f'<option value="{r["key"]}">{esc(P[r["key"]]["name"])} ({r["n"]})</option>' for r in st)
    top_opts = "".join(f'<option value="{r["topic"]}">{r["topic"]:02d} {esc(TOPICS[r["topic"]][1])}</option>' for r in sorted(trows, key=lambda r: r["topic"]))

    body = f"""
<main id="content" class="az"><div class="az-wrap">
<section class="hero" style="margin:24px 0 0"><div class="eyebrow"><span class="tag">Company sheet</span>Amazon</div>
<h1>Amazon interview sheet: spot the pattern, solve it optimally</h1>
<p class="lead">The {len(qs)} questions reported most often for Amazon in the last three months, grouped by the pattern that solves them. Learn to read a question, name the pattern from its wording, state the optimal complexity, and ask the right input and output questions before you code.</p>
<div class="note"><b>About the numbers.</b> Frequency comes from candidate-reported lists (<a href="{SOURCE}" target="_blank" rel="noopener">source</a>) and is relative: 100% means the most reported question in that window. Treat it as a tendency, not official Amazon data. Pattern labels and cues are ours; premium questions are marked.</div></section>
<div class="kp"><div><b>{len(qs)}</b><span>questions (3 months)</span></div><div><b>{len(st)}</b><span>patterns to master</span></div>
<div><b>{tcount[1]}</b><span>Tier 1 (reported most)</span></div>
<div><b><span class="d-Easy">{dcount["Easy"]}</span> / <span class="d-Medium">{dcount["Medium"]}</span> / <span class="d-Hard">{dcount["Hard"]}</span></b><span>easy / medium / hard</span></div>
<div><b id="k-pct">0%</b><span><span id="k-done">0</span> solved</span><div class="meter" style="margin-top:6px"><i id="k-bar"></i></div></div></div>

<h2 id="method">The 6-step method for any question</h2>
<p class="sub">Do these out loud, in this order. Interviewers score the thinking, not only the code.</p>
<div class="az-steps">
<div class="az-step"><b><span class="n">1</span>Restate and fix the I/O</b>Repeat the problem in your words. Ask: input type and size, duplicates, negatives, sorted or not, empty input, what to return (index, value, count, all answers) and its format.</div>
<div class="az-step"><b><span class="n">2</span>Read the constraints</b>n up to 20: exponential or bitmask. 1e3: O(n^2). 1e5: O(n log n) or O(n). 1e6 and more: O(n). This tells you the target before you think of an idea.</div>
<div class="az-step"><b><span class="n">3</span>Brute force first</b>Say the obvious solution and its cost. Then ask what it recomputes. The repeated work points at the pattern.</div>
<div class="az-step"><b><span class="n">4</span>Match the cues</b>Use the finder below: the words in the question (sorted, contiguous, shortest, all combinations, prerequisites, k-th, stream) name the pattern.</div>
<div class="az-step"><b><span class="n">5</span>Code the template</b>Write the pattern's skeleton, then fill in the rule. Name variables for what they mean. State time and space as you finish.</div>
<div class="az-step"><b><span class="n">6</span>Test with edges</b>Empty, one item, all equal, already sorted, maximum size, negative numbers. Walk one example by hand. Offer the follow-up (streaming, memory, parallel).</div></div>

<h2 id="weight">Where Amazon's weight is</h2>
<p class="sub">Share of total three-month frequency by pattern. Start at the top: the first {half} patterns cover about half of everything reported.</p>
<div class="az-scroll"><table><thead><tr><th>Pattern</th><th class="num">Questions</th><th class="num">Share of weight</th><th class="num">Tier 1</th><th class="num">E / M / H</th><th>Course topic</th></tr></thead><tbody>{pw}</tbody></table></div>
<h2 id="topics">By course topic</h2>
<div class="az-scroll"><table><thead><tr><th>DSA Mastery topic</th><th class="num">Questions</th><th class="num">E / M / H</th></tr></thead><tbody>{tw}</tbody></table></div>

<h2 id="cues">Cue finder: what the question says, what to use</h2>
<p class="sub">Type a word from the question (for example "sorted", "k-th", "prerequisite", "all possible").</p>
<div class="az-tools"><input id="f-cue" type="search" placeholder="Search cues" aria-label="Search cues"></div>
<div class="az-scroll"><table id="cue" class="az-cue"><thead><tr><th>Pattern</th><th>Words that give it away</th><th>Decide</th><th>Say</th></tr></thead><tbody>{cue}</tbody></table></div>

<h2 id="playbook">Pattern playbook</h2>
<p class="sub">Open a pattern for the cues, the test that separates it from look-alikes, the template, the complexity to state, the input and output questions to ask, and the common trap.</p>
{"".join(cards)}

<h2 id="bank">Question bank</h2>
<p class="sub">Sorted by three-month frequency. Tier 1 is 50% and above, Tier 2 is 37.5% to 49%, Tier 3 is 25% to 37%. Tick questions as you solve them; progress is saved in this browser only. Click a column to sort.</p>
<div class="az-tools"><input id="f-q" type="search" placeholder="Search title, number, pattern" aria-label="Search questions">
<select id="f-p" aria-label="Pattern"><option value="">All patterns</option>{pat_opts}</select>
<select id="f-t" aria-label="Tier"><option value="">All tiers</option><option value="1">Tier 1</option><option value="2">Tier 2</option><option value="3">Tier 3</option></select>
<select id="f-d" aria-label="Difficulty"><option value="">All difficulty</option><option>Easy</option><option>Medium</option><option>Hard</option></select>
<select id="f-s" aria-label="Status"><option value="">All</option><option value="todo">Not solved</option><option value="done">Solved</option></select>
<label><input id="f-paid" type="checkbox" checked> include premium ({len(qs) - free})</label>
<button class="btn" id="f-reset">Reset</button><span class="cnt" id="cnt" aria-live="polite"></span></div>
<div class="az-scroll"><table id="qb"><thead><tr><th></th><th class="s num" data-k="n">#</th><th class="s" data-k="title">Question</th><th class="s" data-k="pn">Pattern</th><th>Topic</th><th class="s" data-k="diff">Level</th><th class="s num" data-k="f3">3 months</th><th class="num">30 days</th><th class="num">6 months</th><th class="num">All time</th><th>Tier</th></tr></thead>
<tbody>{"".join(qrows)}</tbody></table></div>
<p class="sub" style="margin-top:14px">Want the spreadsheet version with the same data, formulas and a study plan? Download <a href="data/amazon/amazon-dsa-sheet.xlsx" download>amazon-dsa-sheet.xlsx</a>.</p>
</div></main>
<footer class="site-foot"><span>Amazon sheet: frequencies are candidate-reported tendencies, not official data. Source: <a href="{SOURCE}" target="_blank" rel="noopener">leetcode-companywise-interview-questions</a></span><span><a href="dsa.html">DSA Mastery</a></span></footer>
"""
    desc = "Amazon coding interview sheet: most reported LeetCode questions grouped by pattern, with frequency, difficulty, how to spot each pattern and what to ask about input and output."
    head = sitepages.head("Amazon interview sheet | DSA Mastery", desc, SITE_URL + "amazon.html", "Amazon interview sheet")
    head = head.replace("</style></head>", CSS_EXTRA + "</style></head>")
    return (head + f'\n<body class="has-rail">\n<a class="skip" href="#content">Skip to content</a>\n{rail("amazon")}\n'
            + sitepages.topbar("AMZ", "Amazon sheet", "amazon.html", f'<a class="btn" href="dsa.html">{icon("code")}<span class="t-long">DSA Mastery</span></a>', [("Home", "index.html"), ("Companies", None), ("Amazon", None)])
            + body + sitepages.scripts("[]", "", PAGE_JS) + "\n</body></html>\n")


def build_page():
    qs = build()
    return render(qs), qs
