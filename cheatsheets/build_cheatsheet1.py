"""Build the one-sheet (2-side) CS 1342 exam cheat sheet: only what needs memorizing.

    python3 build_cheatsheet1.py
    PYTHONPATH=<weasyprint folder> python3 print_weasy.py cs1342-cheatsheet-1sheet.html cs1342-cheatsheet-1sheet.pdf

Side 1 = exact results (multiple-choice recall). Side 2 = rules, patterns and the analytical recipes.
Every shown result is run with real Python. Uses the same building blocks as the 10-side sheet,
restyled to 2 columns with smaller type; the 10-side sheet itself is not touched.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sheet10_lib as L
from sheet10_lib import side, sec, p, table, ev, code, diagram, finish

L.LINE = 61
L.DOC_TITLE = "CS 1342 Exam Cheat Sheet (1 sheet)"
L.EXTRA_CSS = """
body { font: 7.5pt/1.22 "DejaVu Sans", sans-serif; }
.cols { column-count: 2; column-gap: 0.2in; }
pre { font-size: 7.1pt; line-height: 1.16; margin: 2pt 0; padding: 1.5pt 4pt; }
code { font-size: 7.1pt; padding: 0 1pt; }
h2 { font-size: 8.5pt; margin: 4.5pt 0 1.5pt; padding: 1pt 4pt; border-bottom-width: 1.2pt; }
h2 .num { min-width: 1.9em; }
p { margin: 1.5pt 0; }
th, td { padding: 0.6pt 3pt; }
table { margin: 2pt 0; }
.top b { font-size: 10.5pt; }
"""


def lines(rows):
    """A two-column table without a header row: left = what, right = the fact."""
    table(rows, cls="k", head=False)


# =====================================================================
# SIDE 1 — exact results
# =====================================================================
side(1, "EXACT RESULTS AND DEFINITIONS")

sec("ops", "Operators and numbers", "L01")
p(
    "<b>Order:</b> <code>()</code> → <code>**</code> (right to left) → <code>-x</code> → <code>* / // %</code> → <code>+ -</code> → comparisons → <code>not</code> → <code>and</code> → <code>or</code>"
)
ev(
    [
        ("7 / 2, 8 / 2", "(3.5, 4.0)", "/ always float"),
        ("7 // 2, -7 // 2", "(3, -4)", "rounds DOWN"),
        ("7 % 3, -7 % 3", "(1, 2)"),
        ("7.0 // 2", "3.0"),
        ("2 ** 3 ** 2, -2 ** 2", "(512, -4)"),
        ("10 - 2 * 3 + 4 // 3", "5"),
        ("round(2.5), round(3.5)", "(2, 4)", "to even"),
        ("round(2.567, 2)", "2.57"),
        ("int(3.9), int('42')", "(3, 42)", "cuts"),
        ("int('3.9')", "!ValueError"),
        ("'5' + 3", "!TypeError"),
        ("'ab' * 3", "'ababab'"),
        ("0.1 + 0.2 == 0.3", "False"),
        ("True + True", "2"),
        ("math.sqrt(16)", "4.0", "float"),
        ("5 % 0", "!ZeroDivisionError"),
    ],
    setup="import math",
)

sec("bool", "Comparisons and truthiness", "L01")
ev(
    [
        ("3 < 5 < 4", "False", "3<5 and 5<4"),
        ("5 == 5.0, 5 == '5'", "(True, False)"),
        ("'Z' < 'a', '10' < '9'", "(True, True)", "char by char"),
        ("0 or 'x', 3 and 0", "('x', 0)"),
        ("not 0, not 'no'", "(True, False)"),
    ]
)
p(
    "<b>Falsy:</b> <code>0 0.0 '' [] () {} set() None False</code>. All else truthy (<code>'0'</code> and <code>[0]</code> are True)."
)

sec("str", "Strings", "L02")
p(
    "<code>s = 'Python'</code> indexes 0–5, −6…−1. A slice <b>stops before</b> the end index and never errors; a single index can."
)
ev(
    [
        "s = 'Python'",
        ("s[1:4], s[-3:], s[:2]", "('yth', 'hon', 'Py')"),
        ("s[::2], s[::-1]", "('Pto', 'nohtyP')"),
        ("s[2:99], len(s)", "('thon', 6)"),
        ("s[9]", "!IndexError"),
        ("s[0] = 'J'", "!TypeError", "immutable"),
        ("' a  b '.split()", "['a', 'b']"),
        ("' a  b '.split(' ')", "['', 'a', '', 'b', '']"),
        ("'a,,b'.split(',')", "['a', '', 'b']"),
        ("'-'.join(['a', 'b'])", "'a-b'"),
        ("'  hi  '.strip()", "'hi'", "ends only"),
        ("'banana'.find('z')", "-1"),
        ("'banana'.index('z')", "!ValueError"),
        ("'banana'.replace('a', 'o')", "'bonono'", "ALL"),
        ("'banana'.count('an')", "2"),
        ("'hello world'.title()", "'Hello World'"),
        ("'hELLO'.capitalize()", "'Hello'"),
        ("'4.2'.isdigit()", "False"),
        ("'Fire' in 'firetruck'", "False", "case"),
        ("len('a\\tb')", "3"),
    ]
)
p(
    "<code>s.upper()</code> alone changes nothing: <code>s = s.upper()</code>. <code>input()</code> always returns a <b>str</b>."
)

sec("fmt", "f-string formats", "L02")
ev(
    [
        "x = 1234.5",
        ("f'{x:.2f}|{x:,.2f}'", "'1234.50|1,234.50'"),
        ("f'{x:.0f}|{x:,}'", "'1234|1,234.5'"),
        ("f'[{\"ab\":<5}]'", "'[ab   ]'"),
        ("f'[{\"ab\":>5}]'", "'[   ab]'"),
        ("f'[{\"ab\":^6}]'", "'[  ab  ]'"),
        ("f'{7:03d}|{0.256:.1%}'", "'007|25.6%'"),
        ("f'${2.5 * 3:.2f}'", "'$7.50'"),
    ]
)

sec("list", "Lists, range, tuples", "L03")
table(
    [
        ["Returns <b>None</b>", "Returns a value"],
        [
            "<code>append extend insert remove sort reverse</code>",
            "<code>pop()</code> → item · <code>sorted()</code> → new list · <code>index count len</code>",
        ],
    ]
)
ev(
    [
        "n = [3, 1, 2]",
        "n.append([4, 5])     # ONE item",
        ("len(n), n[-1]", "(4, [4, 5])"),
        "n = [3, 1, 2]",
        ("n.sort(), n", "(None, [1, 2, 3])", "sorts in place"),
        ("n.pop(0), n", "(1, [2, 3])"),
        ("n.remove(9)", "!ValueError"),
        ("[1, 2] + [3], [0] * 3", "([1, 2, 3], [0, 0, 0])"),
        ("list(range(2, 9, 3))", "[2, 5, 8]"),
        ("list(range(5, 0, -2))", "[5, 3, 1]"),
        ("list(range(3, 3))", "[]"),
        ("[x*2 for x in range(4) if x % 2]", "[2, 6]"),
        ("type((5)), type((5,))", "(<class 'int'>, <class 'tuple'>)"),
        ("(1, 2)[0] == 1", "True"),
        ("a, b = (1, 2, 3)", "!ValueError"),
    ]
)
p(
    "<code>random.randint(1, 6)</code> includes 6; <code>range</code> stops before. <code>b = a</code> = same list; <code>a.copy()</code> = new list."
)

sec("dict", "Sets and dictionaries", "L04")
ev(
    [
        ("type({}), len({1, 1, 2})", "(<class 'dict'>, 2)"),
        "a = {1, 2, 3}; b = {2, 3, 4}",
        ("a & b, a - b", "({2, 3}, {1})"),
        ("a | b", "{1, 2, 3, 4}"),
        ("a ^ b", "{1, 4}", "exactly one"),
        ("{1, 2} <= a", "True", "subset"),
        ("a.remove(9)", "!KeyError", "discard: no error"),
        ("a[0]", "!TypeError"),
        "d = {'a': 1}",
        ("d['z']", "!KeyError"),
        ("d.get('z'), d.get('z', 0)", "(None, 0)"),
        ("1 in d, 'a' in d", "(False, True)", "keys only"),
        ("{'k': 1, 'k': 2}", "{'k': 2}", "last wins"),
        ("{[1]: 2}", "!TypeError", "key must be immutable"),
        ("d.pop('a'), d", "(1, {})"),
        ("list({'x': 1, 'y': 2})", "['x', 'y']", "loop = keys"),
        ("dict(zip('ab', [1, 2]))", "{'a': 1, 'b': 2}"),
    ]
)
p(
    "Count: <code>d[k] = d.get(k, 0) + 1</code>. Group: <code>if k not in d: d[k] = []</code> then <code>d[k].append(x)</code>."
)

sec("rx", "Regex (import re)", "L02")
table(
    [
        ["<code>\\d</code> digit", "<code>\\w</code> letter/digit/_", "<code>\\s</code> space"],
        ["<code>.</code> any 1 char", "<code>[ab]</code> a or b", "<code>[^|]</code> not |"],
        ["<code>+</code> 1+", "<code>*</code> 0+", "<code>?</code> 0 or 1"],
        [
            "<code>{4}</code> exactly 4",
            "<code>^</code> start <code>$</code> end",
            "<code>( )</code> group <code>|</code> or",
        ],
    ],
    head=False,
)
ev(
    [
        "t = 'ID 12 PAID; ID 7 UNPAID'",
        ("re.findall(r'\\d+', t)", "['12', '7']", "strings"),
        ("re.findall(r'(\\d+) (PAID|UNPAID)', t)", "[('12', 'PAID'), ('7', 'UNPAID')]"),
        ("re.search(r'(\\d+)', t).group(0, 1)", "('12', '12')"),
        ("re.search(r'xyz', t)", "None"),
        ("re.sub(r'\\d', '#', 'a1b22')", "'a#b##'"),
        ("re.split(r'[;,]\\s*', 'a, b;c')", "['a', 'b', 'c']"),
        ("'PAID' in 'UNPAID'", "True", "use '| PAID |'"),
    ],
    setup="import re",
)
p(
    '<code>None.group()</code> → <b>AttributeError</b>. 0 groups → whole matches; 1 → that group; 2+ → tuples. Use <code>r"..."</code>.'
)

sec("theory", "Theory one-liners", "L01 L07")
lines(
    [
        ["compiler", "whole program first, fast (C, C++)"],
        ["interpreter", "line by line, errors at runtime (Python)"],
        ["Python runs", "<code>.py</code> → bytecode (<code>.pyc</code>) → PVM (hybrid)"],
        ["dynamic typing", "the value has the type; no declarations"],
        ["mutable", "list, dict, set · immutable: int, float, str, bool, tuple"],
        ["module / package", "a <code>.py</code> file / a folder + <code>__init__.py</code>"],
        ["<code>__name__</code>", '<code>"__main__"</code> when run directly'],
        ["history", "Guido van Rossum, 1991, Monty Python"],
    ]
)


# =====================================================================
# SIDE 2 — rules, patterns, recipes
# =====================================================================
side(2, "RULES, PATTERNS AND ANALYTICAL RECIPES")

sec("flow", "Decisions and loops", "L05")
lines(
    [
        ["<code>if/elif/else</code>", "only the <b>first</b> True branch runs; put the strictest test first"],
        ["separate <code>if</code>s", "<b>every</b> one is checked"],
        ["ternary", "<code>a if cond else b</code>"],
        ["<code>break</code>", "leaves the whole loop"],
        ["<code>continue</code>", "skips to the next pass"],
        ["<code>for</code> variable", "keeps its last value after the loop"],
        ["<code>while</code>", "must change its condition, or it is endless"],
    ]
)
code("""
match cmd:
    case "stop" | "quit": ...    # either
    case ("go", n) if n > 0: ... # + guard
    case {"type": t}: ...        # dict key
    case _: ...                  # anything
