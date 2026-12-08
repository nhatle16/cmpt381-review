#!/usr/bin/env python3
"""Build the CMPT 381 final-review kit from one content source.

Reads content_*.py and writes:
  - 4 offline HTML pages into final-review/
  - 5 Markdown notes (+ SVG attachments) into ~/Documents/Obsidian Vault/CMPT 381/
Run:  python3 build/build.py
"""
import html
import json
import re
import sys
import textwrap
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from content_guide import UNITS, TOPICS, CARDS  # noqa: E402
from content_flash import FLASH  # noqa: E402
from content_practice import PRACTICE  # noqa: E402
from content_mock import MOCKS  # noqa: E402
from diagrams import DIAGRAMS  # noqa: E402

OUT = HERE.parent
VAULT = Path.home() / "Documents" / "Obsidian Vault" / "CMPT 381"
TPL = HERE / "templates"
UPDATED = "2026-12-08"
PRI = {"must": ("🔴", "Must-know"), "high": ("🟠", "High"), "med": ("🟡", "Medium"), "rev": ("⚪", "Review")}
CALLOUT = {"must": "danger", "high": "warning", "med": "note", "rev": "quote"}
TYPES = {"short": "Short answer", "code": "Code", "diagram": "Diagram", "apply": "Apply your knowledge"}
TOPIC = {t["id"]: t for t in TOPICS}
POST = {"l23", "l24", "l25", "l26", "l27"}
NAV = [("study-guide.html", "Study guide"), ("flashcards.html", "Flashcards"),
       ("practice-questions.html", "Practice questions"), ("mock-exam.html", "Mock exam")]


# ---------- tiny markdown → HTML (the subset the content uses) ----------
LIST_RE = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
PART_RE = re.compile(r"^\(?[a-h]\)\s")


def inline(s):
    codes = []  # stash code spans so bold/italic can wrap them (e.g. **`Node`**)

    def stash(m):
        codes.append("<code>" + html.escape(m.group(1)) + "</code>")
        return f"\x00{len(codes) - 1}\x00"

    s = html.escape(re.sub(r"`([^`]+)`", stash, s), quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?![\s*])(.+?)(?<![\s*])\*(?![\w*])", r"<em>\1</em>", s)
    return re.sub("\x00(\\d+)\x00", lambda m: codes[int(m.group(1))], s)


def _list(items):
    out, stack = [], []
    for ind, ordered, text in items:
        tag = "ol" if ordered else "ul"
        if not stack or ind > stack[-1][0]:
            out.append(f"<{tag}>")
            stack.append((ind, tag))
        else:
            while len(stack) > 1 and ind < stack[-1][0]:
                out.append(f"</li></{stack.pop()[1]}>")
            out.append("</li>")
        out.append("<li>" + inline(text))
    while stack:
        out.append(f"</li></{stack.pop()[1]}>")
    return "".join(out)


def md_html(md):
    lines = textwrap.dedent(md).strip("\n").split("\n")
    out, i = [], 0
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            i += 1
        elif ln.lstrip().startswith("```"):
            lang, buf, i = ln.strip()[3:], [], i + 1
            while i < len(lines) and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i])
                i += 1
            out.append(f'<pre><code class="lang-{lang or "text"}">{html.escape(textwrap.dedent(chr(10).join(buf)))}</code></pre>')
            i += 1
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            head, body = rows[0], [r for r in rows[1:] if not all(set(c) <= set("-: ") for c in r)]
            out.append('<div class="tbl"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in body) + "</tbody></table></div>")
        elif ln.startswith("#"):
            lvl = len(ln) - len(ln.lstrip("#"))
            out.append(f"<h{min(lvl + 3, 6)}>{inline(ln.lstrip('#').strip())}</h{min(lvl + 3, 6)}>")
            i += 1
        elif LIST_RE.match(ln):
            items = []
            while i < len(lines) and lines[i].strip():
                m = LIST_RE.match(lines[i])
                if m:
                    items.append((len(m.group(1)), m.group(2)[0].isdigit(), m.group(3)))
                else:  # continuation line of the previous item
                    ind, o, t = items[-1]
                    items[-1] = (ind, o, t + " " + lines[i].strip())
                i += 1
            out.append(_list(items))
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not LIST_RE.match(lines[i]) and not lines[i].startswith(("|", "#")) \
                    and not lines[i].lstrip().startswith("```"):
                buf.append(lines[i].strip())
                i += 1
            # keep "a) …" / "(b) …" question parts on their own lines
            html_buf = inline(buf[0])
            for ln2 in buf[1:]:
                html_buf += ("<br>" if PART_RE.match(ln2) else " ") + inline(ln2)
            out.append("<p>" + html_buf + "</p>")
    return "".join(out)


def plain(s):
    """Strip inline markdown for Quizlet import."""
    return re.sub(r"\*\*|`|(?<![\w*])\*(?![\s*])|(?<![\s*])\*(?![\w*])", "", s).replace("\t", " ").strip()


def dd(s):
    return textwrap.dedent(s or "").strip("\n")


# ---------- shared data ----------
def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60]


