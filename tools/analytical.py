"""Analytical (open-ended) practice problems for the revision site.

The final's analytical section is on paper: 3 open-ended questions, answer 2 (40% of the final).
These problems are educated guesses at that format. Students solve them on paper, then reveal
the model answer, which has a step-by-step explanation, a marking guide and common mistakes.

Run:  python3 tools/analytical.py           (--check: only verify site/js/content/analytical.js is current)
Every program shown in a model answer is run with real Python: its output, its error, the
values in its trace table and any extra checks must all match, or nothing is written.
It writes site/js/content/analytical.js. Edit this file, never the generated one.

Building blocks for a problem's answer (a list, shown in order):
  h("...")                 sub-heading
  p("...")                 paragraph (HTML allowed)
  ul([...]) / ol([...])    bullet / numbered list
  table([head, *rows])     a table (HTML allowed in cells)
  prog(src, out=..., raises=..., stdin=..., checks=[...], hangs=True)
                           code + its output, checked by running it
  trace(src, names, rows, out=...)
                           a trace table: lines of src ending in "# TRACE" record the values of
                           `names` (as repr) after that line runs; the rows must match exactly
  code(src)                code that is shown but not run (a sketch or a single line)
"""

import html
import json
import os
import subprocess
import sys
import tempfile
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(HERE, "..", "site", "js", "content", "analytical.js")

KINDS = {
    "trace": "Trace and explain",
    "bugs": "Find and fix the bugs",
    "write": "Write it on paper",
    "explain": "Explain and compare",
    "design": "Design a solution",
    "whatif": "What if…",
}
LECTURES = {
    1: "L01 Basics",
    2: "L02 Strings & regex",
    3: "L03 Lists & tuples",
    4: "L04 Dicts & sets",
    5: "L05 Control flow",
    6: "L06 Functions",
    7: "L07 Exceptions & modules",
    8: "L08 Files",
    9: "L09 Libraries",
}


def write_or_check(path, text):
    """Write the generated file, or with --check only compare it (exit 1 if it is out of date).

    Returns True when the file was written.
    """
    if "--check" in sys.argv:
        with open(path, encoding="utf-8") as f:
            if f.read() != text:
                sys.exit(f"{os.path.relpath(path)} is out of date: run this generator and commit the result")
        print(f"{os.path.relpath(path)} is up to date")
        return False
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return True


PROBLEMS = []
PAPERS = []
VERIFY = []  # every program the build checked; the site's self-test re-runs them
PROBLEMS_FOUND = []  # build errors


def d(s):
    return textwrap.dedent(s).strip("\n")


# ---------------------------------------------------------------- answer blocks
def h(text):
    return {"h": text}


def p(text):
    return {"p": text}


def ul(items):
    return {"list": items}


def ol(items):
    return {"steps": items}


def table(rows):
    return {"table": rows}


def code(src):
    return {"code": d(src)}


HARNESS = r"""
import io, json, sys
spec = json.loads(sys.stdin.read())
sys.stdin = io.StringIO(spec["stdin"])
out = io.StringIO()
real = sys.stdout
sys.stdout = out
ns = {"__name__": "__main__", "__T": []}
err = None
try:
    exec(compile(spec["code"], "main.py", "exec"), ns)
except BaseException as e:
    err = type(e).__name__
sys.stdout = real
checks = []
for expr in spec["checks"]:
    try:
        checks.append(bool(eval(expr, ns)))
    except Exception as e:
        checks.append("error: " + repr(e))
print(json.dumps({"out": out.getvalue(), "err": err, "checks": checks, "trace": ns["__T"]}))
"""


