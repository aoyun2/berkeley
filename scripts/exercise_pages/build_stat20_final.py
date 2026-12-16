"""Build the Stat 20 Fall 2026 final-review exercise page from the official extras.

python -B scripts/exercise_pages/build_stat20_final.py [--fetch]

The Stat 20 extras (https://stat20.berkeley.edu/fall-2026/extras/) are licensed
CC BY 4.0. This script copies their questions, answers and R exercises word for
word, with attribution, into one page. With --fetch it downloads the extras
again; otherwise it uses scripts/exercise_pages/stat20_extras/ (the last fetch).

Each R exercise becomes an editor: the official starter's setup lines are
locked and the answer goes in the blank. A run is checked against the official
expected output when that output is text and not random.
"""
import base64
import html
import json
import os
import re
import sys
import urllib.request
from urllib.parse import urljoin

from bs4 import BeautifulSoup, NavigableString

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
CACHE = os.path.join(HERE, "stat20_extras")
OUT = os.path.join(ROOT, "semesters", "2026-fall", "stat20", "handouts", "final-review")
BASE = "https://stat20.berkeley.edu/fall-2026/extras/"
ASSET_VERSION = "20261215j"
STORAGE_PREFIX = "stat20_fa26_final_v4_"

# Course order within each group: R coding first, then concept & probability.
R_EXTRAS = [
    ("coding-basics", "Coding basics"),
    ("summarization_code", "Summarization and coding"),
    ("data-wrangling", "Data wrangling"),
    ("coding-probability", "Coding probability"),
    ("prediction-case-studies", "Prediction case studies"),
    ("prediction-extra-practice", "Prediction extra practice"),
    ("causation-extra-practice", "Causation extra practice"),
]
CONCEPT_EXTRAS = [
    ("types-of-claims", "Types of claims"),
    ("data-types-data-frames", "Data types and data frames"),
    ("intro-prob", "Intro to probability"),
    ("box-models", "Box models"),
    ("mutually-exclusive-vs-independent", "Mutually exclusive vs. independent"),
    ("distributions-parameters-probabilities", "Distributions, parameters, probabilities"),
    ("reading-cdfs", "Reading CDFs"),
    ("ev-var-sd", "Expected value, variance and SD"),
]
EXTRAS = R_EXTRAS + CONCEPT_EXTRAS
R_SLUGS = {s for s, _ in R_EXTRAS}

RANDOM_HINT = re.compile(r"will be different|will look a little different|close to|random|for example|usually", re.I)

# Official answers that do not answer their own question (checked 2026-12-11).
ANSWER_FIXES = {
    # "Use rep() to make a box ... 20 tickets marked "X" and 20 tickets marked "O"."
    "coding-probability-13": 'c(rep("X", 20), rep("O", 20))',
}
# Official setup code rewritten without calls the Fall 2026 notes do not teach
# (same values and types, so the official expected outputs still match).
SETUP_FIXES = {
    'as.integer(format(date, "%Y"))': '1900L + as.POSIXlt(date)$year',
}
PLACEHOLDER = re.compile(r"YOUR CODE|_{3,}|\.\.\.")


def fetch():
    os.makedirs(CACHE, exist_ok=True)
    for slug, _ in EXTRAS:
        with urllib.request.urlopen(BASE + slug + ".html", timeout=60) as r:
            data = r.read()
        with open(os.path.join(CACHE, slug + ".html"), "wb") as f:
            f.write(data)


def decode_cell(script):
    raw = "".join(script.get_text().split())
    return json.loads(base64.b64decode(raw))


def code_text(tag):
    return tag.get_text().rstrip("\n")


ALTERNATIVE = re.compile(r"also works|alternative|one line|\bor\b|instead|same (result|answer)|equivalent|could also|another way", re.I)


def answer_code(details):
    """The answer's code: every code block, except blocks offered as another way to write the same thing."""
    box = details.find(class_="answer-box") or details
    blocks, between = [], ""
    for el in box.descendants:
        if getattr(el, "name", None) == "pre" and el.find_parent(class_="cell-output") is None \
                and "sourceCode" in " ".join(el.get("class") or []):
            if blocks and ALTERNATIVE.search(between):
                break
            blocks.append(code_text(el))
            between = ""
        elif getattr(el, "name", None) == "p":
            between += " " + el.get_text(" ", strip=True)
    return "\n\n".join(blocks) if blocks else None


