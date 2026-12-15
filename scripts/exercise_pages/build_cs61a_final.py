"""Build the CS 61A Fall 2026 final-review exercise page and its downloads.

python -B scripts/exercise_pages/build_cs61a_final.py

Writes, under semesters/2026-fall/cs61a/handouts/final-review/:
  exercises.html            the page
  exercises/                starter files (Python, SQL, Gleam project)
  solutions/                reference answers
  exercises.zip             the exercises/ folder
"""
import html
import json
import os
import re
import shutil
import sys
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "semesters", "2026-fall", "cs61a", "handouts", "final-review")
sys.path.insert(0, HERE)

import check_cs61a_final as C  # noqa: E402
import cs61a_final_problems as P  # noqa: E402
import cs61a_final_text as T  # noqa: E402

ASSET_VERSION = "20261215h"
STORAGE_PREFIX = "cs61a_fa26_final_v3_"


def esc(s):
    return html.escape(s, quote=True)


def fill(template, parts):
    return C.fill(template, parts)


def starter(template):
    """Starter text: each blank is an empty line (or nothing, inside a line)."""
    return re.sub(r"\{\{\d+\}\}", "", template)


def source_link(p):
    return f'<a href="{esc(p["src"]["url"])}" target="_blank" rel="noopener">{esc(p["src"]["label"])}</a>'


def heading(p):
    """Course-style heading: 'Q3: Largest Factor', then the source (e.g. 'Homework 1')."""
    label = p["src"]["label"]
    q = label.rsplit("Q", 1)[-1] if ", Q" in label else ""
    where = label.split(", Q")[0]
    name = f"Q{q}: {esc(p['title'])}" if q else esc(p["title"])
    link = f'<a href="{esc(p["src"]["url"])}" target="_blank" rel="noopener">{esc(where)}</a>'
    return f'{name} <span class="src">{link}</span>'


def description(p):
    """The problem's description and hint, in the format of the course's questions."""
    t = T.TEXT.get(p["key"])
    if t is None:
        return [f'  <p>{p["prompt"]}</p>']
    out = ["  " + t["body"].replace("\n", "\n  ")]
    if t.get("hint"):
        out.append(f'  <details class="hint"><summary>Hint</summary>{t["hint"]}</details>')
    return out


