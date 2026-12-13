"""Build the finals-only GitHub Pages artifact in a new directory."""
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, unquote
import re
import shutil
import sys
import pymupdf
from assemble_review import assemble

TERM = Path("semesters/2026-fall")
FOURIER = TERM / "math54/handouts/2026-11-30-fourier-series"
PILOT = FOURIER / "pilot.pdf"


def section(course, path):
    """Use a section page when the weekly label has no exact equivalent."""
    if course == "stat20":
        return 72 if "11-" in path else 45
    if course == "cs61a":
        return 1
    for words, page in {
        "math54": [("fourier", 78), ("systems-eigenvalue", 68),
                   ("undetermined", 60), ("second-order", 60), ("symmetr", 56),
                   ("orthogon", 44), ("gram-schmidt", 44), ("eigen", 25),
                   ("vector-space", 25), ("basis", 25)],
        "math110": [("svd", 92), ("complexification", 99), ("determinant", 99),
                    ("spectral", 80), ("orthogon", 66), ("inner-product", 66),
                    ("eigen", 37), ("diagonal", 37), ("polynomial", 37),
                    ("dual", 15), ("quotient", 15), ("linear-map", 15)],
    }[course]:
        if words in path:
            return page
    return 1


def public_files():
    yield Path("index.html")
    yield Path(".nojekyll")
    yield PILOT
    yield FOURIER / "solutions.pdf"
    for course in ("math54", "math110", "cs61a", "stat20"):
        folder = TERM / course
        yield folder / "index.html"
        for exam in (folder / "finals").glob("*/*.pdf"):
            if course == "stat20" and exam.parent.name in {"fa25-final", "sp26-final"}:
                continue
            yield exam
        if course in ("stat20", "cs61a"):
            review = folder / "handouts/final-review"
            for name in ["review.pdf", "solutions.pdf", "exercises.html", "exercises.zip"]:
                yield review / name
            for subdir in ["exercises", "solutions"]:
                for path in (review / subdir).rglob("*"):
                    if path.is_file() and path.suffix in {
                        ".R", ".py", ".sql", ".gleam", ".toml", ".md", ".csv"
                    }:
                        yield path


def build(out):
    out.mkdir(parents=True, exist_ok=False)
    for name in ("assets", "pdfjs"):
        shutil.copytree(name, out / name)
    files = set(public_files())
    for path in files:
        (out / path).parent.mkdir(parents=True, exist_ok=True)
        if path.as_posix().endswith("/finals/final-review/handout.pdf"):
            assemble(path.parent.parent, out / path)
        else:
            shutil.copyfile(path, out / path)
        if path.name == "exercises.html":
            text = (out / path).read_text(encoding="utf8")
            (out / path).write_text(text.replace("final-review/handout.pdf", "final-review/review.pdf"), encoding="utf8")
    pdfs = {p for p in files if p.suffix == ".pdf"}
    names = {}
    for path in pdfs:
        with pymupdf.open(out / path) as doc:
            names[path] = set(doc.resolve_names())
    changes = 0
    for path in sorted(pdfs):
        with pymupdf.open(out / path) as doc:
            for page in doc:
                for link in page.get_links():
                    u = urlsplit(link.get("uri", ""))
                    if u.netloc != "aoyun2.github.io" or not u.path.startswith("/berkeley/"):
                        continue
                    target = parse_qs(u.query).get("file", [u.path])[0]
                    target = Path(unquote(target).removeprefix("/berkeley/"))
                    anchor = parse_qs(u.fragment).get("nameddest", [""])[0]
                    if target in files and (not anchor or anchor in names.get(target, set())):
                        if target.suffix == ".html" and u.fragment:
                            assert f'id="{u.fragment}"' in (out / target).read_text(encoding="utf8"), u
                        continue
                    if "handouts" not in target.parts:
                        raise ValueError((path, target, anchor))
                    course = target.parts[2]
                    review = TERM / course / ("finals/final-review/handout.pdf"
                              if course.startswith("math") else "handouts/final-review/review.pdf")
                    dest = PILOT if target.parent == FOURIER and anchor in names[PILOT] else review
                    frag = ("nameddest=" + anchor if anchor in names[dest]
                            else "page=" + str(section(course, target.as_posix())))
                    link["uri"] = ("https://aoyun2.github.io/berkeley/pdfjs/web/viewer.html"
                                   "?file=/berkeley/" + dest.as_posix() + "#" + frag)
                    page.update_link(link)
                    changes += 1
            if doc.is_dirty:
                doc.saveIncr()
    for path in files:
        if path.suffix != ".html":
            continue
        for href in re.findall(r'(?:href|src)="([^"]+)"', (out / path).read_text(encoding="utf8")):
            u = urlsplit(href)
            if u.scheme or not u.path:
                continue
            dest = (out / path.parent / unquote(u.path)).resolve()
            if "file" in parse_qs(u.query):
                dest = (dest.parent / parse_qs(u.query)["file"][0]).resolve()
            assert dest.is_relative_to(out.resolve()) and dest.is_file(), (path, href)
            anchor = parse_qs(u.fragment).get("nameddest", [""])[0]
            if anchor:
                assert anchor in names[dest.relative_to(out.resolve())], (path, href)
    print(f"Staged {len(pdfs)} PDFs. Updated {changes} cross-references.")


if __name__ == "__main__":
    build(Path(sys.argv[1]))
