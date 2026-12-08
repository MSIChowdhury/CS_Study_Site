"""Building blocks for the 10-side CS 1342 cheat sheet (see build_cheatsheet10.py).

Every example that shows a result is run with real Python while building; the build
stops if any shown result is wrong or any code line is too wide for its column.
"""

import contextlib
import html
import io
import os
import sys
import tempfile

LINE = 64  # monospace characters that fit across one column
SIDES = {}  # side number -> {"title", "blocks"}
SECTIONS = []  # (number, key, title, lecture)
INDEX = []  # (term, key)
FAILS = []
LONG = []
CHECKED = 0
_cur = None
_count = 0
_heading = None


def esc(s):
    return html.escape(s, quote=False)


def side(n, title):
    global _cur, _count
    _cur = n
    _count = 0
    SIDES[n] = {"title": title, "blocks": []}


def add(s):
    """Add a block; a pending section heading is kept together with it."""
    global _heading
    if _heading:
        # keep the heading with the next block, but never nest one "keep" box in another
        # and never keep a block taller than a column: both make Firefox's print layout loop
        if s.startswith('<div class="keep">'):
            s = '<div class="keep">' + _heading + s[len('<div class="keep">') :]
        elif len(s) < 2500:
            s = f'<div class="keep">{_heading}{s}</div>'
        else:
            s = _heading + s
        _heading = None
    SIDES[_cur]["blocks"].append(s)


def sec(key, title, lec="", what=None, how=None, index=()):
    """A numbered section: heading, then 'What it is' and 'How to use it' lines."""
    global _count, _heading
    _count += 1
    num = f"{_cur}.{_count}"
    SECTIONS.append((num, key, title, lec))
    tag = f'<span class="lec">{esc(lec)}</span>' if lec else ""
    _heading = f'<h2 id="s-{key}"><span class="num">{num}</span> {esc(title)}{tag}</h2>'
    for term in index:
        INDEX.append((term, key))
    intro = ""
    if what:
        intro += f'<p class="what"><b>What it is:</b> {what}</p>'
    if how:
        intro += f'<p class="how"><b>How to use it:</b> {how}</p>'
    if intro:
        add(intro)  # heading + What + How stay together


def p(text):
    add(f"<p>{text}</p>")


def ul(items):
    add("<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>")


def ol(items):
    add("<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>")