def flash_cards():
    cards = []
    for tid, block in FLASH.items():
        for n, line in enumerate(l for l in dd(block).split("\n") if l.strip()):
            front, sep, back = line.partition("::")
            assert sep, f"flashcard without '::' in {tid}: {line!r}"
            cards.append(dict(id=f"{tid}-{n}", t=tid, f=front.strip(), b=back.strip()))
    return cards


def weight(m, f):
    """Midterm weight (%) under the course rule. Mirrors midtermWeight() in common.js."""
    target = m + (100 - m) / 2
    if f >= target:
        return 0.0
    if f <= m:
        return 20.0
    return 20 * (target - f) / (target - m)


def check():
    units = {u[0] for u in UNITS}
    for t in TOPICS:
        assert t["unit"] in units and t["pri"] in PRI and t["why"], t["id"]
    for c in CARDS:
        assert c["t"] in TOPIC and dd(c["body"]), c["title"]
        assert c.get("svg") in (None, *DIAGRAMS), c["title"]
    ids = [c["t"] + slug(c["title"]) for c in CARDS]
    assert len(ids) == len(set(ids)), "duplicate card titles"
    assert all(t in TOPIC for t in FLASH)
    assert all(c["f"] and c["b"] for c in flash_cards())
    for q in PRACTICE:
        assert q["t"] in TOPIC and q["type"] in TYPES and dd(q["q"]) and dd(q["a"]), q["q"][:40]
    for v in MOCKS:
        assert len(v["mcq"]) == 15, v["name"]
        for m in v["mcq"]:
            assert m["t"] in TOPIC and len(m["opts"]) == 4 and 0 <= m["ans"] < 4 and m["why"], m["q"][:40]
        for s in TYPES:
            assert any(w["type"] == s for w in v["written"]), (v["name"], s)
        for w in v["written"]:
            assert w["t"] in TOPIC and w["type"] in TYPES and w["marks"] > 0 and dd(w["a"]), w["q"][:40]
    assert md_html("- a\n  - b\n- c") == "<ul><li>a<ul><li>b</li></ul></li><li>c</li></ul>"
    assert md_html("**x** and `a*b*c`") == "<p><strong>x</strong> and <code>a*b*c</code></p>"
    assert inline("**`Node` is** <b>") == "<strong><code>Node</code> is</strong> &lt;b&gt;"
    assert (weight(50, 50), weight(50, 75), weight(50, 62.5), weight(50, 40), weight(70, 90)) == (20, 0, 10, 20, 0)


# ---------- HTML ----------
def badge(pri):
    e, n = PRI[pri]
    return f'<span class="badge {pri}">{e} {n}</span>'


def page(fname, title, body, js, data=None):
    nav = "".join(f'<a href="{f}"{" aria-current=page" if f == fname else ""}>{n}</a>' for f, n in NAV)
    data_tag = ""
    if data is not None:
        data_tag = '<script id="data" type="application/json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"
    doc = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · CMPT 381 final review</title>
