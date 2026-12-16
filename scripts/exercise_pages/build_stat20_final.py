"""Build the Stat 20 Fall 2026 final-review exercise page and its downloads.

python -B scripts/exercise_pages/build_stat20_final.py

Reads the exercises from stat20_final_problems.py and the grader from
stat20_grader.R, and writes, under semesters/2026-fall/stat20/handouts/final-review/:
  exercises.html            the page (R runs in WebR; every exercise is checked)
  exercises/                practice.R, tests.R, PROMPTS.md, README.md
  solutions/solutions.R     the reference answers
  exercises.zip             the exercises/ folder
It also writes stat20_final_exercises.json (the page's exercise data).
Run check_stat20_final.py to test the reference answers and the checks in R.
"""
import html
import json
import os
import re
import sys
import textwrap
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "semesters", "2026-fall", "stat20", "handouts", "final-review")
sys.path.insert(0, HERE)
import stat20_final_problems as P  # noqa: E402

ASSET_VERSION = "20261216b"
STORAGE_PREFIX = "stat20_fa26_final_v6_"
R_LOAD = ("suppressPackageStartupMessages({library(Matching); library(cobalt); library(infer); "
          "library(ggplot2); library(dplyr)}); options(width = 80)")
GRADER = open(os.path.join(HERE, "stat20_grader.R"), encoding="utf-8").read()


def esc(s):
    return html.escape(s, quote=True)


def fill(template, parts):
    return re.sub(r"\{\{(\d+)\}\}", lambda m: parts[int(m.group(1)) - 1], template)


def is_code(it):
    return it.get("kind") != "concept"


def code_box(text, lang="r"):
    return f'<pre><code class="language-{lang}">{esc(text)}</code></pre>'


