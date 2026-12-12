"""Check every CS 61A final-review exercise before the page is built.

python -B scripts/exercise_pages/check_cs61a_final.py

- Python: the reference answer passes its examples and extra cases; the empty
  starter does not.
- SQL: the reference answer produces the official rows.
- Gleam: the reference answers compile and pass their tests (needs `gleam`).
- Practice: prints the displayed output of every part, for the answer key.
"""
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cs61a_final_problems as P  # noqa: E402
import cs61a_harness as H  # noqa: E402


def fill(template, parts):
    return re.sub(r"\{\{(\d+)\}\}", lambda m: parts[int(m.group(1)) - 1], template)


def blank(template):
    return re.sub(r"\{\{(\d+)\}\}", lambda m: "", template)


def check_python():
    bad = 0
    for p in P.PYTHON:
        res = H.grade(fill(p["template"], p["parts"]), p.get("extra", ""))
        if res["status"] != "pass":
            bad += 1
            print("PY FAIL", p["key"], res["detail"][:600])
        empty = H.grade(blank(p["template"]).replace("\n\n", "\n    pass\n\n") + "\n    pass\n", p.get("extra", ""))
        if empty["status"] == "pass":
            bad += 1
            print("PY STARTER PASSES", p["key"])
    print(f"python: {len(P.PYTHON) - bad} of {len(P.PYTHON)} ok")
    return bad


def sql_rows(p, sql):
    db = sqlite3.connect(":memory:")
    db.executescript(p["tables"])
    if p.get("setup_extra"):
        db.executescript(p["setup_extra"])
    db.executescript(sql)
    cur = db.execute(f"SELECT * FROM {p['result']}")
    cols = [d[0] for d in cur.description]
    return cols, [list(r) for r in cur.fetchall()]


def rows_match(p, got):
    key = lambda r: [str(x) for x in r]
    if p["order"] == "any":
        return sorted(map(key, got)) == sorted(map(key, p["rows"]))
    if p["order"] == "exact":
        return list(map(key, got)) == list(map(key, p["rows"]))
    i = 0
    for group in p["rows"]:
        chunk = got[i:i + len(group)]
        if sorted(map(key, chunk)) != sorted(map(key, group)):
            return False
        i += len(group)
    return i == len(got)


def check_sql():
    bad = 0
    for p in P.SQL:
        cols, got = sql_rows(p, fill(p["template"], p["parts"]))
        ok = rows_match(p, got) and (p["columns"] is None or [c.lower() for c in cols] == p["columns"])
        if not ok:
            bad += 1
            print("SQL FAIL", p["key"], cols, got)
    print(f"sql: {len(P.SQL) - bad} of {len(P.SQL)} ok")
    return bad


def check_gleam():
    gleam = shutil.which("gleam") or "/tmp/gleam"
    if not os.path.exists(gleam):
        print("gleam: not installed, skipped")
        return 0
    root = tempfile.mkdtemp()
    subprocess.run([gleam, "new", "--skip-git", "--skip-github", "checks"], cwd=root, check=True,
                   capture_output=True)
    proj = os.path.join(root, "checks")
    toml = os.path.join(proj, "gleam.toml")
    text = open(toml).read()
    with open(toml, "w") as f:
        f.write('target = "javascript"\n' + text)
    main_imports, main_lines = [], []
    for p in P.GLEAM:
        mod = "ex_" + p["key"]
        with open(os.path.join(proj, "src", mod + ".gleam"), "w") as f:
            f.write(fill(p["template"], p["parts"]) + "\n")
        main_imports.append(f"import {mod}.{{*}}" if False else f"import {mod}")
        lets, checks = [], []
        for t in p["tests"]:
            if t.startswith("let "):
                lets.append(t)
            else:
                checks.append(t)
        body = []
        for t in lets:
            body.append("  " + re.sub(r"\b(dict)\.", r"\1.", t))
        for i, t in enumerate(checks):
            body.append(f'  io.println(case {qualify(t, p, mod)} {{ True -> "ok {p["key"]} {i}" False -> "FAIL {p["key"]} {i}" }})')
        main_lines.append(f"fn check_{p['key']}() {{\n" + "\n".join(qualify_lets(body, p, mod)) + "\n}")
    main = ["import gleam/io", "import gleam/dict"] + main_imports
    main += main_lines
    main.append("pub fn main() {\n" + "\n".join(f"  check_{p['key']}()" for p in P.GLEAM) + "\n}")
    with open(os.path.join(proj, "src", "checks.gleam"), "w") as f:
        f.write("\n".join(main) + "\n")
    run = subprocess.run([gleam, "run"], cwd=proj, capture_output=True, text=True)
    out = run.stdout + run.stderr
    fails = [l for l in out.splitlines() if l.startswith("FAIL")]
    oks = [l for l in out.splitlines() if l.startswith("ok ")]
    if run.returncode != 0 or fails:
        print(out[-4000:])
    print(f"gleam: {len(oks)} checks ok, {len(fails)} failed, exit {run.returncode}")
    return len(fails) + (run.returncode != 0)


NAMES = re.compile(r"\b([a-z_][a-z0-9_]*)\(")
CTORS = re.compile(r"\b([A-Z][A-Za-z0-9]*)\b")


def exported(p):
    text = fill(p["template"], p["parts"])
    fns = set(re.findall(r"pub fn ([a-z_][a-z0-9_]*)", text))
    ctors = set()
    for body in re.findall(r"pub type \w+ \{(.*?)\n\}", text, re.S):
        ctors |= set(re.findall(r"^\s*([A-Z]\w*)", body, re.M))
    return fns, ctors


def qualify(expr, p, mod):
    fns, ctors = exported(p)
    expr = re.sub(r"(?<![.\w])([a-z_][a-z0-9_]*)\(", lambda m: f"{mod}.{m.group(1)}(" if m.group(1) in fns else m.group(0), expr)
    expr = re.sub(r"(?<![.\w])([A-Z][A-Za-z0-9]*)\b", lambda m: f"{mod}.{m.group(1)}" if m.group(1) in ctors else m.group(0), expr)
    return expr


def qualify_lets(lines, p, mod):
    return [qualify(l, p, mod) if l.strip().startswith("let ") else l for l in lines]


def displayed(setup, expr):
    import contextlib
    import io
    ns = {}
    exec(setup, ns)
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            value = eval(expr, ns)
    except Exception as exc:
        return buf.getvalue() + f"Error ({type(exc).__name__})"
    shown = buf.getvalue()
    if value is not None:
        shown += repr(value)
    return shown.rstrip("\n")


def practice_answers():
    answers = {}
    for q in P.PRACTICE:
        answers[q["key"]] = [displayed(q["setup"], e) for e in q["parts"]]
    return answers


if __name__ == "__main__":
    bad = check_python() + check_sql() + check_gleam()
    for k, v in practice_answers().items():
        print(k, v)
    sys.exit(1 if bad else 0)