def table(rows, cls="", head=True):
    out = [f'<table class="{cls}">']
    for i, r in enumerate(rows):
        tag = "th" if head and i == 0 else "td"
        out.append("<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in r) + "</tr>")
    add("".join(out) + "</table>")


def trap(text):
    add(f'<div class="trap"><b>⚠ Trap:</b> {text}</div>')


def remember(text):
    add(f'<div class="rem"><b>✔ Remember:</b> {text}</div>')


def diagram(text, caption=""):
    width_check(text)
    cap = f'<div class="cap">{caption}</div>' if caption else ""
    add(f'<pre class="diag">{esc(text)}</pre>{cap}')


def svg(markup, caption=""):
    cap = f'<div class="cap">{caption}</div>' if caption else ""
    add(f'<div class="svg">{markup}</div>{cap}')


# ---------------------------------------------------------------- checking
def fail(where, msg):
    FAILS.append(f"{where}: {msg}")


def width_check(text):
    for line in text.splitlines():
        if len(line) > LINE:
            LONG.append(line)


@contextlib.contextmanager
def sandbox(stdin=""):
    old_cwd, old_in = os.getcwd(), sys.stdin
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        sys.stdin = io.StringIO(stdin)
        try:
            yield
        finally:
            sys.stdin = old_in
            os.chdir(old_cwd)


def _capture(src, ns):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(src, ns)
    return buf.getvalue()


def hl(line):
    """Grey out a trailing # comment (not one inside a string)."""
    quote = None
    for i, ch in enumerate(line):
        if quote:
            if ch == quote:
                quote = None
        elif ch in "\"'":
            quote = ch
        elif ch == "#":
            return esc(line[:i]) + f'<span class="cm">{esc(line[i:])}</span>'
    return esc(line)


def ev(items, setup=""):
    """Example lines: `code → result  # why`.

    items: (expr, result) or (expr, result, why)
             result is repr(eval(expr)); the printed text when expr starts with print(;
             or "!ErrorName" when it must raise that error
           "statement"  -> run and shown as plain code (may end in a # comment)
    """
    global CHECKED
    ns = {}
    rows = []
    with sandbox():
        if setup:
            exec(setup, ns)
        for it in items:
            if isinstance(it, str):
                width_check(it)
                try:
                    _capture(it, ns)
                except Exception as e:
                    fail(it, f"statement raised {type(e).__name__}: {e}")
                rows.append((it, None, None))
                continue
            expr, want = it[0], it[1]
            why = it[2] if len(it) > 2 else None
            width_check(expr)
            CHECKED += 1
            try:
                try:
                    compiled = compile(expr, "<sheet>", "eval")
                except SyntaxError:
                    compiled = None
                if compiled is None or expr.startswith("print("):
                    got = _capture(expr, ns).rstrip("\n")
                else:
                    got = repr(eval(compiled, ns))
                if want.startswith("!"):
                    fail(expr, f"expected {want[1:]}, got {got!r}")
                elif got != want:
                    fail(expr, f"expected {want!r}, got {got!r}")
            except Exception as e:
                if not want.startswith("!") or type(e).__name__ != want[1:]:
                    fail(expr, f"raised {type(e).__name__}: {e} (wanted {want})")
            rows.append((expr, want, why))
    # line up the arrows of the short lines; long lines put the arrow right after the code
    fits = [len(c) for c, r, w in rows if r is not None and len(c) <= 30 and len(c) + len(r.lstrip("!")) + 3 <= LINE]
    pad = max(fits, default=0)
    out = []
    for code, res, why in rows:
        if res is None:
            out.append(hl(code))
            continue
        shown = res[1:] if res.startswith("!") else res
        cls = "err" if res.startswith("!") else "r"
        arrow = f'<span class="{cls}">→ {esc(shown)}</span>'
        comment = f'<span class="cm"># {esc(why)}</span>' if why else ""
        if len(code) <= pad:
            line = hl(code) + " " * (pad - len(code) + 1) + arrow
            used = pad + 3 + len(shown)
        elif len(code) + len(shown) + 3 <= LINE:
            line = hl(code) + " " + arrow
            used = len(code) + 3 + len(shown)
        else:
            line = hl(code) + "\n  " + arrow
            used = 4 + len(shown)
        if why:
            width_check("  # " + why)
            if used + len(why) + 4 <= LINE:
                line += "  " + comment
            else:
                line += "\n    " + comment
        out.append(line)
    add('<pre class="ev">' + "\n".join(out) + "</pre>")


def run(src, out=None, stdin="", error=None):
    """A code block whose printed output is checked and shown under it."""
    global CHECKED
    src = src.strip("\n")
    import textwrap

    src = textwrap.dedent(src)
    width_check(src)
    ns = {"__name__": "__main__"}
    got_err = None
    with sandbox(stdin):
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                exec(src, ns)
        except Exception as e:
            got_err = type(e).__name__
            if got_err != error:
                fail(src.splitlines()[0], f"raised {got_err}: {e}")
    got = buf.getvalue().rstrip()
    if out is not None:
        CHECKED += 1
        width_check(out)
        if got != out.strip("\n").rstrip():
            fail(src.splitlines()[0], f"output\n{got}\n--- expected ---\n{out}")
    if error and got_err != error:
        fail(src.splitlines()[0], f"expected {error}, got {got_err}")
    block = '<pre class="code">' + "\n".join(hl(line) for line in src.splitlines()) + "</pre>"
    if out is not None or error:
        shown = esc(out.strip("\n")) if out else ""
        if error:
            shown += ("\n" if shown else "") + f'<span class="err">{error}</span>'
        if stdin:
            block += f'<div class="cap">typed input: {esc(stdin.strip().replace(chr(10), " ⏎ "))}</div>'
        block += f'<pre class="out">{shown}</pre>'
    add(block)


def code(src):
    """Code that is shown but not run (a sketch, NumPy, the clock)."""
    import textwrap

    src = textwrap.dedent(src.strip("\n"))
    width_check(src)
    add('<pre class="code">' + "\n".join(hl(line) for line in src.splitlines()) + "</pre>")


# ---------------------------------------------------------------- page
CSS = r"""
@page { size: 8.5in 11in; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #111; }
body { font: 7.4pt/1.27 "DejaVu Sans", sans-serif; }
.page { width: 8.5in; height: 11in; padding: 0.28in 0.3in 0.22in; overflow: hidden;
        page-break-after: always; break-after: page; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; break-after: auto; }
.top { display: flex; justify-content: space-between; align-items: center; background: #111; color: #fff;
       padding: 4pt 8pt; margin-bottom: 6pt; }
.top b { font-size: 11pt; letter-spacing: .02em; }
.top span { font-size: 8pt; }
.cols { flex: 1; column-count: 2; column-gap: 0.24in; column-fill: auto; column-rule: 0.5pt solid #bbb; min-height: 0; }
.foot { border-top: 0.6pt solid #888; margin-top: 4pt; padding-top: 2pt; font-size: 6.8pt; color: #444;
        display: flex; justify-content: space-between; }
h2 { font-size: 8.6pt; margin: 5pt 0 2pt; padding: 1.5pt 4pt; border-bottom: 1.4pt solid #111; background: #e9e9e9; }
h2 .num { display: inline-block; min-width: 2.1em; font-weight: bold; }
h2 .lec { float: right; font-weight: normal; font-size: 7.6pt; color: #333; padding-top: 1pt; }
p { margin: 2.5pt 0; }
p.what, p.how { margin: 2pt 0; }
ul, ol { margin: 2pt 0; padding-left: 13pt; }
li { margin: 1pt 0; }
code, pre { font-family: "DejaVu Sans Mono", monospace; }
code { font-size: 6.9pt; background: #efefef; padding: 0 1.5pt; white-space: pre-wrap; }
pre { font-size: 7pt; line-height: 1.2; margin: 3pt 0; padding: 2.5pt 4pt; white-space: pre-wrap; break-inside: avoid; }
pre.ev, pre.code { background: #f4f4f4; border-left: 2pt solid #777; }
pre.out { background: #fff; border: 0.6pt dashed #777; margin-top: -2pt; break-before: avoid; }
pre.out::before { content: "output"; float: right; font: 6.4pt sans-serif; color: #777; }
pre.diag { background: #fff; border: 0.6pt solid #999; }
.cap { font-size: 7pt; color: #444; margin: -1pt 0 3pt; }
.svg { text-align: center; margin: 2pt 0; }
.r { color: #0b5d1e; font-weight: bold; }
.err { color: #b00000; font-weight: bold; }
.cm { color: #666; }
.trap { border-left: 2.5pt solid #b00000; background: #fbeeee; padding: 2pt 5pt; margin: 3pt 0; break-inside: avoid; }
.rem { border-left: 2.5pt solid #0b5d1e; background: #edf6ef; padding: 2pt 5pt; margin: 3pt 0; break-inside: avoid; }
table { border-collapse: collapse; width: 100%; margin: 3pt 0; }
tr { break-inside: avoid; }
th, td { border: 0.5pt solid #aaa; padding: 1pt 3pt; vertical-align: top; text-align: left; }
th { background: #e9e9e9; }
table.k td:first-child { white-space: nowrap; }
.keep { break-inside: avoid; }
.index { display: grid; grid-template-columns: 1fr 1fr 1fr; column-gap: 6pt; font-size: 6.9pt; line-height: 1.3; break-inside: avoid; }
.index b { display: inline-block; min-width: 2.2em; }
"""

FIT_JS = r"""
window.__fit = () => [...document.querySelectorAll('.cols')].map((c, i) => {
  const probe = c.cloneNode(true);
  probe.style.cssText = `column-count:1;height:auto;width:${(c.clientWidth - 0.24 * 96) / 2}px;position:absolute;visibility:hidden`;
  document.body.appendChild(probe);
  const used = probe.scrollHeight; probe.remove();
  return { side: i + 1, over: c.scrollWidth > c.clientWidth + 1, fill: +(used / (2 * c.clientHeight)).toFixed(3) };
});
"""

KEY = (
    '<span><b>→ x</b> what Python gives · <b style="color:#b00000">→ Error</b> Python stops · '
    '<span style="color:#666"># why</span> · <b>⚠</b> trap · <b>✔</b> remember · <b>L05</b> = lecture</span>'
)


# A builder can restyle the sheet (e.g. 3 columns for the one-sheet version) without changing the 10-side one.
EXTRA_CSS = ""
DOC_TITLE = "CS 1342 Cheat Sheet (10 sides)"


def build_html():
    parts = []
    total = len(SIDES)
    for n in sorted(SIDES):
        s = SIDES[n]
        sheet = (n + 1) // 2
        parts.append(
            f'<section class="page"><div class="top"><b>SHEET {sheet} · SIDE {n} — {esc(s["title"])}</b>'
            f'<span>CS 1342 Python · side {n} of {total}</span></div>'
            f'<div class="cols">{"".join(s["blocks"])}</div>'
            f'<div class="foot">{KEY}<span>side {n}</span></div></section>'
        )
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        f'<title>{DOC_TITLE}</title><style>{CSS}{EXTRA_CSS}</style></head><body>{"".join(parts)}<script>{FIT_JS}</script></body></html>'
    )


def finish(out_path):
    if LONG:
        FAILS.append("code lines wider than a column:\n    " + "\n    ".join(LONG))
    keys = {k for _, k, _, _ in SECTIONS}
    for term, k in INDEX:
        if k not in keys:
            FAILS.append(f"index term {term!r} points at unknown section {k!r}")
    if FAILS:
        print(f"{len(FAILS)} problem(s):\n")
        for f in FAILS:
            print(" -", f, "\n")
        sys.exit(1)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(build_html())
    print(
        f"All {CHECKED} shown results checked with Python {sys.version.split()[0]}. "
        f"{len(SECTIONS)} sections, {len(INDEX)} index entries. Wrote {out_path}"
    )