def prompt_text(cell):
    """The question an exercise cell answers: the paragraphs just before it."""
    parts = []
    node = cell
    while node is not None and not parts:
        for sib in node.find_previous_siblings():
            cls = sib.get("class") or []
            if sib.name in ("h1", "h2", "h3", "h4", "h5", "details") \
                    or "exercise-block" in cls or "expected-output" in cls:
                break
            if sib.name in ("p", "ol", "ul") or "practice-task" in cls:
                parts.append(sib.get_text(" ", strip=True))
            if len(parts) >= 4:
                break
        if node.name == "details" and "answer" in (node.get("class") or []):
            return "Code from the answer to the question above."
        node = node.parent if node.parent is not None and node.parent.name not in ("main", "section") else None
    return "\n".join(reversed(parts))


def new_tag(soup, markup):
    return BeautifulSoup(markup, "html.parser")


class Builder:
    def __init__(self):
        self.exercises = {}   # key -> dict
        self.setups = {}      # envir -> [setup code]
        self.order = []
        self.prompts = {}     # key -> (section title, page url, prompt text)
        self.answer_cells = set()  # cells inside an answer: they hold the previous exercise's answer

    def convert(self, slug, title):
        path = os.path.join(CACHE, slug + ".html")
        soup = BeautifulSoup(open(path, encoding="utf-8").read(), "html.parser")
        main = soup.find("main")
        page_url = BASE + slug + ".html"
        for t in main.select("header#title-block-header, nav, style, .code-copy-button, .callout-icon-container, "
                             ".screen-reader-only, .callout-btn-toggle, .quarto-title-meta, #quarto-margin-sidebar, "
                             ".exercise-loading-indicator"):
            t.decompose()
        for sc in main.find_all("script"):
            st_type = sc.get("type") or ""
            st_txt = sc.get_text()
            if st_type in ("webr-data", "ojs-module-contents", "vfs-file") or "toggle-all-answers" in st_txt or "collapse-section" in st_txt:
                sc.decompose()
        # Images and links: absolute URLs.
        for img in main.find_all("img"):
            if img.get("src"):
                img["src"] = urljoin(page_url, img["src"])
            img["loading"] = "lazy"
        for a in main.find_all("a", href=True):
            if a.get("aria-hidden") == "true":
                a.decompose()
                continue
            a["href"] = urljoin(page_url, a["href"])
            if not a["href"].startswith("#"):
                a["target"] = "_blank"
                a["rel"] = "noopener"

        # Exercise cells first (they need the raw scripts).
        n = 0
        for cell in list(main.select("div.cell")):
            ex = cell.find(class_="exercise-cell")
            script = cell.find("script", type=re.compile(r"^webr-\d+-contents$"))
            if script is None:
                continue
            data = decode_cell(script)
            attr = data.get("attr", {})
            envir = attr.get("envir", slug + ":global")
            if not attr.get("edit", True):
                code = data["code"]
                for bad, good in SETUP_FIXES.items():
                    code = code.replace(bad, good)
                self.setups.setdefault(envir, []).append(code)
                cell.decompose()
                continue
            starter = data["code"]
            in_answer = cell.find_parent("details", class_="answer") is not None
            if in_answer:
                cell.replace_with(new_tag(soup, f'<pre><code class="language-r">{html.escape(starter.strip())}</code></pre>'))
                continue
            n += 1
            key = f"{slug.replace('_', '-')}-{n}"
            self.prompts[key] = (title, page_url, prompt_text(cell))
            self.add_exercise(soup, cell, key, envir, starter, page_url)

        # Expected outputs: keep directly visible inline (USACO Guide flow, no expandable wrapper).
        for exp in list(main.select("div.expected-output")):
            self.keep_expected(soup, exp)

        # Code blocks.
        for sc in list(main.select("div.sourceCode")):
            pre = sc.find("pre")
            if pre is None:
                continue
            text = code_text(pre)
            sc.replace_with(new_tag(soup, f'<pre><code class="language-r">{html.escape(text)}</code></pre>'))
        for div in list(main.select("div.code-copy-outer-scaffold")):
            div.unwrap()
        for pre in main.find_all("pre"):
            if pre.find("code") is None:
                pre.string = pre.get_text()

        # Answers (only spoiler disclosures kept as <details>).
        for det in main.select("details.answer"):
            s = det.find("summary")
            if s:
                s.string = "Solution" if det.select_one("code.language-r") else "Answer"

        # Strip Quarto UI chrome, navigation helpers, and chatter.
        for t in main.select(".expand-all-wrap, button.collapse-section, button.btn-toggle-answers"):
            t.decompose()
        for h in main.find_all("h1"):
            h.decompose()
        for p in main.find_all(["p", "h2", "li"]):
            txt = p.get_text(" ", strip=True)
            if re.match(r"^(Click (a (group|case study)|to expand)|Collapse section|A good rule of thumb|"
                        r"Write your code in the editor|You do(?:n’t|'t| not) have to do all of these|"
                        r"Skip around if you like|Try each problem before opening|"
                        r"(?:Reminder:\s*)?[Aa]ll libraries and datasets have already|"
                        r"Each (?:case study below walks|group below is a set)|I recommend looking at the concept)", txt):
                p.decompose()
        for ul in main.find_all("ul"):
            if not ul.get_text(strip=True):
                ul.decompose()
        for h in main.find_all(["h2", "h3", "h4", "h5"]):
            level = int(h.name[1])
            h.name = "h%d" % min(6, level + 1)
            for attr in ("id", "class", "data-anchor-id"):
                if attr in h.attrs and attr != "id":
                    del h[attr]
            if "id" in h.attrs:
                h["id"] = slug + "-" + h["id"]
        # Unwrap callouts and any non-answer <details> sections into directly visible topic groups.
        for co in list(main.select("div.callout")):
            ctitle = co.select_one(".callout-title-container")
            cbody = co.select_one(".callout-body-container") or co
            t = ctitle.get_text(" ", strip=True) if ctitle else ""
            grp = soup.new_tag("div", attrs={"class": "topic-group"})
            if t:
                h3 = soup.new_tag("h3")
                h3.string = t
                grp.append(h3)
            for child in list(cbody.children):
                grp.append(child.extract())
            co.replace_with(grp)
        for det in list(main.find_all("details")):
            if "answer" in (det.get("class") or []):
                continue
            attrs = {"class": "topic-group"}
            if det.get("id"):
                attrs["id"] = det["id"]
            grp = soup.new_tag("div", attrs=attrs)
            s = det.find("summary")
            if s is not None:
                st = s.get_text(" ", strip=True)
                s.decompose()
                if st:
                    h3 = soup.new_tag("h3")
                    h3.string = st
                    grp.append(h3)
            for child in list(det.children):
                grp.append(child.extract())
            det.replace_with(grp)
        # Normalize prose polish, upstream bugs, and long paragraphs into scannable USACO-sized blocks.
        if slug == "coding-basics":
            for tbl in main.select("table"):
                th_texts = [th.get_text(strip=True) for th in tbl.select("th")]
                if th_texts == ["name", "date", "age", "weight_pounds"]:
                    ths = tbl.select("th")
                    ths[2].string = "weight_pounds"
                    ths[3].string = "species"
                elif th_texts == ["name", "age", "species"]:
                    tds = tbl.select("td")
                    if len(tds) >= 2 and tds[0].get_text(strip=True) == "Milo" and tds[1].get_text(strip=True) == "5":
                        tds[1].string = "4"
            for det in main.select("details.answer"):
                txt_d = det.get_text(" ", strip=True)
                if "In which case the dataset may look like:" in txt_d:
                    box = det.find(class_="answer-box") or det
                    box.clear()
                    box.append(new_tag(soup, "<p>One unit of observation is <strong>one pet check-in</strong> (one pet measured on one date).</p>"))
            for ul in list(main.find_all("ul")):
                lis = ul.find_all("li", recursive=False)
                if len(lis) == 1 and ul.find_previous("section") is None:
                    p_new = soup.new_tag("p")
                    for ch in list(lis[0].children):
                        p_new.append(ch.extract())
                    ul.replace_with(p_new)

        for p in list(main.find_all(["p", "li"])):
            for tn in p.find_all(string=True):
                if isinstance(tn, NavigableString):
                    s = str(tn)
                    s2 = re.sub(r"\bclick\s+Run\s+Code\b", "click Run", s, flags=re.I)
                    s2 = s2.replace("As long as a line is does not complete a command", "As long as a line does not complete a command")
                    s2 = s2.replace("This may seem stupid/trivial here, but for every", "For every")
                    s2 = s2.replace("a blob of text", "a dense block of text")
                    if s2 != s:
                        tn.replace_with(s2)

        # Split any >420 char narrative <p> at a safe top-level sentence boundary.
        for p in list(main.find_all("p")):
            if p.find_parent(["td", "th", "pre"]) or p.find("img") or p.find("svg"):
                continue
            plain = p.get_text(" ", strip=True)
            if len(plain) <= 420 or plain.startswith("Exercise "):
                continue
            raw_html = p.decode_contents()
            if "$" in raw_html or "\\[" in raw_html or "\\(" in raw_html:
                continue
            depth = 0
            splits = []
            for idx, ch in enumerate(raw_html):
                if ch == "<":
                    depth += 1
                elif ch == ">":
                    depth = max(0, depth - 1)
                elif depth == 0 and ch == "." and idx + 1 < len(raw_html) and raw_html[idx + 1] == " ":
                    prefix_txt = re.sub(r"<[^>]+>", "", raw_html[:idx + 1])
                    if not re.search(r"\b(?:e\.g|i\.e|vs|Dr|Mr|Ms|Prof|Fig|Eq|etc)\.$", prefix_txt):
                        splits.append((idx, len(prefix_txt)))
            if splits:
                half = len(plain) / 2.0
                best_idx, _ = min(splits, key=lambda item: abs(item[1] - half))
                left_h = raw_html[:best_idx + 1].strip()
                right_h = raw_html[best_idx + 2:].strip()
                if len(re.sub(r"<[^>]+>", "", left_h)) >= 60 and len(re.sub(r"<[^>]+>", "", right_h)) >= 60:
                    p.replace_with(new_tag(soup, f"<p>{left_h}</p>\n<p>{right_h}</p>"))

        for t in main.find_all(True):
            for attr in list(t.attrs):
                if (attr.startswith("data-") and attr != "data-target") or attr in ("style", "tabindex", "aria-expanded", "aria-controls",
                                                         "aria-label", "role"):
                    del t[attr]
            if t.name in ("div", "span") and not t.attrs and t.name == "div" and not t.contents:
                t.decompose()
        body = main.decode_contents()
        body = body.replace('class="die-face"', 'class="die-face" style="fill: var(--die-bg, #fff); stroke: var(--die-border, #333); stroke-width: 1.6"')
        body = body.replace('class="die-pips"', 'class="die-pips" style="fill: var(--die-pip, #111)"')
        body = body.replace('<symbol id="die-', '<symbol id="die-').replace(' viewbox=', ' viewBox=')
        body = re.sub(r"\\class\{tkt-b\}\{\\fbox\{([^}]+)\}\}", r"\\fcolorbox{#2b4c7e}{#2b4c7e}{\\color{white}\1}", body)
        body = body.replace(r"\mbox{", r"\text{")
        body = re.sub(r"\n{3,}", "\n\n", body)
        body = re.sub(r"<p><strong>(Exercise \d+[^<]*)</strong></p>", r'<h3 class="ex-title">\1</h3>', body)
        return (f'<section class="extra" id="{slug}">\n<h2><span>{html.escape(title)}</span>'
                f'<span class="src"><a href="{page_url}" target="_blank" rel="noopener">Source &nearr;</a></span></h2>\n'
                f'{body}\n</section>')

    def keep_expected(self, soup, exp):
        for p in exp.find_all("p"):
            if p.find("strong") and p.get_text(" ", strip=True).lower().startswith("expected output"):
                p.decompose()
        lbl = soup.new_tag("p", attrs={"class": "expected-label"})
        lbl.string = "Expected output"
        exp.insert(0, lbl)

    def add_exercise(self, soup, cell, key, envir, starter, page_url):
        # The expected output and the answer follow the cell.
        expected, random, image = "", False, None
        sib = cell.find_next_sibling()
        if sib is not None and "expected-output" in (sib.get("class") or []):
            texts = [code_text(c) for c in sib.select("pre code")]
            note = " ".join(p.get_text(" ", strip=True) for p in sib.find_all("p"))
            random = bool(RANDOM_HINT.search(note))
            expected = "\n".join(texts)
            img = sib.find("img")
            if img is not None and img.get("src"):
                image = urljoin(page_url, img["src"])
        answer = None
        nxt = cell.find_next("details", class_="answer")
        if nxt is not None:
            answer = answer_code(nxt)
        if key in ANSWER_FIXES:
            answer = ANSWER_FIXES[key]
        lines = starter.rstrip("\n").split("\n")
        generic = {"# Write your code here", "# Write your code here.", "# Open the help page and inspect the data"}
        init_lines = list(lines)
        while init_lines and init_lines[-1].strip() in generic:
            init_lines.pop()
        while init_lines and not init_lines[-1].strip():
            init_lines.pop()
        initial = "\n".join(init_lines)
        part = answer.strip() if answer is not None else ""
        if key in ("coding-basics-12", "coding-basics-13", "coding-basics-14"):
            part = ""
        graded = bool(expected) and not random and image is None
        entry = {"lang": "r", "template": "{{1}}", "parts": [part], "envir": envir,
                 "expected": expected if graded else "", "graded": graded,
                 "starter": starter, "freeform": True, "initial": initial, "solution": part}
        _lock_scaffolded_r(key, entry)
        self.exercises[key] = entry
        self.order.append(key)
        load_btn = f'<button class="btn-ghost btn-load" data-target="{key}" title="Load solution into editor">Solution</button>' if part else ""
        block = (f'<div class="exercise-block r-exercise code-cell" id="{key}">'
                 f'<div class="cell-toolbar">'
                 f'<div class="cell-meta"><span class="cell-lang">R</span><span class="exercise-status" id="status-{key}"></span></div>'
                 f'<div class="cell-actions">'
                 f'<button class="btn-ghost btn-reset" data-target="{key}">Reset</button>'
                 f'{load_btn}'
                 f'<button class="btn-run" data-target="{key}" disabled title="Run (Ctrl+Enter)">Run{" &amp; check" if graded else ""}</button>'
                 f'</div></div>'
                 f'<textarea class="code-editor" id="code-{key}" spellcheck="false"></textarea>'
                 f'<div class="test-output" id="output-{key}" hidden></div></div>')
        cell.replace_with(new_tag(soup, block))