<style>{(TPL / "style.css").read_text()}</style></head>
<body><header class="top"><div class="wrap"><span class="brand">CMPT 381 · Final review</span><nav>{nav}</nav></div></header>
<main class="wrap">{body}</main>{data_tag}
<script>{(TPL / "common.js").read_text()}</script><script>{(TPL / js).read_text()}</script></body></html>"""
    (OUT / fname).write_text(doc)


CALC = """<details class="calc panel"><summary>🧮 Midterm-weight calculator</summary>
<p class="muted">Rule: target = midterm + (100 − midterm) / 2. Final ≤ midterm → midterm weight stays 20%. Final ≥ target → 0%. In between → reduced proportionally.</p>
<div class="calc-row"><label>Midterm % <input type="number" min="0" max="100" step="0.5" data-calc="m" value="70"></label>
<label>Final % <input type="number" min="0" max="100" step="0.5" data-calc="f" value="80"></label>
<output data-calc="out"></output></div></details>"""


def study_guide_html():
    by_topic = {}
    for c in CARDS:
        by_topic.setdefault(c["t"], []).append(c)
    must = [t for t in TOPICS if t["pri"] == "must"]
    head = f"""<section class="hero"><h1>Study guide</h1>
<p>{len(CARDS)} concept cards from all 26 lectures. Click a card to expand it. Priorities favour lectures 23–27 (after the midterm) and the earlier topics they build on.</p>
<p class="legend">{''.join(badge(p) for p in PRI)}</p>
<div class="panel start"><strong>Start here (must-know):</strong> {' · '.join(f'<a href="#{t["id"]}">{t["lec"]} {html.escape(t["title"])}</a>' for t in must)}</div>
{CALC}</section>
<div class="toolbar"><input type="search" id="q" placeholder="Search cards… (e.g. memento, consume, severity)" aria-label="Search cards">
<div class="chips" role="group" aria-label="Filter by priority">{''.join(f'<button class="chip {p} on" data-pri="{p}" aria-pressed="true">{PRI[p][0]} {PRI[p][1]}</button>' for p in PRI)}</div>
<button id="expand">Expand all</button><button id="collapse">Collapse all</button>
<label class="tog"><input type="checkbox" id="hideDone"> Hide reviewed</label><span id="progress" class="muted"></span></div>
<details class="toc panel"><summary>Jump to a lecture</summary><div class="toc-grid">""" + "".join(
        f'<a href="#{t["id"]}">{PRI[t["pri"]][0]} {t["lec"]} {html.escape(t["title"])}</a>' for t in TOPICS) + "</div></details>"
    parts = [head]
    for uid, uname in UNITS:
        parts.append(f'<section class="unit" id="{uid}"><h2>{html.escape(uname)}</h2>')
        for t in [t for t in TOPICS if t["unit"] == uid]:
            parts.append(f'<div class="topic" id="{t["id"]}" data-pri="{t["pri"]}"><h3><span class="lec">{t["lec"]}</span> {html.escape(t["title"])} {badge(t["pri"])}</h3>'
                         f'<p class="why">Why this priority: {html.escape(t["why"])}</p>')
            for c in by_topic.get(t["id"], []):
                cid = t["id"] + "-" + slug(c["title"])
                extra = ""
                if c.get("svg"):
                    extra += f'<figure class="diagram">{DIAGRAMS[c["svg"]]}</figure>'
                if c.get("exam"):
                    extra += f'<div class="exam"><h4>How it gets asked</h4>{md_html(c["exam"])}</div>'
                if c.get("traps"):
                    extra += f'<div class="traps"><h4>Traps</h4>{md_html(c["traps"])}</div>'
                verify = '<p class="verify">⚠️ Part of this card is reconstructed, not copied from the slides. Check it against your lab or assignment code.</p>' if c.get("verify") else ""
                parts.append(f'<details class="card" id="{cid}" data-pri="{t["pri"]}"><summary><span class="ctitle">{inline(c["title"])}</span>'
                             f'<span class="tick" aria-hidden="true">✓</span></summary><div class="cbody">{md_html(c["body"])}{extra}{verify}'
                             f'<label class="done"><input type="checkbox" data-id="{cid}"> Reviewed</label></div></details>')
            parts.append("</div>")
        parts.append("</section>")
    page("study-guide.html", "Study guide", "".join(parts), "guide.js")


def flashcards_html():
    data = [dict(id=c["id"], t=c["t"], lec=TOPIC[c["t"]]["lec"], topic=TOPIC[c["t"]]["title"], pri=TOPIC[c["t"]]["pri"],
                 f=inline(c["f"]), b=inline(c["b"])) for c in flash_cards()]
    opts = "".join(f'<option value="{t["id"]}">{PRI[t["pri"]][0]} {t["lec"]} {html.escape(t["title"])}</option>' for t in TOPICS if t["id"] in FLASH)
    body = f"""<section class="hero"><h1>Flashcards</h1><p>{len(data)} cards. Space or click flips · ← → move · 1 = again · 2 = got it.</p></section>
