#!/usr/bin/env python3
"""Scan the prose of LaTeX handouts for machine-writing tells.

Flattens each .tex file to its prose (code listings, figures, math and macros
removed; section titles kept as Markdown headings) and runs the declauding
linter (scripts/prose/declaude_lint.py, MIT, from oaustegard/claude-skills) on
it. Findings are mapped back to .tex line numbers.

    python -B scripts/check_prose.py FILE_OR_DIR [...]

A hit is a candidate, not a verdict: read it against standards/prose-tells.md
and either rewrite the sentence or note in audit.md why it stays.
"""
from __future__ import annotations

import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LINT = os.path.join(HERE, "prose", "declaude_lint.py")

DROP_ENVS = r"py|rcode|sql|plain|lstlisting|gleam|tikzpicture|tikzcd|axis|fig|align\*?|equation\*?|gather\*?|longtable|tabular|tabularx"
INLINE_CODE = re.compile(r"\\(?:pycd|sqlcd|gleamcd|rcd|lstinline)(.)(.*?)\1|\\(?:cd|texttt)\{(?:[^{}]|\{[^{}]*\})*\}")


def flatten(src: str) -> list[str]:
    """Return one prose line per source line (blank where nothing is prose)."""
    t = re.sub(r"(?<!\\)%.*", "", src)
    blank = lambda m: "\n" * m.group().count("\n")
    t = re.sub(r"\\begin\{(" + DROP_ENVS + r")\}.*?\\end\{\1\}", blank, t, flags=re.S)
    t = t.split("\\begin{document}", 1)[-1] if "\\begin{document}" in t else t
    pre = src.split("\\begin{document}", 1)[0].count("\n") if "\\begin{document}" in src else 0
    t = "\n" * pre + t
    t = re.sub(r"\\\[.*?\\\]", lambda m: "X" + "\n" * m.group().count("\n"), t, flags=re.S)
    t = re.sub(r"\$[^$]*\$", "X", t)
    t = INLINE_CODE.sub("CODE", t)
    t = re.sub(r"\\(?:sub)*section\*?\{([^{}]*)\}", lambda m: "## " + m.group(1), t)
    t = re.sub(r"\\(?:begin|end)\{[^}]*\}(?:\[[^\]]*\])?(?:\{[^{}]*\})?", " ", t)
    for _ in range(3):
        t = re.sub(r"\\(?:textbf|emph|textit|vocab|qlink|ilink\{[^{}]*\}|hyperref\[[^\]]*\]|xlink\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}|href\{[^{}]*\}|secref|text)\{([^{}]*)\}", r"\1", t)
    t = re.sub(r"\\(?:target|label|ref|Needspace|vspace|hspace|idea)\*?\{[^{}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z@]+\*?(?:\[[^\]]*\])?", " ", t)
    t = t.replace("~", " ").replace("{", "").replace("}", "").replace("``", '"').replace("''", '"')
    t = t.replace("---", "\u2014").replace("--", "\u2013")
    return t.split("\n")


def rates(text: str) -> str:
    """Rates per 1000 prose words, for information (reference-style.md 7.7 records the references' rates; they are not targets)."""
    body = "\n".join(l for l in text.split("\n") if not l.startswith("## "))
    words = re.findall(r"[A-Za-z']+", body)
    n = max(len(words), 1)
    low = [w.lower() for w in words]
    per = lambda c: 1000 * c / n
    we = sum(w in ("we", "us", "our", "we'll", "we're", "let's") for w in low)
    you = sum(w in ("you", "your", "you'll", "you're", "you've") for w in low)
    lets = sum(w == "let's" for w in low)
    sents = [s for s in re.split(r"(?<=[.!?])\s+", body) if len(re.findall(r"[A-Za-z]+", s)) >= 2]
    q = sum(s.rstrip().endswith("?") for s in sents)
    mean = sum(len(re.findall(r"[A-Za-z']+", s)) for s in sents) / max(len(sents), 1)
    short = sum(len(re.findall(r"[A-Za-z']+", s)) <= 6 for s in sents) / max(len(sents), 1)
    return (f"{n} words: we {per(we):.1f}, you {per(you):.1f}, let's {per(lets):.1f}, questions {per(q):.1f} per 1000; "
            f"mean sentence {mean:.1f} words; {100*short:.0f}% of sentences <= 6 words")


def scan(path: str) -> list[tuple[int, str, str]]:
    src = open(path, encoding="utf-8").read()
    lines = flatten(src)
    # The flattened text keeps the source's line count except where headings added lines.
    out_lines, mapping = [], []
    for i, ln in enumerate(lines):
        out_lines.append(ln)
        mapping.append(i)
    text = "\n".join(out_lines)
    res = subprocess.run([sys.executable, "-B", LINT, "-", "--json", "--no-html", "--statement-headers"],
                         input=text, capture_output=True, text=True)
    try:
        data = json.loads(res.stdout or "{}")
    except json.JSONDecodeError:
        return [(0, "prose-lint-error", res.stderr.strip()[:200])]
    hits = data.get("hits", data if isinstance(data, list) else [])
    found = [(0, "prose-rates", rates(text))]
    for h in hits:
        n = h.get("line", 0)
        cat = h.get("category", "?")
        note = h.get("note", "")
        frag = h.get("match", h.get("text", ""))
        found.append((n, f"prose-tell ({cat}): {note}", str(frag)[:90]))
    return found


def main(argv: list[str]) -> int:
    paths = []
    for a in argv or ["."]:
        if os.path.isdir(a):
            for root, _, files in os.walk(a):
                paths += [os.path.join(root, f) for f in files if f.endswith(".tex")]
        else:
            paths.append(a)
    total = 0
    for p in sorted(paths):
        for n, kind, frag in scan(p):
            print(f"{p}:{n}  {kind}  {frag}")
            total += 1
    print(f"{total} candidates")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