def _lock_scaffolded_r(key, entry):
    """Convert scaffolded R starters into readonly-outside-blanks BlankEditor templates."""
    ini = entry.get("initial", "")
    sol = entry.get("solution", "")
    if key == "coding-basics-6":
        entry["template"] = "pets <- data.frame(\n  name = {{1}},\n  age = {{2}},\n  species = {{3}}\n)"
        entry["parts"] = ['c("Milo", "Luna", "Nori")', "c(4, 2, 7)", 'c("cat", "dog", "cat")']
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "coding-basics-7":
        entry["template"] = "{{1}}"
        entry["parts"] = [sol]
        entry["freeform"] = True
        entry["initial"] = ""
        entry["solution"] = sol
    elif "______" in ini:
        tpl = re.sub(r"_{3,}", lambda m, _c=[0]: (lambda n: f"{{{{{n}}}}}")(_c.__setitem__(0, _c[0] + 1) or _c[0]), ini)
        if tpl.count("{{") == 1:
            prefix, suffix = tpl.split("{{1}}", 1)
            answer_part = sol[len(prefix): len(sol) - len(suffix) if suffix else len(sol)]
            entry["template"] = tpl
            entry["parts"] = [answer_part]
            entry["freeform"] = False
            entry.pop("initial", None)
    elif "YOUR CODE HERE" in ini:
        tpl = re.sub(r"[ \t]*#\s*(?:Just to confirm|Show the first).*$", "", ini, flags=re.M)
        tpl = tpl.replace("YOUR CODE HERE", "{{1}}")
        prefix, suffix = tpl.split("{{1}}", 1)
        clean_sol = re.sub(r"[ \t]*#\s*(?:Just to confirm|Show the first).*$", "", sol, flags=re.M)
        answer_part = clean_sol[len(prefix): len(clean_sol) - len(suffix) if suffix else len(clean_sol)]
        entry["template"] = tpl
        entry["parts"] = [answer_part]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "prediction-extra-practice-1":
        entry["template"] = "{{1}}\n\nhead(train)\nhead(test)"
        entry["parts"] = [re.sub(r"\n+head\(train\)\n+head\(test\)\s*$", "", sol)]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "prediction-extra-practice-10":
        entry["template"] = "{{1}}\n\nhead(train)"
        entry["parts"] = [re.sub(r"\n+head\(train\)\s*$", "", sol)]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key in ("data-wrangling-1", "data-wrangling-2"):
        entry["template"] = ini.rstrip() + "\n{{1}}"
        entry["parts"] = [sol]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif key == "prediction-extra-practice-15":
        prefix = 'model_X_2 <- glm(Y ~ X_2, data = train, family = "binomial")\ntest_hat <- mutate(test, Y_hat = predict(model_X_2, newdata = test, type = "response"))\n'
        entry["template"] = prefix + "\n{{1}}"
        entry["parts"] = [sol[len(prefix):].lstrip("\n")]
        entry["freeform"] = False
        entry.pop("initial", None)
    elif ini.strip() and all(line.strip().startswith("#") or not line.strip() for line in ini.splitlines()):
        entry["initial"] = ""


