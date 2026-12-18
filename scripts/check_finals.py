"""Check the Fall 2026 study materials. Run with Python 3 and PyMuPDF installed."""

from collections import Counter
from functools import lru_cache
from pathlib import Path
import re
import sqlite3
from urllib.parse import parse_qs, unquote, urlsplit
from zipfile import ZipFile

import pymupdf

ROOT = Path(__file__).resolve().parents[1]
TERM = ROOT / "semesters/2026-fall"
@lru_cache(maxsize=None)
def pdf_index(path):
    with pymupdf.open(path) as doc:
        return len(doc), doc.resolve_names()


def check_page(source, target, page_number):
    count, _ = pdf_index(target)
    if not 1 <= page_number <= count:
        raise ValueError(f"{source} links to page {page_number} of {target} ({count} pages)")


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
        heading = next((h for h in (r"\section{Problem set}", r"\section{Exercises}") if h in tex), None)
        if heading:
            tex = tex.split(heading, 1)[1].split(r"\section{Hints}", 1)[0].split(r"\section*{Hints}", 1)[0]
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
                pattern = r"\\begin\{prob\}\\textbf\{Question (\d+)\."
                n = len(re.findall(pattern, paper))
                if n < 1:
                    raise ValueError(f"No questions in {exam}")
                require_sequence(paper, pattern, n, exam)
                require_sequence(key, r"\\begin\{prob\}\\textbf\{Q(\d+)\.", n, exam)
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
            for name in ("handout.tex", "solutions.tex"):
                text = (review / name).read_text(encoding="utf-8")
                d_count = 20 if course == "math110" else 24
                for n in range(1, d_count + 1):
                    if not re.search(rf"\bD{n}[.\s:({{]", text):
                        raise ValueError(f"Missing D{n} in {review / name}")
                if course == "math54":
                    blocks = re.findall(r"\\begin\{enumerate\}\[label=\\textbf\{T\\arabic\*.*?\\end\{enumerate\}", text, re.S)
                    if sum(block.count(r"\item ") for block in blocks) != 35:
                        raise ValueError(f"Expected 35 true-or-false items in {review / name}")
    if count != {"cs61a": 6, "math54": 5, "math110": 5, "stat20": 2}:
        raise ValueError(f"Unexpected paper count: {count}")
    print("All 18 practice exams have matching question numbers. Cumulative sets and both starter archives checked.")


if __name__ == "__main__":
    check_pdfs()
    check_weekly_keys()
    check_weekly_archives()
    check_sql_key()
    check_final_sets()
    # Each check raises on its first finding. Only a complete run reaches here.
    print("check_finals: 0 findings")

