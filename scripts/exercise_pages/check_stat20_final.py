"""Run every Stat 20 final-review R answer with its official setup and compare
it with the official expected output.  python -B scripts/exercise_pages/check_stat20_final.py"""
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(HERE, "stat20_final_exercises.json")))


def fill(t, parts):
    return re.sub(r"\{\{(\d+)\}\}", lambda m: parts[int(m.group(1)) - 1], t)


def norm(s):
    return "\n".join(l.rstrip() for l in s.replace("×", "x").split("\n") if l.strip())


def run_all():
    keys = data["order"]
    script = ['suppressPackageStartupMessages({library(dplyr); library(ggplot2); library(broom); library(patchwork); library(tidyr)})',
              'options(width = 80); envs <- list(global = globalenv()); res <- list()',
              'pdf(NULL)']
    for name, codes in data["setups"].items():
        if name != "global":
            script.append(f'envs[[{json.dumps(name)}]] <- new.env(parent = globalenv())')
        for c in codes:
            c = c.replace("library(tidyverse)", "library(dplyr); library(ggplot2); library(tidyr)")
            script.append(f'eval(parse(text = {json.dumps(c)}), envir = envs[[{json.dumps(name)}]])')
    for k in keys:
        e = data["exercises"][k]
        code = fill(e["template"], e["parts"])
        env = e["envir"] if e["envir"] in data["setups"] or e["envir"] == "global" else "global"
        script.append(f'res[[{json.dumps(k)}]] <- tryCatch(paste(capture.output(source(textConnection({json.dumps(code)}), '
                      f'local = envs[[{json.dumps(env)}]], print.eval = TRUE, echo = FALSE)), collapse = "\\n"), '
                      f'error = function(e) paste("ERROR:", conditionMessage(e)))')
    out_json = tempfile.mktemp(suffix=".json")
    script.append(f'jsonlite::write_json(res, {json.dumps(out_json)}, auto_unbox = TRUE)')
    with tempfile.NamedTemporaryFile("w", suffix=".R", delete=False) as f:
        f.write("\n".join(script))
    out = subprocess.run(["Rscript", f.name], capture_output=True, text=True)
    if out.returncode:
        print(out.stderr[-3000:])
        sys.exit(1)
    return json.load(open(out_json))


res = run_all()
bad = errors = 0
for k in data["order"]:
    e = data["exercises"][k]
    got = res.get(k, "")
    if isinstance(got, list):
        got = "\n".join(got)
    if got.startswith("ERROR:"):
        errors += 1
        print("ERROR", k, got[:200])
    elif e["graded"] and norm(got) != norm(e["expected"]):
        bad += 1
        print("MISMATCH", k, "\n  got:", norm(got)[:300].replace("\n", " | "), "\n  exp:", norm(e["expected"])[:300].replace("\n", " | "))
print(f"{len(data['order'])} answers run: {errors} errors, {bad} graded mismatches")
sys.exit(1 if bad or errors else 0)