<div class="toolbar"><select id="deck" aria-label="Deck"><option value="all">All topics</option><option value="post">After the midterm (L23–27)</option>
<option value="must">🔴 Must-know only</option><option value="mustHigh">🔴 + 🟠 Must-know and high</option>{opts}</select>
<label class="tog"><input type="checkbox" id="missedOnly"> Only cards not yet "got it"</label>
<button id="shuffle">Shuffle</button><button id="reset">Reset progress</button><span id="stats" class="muted"></span></div>
<div class="fc-stage"><button class="flash" id="card" aria-live="polite"><span class="fc-meta" id="meta"></span><span class="fc-text" id="face"></span><span class="fc-hint" id="hint">click to flip</span></button>
<div class="fc-controls"><button id="prev" aria-label="Previous">←</button><button id="again" class="again">Again (1)</button>
<button id="flip">Flip (space)</button><button id="got" class="got">Got it (2)</button><button id="next" aria-label="Next">→</button></div>
<div class="bar"><div id="barfill"></div></div></div>"""
    page("flashcards.html", "Flashcards", body, "flash.js", data)


def written_html(q, n, extra_attr="", marks=None):
    t = TOPIC[q["t"]]
    mk = f'<span class="marks">{marks} marks</span>' if marks else ""
    return (f'<article class="q" id="{q.get("id", "")}" data-type="{q["type"]}" data-pri="{t["pri"]}"{extra_attr}>'
            f'<header><span class="qn">Q{n}</span><span class="type {q["type"]}">{TYPES[q["type"]]}</span>'
            f'<span class="lec">{t["lec"]}</span>{badge(t["pri"])}{mk}</header>{md_html(q["q"])}'
            f'<details class="answer"><summary>Show model answer</summary>{md_html(q["a"])}</details>')


def practice_html():
    parts = [f"""<section class="hero"><h1>Practice written questions</h1>
<p>{len(PRACTICE)} questions in the final's written formats. {sum(q['t'] in POST for q in PRACTICE)} are on lectures 23–27. Write your answer on paper first, then open the model answer and mark yourself against its points.</p></section>
<div class="toolbar"><div class="chips" role="group" aria-label="Filter by type">{''.join(f'<button class="chip on" data-type="{k}" aria-pressed="true">{v}</button>' for k, v in TYPES.items())}</div>
<label class="tog"><input type="checkbox" id="postOnly"> Lectures 23–27 only</label>
<label class="tog"><input type="checkbox" id="hideDone"> Hide done</label><span id="progress" class="muted"></span></div>"""]
    n = 0
    for k, v in TYPES.items():
        parts.append(f'<section class="qtype" data-type="{k}"><h2>{v}</h2>')
        for q in [q for q in PRACTICE if q["type"] == k]:
            n += 1
            q = dict(q, id=f"p{n}")
            parts.append(written_html(q, n, f' data-post="{int(q["t"] in POST)}"') +
                         f'<label class="done"><input type="checkbox" data-id="p{n}"> Done</label></article>')
        parts.append("</section>")
    page("practice-questions.html", "Practice questions", "".join(parts), "practice.js")


SECTIONS = [("short", "Part 2 · Short answer"), ("code", "Part 3 · Code"), ("diagram", "Part 4 · Diagramming"), ("apply", "Part 5 · Apply your knowledge")]


def mock_html():
    tabs = "".join(f'<button class="tab" data-v="{v["name"]}">Variant {v["name"]}</button>' for v in MOCKS)
    items = [i for v in MOCKS for i in v["mcq"] + v["written"]]
    post_pct = round(100 * sum(i["t"] in POST for i in items) / len(items))
    parts = [f"""<section class="hero"><h1>Mock final exam</h1>