def plain(s):
    """Prompt HTML as plain text for comments in the R files."""
    s = re.sub(r"<li>", "\n- ", s)
    s = re.sub(r"</(p|ul|ol|table|tr)>|<br>", "\n", s)
    s = re.sub(r"</t[dh]>", " | ", s)
    s = re.sub(r"<pre><code[^>]*>", "\n", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    for a, b in ((r"\(", ""), (r"\)", ""), (r"\[", ""), (r"\]", ""), (r"\mathbb{P}", "P"), (r"\mathbb{E}", "E"),
                 (r"\le", "<="), (r"\ge", ">="), (r"\neq", "!="), (r"\mid", "|"), (r"\sim", "~"), (r"\cdot", "*"),
                 (r"\colon", ":"), (r"\,", " "), (r"\{", "{"), (r"\}", "}")):
        s = s.replace(a, b)
    s = re.sub(r"\\(?:mathrm|text|operatorname)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\t?frac\{([^{}]*)\}\{([^{}]*)\}", r"\1/\2", s)
    s = re.sub(r"\\tfrac(\d)(\d)", r"\1/\2", s)
    return re.sub(r"[ \t]+\n", "\n", re.sub(r"\n{3,}", "\n\n", s)).strip()


def comment(text, mark="#"):
    lines = []
    for para in text.split("\n"):
        if not para.strip():
            lines.append(mark)
            continue
        lines += [f"{mark} {l}" for l in textwrap.wrap(para, 76, subsequent_indent="  " if para.startswith("- ") else "")]
    return "\n".join(lines)


# ---------------------------------------------------------------- page ---

def editor(it):
    key = it["key"]
    out = ['  <div class="code-cell">',
           '    <div class="cell-toolbar">',
           '      <div class="cell-meta">',
           '        <span class="cell-lang">R</span>',
           f'        <span class="exercise-status" id="status-{key}"></span>',
           '      </div>',
           '      <div class="cell-actions">',
           f'        <button class="btn-ghost btn-reset" data-target="{key}">Reset</button>',
           f'        <button class="btn-ghost btn-load" data-target="{key}" title="Load solution into editor">Solution</button>',
           f'        <button class="btn-run" data-target="{key}" disabled title="Run (Ctrl+Enter)">Run &amp; check</button>',
           '      </div>',
           '    </div>',
           f'    <textarea class="code-editor" id="code-{key}" spellcheck="false"></textarea>',
           f'    <div class="test-output" id="output-{key}" hidden></div>',
           '  </div>']
    return "\n".join(out)


def item_html(it):
    key = it["key"]
    out = [f'<article class="exercise-block" id="{key}">',
           f'  <h3 class="ex-title"><span>{esc(it["title"])}</span><span class="src">{it["level"]}</span></h3>',
           "  " + it["prompt"].replace("\n", "\n  ")]
    if is_code(it):
        if it.get("hint"):
            out.append(f'  <details class="hint"><summary>Hint</summary>{it["hint"]}</details>')
        out.append(editor(it))
        out.append('  <details class="answer"><summary>Solution</summary>')
        out.append("  " + it["editorial"])
        out.append("  " + code_box(fill(it["template"], it["parts"])))
        out.append("  </details>")
    else:
        out.append(f'  <details class="answer"><summary>Answer</summary>{it["answer"]}</details>')
    out.append("</article>")
    return "\n".join(out)


def section_html(sec):
    f = sec["focus"]
    aliases = "".join(f'<span id="{a}" class="anchor"></span>' for a in sec.get("aliases", []))
    out = [f'<section id="{sec["id"]}">{aliases}',
           f'<h2>{esc(sec["title"])}</h2>',
           sec["intro"],
           '<div class="focus-example">',
           code_box(f["code"]),
           f'<div class="expected-output"><p class="expected-label">Output</p><pre><code class="language-plaintext">{esc(f["output"])}</code></pre></div>',
           '</div>']
    if sec.get("data"):
        out.append(sec["data"])
    out += [item_html(it) for it in sec["items"]]
    out.append("</section>")
    return "\n".join(out)


def exercise_config():
    data = {}
    for sec in P.SECTIONS:
        for it in sec["items"]:
            if not is_code(it):
                continue
            data[it["key"]] = {
                "lang": "r", "title": it["title"], "template": it["template"], "parts": it["parts"],
                "freeform": False, "envir": it["setup"], "targets": it.get("targets", []),
                "tol": it.get("tol", 1e-6), "fixtures": it.get("fixtures", []), "check": it.get("check", ""),
            }
    return data


def page():
    engine = open(os.path.join(HERE, "exercise_page.js"), encoding="utf-8").read()
    exercises = exercise_config()
    config = {"storagePrefix": STORAGE_PREFIX, "exercises": exercises, "rSetup": P.SETUPS,
              "rPackages": P.R_PACKAGES, "rLoad": R_LOAD, "rPrelude": GRADER, "harness": ""}
    cfg = json.dumps(config, ensure_ascii=False).replace("</", "<\\/")
    nav, opts = [], []
    for sec in P.SECTIONS:
        n = len(sec["items"])
        nav.append(f'      <a href="#{sec["id"]}"><span>{esc(sec["title"])}</span><span class="nav-count">{n}</span></a>')
        opts.append(f'        <option value="{sec["id"]}">{esc(sec["title"])} ({n})</option>')
    sections = "\n\n".join(section_html(s) for s in P.SECTIONS)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Final review exercises &mdash; STAT 20</title>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.css">
<link rel="stylesheet" media="(prefers-color-scheme: light)" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github.min.css">
<link rel="stylesheet" media="(prefers-color-scheme: dark)" href="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/styles/github-dark.min.css">
<link rel="stylesheet" href="../../../../../assets/exercises.css?v={ASSET_VERSION}">
<script src="../../../../../assets/exercise-blanks.js?v={ASSET_VERSION}"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js"></script>
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/lib/codemirror.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/mode/r/r.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/edit/matchbrackets.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/edit/closebrackets.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/codemirror@5.65.18/addon/selection/active-line.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/highlight.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/@highlightjs/cdn-assets@11.10.0/languages/r.min.js"></script>
</head>
<body class="has-sidebar">

<header class="page-header">
  <p class="breadcrumb"><a href="../../../../../index.html">All courses</a> &rsaquo; <a href="../../index.html">STAT 20</a></p>
  <h1>Final review</h1>
  <p class="page-links"><a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/stat20/handouts/final-review/handout.pdf" target="_blank" rel="noopener">Handout</a> &middot; <a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/stat20/handouts/final-review/solutions.pdf" target="_blank" rel="noopener">Solutions</a> &middot; <a href="exercises.zip">exercises.zip</a> &middot; <a href="solutions/solutions.R" download>solutions.R</a></p>
</header>

<div class="workbook">
  <aside class="sidebar" aria-label="Topics">
    <nav class="sidebar-nav">
{chr(10).join(nav)}
    </nav>
    <div class="sidebar-tools">
      <div class="sidebar-score" id="score">0 / {len(exercises)} passed</div>
      <div class="sidebar-status-row"><span class="status-dot is-loading" id="engine-dot"></span><span id="engine-status">Loading R&hellip;</span></div>
      <div class="sidebar-actions">
        <button class="btn-link" id="btn-run-all" disabled>Run all</button>
        <button class="btn-link" id="btn-restart-r" disabled>Restart R</button>
        <button class="btn-link" id="btn-reset-topic">Reset topic</button>
        <button class="btn-link" id="btn-show-all">Show all topics</button>
      </div>
    </div>
  </aside>

  <main class="workbook-main">
    <div class="mobile-topic-bar">
      <label for="topic-select">Topic</label>
      <select id="topic-select">
{chr(10).join(opts)}
      </select>
    </div>

{sections}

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


# ------------------------------------------------------------- offline ---

def rstr(s):
    dash = "-"
    while f"]{dash}\"" in s:
        dash += "-"
    return f'r"{dash}[{s}]{dash}"'


def rvec(items):
    return "c(" + ", ".join(rstr(x) for x in items) + ")" if items else "character(0)"


def r_script(answers):
    head = ["# STAT 20 final review: R exercises.",
            "# Run each setup block before the exercises under it. Fill every ___ and",
            "# check your answers with:  Rscript tests.R " + ("../solutions/solutions.R" if answers else "practice.R"),
            "# The datasets are simulated by the setup code.", ""]
    out, seen = head, set()
    for sec in P.SECTIONS:
        out += ["", "#" * 78, f"# {sec['title']}", "#" * 78]
        for it in sec["items"]:
            if not is_code(it):
                continue
            if it["setup"] not in seen and it["setup"] != "plain":
                seen.add(it["setup"])
                out += ["", f"# ---- setup {it['setup']} ----"] + [c.rstrip() for c in P.SETUPS[it["setup"]]]
            out += ["", f"# ==== {it['key']} ====", comment(f"{it['title']} ({it['level']}). " + plain(it["prompt"]))]
            body = fill(it["template"], it["parts"]) if answers else re.sub(r"\{\{\d+\}\}", "___", it["template"])
            out.append(body.rstrip())
    return "\n".join(out) + "\n"


TESTS_HEAD = r"""# Check the final-review R exercises:  Rscript tests.R practice.R
# Each exercise block of the file runs in a fresh environment built from its
# setup, then its objects are compared with the reference answer's, on the data
# and on a second dataset with the same columns. A block that still has ___ is
# reported as not attempted.
suppressPackageStartupMessages({library(Matching); library(cobalt); library(infer); library(ggplot2); library(dplyr)})
options(width = 80)
pdf(NULL)
args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "practice.R"
lines <- readLines(path, warn = FALSE)
"""

TESTS_TAIL = r"""
marks <- grep("^# (====|----) ", lines)
counts <- c(pass = 0, fail = 0, todo = 0)
for (i in seq_along(marks)) {
  hdr <- lines[marks[i]]
  if (!startsWith(hdr, "# ==== ")) next
  key <- sub("^# ==== (.*) ====$", "\\1", hdr)
  stop_ <- if (i < length(marks)) marks[i + 1] - 1 else length(lines)
  body <- lines[seq(marks[i] + 1, stop_)]
  code <- paste(body[!grepl("^#", body)], collapse = "\n")
  ex <- EX[[key]]
  if (is.null(ex)) next
  if (grepl("___", code, fixed = TRUE)) {
    counts["todo"] <- counts["todo"] + 1
    cat(sprintf("TODO  %s\n", key))
    next
  }
  msgs <- .grade(code, ex$sol, SETUPS[[ex$setup]], ex$fixtures, ex$targets, ex$tol, ex$check)
  if (length(msgs)) {
    counts["fail"] <- counts["fail"] + 1
    cat(sprintf("FAIL  %s\n%s\n", key, paste0("      ", msgs, collapse = "\n")))
  } else {
    counts["pass"] <- counts["pass"] + 1
    cat(sprintf("PASS  %s\n", key))
  }
}
cat(sprintf("%d passed, %d not yet, %d not attempted\n", counts["pass"], counts["fail"], counts["todo"]))
"""


def tests_r():
    out = [TESTS_HEAD, "# ---- grader (the same code the web page runs) ----", GRADER.strip(), "",
           "# ---- data setups ----", "SETUPS <- list("]
    out.append(",\n".join(f"  {rstr(k)} = {rvec(v)}" for k, v in P.SETUPS.items()))
    out.append(")\n\n# ---- reference answers and checks ----\nEX <- list(")
    rows = []
    for sec in P.SECTIONS:
        for it in sec["items"]:
            if not is_code(it):
                continue
            rows.append(f"  {rstr(it['key'])} = list(setup = {rstr(it['setup'])}, sol = {rstr(fill(it['template'], it['parts']))},\n"
                        f"    targets = {rvec(it.get('targets', []))}, tol = {it.get('tol', 1e-6)},\n"
                        f"    fixtures = {rvec(it.get('fixtures', []))}, check = {rstr(it.get('check', ''))})")
    out.append(",\n".join(rows))
    out.append(")")
    out.append(TESTS_TAIL)
    return "\n".join(out)


def prompts_md():
    out = ["# STAT 20 final review: questions", "",
           "The same questions as `exercises.html`, without the answers. The R exercises are in `practice.R`.", ""]
    for sec in P.SECTIONS:
        out += [f"## {sec['title']}", ""]
        for it in sec["items"]:
            tag = "R" if is_code(it) else "question"
            out += [f"**{it['key']}** ({it['level']}, {tag}). {it['title']}.", "", plain(it["prompt"]), ""]
    return "\n".join(out)


def readme():
    rows = ["| id | topic | level | data |", "| --- | --- | --- | --- |"]
    for sec in P.SECTIONS:
        for it in sec["items"]:
            if is_code(it):
                rows.append(f"| `{it['key']}` | {sec['title']}: {it['title']} | {it['level']} | {it['setup']} |")
    n = len(rows) - 2
    return f"""# STAT 20 final review: R exercises

{n} R exercises in course order, from data frames to matching. `practice.R` has one block per exercise, with
`___` where your code goes; `PROMPTS.md` lists every question, including the ones answered in words on the page.

## Setup

R 4.1 or newer (for `|>`), with the packages dplyr, ggplot2, infer, Matching and cobalt:

    install.packages(c("dplyr", "ggplot2", "infer", "Matching", "cobalt"))

Run a block's setup section (marked `# ---- setup ... ----`) before the exercises under it. Every dataset is
simulated by that setup code; the scenarios follow the final-review practice problems.

## Checking

    Rscript tests.R practice.R

Each exercise block runs in a fresh environment built from its setup. The objects it creates are compared with the
reference answer's, on the data and, for most exercises, on a second dataset with the same columns and different
values, so a typed-in number does not pass. Simulations use a fixed seed and a stated tolerance. The web page
`exercises.html` runs the same grader in the browser (WebR). The reference answers are `solutions.R` on the page; saved
next to `tests.R`, `Rscript tests.R solutions.R` checks them.

## Exercises

{chr(10).join(rows)}
"""


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    write(os.path.join(OUT, "exercises.html"), page())
    ex_dir = os.path.join(OUT, "exercises")
    write(os.path.join(ex_dir, "practice.R"), r_script(False))
    write(os.path.join(ex_dir, "tests.R"), tests_r())
    write(os.path.join(ex_dir, "PROMPTS.md"), prompts_md())
    write(os.path.join(ex_dir, "README.md"), readme())
    write(os.path.join(OUT, "solutions", "solutions.R"), r_script(True))
    with zipfile.ZipFile(os.path.join(OUT, "exercises.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for name in ("README.md", "PROMPTS.md", "practice.R", "tests.R"):
            z.write(os.path.join(ex_dir, name), "exercises/" + name)
    with open(os.path.join(HERE, "stat20_final_exercises.json"), "w", encoding="utf-8") as f:
        json.dump({"setups": P.SETUPS, "exercises": exercise_config()}, f, indent=1)
    n_code = len(exercise_config())
    n_all = sum(len(s["items"]) for s in P.SECTIONS)
    print(f"{n_code} R exercises and {n_all - n_code} written questions in {len(P.SECTIONS)} sections")


if __name__ == "__main__":
    main()
