"""Check the Fall 2026 study materials. Run with Python 3 and PyMuPDF installed."""

from collections import Counter
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
import re
import sqlite3
from urllib.parse import parse_qs, unquote, urlsplit
from zipfile import ZipFile

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
TERM = ROOT / "semesters/2026-fall"
MATERIALS = TERM / "finals-review-audit.html"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []
        self.ids = set()
        self.weekly_targets = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for field in ("data-problem", "data-answer"):
            if field in attrs:
                self.weekly_targets.append((field, attrs[field], attrs["href"]))
        self.urls.extend(attrs[k] for k in ("href", "src") if attrs.get(k))


def read_html(path):
    page = Links()
    page.feed(path.read_text(encoding="utf-8"))
    return page


@lru_cache(maxsize=None)
def pdf_index(path):
    with pymupdf.open(path) as doc:
        return len(doc), doc.resolve_names()


def check_page(source, target, page_number):
    count, _ = pdf_index(target)
    if not 1 <= page_number <= count:
        raise ValueError(f"{source} links to page {page_number} of {target} ({count} pages)")


def check_guide():
    markup = MATERIALS.read_text(encoding="utf-8")
    for marker, expected in (("<summary>Check after your attempt</summary>", 23),
                             ("<summary>Printed answer labels (", 39)):
        if markup.count(marker) != expected:
            raise ValueError(f"Expected {expected} guide entries for {marker}")
    guide = read_html(MATERIALS)
    paths = {unquote(urlsplit(url).path) for url in guide.urls}
    for filename in ("handout.pdf", "exam.pdf", "exercises.zip", "exercises.html"):
        for source in TERM.rglob(filename):
            if source.relative_to(TERM).as_posix() not in paths:
                raise ValueError(f"Guide omits {source}")
    check_weekly_targets(guide)
    checked = 0
    for url in guide.urls:
        link = urlsplit(url)
        if link.scheme or link.netloc:
            continue
        target = (MATERIALS.parent / unquote(link.path)).resolve() if link.path else MATERIALS
        if not target.is_file():
            raise ValueError(f"Missing guide target {url}")
        if link.fragment.startswith("page="):
            check_page(MATERIALS, target, int(link.fragment[5:]))
        elif link.fragment and target.suffix == ".html" and link.fragment not in read_html(target).ids:
            raise ValueError(f"Missing section {url}")
        checked += 1
    print(f"Guide: {checked} local links open at existing files, pages or sections.")


def check_weekly_targets(guide):
    pairs = {}
    for role, label, url in guide.weekly_targets:
        link = urlsplit(url)
        target = TERM / unquote(link.path)
        page_number = int(link.fragment.removeprefix("page="))
        expected = "handout.pdf" if role == "data-problem" else "solutions.pdf"
        if target.name != expected or role in pairs.setdefault(target.parent, {}):
            raise ValueError(f"Invalid or repeated weekly link: {url}")
        pairs[target.parent][role] = label
        with pymupdf.open(target) as doc:
            text = doc[page_number - 1].get_text()
        # Some packets print several numbered prompts in a single paragraph.
        pattern = r"(?<!\w)" + re.escape(label).replace(r"\ ", r"\s+") + r"\s*[.(]"
        if not re.search(pattern, text):
            raise ValueError(f"{label} does not occur as a printed label at {url}")
    weekly = {p.parent for p in TERM.glob("*/handouts/*/handout.pdf") if p.parent.name != "final-review"}
    if set(pairs) != weekly:
        raise ValueError("Guide and weekly packet directories differ")
    for directory, roles in pairs.items():
        if len(roles) != 2 or roles["data-problem"] != roles["data-answer"]:
            raise ValueError(f"Guide problem and key labels differ in {directory}")
    print(f"Weekly links: {len(pairs)} pairs have the selected label on both printed pages.")


def check_weekly_archives():
    for archive in TERM.rglob("exercises.zip"):
        if archive.parent.name == "final-review":
            continue
        directory = archive.parent / "exercises"
        with ZipFile(archive) as bundle:
            seen = set()
            for member in bundle.infolist():
                if member.is_dir():
                    continue
                relative = Path(member.filename)
                base = archive.parent if relative.parts[0] in {"solutions", "exercises"} else directory
                source = base / relative
                if source in seen:
                    raise ValueError(f"Duplicate archive member in {archive}: {member.filename}")
                seen.add(source)
                # Windows and Git checkouts can use different newlines for these text files.
                if source.read_bytes().replace(b"\r\n", b"\n") != bundle.read(member).replace(b"\r\n", b"\n"):
                    raise ValueError(f"Archive differs from {source}")
            missing = {p for p in directory.rglob("*") if p.is_file() and "__pycache__" not in p.parts} - seen
            if missing:
                raise ValueError(f"Starter files missing from {archive}: {missing}")
    print("Weekly coding archives match their source files, allowing for text line endings.")