<p>{len(MOCKS)} variants with the same blueprint: 15 multiple choice, 4 short answer, 2 code, 2 diagramming, 2 apply-your-knowledge. {post_pct}% of items cover lectures 23–27. Do one closed-book, timed, on paper.</p></section>
<div class="toolbar"><div class="tabs" role="tablist">{tabs}</div>
<span class="timer"><input type="number" id="mins" value="120" min="10" max="240" aria-label="Minutes"> min <button id="tstart">Start timer</button><button id="treset">Reset</button><output id="clock">2:00:00</output></span></div>"""]
    for v in MOCKS:
        total = 15 + sum(w["marks"] for w in v["written"])
        parts.append(f'<section class="variant" data-v="{v["name"]}" data-total="{total}" hidden><h2>Variant {v["name"]} <span class="muted">· {total} marks</span></h2>'
                     f'<h3>Part 1 · Multiple choice <span class="muted">(15 × 1 mark)</span></h3><ol class="mcq">')
        for i, m in enumerate(v["mcq"]):
            name = f'{v["name"]}-m{i}'
            opts = "".join(f'<label><input type="radio" name="{name}" value="{j}"> <b>{"ABCD"[j]}.</b> {inline(o)}</label>' for j, o in enumerate(m["opts"]))
            parts.append(f'<li data-ans="{m["ans"]}"><div class="stem">{md_html(m["q"])}</div><div class="opts">{opts}</div>'
                         f'<p class="why" hidden><b>Answer {"ABCD"[m["ans"]]}.</b> {inline(m["why"])} <span class="lec">{TOPIC[m["t"]]["lec"]}</span></p></li>')
        parts.append('</ol><p><button class="grade">Mark multiple choice</button> <output class="mcqscore"></output></p>')
        n = 15
        for k, title in SECTIONS:
            parts.append(f"<h3>{title}</h3>")
            for w in [w for w in v["written"] if w["type"] == k]:
                n += 1
                parts.append(written_html(w, n, marks=w["marks"]) +
                             f'<label class="self">Your mark <input type="number" class="selfmark" min="0" max="{w["marks"]}" step="0.5"> / {w["marks"]}</label></article>')
        parts.append(f'<div class="panel score"><strong>Total:</strong> <output class="total">—</output> '
                     f'<button class="tocalc">Use this % as my final in the calculator</button></div></section>')
    parts.append(CALC)
    page("mock-exam.html", "Mock exam", "".join(parts), "mock.js")


# ---------- Markdown for Obsidian ----------
def quote(s, depth=1):
    pre = "> " * depth
    return "\n".join(pre + l if l.strip() else pre.rstrip() for l in s.split("\n"))


def callout(kind, title, body, fold="-", depth=1):
    return quote(f"[!{kind}]{fold} {title}\n{body}", depth)


def front(type_, tags, **extra):
    ex = "".join(f"{k}: {v}\n" for k, v in extra.items())
    return f"---\ncourse: CMPT 381\ntype: {type_}\nupdated: {UPDATED}\n{ex}tags: [cmpt381, final, {tags}]\n---\n\n"


def heading(t):
    return f'{t["lec"]} {t["title"]}'


def study_guide_md(svg_names):
    out = [front("study-guide", "study-guide", cards=len(CARDS)), "# Final Study Guide\n",
           f"{len(CARDS)} concept cards from all 26 lectures. Open a card to read it. Hub: [[CMPT 381 Home]] · drill: [[Flashcards]] · [[Final Practice Questions]] · [[Mock Exams]].\n",
           "> [!info] Priority legend\n> " + " · ".join(f"{e} **{n}**" for e, n in PRI.values()) +
           "\n> Lectures 23–27 came after the midterm (which covered 02–22), so they carry the most weight.\n",
           "## Jump to\n" + "\n".join(f"- {PRI[t['pri']][0]} [[#{heading(t)}]]" for t in TOPICS) + "\n"]
    for uid, uname in UNITS:
        out.append(f"## {uname}\n")
        for t in [t for t in TOPICS if t["unit"] == uid]:
            out.append(f"### {heading(t)}\n\n{PRI[t['pri']][0]} **{PRI[t['pri']][1]}** · {t['why']}\n")
            for c in [c for c in CARDS if c["t"] == t["id"]]:
                body = dd(c["body"])
                if c.get("svg"):
                    body += f"\n\n![[{svg_names[c['svg']]}]]"
                if c.get("exam"):
                    body += "\n\n**How it gets asked**\n" + dd(c["exam"])
                if c.get("traps"):
                    body += "\n\n**Traps**\n" + dd(c["traps"])
                if c.get("verify"):
                    body += "\n\n*⚠️ Partly reconstructed, not copied from the slides. Check it against your lab or assignment code.*"
                out.append(callout(CALLOUT[t["pri"]], f"{PRI[t['pri']][0]} {c['title']}", body) + "\n")
    (VAULT / "Final Study Guide.md").write_text("\n".join(out))


def flashcards_md():
    cards = flash_cards()
    out = [front("flashcards", "flashcards", cards=len(cards)), "# Flashcards\n",
           f"{len(cards)} cards in {len(FLASH)} topic sets. Notes: [[Final Study Guide]] · hub: [[CMPT 381 Home]]. "
           "The HTML version has flip, shuffle and got-it/again piles.\n",
           "> [!tip] Import one set into Quizlet\n> 1. Hover a code block below and click its **copy** button.\n"
           "> 2. Quizlet → **Create** → **Flashcard set** → **Import**.\n"
           "> 3. Paste. Set **Between term and definition: Tab** and **Between cards: New line**.\n"
           "> 4. Title it with the set name, e.g. `CMPT 381 · L25 Undo and redo`, then **Import** → **Create**.\n"]
    for t in TOPICS:
        cs = [c for c in cards if c["t"] == t["id"]]
        if cs:
            out.append(f"## {PRI[t['pri']][0]} {heading(t)} ({len(cs)})\n\n```\n" +
                       "\n".join(f"{plain(c['f'])}\t{plain(c['b'])}" for c in cs) + "\n```\n")
    (VAULT / "Flashcards.md").write_text("\n".join(out))


def written_md(q, n, marks=None):
    t = TOPIC[q["t"]]
    mk = f" · {marks} marks" if marks else ""
    return (callout("question", f"Q{n} · {TYPES[q['type']]} · {t['lec']} {PRI[t['pri']][0]}{mk}", dd(q["q"]) + "\n\n" +
                    callout("success", "Model answer", dd(q["a"])), fold="") + "\n")


def practice_md():
    out = [front("practice", "practice", questions=len(PRACTICE)), "# Final Practice Questions\n",
           f"{len(PRACTICE)} written questions, {sum(q['t'] in POST for q in PRACTICE)} on lectures 23–27. Answer on paper first, then open the model answer. "
           "Hub: [[CMPT 381 Home]] · timed practice: [[Mock Exams]].\n",
           "## Jump to\n" + "\n".join(f"- [[#{v}]]" for v in TYPES.values()) + "\n"]
    n = 0
    for k, v in TYPES.items():
        out.append(f"## {v}\n")
        for q in [q for q in PRACTICE if q["type"] == k]:
            n += 1
            out.append(written_md(q, n))
    (VAULT / "Final Practice Questions.md").write_text("\n".join(out))


def mock_md():
    out = [front("mock-exam", "mock-exam", variants=len(MOCKS)), "# Mock Exams\n",
           f"{len(MOCKS)} variants with the same blueprint as the final: multiple choice, short answer, code, diagramming, and apply-your-knowledge. "
           "Do one closed-book in 2 hours on paper, then mark it with the folded answers. The HTML version auto-marks the multiple choice and has a timer. "
           "Hub: [[CMPT 381 Home]].\n",
           "> [!todo] Tracker\n" + "\n".join(f"> - [ ] Variant {v['name']} done · score: ___ / {15 + sum(w['marks'] for w in v['written'])}" for v in MOCKS) + "\n"]
    for v in MOCKS:
        out.append(f"## Variant {v['name']}\n\n### Part 1 · Multiple choice (15 × 1 mark)\n")
        for i, m in enumerate(v["mcq"], 1):
            opts = "\n".join(f"- **{'ABCD'[j]}.** {o}" for j, o in enumerate(m["opts"]))
            out.append(f"**{i}.** {dd(m['q'])}\n\n{opts}\n\n" +
                       callout("success", "Answer", f"**{'ABCD'[m['ans']]}.** {m['why']} ({TOPIC[m['t']]['lec']})") + "\n")
        n = 15
        for k, title in SECTIONS:
            out.append(f"### {title}\n")
            for w in [w for w in v["written"] if w["type"] == k]:
                n += 1
                out.append(written_md(w, n, w["marks"]))
    (VAULT / "Mock Exams.md").write_text("\n".join(out))


def home_md():
    rows = "\n".join(f"| {PRI[t['pri']][0]} {PRI[t['pri']][1]} | {t['lec']} {t['title']} | {t['why']} |"
                     for p in PRI for t in TOPICS if t["pri"] == p)
    ex = "\n".join(f"| {m} | {m + (100 - m) / 2:g} | {f} | {weight(m, f):.1f}% |" for m, f in [(50, 50), (50, 62.5), (50, 75), (70, 80), (80, 95)])
    html_dir = OUT.as_posix()
    body = f"""{front("home", "home")}# CMPT 381 · Final Hub

