"""Shared engine for the per-handout term blocks.

Every handout must define each term it uses or recap it. A course's terms live in
``scripts/terms_data/<course>.py`` as ``Term`` records: the regex that detects a use,
the display name, the anchor slug (``def-<slug>``), the packet that defines the term
(``None`` for a term no packet defines), the source text the ``\\target`` goes in front
of, and the one-line definition.

For each weekly handout, the terms it uses that an earlier packet defines (or that no
packet defines) are listed in its Prerequisites, under one item:

    \\ii\\target{fact-terms}\\textbf{Terms from earlier weeks.}

A final-review packet, which has no Prerequisites, gets the same list as a
``\\section{Definitions}`` before its first section.
"""
from __future__ import annotations

import glob
import importlib
import os
import re
from dataclasses import dataclass

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SEMESTER = os.path.join(REPO_ROOT, "semesters", "2026-fall")
COURSES = ("math54", "math110", "stat20", "cs61a")
FINAL_REVIEWS = {
    "math54": "finals/final-review/handout.tex",
    "math110": "finals/final-review/handout.tex",
    "stat20": "handouts/final-review/handout.tex",
    "cs61a": "handouts/final-review/handout.tex",
}

CODE_ENVS = r"python|py|sql|gleam|scheme|rcode|lstlisting|verbatim|tikzpicture"
ITEM_BLOCK = re.compile(r"  (\\Needspace\{6\\baselineskip\})?\\ii\\target\{fact-terms\}.*?\\end\{itemize\}\n", re.S)
SECTION_BLOCK = re.compile(r"\\section\{Definitions\}\n\\begin\{itemize\}\[itemsep=1pt,topsep=2pt\]\n.*?\\end\{itemize\}\n\n", re.S)


@dataclass(frozen=True)
class Term:
    pattern: str
    name: str
    slug: str | None
    source: str | None
    anchor: str | None
    text: str

    @property
    def regex(self) -> str:
        """The pattern, searched case-insensitively except for TeX macros:
        \\Col matches only the macro \\Col, not \\col or the start of \\color."""
        return re.sub(r"\\\\([A-Za-z]+)", r"(?-i:\\\\\1(?![A-Za-z]))", self.pattern)


def load(course: str):
    return importlib.import_module(f"terms_data.{course}")


def strip_comments(src: str) -> str:
    return re.sub(r"(?<!\\)%.*", "", src)


def searchable(src: str) -> str:
    """Document body without comments, code listings, figures, or link targets."""
    src = strip_comments(src)
    start = src.find(r"\begin{document}")
    src = src[start:] if start >= 0 else src
    src = re.sub(rf"\\begin\{{({CODE_ENVS})\}}.*?\\end\{{\1\}}", "", src, flags=re.S)
    return re.sub(r"\\(xlink|xweek)\{[^{}]*\}\{[^{}]*\}(\{[^{}]*\})?", "", src)


def packet_date(data, packet: str) -> str:
    return data.UNDATED.get(packet, packet)


def defines_locally(term: Term, body: str) -> bool:
    return bool(re.search(r"(\\vocab\{|\\begin\{definition\*?\}\[|\\textbf\{Definition[^}]*\}[^\n]{0,200}\\textbf\{)[^\]}]*("
                          + term.regex + ")", body, re.I))


def needed_terms(course: str, path: str, date: str) -> list[Term]:
    data = load(course)
    raw = SECTION_BLOCK.sub("", ITEM_BLOCK.sub("", open(path, encoding="utf-8").read()))
    body = searchable(raw)
    out = []
    for t in data.TERMS:
        if t.source is not None and packet_date(data, t.source) >= date:
            continue
        if t.slug in data.LA_ONLY and data.LA_ONLY_UNTIL and date >= data.LA_ONLY_UNTIL:
            continue
        if not re.search(t.regex, body, re.I):
            continue
        if defines_locally(t, body):
            continue
        if t.source is not None and re.search(r"def-" + re.escape(t.slug) + r"\}", raw):
            continue  # already linked from this handout's own Prerequisites
        out.append(t)
    return sorted(out, key=lambda t: t.name.lower())


# Course macros a term text may use, with a fallback for handouts whose preamble lacks them.
FALLBACK = {
    "Nul": r"\operatorname{Nul}", "Col": r"\operatorname{Col}", "Row": r"\operatorname{Row}",
    "spn": r"\operatorname{Span}", "rank": r"\operatorname{rank}", "tr": r"\operatorname{tr}",
    "nul": r"\operatorname{null}", "range": r"\operatorname{range}",
}
_TEMPLATES = None