""")
p("No case matches and no <code>_</code> → nothing happens (no error). First match wins, no fall-through.")
code("""
i = 0
while i < len(q):        # < not <=
    item = q[i]
    i += 1               # BEFORE continue
    if item == "":
        continue
    if item == "STOP":
        break
""")
code("""
x = int(input())         # sentinel: read
while x != -1:
    total += x
    x = int(input())     # read again LAST
""")

sec("fn", "Functions", "L06")
lines(
    [
        ["no <code>return</code>", "the function gives back <code>None</code>"],
        ["<code>return</code>", "ends the function at once (even in a loop)"],
        ["<code>return a, b</code>", "a tuple → <code>x, y = f()</code>"],
        ["defaults", "come last: <code>def f(a, b=1)</code>"],
        ["keyword args", "by name, any order: <code>f(b=2, a=1)</code>"],
        ["<code>*args</code> / <code>**kw</code>", "tuple / dict of extras"],
        ["after a lone <code>*</code>", "keyword-only arguments"],
        ["read a global", "fine"],
        ["change a global", "needs <code>global x</code> (else UnboundLocalError)"],
        ["local name outside", "NameError"],
        ["list passed in", "the caller's list changes"],
        ["type hints", "not checked: <code>f(x: int)</code> accepts anything"],
    ]
)
ev(
    [
        "def f(w, h=2): return w * h",
        ("f(3), f(3, 4), f(h=5, w=1)", "(6, 12, 5)"),
        ("f()", "!TypeError"),
        ("sorted(['bb', 'a'], key=len)", "['a', 'bb']"),
        "pts = [(1, 'b'), (0, 'z')]",
        ("max(pts, key=lambda p: p[1])", "(0, 'z')"),
    ]
)

sec("exc", "try / except / raise", "L07")
diagram("""\
try ─ok─► else ─► finally
 └─error X─► except X ─► finally