def plain_comment(p, mark):
    """The description as comment lines for the download files."""
    import textwrap
    t = T.TEXT.get(p["key"])
    if t is None:
        return ""
    text = t["body"] + ("<p>Hint: " + t["hint"] + "</p>" if t.get("hint") else "")
    text = re.sub(r"</?(p|ul|ol)>", "\n", text)
    text = re.sub(r"<li>", "\n- ", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    lines = []
    for para in [x.strip() for x in text.split("\n") if x.strip()]:
        lines += textwrap.wrap(para, 76, subsequent_indent="  " if para.startswith("- ") else "") or [""]
    return "\n".join(f"{mark} {l}" for l in lines) + "\n"


def code_box(text, lang):
    return f'<pre><code class="language-{lang}">{esc(text)}</code></pre>'


def editor_block(p, lang, runnable):
    key = p["key"]
    hl = {"python": "python", "sql": "sql", "gleam": "gleam"}[lang]
    lang_label = {"python": "Python", "sql": "SQL", "gleam": "Gleam"}[lang]
    out = [f'<article class="exercise-block" id="{key}">',
           f'  <h3><span>{heading(p).split(" <span")[0]}</span><span class="src">{heading(p).split("<span class=\"src\">", 1)[1]}</h3>']
    out += description(p)
    if lang == "sql":
        out.append('  <details class="tables"><summary>Tables</summary>')
        out.append("  " + code_box(p["tables"], "sql"))
        out.append("  </details>")
    out.append('  <div class="code-cell">')
    out.append('    <div class="cell-toolbar">')
    out.append('      <div class="cell-meta">')
    out.append(f'        <span class="cell-lang">{lang_label}</span>')
    out.append(f'        <span class="exercise-status" id="status-{key}"></span>')
    out.append('      </div>')
    out.append('      <div class="cell-actions">')
    out.append(f'        <button class="btn-ghost btn-reset" data-target="{key}">Reset</button>')
    out.append(f'        <button class="btn-ghost btn-load" data-target="{key}" title="Load solution into editor">Solution</button>')
    if runnable:
        out.append(f'        <button class="btn-run" data-target="{key}" disabled title="Run (Ctrl+Enter)">Run &amp; check</button>')
    out.append('      </div>')
    out.append('    </div>')
    out.append(f'    <textarea class="code-editor" id="code-{key}" spellcheck="false"></textarea>')
    if runnable:
        out.append(f'    <div class="test-output" id="output-{key}" hidden></div>')
    out.append('  </div>')
    out.append("  <details><summary>Solution</summary>")
    out.append("  " + code_box(fill(p["template"], p["parts"]), hl))
    out.append("  </details>")
    out.append("</article>")
    return "\n".join(out)


def practice_block(q, answers):
    hdr = heading(q)
    left, right = hdr.split(' <span class="src">', 1)
    out = [f'<article class="exercise-block" id="{q["key"]}">',
           f'  <h3><span>{left}</span><span class="src">{right}</h3>',
           f'  <p>{q["intro"]}</p>']
    if q["setup"]:
        out.append("  " + code_box(q["setup"], "python"))
    out.append('  <ol class="parts" type="a">')
    for expr, ans in zip(q["parts"], answers):
        out.append(f'    <li><code>{esc(expr)}</code>'
                   f'<details><summary>Answer</summary><pre class="plain">{esc(ans)}</pre></details></li>')
    out.append("  </ol>")
    out.append("</article>")
    return "\n".join(out)


def exercise_data():
    data = {}
    for p in P.PYTHON:
        data[p["key"]] = {"lang": "python", "template": p["template"], "parts": p["parts"],
                          "extra": p.get("extra", ""), "title": p["title"]}
    for p in P.SQL:
        data[p["key"]] = {"lang": "sql", "template": p["template"], "parts": p["parts"], "title": p["title"],
                          "setup": p["tables"] + "\n" + p.get("setup_extra", ""), "result": p["result"],
                          "columns": p["columns"], "order": p["order"], "rows": p["rows"]}
    for p in P.GLEAM:
        data[p["key"]] = {"lang": "gleam", "template": p["template"], "parts": p["parts"], "title": p["title"]}
    return data


LINK_TREE = '''@dataclass
class Link:
    first: object
    rest: object = ()          # another Link, or () for the end

    def __str__(self):         # print(Link(1, Link(2))) displays (1 2)
        ...

@dataclass
class Tree:
    label: object
    branches: list = field(default_factory=list)

    def is_leaf(self):
        return not self.branches

    def __str__(self):         # one label per line, two spaces per level
        ...'''


def problem_table(items):
    rows = []
    for p in items:
        label = p["src"]["label"]
        q = label.rsplit("Q", 1)[-1] if ", Q" in label else ""
        where = label.split(", Q")[0]
        name = f"Q{q}: {esc(p['title'])}" if q else esc(p["title"])
        rows.append(
            f'      <tr><td><a href="#{p["key"]}">{name}</a></td>'
            f'<td><a href="{esc(p["src"]["url"])}" target="_blank" rel="noopener">{esc(where)}</a></td></tr>'
        )
    return (
        '<details class="group"><summary>Problem list (' + str(len(items)) + ')</summary>\n'
        '<div class="tablewrap">\n'
        '  <table class="problem-index">\n'
        '    <thead><tr><th>Problem</th><th>Source</th></tr></thead>\n'
        '    <tbody>\n' + "\n".join(rows) + '\n    </tbody>\n'
        '  </table>\n'
        '</div>\n'
        '</details>'
    )


def page(answers):
    harness = open(os.path.join(HERE, "cs61a_harness.py"), encoding="utf-8").read()
    engine = open(os.path.join(HERE, "exercise_page.js"), encoding="utf-8").read()
    py_tbl = problem_table(P.PYTHON)
    sql_tbl = problem_table(P.SQL)
    gl_tbl = problem_table(P.GLEAM)
    pr_tbl = problem_table(P.PRACTICE)
    py = "\n\n".join(editor_block(p, "python", True) for p in P.PYTHON)
    sql = "\n\n".join(editor_block(p, "sql", True) for p in P.SQL)
    gl = "\n\n".join(editor_block(p, "gleam", False) for p in P.GLEAM)
    pr = "\n\n".join(practice_block(q, answers[q["key"]]) for q in P.PRACTICE)
    live = len(P.PYTHON) + len(P.SQL)
    config = {
        "storagePrefix": STORAGE_PREFIX,
        "exercises": exercise_data(),
        "harness": harness,
        "gleamTypes": sorted(set(re.findall(r"\b([A-Z][A-Za-z0-9]*)\b",
                                            " ".join(p["template"] for p in P.GLEAM)))),
    }
    cfg = json.dumps(config, ensure_ascii=False).replace("</", "<\\/")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Final review exercises &mdash; COMPSCI 61A</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.css">
<link rel="stylesheet" media="(prefers-color-scheme: light)" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github.min.css">
<link rel="stylesheet" media="(prefers-color-scheme: dark)" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github-dark.min.css">
<link rel="stylesheet" href="../../../../../assets/exercises.css?v={ASSET_VERSION}">
<script src="../../../../../assets/exercise-blanks.js?v={ASSET_VERSION}"></script>
<script src="https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/sql.js/1.12.0/sql-wasm.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/mode/python/python.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/mode/sql/sql.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/edit/matchbrackets.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/edit/closebrackets.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/selection/active-line.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/highlight.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/languages/python.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/languages/sql.min.js"></script>
</head>
<body class="has-sidebar">

<header class="page-header">
  <p class="breadcrumb"><a href="../../../../../index.html">All courses</a> &rsaquo; <a href="../../index.html">COMPSCI 61A</a></p>
  <h1>Final review</h1>
  <p class="page-links"><a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/cs61a/handouts/final-review/handout.pdf" target="_blank" rel="noopener">Handout</a> &middot; <a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/cs61a/handouts/final-review/solutions.pdf" target="_blank" rel="noopener">Solutions</a> &middot; <a href="exercises.zip">exercises.zip</a></p>
</header>

<div class="workbook">
  <aside class="sidebar" aria-label="Topics">
    <nav class="sidebar-nav">
      <a href="#python"><span>Python</span><span class="nav-count">{len(P.PYTHON)}</span></a>
      <a href="#sql"><span>SQL</span><span class="nav-count">{len(P.SQL)}</span></a>
      <a href="#gleam"><span>Gleam</span><span class="nav-count">{len(P.GLEAM)}</span></a>
      <a href="#display"><span>What Python displays</span><span class="nav-count">{len(P.PRACTICE)}</span></a>
    </nav>
    <div class="sidebar-tools">
      <div class="sidebar-score" id="score">0 / {live} passed</div>
      <div class="sidebar-status-row"><span class="status-dot is-loading" id="engine-dot"></span><span id="engine-status">Loading Python &amp; SQLite&hellip;</span></div>
      <div class="sidebar-actions">
        <button class="btn-link" id="btn-run-all" disabled>Run all</button>
        <button class="btn-link" id="btn-reset-topic">Reset topic</button>
        <button class="btn-link" id="btn-show-all">Show all topics</button>
      </div>
    </div>
  </aside>

  <main class="workbook-main">
    <div class="mobile-topic-bar">
      <label for="topic-select">Topic</label>
      <select id="topic-select">
        <option value="python">Python ({len(P.PYTHON)})</option>
        <option value="sql">SQL ({len(P.SQL)})</option>
        <option value="gleam">Gleam ({len(P.GLEAM)})</option>
        <option value="display">What Python displays ({len(P.PRACTICE)})</option>
      </select>
    </div>

<section id="python">
<h2>Python</h2>
{py_tbl}
<details><summary>The <code>Link</code> and <code>Tree</code> classes</summary>
{code_box(LINK_TREE, "python")}
</details>

{py}
</section>

<section id="sql">
<h2>SQL</h2>
{sql_tbl}

{sql}
</section>

<section id="gleam">
<h2>Gleam</h2>
{gl_tbl}

{gl}
</section>

<section id="display">
<h2>What Python displays</h2>
{pr_tbl}

{pr}
</section>

    <nav class="topic-pager" aria-label="Topic navigation"></nav>
  </main>
</div>

<script id="exercise-config" type="application/json">{cfg}</script>
<script>
{engine}
</script>
</body>
</html>
'''


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\r\n") as f:
        f.write(text)


HARNESS_HEADER = '''"""CS 61A Fall 2026 final review: Python exercises.

Run all the examples:   python3 -m doctest final_review.py
"""
from collections.abc import Iterator
from dataclasses import dataclass, field


@dataclass
class Link:
    first: object
    rest: object = ()

    def __class_getitem__(cls, item):
        return cls

    def __str__(self):
        items, s = [], self
        while s != ():
            items.append(str(s.first))
            s = s.rest
        return "(" + " ".join(items) + ")"


@dataclass
class Tree:
    label: object
    branches: list = field(default_factory=list)

    def __class_getitem__(cls, item):
        return cls

    def is_leaf(self):
        return not self.branches

    def __str__(self):
        def lines(t, indent):
            yield "  " * indent + str(t.label)
            for b in t.branches:
                yield from lines(b, indent + 1)
        return "\\n".join(lines(self, 0))


type LinkedList[T] = Link | tuple[()]
'''


def python_file(answers):
    blocks = []
    for p in P.PYTHON:
        if answers:
            body = fill(p["template"], p["parts"])
        else:
            body = re.sub(r"\{\{(\d+)\}\}", lambda m: blank_line(p, m), p["template"])
        blocks.append(f"# {p['title']} ({p['src']['label']}): {p['src']['url']}\n" + plain_comment(p, "#") + body)
    return HARNESS_HEADER + "\n\n" + "\n\n\n".join(blocks) + "\n"


def blank_line(p, m):
    tpl = p["template"]
    start = m.start()
    line_start = tpl.rfind("\n", 0, start) + 1
    if tpl[line_start:start].strip():
        return "..."
    part = p["parts"][int(m.group(1)) - 1]
    indent = re.match(r"[ \t]*", part).group(0)
    return indent + '"*** YOUR CODE HERE ***"'


def sql_file(answers):
    out = ["-- CS 61A Fall 2026 final review: SQL exercises.", "-- Run in sqlite3:  .read final_review.sql", ""]
    for p in P.SQL:
        out.append(f"-- {p['title']} ({p['src']['label']}): {p['src']['url']}")
        out.append(plain_comment(p, "--").rstrip("\n"))
        setup = p["tables"] + ("\n" + p["setup_extra"] if p.get("setup_extra") else "")
        made = re.findall(r"CREATE TABLE (\w+)", setup + p["template"])
        out.append(" ".join(f"DROP TABLE IF EXISTS {t};" for t in dict.fromkeys(made)))
        out.append(setup)
        if answers:
            out.append(fill(p["template"], p["parts"]))
        else:
            out.append(re.sub(r"\{\{\d+\}\}", "  SELECT \"replace this query\"", p["template"]))
        out.append("")
    return "\n".join(out)


def gleam_project(base, answers):
    if os.path.exists(base):
        shutil.rmtree(base)
    write(os.path.join(base, "gleam.toml"), 'name = "final_review"\nversion = "1.0.0"\ntarget = "javascript"\n\n'
          '[dependencies]\ngleam_stdlib = ">= 0.44.0 and < 2.0.0"\n')
    for p in P.GLEAM:
        text = fill(p["template"], p["parts"]) if answers else re.sub(r"\{\{\d+\}\}", "  todo", p["template"])
        head = f"// {p['title']} ({p['src']['label']}): {p['src']['url']}\n" + plain_comment(p, "//")
        write(os.path.join(base, "src", f"{p['key']}.gleam"), head + text + "\n")


def main():
    answers = C.practice_answers()
    write(os.path.join(OUT, "exercises.html"), page(answers))
    ex = os.path.join(OUT, "exercises")
    sol = os.path.join(OUT, "solutions")
    for d in (ex, sol):
        if os.path.exists(d):
            shutil.rmtree(d)
    write(os.path.join(ex, "final_review.py"), python_file(False))
    write(os.path.join(ex, "final_review.sql"), sql_file(False))
    gleam_project(os.path.join(ex, "gleam"), False)
    write(os.path.join(ex, "README.md"),
          "# CS 61A final review exercises\n\n"
          "- `final_review.py`: replace each `\"*** YOUR CODE HERE ***\"`, then run `python3 -m doctest final_review.py`.\n"
          "- `final_review.sql`: replace each placeholder query, then run `sqlite3 < final_review.sql`.\n"
          "- `gleam/`: replace each `todo`, then run `gleam build` inside the folder.\n")
    write(os.path.join(sol, "final_review.py"), python_file(True))
    write(os.path.join(sol, "final_review.sql"), sql_file(True))
    gleam_project(os.path.join(sol, "gleam"), True)
    zpath = os.path.join(OUT, "exercises.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for folder, _, files in os.walk(ex):
            for name in sorted(files):
                full = os.path.join(folder, name)
                z.write(full, "exercises/" + os.path.relpath(full, ex).replace(os.sep, "/"))
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