def _template_text() -> str:
    global _TEMPLATES
    if _TEMPLATES is None:
        _TEMPLATES = "".join(open(os.path.join(REPO_ROOT, "templates", n), encoding="utf-8").read()
                             for n in ("evan.sty", "handout.sty", "figure-ink.sty"))
    return _TEMPLATES


def localize(text: str, preamble: str) -> str:
    """Replace course macros that this handout does not define by their fallbacks."""
    defs = preamble + _template_text()
    for macro, fallback in FALLBACK.items():
        if re.search(r"\\" + macro + r"(?![A-Za-z])", text) and not re.search(
                r"\\(newcommand|renewcommand|providecommand|DeclareMathOperator|def)\*?\{?\\" + macro + r"(?![A-Za-z])", defs):
            text = re.sub(r"\\" + macro + r"(?![A-Za-z])", lambda _m: fallback, text)
    return text


def item(course: str, t: Term, preamble: str = "") -> str:
    text = localize(t.text, preamble)
    if t.source is None:
        return f"\\ii \\textbf{{{t.name}}}: {text}"
    return f"\\ii \\xlink{{{course}}}{{{t.source}}}{{def-{t.slug}}}{{\\textbf{{{t.name}}}}}: {text}"


def preamble_of(src: str) -> str:
    return src[:src.find(r"\begin{document}")]


def weekly_handouts(course: str) -> list[tuple[str, str]]:
    data = load(course)
    out = []
    for path in sorted(glob.glob(os.path.join(SEMESTER, course, "handouts", "*", "handout.tex"))):
        packet = os.path.basename(os.path.dirname(path))
        if packet == "final-review":
            continue
        out.append((path, packet_date(data, packet)))
    return out


def render_weekly(course: str, src: str, terms: list[Term]) -> str:
    data = load(course)
    src = ITEM_BLOCK.sub("", src)
    if not terms:
        return src
    i = src.find(r"\section{Prerequisites}")
    if i < 0:
        raise ValueError("handout uses earlier terms but has no Prerequisites section")
    j = src.find(r"\end{enumerate}", i)
    items = "\n".join("    " + item(course, t, preamble_of(src)) for t in terms)
    block = (f"  \\Needspace{{6\\baselineskip}}\\ii\\target{{fact-terms}}\\textbf{{{data.TITLE}.}}\n"
             "  \\begin{itemize}[itemsep=1pt,topsep=2pt]\n" + items + "\n  \\end{itemize}\n")
    return src[:j] + block + src[j:]


def render_review(course: str, src: str, terms: list[Term]) -> str:
    src = SECTION_BLOCK.sub("", src)
    if not terms:
        return src
    items = "\n".join("  " + item(course, t, preamble_of(src)) for t in terms)
    block = "\\section{Definitions}\n\\begin{itemize}[itemsep=1pt,topsep=2pt]\n" + items + "\n\\end{itemize}\n\n"
    i = src.find("\\section{", src.find("\\begin{document}"))
    return src[:i] + block + src[i:]


def anchor_targets(course: str) -> dict[str, str]:
    """Source text with \\target{def-<slug>} placed before each anchor; returns {path: new_text}."""
    data = load(course)
    changed = {}
    for t in data.TERMS:
        if t.source is None or t.anchor is None:
            continue
        path = os.path.join(SEMESTER, course, "handouts", t.source, "handout.tex")
        src = changed.get(path) or open(path, encoding="utf-8").read()
        tag = f"\\target{{def-{t.slug}}}"
        if tag in src:
            continue
        if src.count(t.anchor) != 1:
            raise ValueError(f"{course}: anchor for {t.name!r} occurs {src.count(t.anchor)} times in {t.source}")
        changed[path] = src.replace(t.anchor, tag + t.anchor, 1)
    return changed


def expected(course: str) -> dict[str, str]:
    """Map each affected .tex path to the text it should have."""
    out = anchor_targets(course)
    for path, date in weekly_handouts(course):
        src = out.get(path) or open(path, encoding="utf-8").read()
        out[path] = render_weekly(course, src, needed_terms(course, path, date))
    review = os.path.join(SEMESTER, course, FINAL_REVIEWS[course])
    src = out.get(review) or open(review, encoding="utf-8").read()
    out[review] = render_review(course, src, needed_terms(course, review, "zzzz"))
    return out


def check() -> list[tuple[str, int, str, str]]:
    findings = []
    for course in COURSES:
        try:
            want = expected(course)
        except ValueError as exc:
            findings.append((f"scripts/terms_data/{course}.py", 0, "terms-data", str(exc)))
            continue
        for path, text in want.items():
            if open(path, encoding="utf-8").read() != text:
                rel = os.path.relpath(path, REPO_ROOT).replace(os.sep, "/")
                findings.append((rel, 0, "terms-block-stale",
                                 "term definitions or anchors are out of date; run python -B scripts/terms.py"))
    return findings