def execute(src, stdin="", checks=(), timeout=3):
    with tempfile.TemporaryDirectory() as work:
        try:
            r = subprocess.run(
                [sys.executable, "-I", "-c", HARNESS],
                input=json.dumps({"code": src, "stdin": stdin, "checks": list(checks)}),
                capture_output=True,
                text=True,
                cwd=work,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return None
    return json.loads(r.stdout)


def _check(src, label, out=None, raises=None, stdin="", checks=(), hangs=False):
    res = execute(src, stdin, checks)
    if hangs:
        if res is not None:
            PROBLEMS_FOUND.append(f"{label}: expected an endless loop, but it finished")
        return res
    if res is None:
        PROBLEMS_FOUND.append(f"{label}: timed out")
        return None
    if res["err"] != raises:
        PROBLEMS_FOUND.append(f"{label}: raised {res['err']}, expected {raises}")
    if out is not None and res["out"].rstrip("\n") != out.rstrip("\n"):
        PROBLEMS_FOUND.append(f"{label}: printed\n{res['out']}--- expected ---\n{out}")
    if any(c is not True for c in res["checks"]):
        PROBLEMS_FOUND.append(f"{label}: checks {list(zip(checks, res['checks']))}")
    VERIFY.append({"code": src, "stdin": stdin, "out": res["out"], "fails": bool(raises)})
    return res


def prog(src, out=None, raises=None, stdin="", checks=(), hangs=False, label="program"):
    src = d(src)
    blocks = {
        "code": src,
        "check": dict(out=out, raises=raises, stdin=stdin, checks=list(checks), hangs=hangs, label=label),
    }
    shown = []
    if out:
        shown.append(out)
    if raises:
        shown.append(f"{raises} (the program stops here)")
    if hangs:
        shown.append("(never finishes: endless loop)")
    if stdin:
        blocks["stdin"] = stdin
    blocks["out"] = "\n".join(shown) if shown else "(prints nothing)"
    return blocks


def trace(src, names, rows, out=None, stdin="", label="trace"):
    """Trace table checked by recording `names` after every line marked # TRACE."""
    return {"trace_src": d(src), "names": names, "rows": rows, "out": out, "stdin": stdin, "label": label}


def instrument(src, names):
    lines = []
    for line in src.split("\n"):
        if line.rstrip().endswith("# TRACE"):
            clean = line.rstrip()[: -len("# TRACE")].rstrip()
            indent = clean[: len(clean) - len(clean.lstrip())]
            lines.append(clean)
            lines.append(f"{indent}__T.append([repr(v) for v in ({', '.join(names)},)])")
        else:
            lines.append(line)
    return "\n".join(lines)


def strip_marks(src):
    return "\n".join(
        line.rstrip()[: -len("# TRACE")].rstrip() if line.rstrip().endswith("# TRACE") else line
        for line in src.split("\n")
    )


# ---------------------------------------------------------------- problems
def problem(id, kind, lec, mins, title, intro, parts, answer, marks, mistakes, code=None, code_check=None, paper=None):
    """code_check: dict(out=..., raises=..., stdin=..., hangs=...) for the question's own program."""
    PROBLEMS.append(
        dict(
            id=id,
            kind=kind,
            lec=lec,
            mins=mins,
            title=title,
            intro=intro,
            parts=parts,
            answer=answer,
            marks=marks,
            mistakes=mistakes,
            code=d(code) if code else None,
            code_check=code_check,
            paper=paper,
        )
    )


def paper(n, title, ids, note):
    PAPERS.append(dict(n=n, title=title, ids=ids, note=note))


# ================================================================ the problems
exec(open(os.path.join(HERE, "analytical_problems.py"), encoding="utf-8").read())


# ---------------------------------------------------------------- build
def finish_blocks(prob):
    out = []
    for b in prob["answer"]:
        if "check" in b:
            c = b.pop("check")
            _check(b["code"], f"{prob['id']} {c.pop('label')}", **c)
            out.append(b)
        elif "trace_src" in b:
            src = b["trace_src"]
            res = _check(instrument(src, b["names"]), f"{prob['id']} {b['label']}", out=b["out"], stdin=b["stdin"])
            if res is not None:
                VERIFY[-1]["code"] = strip_marks(src)  # the site re-runs it without the recording lines
            # rows are written as repr() strings, e.g. "3", "'ab'", "[1, 2]"
            if res is not None and [list(r) for r in b["rows"]] != res["trace"]:
                PROBLEMS_FOUND.append(
                    f"{prob['id']} {b['label']}: trace rows\n  got      {res['trace']}\n  expected {b['rows']}"
                )
            head = ["Step"] + [f"<code>{html.escape(n)}</code>" for n in b["names"]]
            rows = [[str(i + 1)] + [f"<code>{html.escape(v)}</code>" for v in r] for i, r in enumerate(b["rows"])]
            out.append({"table": [head] + rows})
        else:
            out.append(b)
    return out


def main():
    ids = set()
    for prob in PROBLEMS:
        if prob["id"] in ids:
            PROBLEMS_FOUND.append(f"duplicate id {prob['id']}")
        ids.add(prob["id"])
        if prob["kind"] not in KINDS:
            PROBLEMS_FOUND.append(f"{prob['id']}: unknown kind {prob['kind']}")
        if prob["code"]:
            prob["code"] = strip_marks(prob["code"])
            if prob["code_check"] is not None:
                c = dict(prob["code_check"])
                _check(prob["code"], f"{prob['id']} question code", **c)
        prob["answer"] = finish_blocks(prob)
        prob["points"] = sum(pts for _, pts in prob["marks"])
        prob.pop("code_check")
        if prob["points"] != 20:
            PROBLEMS_FOUND.append(f"{prob['id']}: marking guide adds to {prob['points']}, not 20")
    for pa in PAPERS:
        for i in pa["ids"]:
            if i not in ids:
                PROBLEMS_FOUND.append(f"paper {pa['n']}: unknown problem {i}")
        if len(pa["ids"]) != 3:
            PROBLEMS_FOUND.append(f"paper {pa['n']}: needs exactly 3 problems")
    paper_ids = [i for pa in PAPERS for i in pa["ids"]]
    if len(paper_ids) != len(set(paper_ids)):
        PROBLEMS_FOUND.append("a problem is used in two papers")

    if PROBLEMS_FOUND:
        print("\n\n".join(PROBLEMS_FOUND))
        sys.exit(1)

    data = {
        "kinds": KINDS,
        "lectures": {str(k): v for k, v in LECTURES.items()},
        "problems": PROBLEMS,
        "papers": PAPERS,
        "verify": VERIFY,
    }
    text = (
        "/* Analytical practice problems. Generated by tools/analytical.py, which also runs every program\n"
        "   in the model answers with real Python. Edit tools/analytical_problems.py and run it again. */\n"
        "CS.analytical = " + json.dumps(data, indent=1, ensure_ascii=False) + ";\n"
    )
    if not write_or_check(OUT_FILE, text):
        return
    bank = [x for x in PROBLEMS if not x["paper"]]
    kinds = {k: sum(1 for x in PROBLEMS if x["kind"] == k) for k in KINDS}
    print(
        f"{len(PROBLEMS)} problems ({len(bank)} in the bank, {len(PROBLEMS) - len(bank)} in {len(PAPERS)} papers), "
        f"{len(VERIFY)} programs checked. By type: {kinds}"
    )


main()