> [!important] Final exam format
> Same as the midterm: **multiple choice, code, short answer, diagramming, apply-your-knowledge**.
> Covers the whole course, with **more focus on lectures 23–27** (the midterm covered 02–22).
> Expect scenarios that differ from the class examples. Questions come from lectures, notes, assignments, labs and readings.

## Start here
> [!abstract] 📚 [[Final Study Guide|Study guide]]
> {len(CARDS)} foldable concept cards with priority labels, diagrams, "how it gets asked" and traps.

> [!example] 🃏 [[Flashcards]]
> {len(flash_cards())} cards, Quizlet-importable.

> [!question] ✍️ [[Final Practice Questions|Practice questions]]
> {len(PRACTICE)} written questions by type, with model answers.

> [!todo] ⏱️ [[Mock Exams]]
> {len(MOCKS)} full mock variants with answers.

> [!tip] Interactive HTML versions (open in a browser)
> [Study guide](file://{html_dir}/study-guide.html) · [Flashcards](file://{html_dir}/flashcards.html) · [Practice](file://{html_dir}/practice-questions.html) · [Mock exam](file://{html_dir}/mock-exam.html)
> Folder: `{html_dir}`. To change content, edit `build/content_*.py` and run `python3 build/build.py`.

## Suggested order
1. Read every 🔴 card in the [[Final Study Guide]] (L23–L26), then 🟠 L27 and the 🟠 cumulative topics.
2. Drill the 🔴 + 🟠 flashcard decks until the "again" pile is empty.
3. Do the code and diagram [[Final Practice Questions]] on paper. Those formats lose the most marks.
4. Sit Mock Variant A timed. Review every miss in the study guide. Then do B and C.

## Priorities
| Label | Topic | Why |
|---|---|---|
{rows}

## Midterm-weight rule
Target = midterm + (100 − midterm) / 2. A final at or below your midterm keeps the midterm at 20%. A final at or above the target drops it to 0%. In between, it falls proportionally.

| Midterm | Target | Final | Midterm weight |
|---|---|---|---|
{ex}
"""
    (VAULT / "CMPT 381 Home.md").write_text(body)


def main():
    check()
    study_guide_html()
    flashcards_html()
    practice_html()
    mock_html()
    (VAULT / "attachments").mkdir(parents=True, exist_ok=True)
    svg_names = {}
    for k, s in DIAGRAMS.items():
        svg_names[k] = f"cmpt381-{k}.svg"
        (VAULT / "attachments" / svg_names[k]).write_text(s)
    study_guide_md(svg_names)
    flashcards_md()
    practice_md()
    mock_md()
    home_md()
    fc = flash_cards()
    print(f"cards {len(CARDS)} · flashcards {len(fc)} ({sum(c['t'] in POST for c in fc)} post-midterm) · "
          f"practice {len(PRACTICE)} ({sum(q['t'] in POST for q in PRACTICE)} post-midterm) · "
          f"mocks {len(MOCKS)} × ({', '.join(str(15 + len(v['written'])) for v in MOCKS)} items)")
    for v in MOCKS:
        items = v["mcq"] + v["written"]
        print(f"  variant {v['name']}: {sum(i['t'] in POST for i in items)}/{len(items)} items post-midterm")


if __name__ == "__main__":
    main()