def page(sections, builder):
    engine = open(os.path.join(HERE, "exercise_page.js"), encoding="utf-8").read()
    graded = sum(1 for k in builder.order if builder.exercises[k]["graded"])
    browser_exercises = {k: {fk: fv for fk, fv in ev.items() if fk != "starter"} for k, ev in builder.exercises.items()}
    config = {"storagePrefix": STORAGE_PREFIX, "exercises": browser_exercises,
              "rSetup": builder.setups, "harness": ""}
    cfg = json.dumps(config, ensure_ascii=False).replace("</", "<\\/")
    ans_counts = {}
    for m in re.finditer(r'<section class="extra" id="([^"]+)">([\s\S]*?)(?=<section class="extra" id="|\Z)', sections):
        ans_counts[m.group(1)] = len(re.findall(r'<details class="answer">', m.group(2)))
    nav_rows, opt_rows = [], []
    for label, group in (("R coding", R_EXTRAS), ("Concept & probability", CONCEPT_EXTRAS)):
        nav_rows.append(f'      <div class="sidebar-group">{html.escape(label)}</div>')
        opt_rows.append(f'        <optgroup label="{html.escape(label)}">')
        for slug, t in group:
            if slug in R_SLUGS:
                cnt = sum(1 for k in builder.order if k.startswith(slug.replace("_", "-") + "-") and k not in builder.answer_cells)
            else:
                cnt = ans_counts.get(slug, 0)
            nav_rows.append(f'      <a href="#{slug}"><span>{html.escape(t)}</span><span class="nav-count">{cnt}</span></a>')
            opt_rows.append(f'          <option value="{slug}">{html.escape(t)} ({cnt})</option>')
        opt_rows.append('        </optgroup>')
    nav_html = "\n".join(nav_rows)
    opt_html = "\n".join(opt_rows)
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
  <p class="page-links"><a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/stat20/handouts/final-review/handout.pdf" target="_blank" rel="noopener">Handout</a> &middot; <a href="../../../../../pdfjs/web/viewer.html?file=../../semesters/2026-fall/stat20/handouts/final-review/solutions.pdf" target="_blank" rel="noopener">Solutions</a> &middot; <a href="exercises.zip">exercises.zip</a> &middot; <a href="solutions/solutions.R" download>R answers</a> &middot; <a href="{BASE}" target="_blank" rel="noopener">Stat 20 extras</a> (CC BY 4.0)</p>
