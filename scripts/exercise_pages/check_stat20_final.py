"""Check the Stat 20 final-review exercises in local R.

python -B scripts/exercise_pages/check_stat20_final.py [--show-focus]

For every R exercise in stat20_final_problems.py, through the same grader the
page and tests.R use (stat20_grader.R):
  - the reference solution must pass, on the data and on every fixture;
  - the blank starter must fail;
  - an answer that types in the reference values must fail when the exercise
    has a fixture (the hidden second dataset);
  - each extra wrong answer listed under "wrong" must fail.
Each section's focus example is re-run and its printed output compared with
the text on the page. Needs Rscript with dplyr, ggplot2, infer, Matching, cobalt.
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stat20_final_problems as P  # noqa: E402


def fill(template, parts):
    return re.sub(r"\{\{(\d+)\}\}", lambda m: parts[int(m.group(1)) - 1], template)


def blank(template):
    return re.sub(r"\{\{\d+\}\}", "", template)


def rstr(s):
    """An R raw string literal holding s."""
    dash = "-"
    while f"]{dash}\"" in s:
        dash += "-"
    return f'r"{dash}[{s}]{dash}"'


def rvec(items):
    return "c(" + ", ".join(rstr(x) for x in items) + ")" if items else 'character(0)'


def exercises():
    for sec in P.SECTIONS:
        for it in sec["items"]:
            if it.get("kind") != "concept":
                yield sec, it


def build_script():
    out = ["suppressPackageStartupMessages({library(Matching); library(cobalt); library(infer); library(ggplot2); library(dplyr)})",
           "options(width = 80)", "pdf(NULL)",
           f"source({rstr(os.path.join(HERE, 'stat20_grader.R'))})",
           ".plain <- function(x) { if (inherits(x, c('lm', 'glm'))) return(coef(x)); if (is.data.frame(x)) { x <- as.data.frame(x); attributes(x) <- list(names = names(x), class = 'data.frame', row.names = seq_len(nrow(x))) }; x }",
           "report <- function(key, case, msgs, want_pass) {",
           "  ok <- if (want_pass) length(msgs) == 0 else length(msgs) > 0",
           "  cat(sprintf('%s\\t%s\\t%s\\t%s\\n', if (ok) 'OK' else 'BAD', key, case, gsub('[\\t\\n]', ' ', paste(msgs, collapse = ' | '))))",
           "}"]
    for sec, it in exercises():
        key = it["key"]
        setup = rvec(P.SETUPS[it["setup"]])
        fixtures = rvec(it.get("fixtures", []))
        targets = rvec(it.get("targets", []))
        tol = it.get("tol", 1e-6)
        check = rstr(it.get("check", ""))
        sol = fill(it["template"], it["parts"])
        args = f"{setup}, {fixtures}, {targets}, {tol}, {check}"
        out.append(f"sol <- {rstr(sol)}")
        out.append(f"report({rstr(key)}, 'reference', .grade(sol, sol, {args}), TRUE)")
        out.append(f"report({rstr(key)}, 'blank starter', .grade({rstr(blank(it['template']))}, sol, {args}), FALSE)")
        for i, w in enumerate(it.get("wrong", [])):
            out.append(f"report({rstr(key)}, 'wrong {i + 1}', .grade({rstr(fill(it['template'], w[0]))}, sol, {args}), FALSE)")
        if it.get("fixtures") and it.get("targets"):
            # Typed-in values: evaluate the reference once, dput each target, use that as the answer.
            out.append(f"re <- .new_env({setup}); invisible(.quiet_run(sol, re))")
            out.append("typed <- paste(vapply(" + targets + ", function(nm) paste(nm, '<-', paste(deparse(.plain(get(nm, re))), collapse = ' ')), ''), collapse = '\\n')")
            out.append(f"report({rstr(key)}, 'typed-in values', .grade(typed, sol, {args}), FALSE)")
    for sec in P.SECTIONS:
        f = sec["focus"]
        out.append(f"fe <- .new_env({rvec(P.SETUPS[f['setup']])})")
        out.append(f"got <- paste(capture.output(source(textConnection({rstr(f['code'])}), local = fe, print.eval = TRUE, echo = FALSE)), collapse = '\\n')")
        out.append(f"want <- {rstr(f['output'])}")
        out.append("norm <- function(s) gsub('\\u00d7', 'x', gsub('[ ]+\\n', '\\n', sub('\\\\s+$', '', s)))")
        out.append(f"cat(sprintf('%s\\t%s\\tfocus\\t%s\\n', if (norm(got) == norm(want)) 'OK' else 'BAD', {rstr(sec['id'])}, if (norm(got) == norm(want)) '' else gsub('\\n', '\\\\\\\\n', got)))")
    return "\n".join(out) + "\n"


def main():
    script = build_script()
    with tempfile.NamedTemporaryFile("w", suffix=".R", delete=False, encoding="utf-8") as f:
        f.write(script)
        path = f.name
    env = dict(os.environ, LC_ALL="C.UTF-8")
    res = subprocess.run(["Rscript", path], capture_output=True, text=True, env=env)
    os.unlink(path)
    lines = [l for l in res.stdout.splitlines() if "\t" in l]
    bad = [l for l in lines if l.startswith("BAD")]
    for l in lines:
        if l.startswith("BAD") or "--show" in sys.argv:
            print(l)
    if res.returncode:
        print(res.stderr[-3000:])
    n_ex = sum(1 for _ in exercises())
    print(f"{n_ex} exercises, {len(lines)} checks, {len(bad)} failed")
    return 1 if bad or res.returncode else 0


if __name__ == "__main__":
    sys.exit(main())