def check_pdf_link(source, annotation, page_count):
    kind = annotation["kind"]
    if kind in (pymupdf.LINK_NAMED, pymupdf.LINK_GOTO):
        if not 0 <= annotation.get("page", -1) < page_count:
            raise ValueError(f"Unresolved internal link in {source}: {annotation}")
        return
    if kind == pymupdf.LINK_LAUNCH:
        name, _, fragment = annotation["file"].partition("#")
        target = source.parent / name
    else:
        link = urlsplit(annotation.get("uri", ""))
        if link.hostname != "aoyun2.github.io":
            return
        name = parse_qs(link.query).get("file", [link.path])[0]
        if not name.startswith("/berkeley/"):
            raise ValueError(f"Unknown project path {name}")
        target = ROOT / name.removeprefix("/berkeley/")
        fragment = link.fragment
    if target.suffix != ".pdf":
        return
    if not target.is_file():
        raise ValueError(f"{source} links to missing PDF {target}")
    if fragment.startswith("nameddest="):
        dest = unquote(fragment.removeprefix("nameddest="))
        if dest not in pdf_index(target)[1]:
            raise ValueError(f"{source} links to missing destination {dest} in {target}")
    if fragment.startswith("page="):
        check_page(source, target, int(fragment[5:]))


def check_pdfs():
    counts = Counter()
    for path in sorted(TERM.rglob("*.pdf")):
        with pymupdf.open(path) as doc:
            if not len(doc) or doc.needs_pass:
                raise ValueError(f"Unreadable PDF: {path}")
            counts["files"] += 1
            for number, page in enumerate(doc, 1):
                counts["pages"] += 1
                raster = page.get_pixmap(matrix=pymupdf.Matrix(.28, .28), colorspace=pymupdf.csGRAY)
                if not page.get_text().strip() or min(raster.samples) > 240:
                    raise ValueError(f"Empty page {number} in {path}")
                for block in page.get_text("blocks"):
                    box = pymupdf.Rect(block[:4])
                    bounds = page.rect + (-1, -1, 1, 1)
                    if not bounds.contains(box):
                        raise ValueError(f"Page {number} in {path} has text outside its margin")
                for annotation in page.get_links():
                    check_pdf_link(path, annotation, len(doc))
    print(f"PDFs: {counts['files']} opened, {counts['pages']} nonblank pages rendered. Local PDF links checked.")


def check_weekly_keys():
    course_counts = Counter()
    for source in sorted(TERM.glob("*/handouts/*/handout.tex")):
        if source.parent.name == "final-review":
            continue
        tex = source.read_text(encoding="utf-8")
        if r"\section{Problem set}" in tex:
            tex = tex.split(r"\section{Problem set}", 1)[1].split(r"\section{Hints}", 1)[0]
            tex = tex.split(r"\section{Proofs of the facts used}", 1)[0]
        elif "tables-sql" in source.parent.name:
            tex = tex[tex.index(r"\textbf{R1 ("):]
        ids = set(re.findall(r"\\textbf\{((?:HW\d+\s+)?[A-Z][a-z]?\d+)(?=[. (])", tex))
        if "tables-sql" in source.parent.name:
            ids.update(f"E{n}" for n in range(1, 10))
        if not ids:
            raise ValueError(f"No problem labels found in {source}")
        with pymupdf.open(source.with_name("solutions.pdf")) as key:
            text = "\n".join(page.get_text() for page in key)
        for label in ids:
            pattern = re.escape(label).replace(r"\ ", r"\s+")
            if not re.search(r"^\s*" + pattern + r"(?=[. (\n])", text, re.MULTILINE):
                raise ValueError(f"Missing printed answer label {label} in {source.parent}")
        course_counts[source.relative_to(TERM).parts[0]] += len(ids)
    print("Weekly problem labels found in keys:", dict(sorted(course_counts.items())))


def check_sql_key():
    directory = TERM / "cs61a/handouts/2026-11-16-tables-sql-aggregation"
    text = (directory / "solutions.tex").read_text(encoding="utf-8")
    cases = {"E1": ["D", "A", "B"], "E5": [("Amy", 9)], "E9": ["B", "D"]}
    with sqlite3.connect(":memory:") as db:
        db.executescript("""
            CREATE TABLE books(title, author, year, pages);
            CREATE TABLE loans(title, member, days);
            INSERT INTO books VALUES ('B','X',2000,300), ('A','X',2000,300), ('D','Y',2001,400);
            INSERT INTO loans VALUES ('A','Zed',9), ('A','Amy',9), (NULL,'Sam',2);
        """)
        for name, expect in cases.items():
            section = text.split(r"\questionlink{" + name + "}", 1)[1]
            query = section.split(r"\begin{sql}", 1)[1].split(r"\end{sql}", 1)[0]
            rows = db.execute(query).fetchall()
            actual = rows if name == "E5" else [row[0] for row in rows]
            if actual != expect:
                raise ValueError(f"Printed {name}: expected {expect}, got {actual}")
        db.execute("DELETE FROM loans")
        section = text.split(r"\questionlink{E5}", 1)[1]
        query = section.split(r"\begin{sql}", 1)[1].split(r"\end{sql}", 1)[0]
        if db.execute(query).fetchall():
            raise ValueError("Printed E5 returns a winner for an empty table")
    print("Printed SQL answers E1, E5 and E9 passed ties, absent loans, a NULL title and an empty table.")