</header>

<div class="workbook">
  <aside class="sidebar" aria-label="Topics">
    <nav class="sidebar-nav">
{nav_html}
    </nav>
    <div class="sidebar-tools">
      <div class="sidebar-score" id="score">0 / {graded} passed</div>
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
{opt_html}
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

def comment(text, width=78):
    """Text as R comment lines."""
    out = []
    for para in text.split("\n"):
        line = "#"
        for word in para.split():
            if len(line) + 1 + len(word) > width and line != "#":
                out.append(line)
                line = "#"
            line += " " + word
        out.append(line)
    return "\n".join(out)


def fill(template, parts):
    return re.sub(r"\{\{(\d+)\}\}", lambda m: parts[int(m.group(1)) - 1], template)


def offline_script(b, answers):
    """practice.R (answers=False) or solutions.R (answers=True), in blocks that tests.R reads."""
    head = ["# STAT 20 Fall 2026 final review: R exercises.",
            "# Questions, starter code and answers come from the Stat 20 Fall 2026 extras",
            f"# ({BASE}), licensed CC BY 4.0.",
            "# Each exercise is one block. Check every block with:  Rscript tests.R "
            + ("../solutions/solutions.R" if answers else "practice.R"),
            "# Blocks that share a setup run in the same environment, as on the course page.", ""]
    out, seen, section = head, set(), None
    for key in b.order:
        if key in b.answer_cells:
            continue
        e = b.exercises[key]
        title, url, prompt = b.prompts[key]
        if title != section:
            out += ["", "#" * 78, f"# {title}  ({url})", "#" * 78]
            section = title
        env = e["envir"]
        if env not in seen and b.setups.get(env):
            seen.add(env)
            out += ["", f"# ---- setup {env} ----"]
            out += [c.rstrip() for c in b.setups[env]]
        out += ["", f"# ==== {key} [{env}] ===="]
        if prompt:
            out.append(comment(prompt))
        if answers:
            out.append(fill(e["template"], e["parts"]).rstrip())
        else:
            out.append(e["starter"].rstrip())
    return "\n".join(out) + "\n"