rest of try SKIPPED; 1st match runs""")
p(
    '<code>except (A, B) as e:</code> → <code>print(e)</code> shows the message. <code>raise ValueError("msg")</code>. Uncaught error → program stops. '
    "<code>finally</code> runs even after <code>return</code>."
)

sec("err", "Error → typical cause", "L07")
table(
    [
        ["<code>SyntaxError</code>", "missing <code>:</code>, <code>def f(a=1, b)</code>"],
        ["<code>IndentationError</code>", "block not indented"],
        ["<code>NameError</code>", "typo, local used outside"],
        ["<code>TypeError</code>", "<code>'5'+3</code>, tuple/str change, wrong arg count"],
        ["<code>ValueError</code>", "<code>int('x')</code>, <code>remove(9)</code>, unpack count"],
        ["<code>IndexError</code>", "<code>lst[len(lst)]</code>, <code>while i &lt;= len</code>"],
        ["<code>KeyError</code>", "<code>d['missing']</code>, <code>set.remove</code>"],
        ["<code>AttributeError</code>", "<code>None.group()</code>"],
        ["<code>ZeroDivisionError</code>", "<code>/ // %</code> by 0"],
        ["<code>FileNotFoundError</code>", "<code>open(f)</code> missing, mode r"],
        ["<code>UnboundLocalError</code>", "<code>x += 1</code> in def, no <code>global</code>"],
        ["<code>ModuleNotFoundError</code>", "<code>import maths</code>"],
    ],
    cls="k",
    head=False,
)

sec("file", "Files", "L08")
lines(
    [
        ['<code>"r"</code>', "read (default); missing → FileNotFoundError"],
        ['<code>"w"</code>', "<b>erases</b>, then writes"],
        ['<code>"a"</code>', "adds to the end"],
        ["<code>f.write(s)</code>", "str only; adds <b>no</b> <code>\\n</code>"],
        ["<code>f.read()</code>", "whole file, one str"],
        ["read lines", '<code>for line in f:</code> → <code>line.strip().split("|")</code> → <code>int()</code>'],
        ["CSV", '<code>newline=""</code>; values are <b>str</b>; header is row 0'],
        ["JSON", "<code>json.dump(d, f)</code> / <code>json.load(f)</code>; types kept"],
        ["<code>with open(...)</code>", "closes the file automatically"],
    ]
)

sec("lib", "Libraries", "L09")
ev(
    [
        "from itertools import *",
        ("len(list(permutations('abc', 2)))", "6", "order counts"),
        ("len(list(combinations('abc', 2)))", "3"),
        ("len(list(product('ab', 'xyz')))", "6"),
        ("[k for k, g in groupby('aabba')]", "['a', 'b', 'a']", "neighbours only"),
        ("list(map(int, ['4', '5']))", "[4, 5]"),
        ("list(filter(lambda x: x > 1, [1, 2]))", "[2]"),
        ("reduce(lambda a, b: a * b, [2, 3, 4])", "24"),
    ],
    setup="from functools import reduce",
)
table(
    [
        ["<code>%Y</code> 2024", "<code>%m</code> 08", "<code>%d</code> 19"],
        ["<code>%H</code> 14", "<code>%I</code> 02", "<code>%p</code> PM"],
        ["<code>%M</code> min", "<code>%A</code> Monday", "<code>%B</code> August"],
    ],
    head=False,
)
p(
    "<code>strftime</code> date→text · <code>strptime(text, fmt)</code> text→date · <code>(d2 - d1).days</code> · <code>+ timedelta(days=n)</code> · "
    "<code>weekday()</code> Mon = 0 · <code>calendar.isleap(y)</code> · <code>map</code>/<code>filter</code> need <code>list()</code> · "
    "<code>from functools import reduce</code>. NumPy: <code>a * 2</code> works on every item; <code>a[a &gt; 1]</code> filters."
)

sec("recipes", "Analytical recipes (40%: answer 2 of 3)", "")
lines(
    [
        [
            "<b>Trace</b>",
            "table: 1 column per variable, 1 row per pass; check the condition first; copy output exactly",
        ],
        [
            "<b>Bugs</b>",
            'check ① str from input/file/CSV ② off-by-one (range, slice, &lt;=) ③ missing key/index ④ print vs return ⑤ index vs continue ⑥ indent ⑦ "w" erases ⑧ result not saved. Write: line → effect → fix',
        ],
        ["<b>Write</b>", "steps as # comments → structure → loop → ifs → exact output → test by hand"],
        ["<b>Explain</b>", '"X is …, whereas Y is … . For example … . Use X when …"'],
        ["<b>Design</b>", "data structure + why → numbered steps → key function → one call + result"],
        ["<b>What if</b>", "for each change: output / error / endless loop + why, name the line"],
    ]
)


if __name__ == "__main__":
    finish(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cs1342-cheatsheet-1sheet.html"))