def require_sequence(text, pattern, count, path):
    found = [int(value) for value in re.findall(pattern, text, re.MULTILINE)]
    expected = list(range(1, count + 1))
    if found != expected:
        raise ValueError(f"{path}: expected {expected}, found {found}")


def check_final_sets():
    count = Counter()
    for course in ("cs61a", "math54", "math110", "stat20"):
        for exam in sorted((TERM / course / "finals").glob("*/exam.tex")):
            paper = exam.read_text(encoding="utf-8")
            key = exam.with_name("solutions.tex").read_text(encoding="utf-8")
            if course == "cs61a":
                pattern = r"\\(?:section\*|examsec)\{(\d+)\."
                n = len(re.findall(pattern, paper))
                if n < 1:
                    raise ValueError(f"No questions in {exam}")
                for text in (paper, key):
                    require_sequence(text, pattern, n, exam)
            if course == "math54":
                for text in (paper, key):
                    require_sequence(text, r"\\(?:noindent\\textbf|solhead)\{Question (\d+)[.: }]", 9, exam)
            if course == "math110":
                require_sequence(paper, r"^\\textbf\{(\d+)\. .* \(\d+ points\)\.\}", 6, exam)
                require_sequence(key, r"^\\subsection\*\{(\d+)\.", 6, exam)
                if sum(map(int, re.findall(r"^\\textbf\{\d+\. .* \((\d+) points\)\.\}", paper, re.M))) != 100:
                    raise ValueError(f"Points do not total 100 in {exam}")
            if course == "stat20":
                require_sequence(paper, r"\\begin\{prob\}\\textbf\{Question (\d+)\.", 45, exam)
                require_sequence(key, r"\\begin\{prob\}\\textbf\{Q(\d+)\.", 45, exam)
                for text in (paper, key):
                    require_sequence(text, r"\\begin\{prob\}\\textbf\{Short Answer (\d+) ", 5, exam)
            count[course] += 1
        review = next((TERM / course).glob("*/final-review/handout.tex")).parent
        if course in ("cs61a", "stat20"):
            for name in ("handout.tex", "solutions.tex"):
                text = (review / name).read_text(encoding="utf-8")
                for n in range(1, 17):
                    if not re.search(r"\bP" + str(n) + r"(?=[. (])", text):
                        raise ValueError(f"Missing P{n} in {review / name}")
            with ZipFile(review / "exercises.zip") as archive:
                expected = {p.relative_to(review).as_posix() for p in (review / "exercises").rglob("*")
                            if p.is_file() and "__pycache__" not in p.parts}
                members = {member.filename for member in archive.infolist() if not member.is_dir()}
                if members != expected:
                    raise ValueError(f"Starter archive file list differs in {review}: {members ^ expected}")
                for member in members:
                    if (review / member).read_bytes().replace(b"\r\n", b"\n") != archive.read(member).replace(b"\r\n", b"\n"):
                        raise ValueError(f"Starter archive differs from {member}")
        else:
            if course == "math110":
                for name in ("handout.tex", "solutions.tex"):
                    text = (review / name).read_text(encoding="utf-8")
                    require_sequence(text, r"^\\(?:begin\{prob\}\\textbf|subsection\*)\{R(\d+)\.", 15, review / name)
            for name in ("handout.tex", "drills-solutions.tex"):
                text = (review / name).read_text(encoding="utf-8")
                for n in range(1, 21):
                    if not re.search(r"\bD" + str(n) + r"[.\s:({]", text):
                        raise ValueError(f"Missing D{n} in {review / name}")
                if course == "math54":
                    blocks = re.findall(r"\\begin\{enumerate\}\[label=\\textbf\{T\\arabic\*.*?\\end\{enumerate\}", text, re.S)
                    if sum(block.count(r"\item ") for block in blocks) != 35:
                        raise ValueError(f"Expected 35 true-or-false items in {review / name}")
    if count != {"cs61a": 6, "math54": 4, "math110": 4, "stat20": 3}:
        raise ValueError(f"Unexpected paper count: {count}")
    print("All 17 practice exams have matching question numbers. Cumulative sets and both starter archives checked.")


if __name__ == "__main__":
    check_guide()
    check_pdfs()
    check_weekly_keys()
    check_weekly_archives()
    check_sql_key()
    check_final_sets()