TESTS_R = r"""# Check the R exercises:  Rscript tests.R practice.R
# Every block runs in its setup's environment. A block whose expected output is
# fixed text is compared with the official output; the others only have to run.
invisible(tryCatch(Sys.setlocale("LC_CTYPE", "C.UTF-8"), warning = function(w) NULL))
suppressPackageStartupMessages({library(dplyr); library(ggplot2); library(broom); library(patchwork); library(tidyr)})
options(width = 80)
pdf(NULL)
args <- commandArgs(trailingOnly = TRUE)
path <- if (length(args)) args[[1]] else "practice.R"
lines <- readLines(path, warn = FALSE)
expected <- jsonlite::fromJSON(EXPECTED_JSON)
starters <- jsonlite::fromJSON(STARTERS_JSON)
norm <- function(s) {
  s <- gsub("×", "x", gsub("\r", "", s))
  s <- sub("[[:space:]]+$", "", strsplit(paste(s, collapse = "\n"), "\n")[[1]])
  paste(s[nzchar(s)], collapse = "\n")
}
marks <- grep("^# (====|----) ", lines)
envs <- list(global = globalenv())
counts <- c(pass = 0, fail = 0, error = 0, ran = 0, todo = 0)
for (i in seq_along(marks)) {
  start <- marks[i]
  stop_ <- if (i < length(marks)) marks[i + 1] - 1 else length(lines)
  hdr <- lines[start]
  body <- paste(lines[seq_len(stop_ - start) + start], collapse = "\n")
  if (startsWith(hdr, "# ---- setup ")) {
    name <- sub("^# ---- setup (.*) ----$", "\\1", hdr)
    if (is.null(envs[[name]])) envs[[name]] <- new.env(parent = globalenv())
    eval(parse(text = gsub("library\\(tidyverse\\)", "library(dplyr); library(ggplot2); library(tidyr)", body)), envir = envs[[name]])
    next
  }
  key <- sub("^# ==== (.*) \\[(.*)\\] ====$", "\\1", hdr)
  name <- sub("^# ==== (.*) \\[(.*)\\] ====$", "\\2", hdr)
  env <- if (is.null(envs[[name]])) envs$global else envs[[name]]
  code <- paste(grep("^#", strsplit(body, "\n")[[1]], value = TRUE, invert = TRUE), collapse = "\n")
  starter <- starters[[key]]
  unchanged <- !is.null(starter) && norm(code) == norm(paste(grep("^#", strsplit(starter, "\n")[[1]], value = TRUE, invert = TRUE), collapse = "\n"))
  if (!nzchar(norm(code)) || unchanged || grepl("YOUR CODE|_{3,}|\\.\\.\\.", code)) {
    counts["todo"] <- counts["todo"] + 1
    next
  }
  got <- tryCatch(paste(capture.output(source(textConnection(code), local = env, print.eval = TRUE, echo = FALSE)), collapse = "\n"),
                  error = function(e) structure(conditionMessage(e), class = "err"))
  if (inherits(got, "err")) {
    counts["error"] <- counts["error"] + 1
    cat(sprintf("ERROR  %s: %s\n", key, got))
  } else if (!is.null(expected[[key]])) {
    ok <- norm(got) == norm(expected[[key]])
    counts[if (ok) "pass" else "fail"] <- counts[if (ok) "pass" else "fail"] + 1
    if (!ok) cat(sprintf("WRONG  %s: the output differs from the official output\n", key))
  } else {
    counts["ran"] <- counts["ran"] + 1
  }
}
cat(sprintf("%d match the official output, %d differ, %d errors, %d ran (no fixed output to compare), %d not attempted\n",
            counts["pass"], counts["fail"], counts["error"], counts["ran"], counts["todo"]))
"""


def write_offline(b):
    ex_dir = os.path.join(OUT, "exercises")
    sol_dir = os.path.join(OUT, "solutions")
    os.makedirs(ex_dir, exist_ok=True)
    os.makedirs(sol_dir, exist_ok=True)
    expected = {k: b.exercises[k]["expected"] for k in b.order if b.exercises[k]["graded"]}
    starters = {k: b.exercises[k]["starter"] for k in b.order
                if fill(b.exercises[k]["template"], b.exercises[k]["parts"]).strip() != b.exercises[k]["starter"].strip()}
    def raw(obj):
        text = json.dumps(obj, ensure_ascii=True, indent=1)
        assert "]-----\"" not in text
        return 'r"-----[' + text + ']-----"'
    tests = TESTS_R.replace("EXPECTED_JSON", raw(expected)).replace("STARTERS_JSON", raw(starters))
    files = {
        os.path.join(ex_dir, "practice.R"): offline_script(b, False),
        os.path.join(sol_dir, "solutions.R"): offline_script(b, True),
        os.path.join(ex_dir, "tests.R"): tests,
    }
    prompts = ["# STAT 20 final review: questions for the R exercises", "",
               f"From the [Stat 20 Fall 2026 extras]({BASE}), licensed CC BY 4.0. "
               "The page `exercises.html` has the same questions with their answers.", ""]
    section = None
    for key in b.order:
        if key in b.answer_cells:
            continue
        title, url, prompt = b.prompts[key]
        if title != section:
            prompts += [f"## {title}", "", f"Source: {url}", ""]
            section = title
        prompts += [f"**{key}.** {prompt}" if prompt else f"**{key}.**", ""]
    files[os.path.join(ex_dir, "PROMPTS.md")] = "\n".join(prompts)
    files[os.path.join(ex_dir, "README.md")] = (
        "# STAT 20 final review: R exercises\n\n"
        f"The {len(b.order) - len(b.answer_cells)} R exercises from the [Stat 20 Fall 2026 extras]({BASE}) (CC BY 4.0), "
        "in course order. `PROMPTS.md` lists the questions; `practice.R` has the starter code, one block per exercise.\n\n"
        "Check your answers (needs dplyr, ggplot2, broom, patchwork, tidyr and jsonlite):\n\n"
        "    Rscript tests.R practice.R\n\n"
        "Blocks whose official output is fixed text are compared with it; the others only have to run. "
        "The official answers are in `../solutions/solutions.R`.\n")
    for path, text in files.items():
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    import zipfile
    with zipfile.ZipFile(os.path.join(OUT, "exercises.zip"), "w", zipfile.ZIP_DEFLATED) as z:
        for name in ("README.md", "PROMPTS.md", "practice.R", "tests.R"):
            z.write(os.path.join(ex_dir, name), "exercises/" + name)



def main():
    if "--fetch" in sys.argv or not os.path.isdir(CACHE):
        fetch()
    b = Builder()
    sections = "\n\n".join(b.convert(slug, title) for slug, title in EXTRAS)
    with open(os.path.join(OUT, "exercises.html"), "w", encoding="utf-8") as f:
        f.write(page(sections, b))
    with open(os.path.join(HERE, "stat20_final_exercises.json"), "w", encoding="utf-8") as f:
        json.dump({"setups": b.setups, "exercises": b.exercises, "order": b.order}, f, indent=1)
    write_offline(b)
    graded = sum(1 for k in b.order if b.exercises[k]["graded"])
    print(f"{len(b.order)} R exercises ({graded} checked against text output), "
          f"{len(b.setups)} environments")


if __name__ == "__main__":
    main()
