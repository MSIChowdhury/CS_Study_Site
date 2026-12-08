"""Build the 10-side CS 1342 cheat sheet (5 US Letter sheets, printed double-sided).

    python3 build_cheatsheet10.py                       # check every example, write the HTML
    PYTHONPATH=<weasyprint folder> python3 print_weasy.py cs1342-cheatsheet-10.html cs1342-cheatsheet-10.pdf
    (WeasyPrint 62.3 with pydyf 0.10.0; it also reports how full each side is)

Every section has the same shape: What it is → How to use it → examples (code → result
# why) → ⚠ Trap / ✔ Remember. Side 1 (contents, index, key, top traps) is built last,
because it lists every other side.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sheet10_lib import (
    side,
    sec,
    p,
    ul,
    ol,
    table,
    trap,
    remember,
    diagram,
    svg,
    ev,
    run,
    code,
    SECTIONS,
    add,
    esc,
    finish,
)

# =====================================================================
# SIDE 2 — L01 Basics
# =====================================================================
side(2, "PYTHON BASICS (L01)")

sec(
    "types",
    "Values and types",
    "L01",
    what="every value has a <b>type</b>. The type decides what you can do with it.",
    how="<code>type(x)</code> tells you the type. You never declare it: Python is <b>dynamically typed</b>.",
    index=["type()", "int / float / str / bool / None", "dynamic typing"],
)
table(
    [
        ["Type", "Example", "Plain meaning"],
        ["<code>int</code>", "<code>42</code>, <code>-7</code>", "whole number (any size)"],
        [
            "<code>float</code>",
            "<code>3.5</code>, <code>2.0</code>, <code>1.5e3</code>",
            "decimal number (stored approximately)",
        ],
        ["<code>str</code>", "<code>\"hi\"</code>, <code>'7'</code>", "text, in quotes"],
        ["<code>bool</code>", "<code>True</code>, <code>False</code>", "yes / no (True counts as 1)"],
        ["<code>NoneType</code>", "<code>None</code>", '"no value" (what a function with no return gives)'],
    ]
)
ev(
    [
        ("type(7), type(7.0)", "(<class 'int'>, <class 'float'>)"),
        ("type('7')", "<class 'str'>", "quotes make it text"),
        ("True + True", "2", "True counts as 1"),
        "x = 5",
        "x = 'five'          # allowed: the name just moves",
        ("type(x)", "<class 'str'>"),
    ]
)
p(
    "<b>Indentation</b> (4 spaces) marks a block after a <code>:</code>. Wrong indentation → <code>IndentationError</code>. "
    "Names may use letters, digits and <code>_</code>, can't start with a digit, and are case-sensitive (<code>Total</code> ≠ <code>total</code>)."
)

sec(
    "arith",
    "Arithmetic operators",
    "L01",
    what="the maths symbols. <code>/</code>, <code>//</code> and <code>%</code> are the three kinds of division.",
    how="<code>//</code> = how many whole times, <code>%</code> = what is left over.",
    index=["// floor division", "% remainder", "** power", "/ always float"],
)
ev(
    [
        ("7 / 2", "3.5", "/ always gives a float"),
        ("8 / 2", "4.0", "even when it divides evenly"),
        ("7 // 2", "3", "whole times: 2 fits 3 times in 7"),
        ("7 % 2", "1", "left over: 7 - 3*2"),
        ("-7 // 2", "-4", "// rounds DOWN (toward -inf)"),
        ("-7 % 2", "1", "so -7 = -4*2 + 1"),
        ("7.0 // 2", "3.0", "a float in → a float out"),
        ("2 ** 3", "8", "power"),
        ("2 ** -1", "0.5"),
        ("5 / 0", "!ZeroDivisionError", "also // 0 and % 0"),
    ]
)
remember(
    "Split a number into pieces: <code>total // size</code> = full groups, <code>total % size</code> = leftovers. "
    "An extra group is needed only <code>if leftovers &gt; 0</code>."
)
ev(
    [
        ("950 // 24, 950 % 24", "(39, 14)", "39 full boxes, 14 left"),
        ("3725 // 3600, 3725 % 3600 // 60", "(1, 2)", "1 hour, 2 minutes"),
    ]
)

sec(
    "prec",
    "Operator precedence (which goes first)",
    "L01",
    what="the order Python works out a long expression, like maths (BODMAS).",
    how="when unsure, add brackets: they always go first.",
    index=["precedence", "order of operations"],
)
table(
    [
        ["Order", "Operators"],
        ["1 (first)", "<code>( )</code> brackets"],
        ["2", "<code>**</code> power — works <b>right to left</b>"],
        ["3", "unary <code>-x</code>"],
        ["4", "<code>*  /  //  %</code> (left to right)"],
        ["5", "<code>+  -</code>"],
        ["6", "comparisons <code>&lt; &lt;= == != &gt; &gt;=</code>"],
        ["7, 8, 9 (last)", "<code>not</code>, then <code>and</code>, then <code>or</code>"],
    ],
    cls="k",
)
ev(
    [
        ("10 - 2 * 3 + 4 // 3", "5", "6 and 1 first: 10-6+1"),
        ("2 ** 3 ** 2", "512", "3**2 first, then 2**9"),
        ("-2 ** 2", "-4", "means -(2**2)"),
        ("(-2) ** 2", "4"),
    ]
)

sec(
    "conv",
    "Converting between types",
    "L01",
    what="turning a value into another type, e.g. text from <code>input()</code> into a number.",
    how="<code>int(x)</code>, <code>float(x)</code>, <code>str(x)</code>, <code>round(x, digits)</code>.",
    index=["int() float() str()", "round()", "ValueError (int('x'))", "TypeError ('5' + 3)"],
)
ev(
    [
        ("int('42'), float('2.5')", "(42, 2.5)"),
        ("int(3.9)", "3", "cuts off the decimals, no rounding"),
        ("int('3.9')", "!ValueError", "int() can't read decimal text"),
        ("int(float('3.9'))", "3"),
        ("str(25) + '%'", "'25%'"),
        ("'5' + 3", "!TypeError", "can't add text and a number"),
        ("'ab' * 3", "'ababab'", "str * int repeats"),
        ("round(2.567, 2)", "2.57"),
        ("round(2.5), round(3.5)", "(2, 4)", "halves round to the even number"),
        ("0.1 + 0.2", "0.30000000000000004", "floats are approximate"),
    ]
)
ev(
    [
        "import math",
        ("math.sqrt(16)", "4.0", "always a float"),
        ("math.pi", "3.141592653589793"),
        ("math.floor(2.7), math.ceil(2.1)", "(2, 3)", "round down / up"),
        ("abs(-4), math.factorial(5)", "(4, 120)"),
    ]
)
p(
    "Numbers can be written <code>1_000_000</code> (underscores are ignored) or <code>2.5e3</code> (= 2500.0). Complex numbers use <code>j</code>: <code>abs(3+4j)</code> → <code>5.0</code>."
)

sec(
    "cmp",
    "Comparisons and Boolean logic",
    "L01",
    what="questions that answer <code>True</code> or <code>False</code>.",
    how="<code>==</code> compares, <code>=</code> stores. Combine with <code>and</code> (all true), <code>or</code> (any true), <code>not</code> (flip).",
    index=["== vs =", "and / or / not", "chained comparison", "truthy / falsy"],
)
ev(
    [
        ("5 == 5.0, 5 != '5'", "(True, True)", "an int never equals a str"),
        ("3 < 5 < 4", "False", "means 3<5 and 5<4"),
        ("18 <= 30 <= 26", "False", "range check in one go"),
        ("'Z' < 'a', '10' < '9'", "(True, True)", "text compares letter by letter"),
        ("not 0, not 'no'", "(True, False)"),
        ("0 or 'x', 3 and 0", "('x', 0)", "and/or return a value"),
        ("bool(''), bool('0'), bool([])", "(False, True, False)"),
    ]
)
remember(
    "<b>Falsy</b> (count as False): <code>0  0.0  ''  []  ()  {}  set()  None  False</code>. Everything else is <b>truthy</b>."
)

sec(
    "aug",
    "Variables and augmented assignment",
    "L01",
    what="a variable is a <b>name</b> that points at a value. <code>x += 3</code> is short for <code>x = x + 3</code>.",
    how="<code>+=  -=  *=  /=  //=  %=  **=</code> all update the name in one step.",
    index=["+= -= *=", "print(sep=, end=)"],
)
run(
    """
battery = 80
battery -= 15      # 65
battery *= 2       # 130
battery //= 3      # 43
print(battery)
print("a", "b", sep="-", end="!")
print("c")
""",
    "43\na-b!c",
)
p(
    "<code>print(a, b)</code> puts a space between items; <code>sep=</code> changes it, and <code>end=</code> replaces the newline at the end."
)

# =====================================================================
# SIDE 3 — L02 Strings and f-strings
# =====================================================================
side(3, "STRINGS, input() AND f-STRINGS (L02)")

sec(
    "idx",
    "Indexing and slicing",
    "L02 L03",
    what="picking one character (<code>s[i]</code>) or a piece (<code>s[start:stop:step]</code>). Lists and tuples work the same way.",
    how="indexes start at <b>0</b>; negative indexes count from the end. A slice <b>stops before</b> <code>stop</code>.",
    index=["indexing s[i]", "slicing s[a:b:c]", "reverse s[::-1]", "IndexError"],
)
diagram("""\
 s =   P    y    t    h    o    n
       0    1    2    3    4    5     from the front
      -6   -5   -4   -3   -2   -1     from the back""")
ev(
    [
        "s = 'Python'",
        ("s[0], s[-1]", "('P', 'n')", "first, last"),
        ("s[1:4]", "'yth'", "1, 2, 3 (not 4)"),
        ("s[:2], s[4:]", "('Py', 'on')", "start / end left out"),
        ("s[-3:]", "'hon'", "the last three"),
        ("s[::2]", "'Pto'", "every 2nd character"),
        ("s[::-1]", "'nohtyP'", "reversed"),
        ("s[2:100]", "'thon'", "slices never go out of range"),
        ("s[10]", "!IndexError", "a single index can"),
        ("len(s)", "6"),
    ]
)

sec(
    "smeth",
    "String methods",
    "L02",
    what="built-in actions on text. Each returns a <b>new</b> value; the original string never changes.",
    how="<code>text.method(...)</code>; chain them: <code>name.strip().title()</code>.",
    index=[
        "strip()",
        "split() vs split(' ')",
        "join()",
        "find() vs index()",
        "replace()",
        "upper/lower/title",
        "count()",
        "startswith()",
        "isdigit()",
        "in (substring)",
    ],
)
ev(
    [
        ("'  Hi  '.strip()", "'Hi'", "ends only, not the middle"),
        ("'a,b,,c'.split(',')", "['a', 'b', '', 'c']"),
        ("'  a  b '.split()", "['a', 'b']", "any spaces, ends ignored"),
        ("'  a  b '.split(' ')", "['', '', 'a', '', 'b', '']", "EVERY space"),
        ("'-'.join(['a', 'b', 'c'])", "'a-b-c'", "glue goes between"),
        ("'hello world'.title()", "'Hello World'"),
        ("'hELLO'.capitalize()", "'Hello'"),
        ("'Hi'.upper(), 'Hi'.lower()", "('HI', 'hi')"),
        ("'banana'.count('an')", "2"),
        ("'banana'.find('n')", "2", "first position"),
        ("'banana'.find('z')", "-1", "missing → -1"),
        ("'banana'.index('z')", "!ValueError", "missing → error"),
        ("'banana'.replace('a', 'o')", "'bonono'", "replaces ALL"),
        ("'banana'.replace('a', 'o', 1)", "'bonana'", "only the first 1"),
        ("'pk-101'.startswith('pk')", "True"),
        ("'42'.isdigit(), '4.2'.isdigit()", "(True, False)"),
        ("'7'.zfill(3)", "'007'"),
        ("'fire' in 'firetruck'", "True", "exact, case-sensitive"),
        ("'Fire' in 'firetruck'", "False"),
    ]
)
trap(
    "<code>name.upper()</code> on its own line does nothing useful: the result is thrown away. Save it: <code>name = name.upper()</code>."
)

sec(
    "join",
    "Joining, repeating and special characters",
    "L02",
    what="<code>+</code> joins strings, <code>*</code> repeats them, and backslash codes make special characters.",
    how="<code>\\n</code> new line, <code>\\t</code> tab, <code>\\\\</code> a backslash, <code>\\'</code> a quote inside quotes.",
    index=["\\n newline / \\t tab", "+ and * on strings"],
)
ev(
    [
        ("'Hi' * 3 + '!'", "'HiHiHi!'", "* happens before +"),
        ("len('a\\tb')", "3", "\\t is ONE character"),
        ("print('A\\nB')", "A\nB"),
    ]
)

sec(
    "input",
    "Reading input()",
    "L02",
    what="<code>input()</code> waits for the user to type a line and press Enter.",
    how="it <b>always returns a str</b>. Convert before doing maths.",
    index=["input() returns str", "reading two numbers on one line"],
)
table(
    [
        ["Typed input", "Code", "Result"],
        ["<code>7</code>", "<code>n = int(input())</code>", "the int 7"],
        ["<code>2.5</code>", "<code>x = float(input())</code>", "the float 2.5"],
        ["<code>3 4</code>", "<code>a, b = input().split()</code>", "<code>'3'</code>, <code>'4'</code> (still text!)"],
        ["<code>3 4</code>", "<code>a, b = [int(v) for v in input().split()]</code>", "3, 4"],
        ["<code>Ann, Bo</code>", "<code>names = input().split(', ')</code>", "<code>['Ann', 'Bo']</code>"],
    ]
)
run(
    """
a, b = input().split()
print(a + b, int(a) + int(b))
""",
    "34 7",
    stdin="3 4\n",
)
trap(
    '<code>input("Enter: ")</code> prints its prompt. If the expected output has no prompt, call <code>input()</code> with nothing inside.'
)

sec(
    "fstr",
    "f-strings: printing exactly right",
    "L02",
    what="a string with <code>f</code> in front; anything inside <code>{ }</code> is worked out and inserted.",
    how='<code>f"{value:format}"</code>. The format comes after a colon.',
    index=[
        "f-strings",
        ":.2f two decimals",
        ":, thousands",
        ":<10 :>10 :^10 alignment",
        ":03d zero padding",
        ":.1% percent",
    ],
)
table(
    [
        ["Format", "Means", "Example → result"],
        ["<code>:.2f</code>", "2 decimals", "<code>f'{3.14159:.2f}'</code> → <code>3.14</code>"],
        ["<code>:,</code>", "thousands commas", "<code>f'{1234567:,}'</code> → <code>1,234,567</code>"],
        ["<code>:,.2f</code>", "both", "<code>f'{1234.5:,.2f}'</code> → <code>1,234.50</code>"],
        ["<code>:&lt;8</code>", "left, width 8", "<code>'ab      '</code>"],
        ["<code>:&gt;8</code>", "right, width 8", "<code>'      ab'</code>"],
        ["<code>:^8</code>", "centre, width 8", "<code>'   ab   '</code>"],
        ["<code>:03d</code>", "pad with zeros", "<code>f'{7:03d}'</code> → <code>007</code>"],
        ["<code>:.1%</code>", "as a percent", "<code>f'{0.256:.1%}'</code> → <code>25.6%</code>"],
    ],
    cls="k",
)
ev(
    [
        "p = 1234.5",
        ("f'{p:.2f}'", "'1234.50'"),
        ("f'{p:,.2f}'", "'1,234.50'"),
        ("f'${p * 2:.2f}'", "'$2469.00'", "maths inside { }"),
        ("f'[{\"ab\":<5}][{7:>3}]'", "'[ab   ][  7]'"),
        ("f'{0.256:.1%}'", "'25.6%'"),
    ]
)
run(
    """
items = [("Tea", 2.5), ("Cake", 4)]
for name, price in items:
    print(f"{name:<8}${price:>6.2f}")
print("=" * 15)
""",
    "Tea     $  2.50\nCake    $  4.00\n===============",
)
remember(
    "Calculate with full precision and round only when printing (<code>:.2f</code>). Copy labels, spaces and punctuation from the expected output exactly."
)

# =====================================================================
# SIDE 4 — L02 Regular expressions
# =====================================================================
side(4, "REGULAR EXPRESSIONS (L02) · TOP 12 TRAPS")

sec(
    "rxwhat",
    "What regex is for",
    "L02",
    what="a <b>pattern language</b> for finding and pulling pieces out of text (IDs, prices, emails, dates).",
    how='<code>import re</code>, then write the pattern as a <b>raw string</b> <code>r"..."</code> so backslashes stay as typed.',
    index=["regex: when to use", 'raw string r"..."'],
)
ev([("len('\\n'), len(r'\\n')", "(1, 2)", "raw keeps the backslash")])

sec(
    "rxsym",
    "Pattern building blocks",
    "L02",
    what="each symbol matches a kind of character or says how many.",
    how='combine them left to right: <code>r"\\d{3}-\\d{4}"</code> = 3 digits, a dash, 4 digits.',
    index=["\\d \\w \\s .", "+ * ? {n}", "[abc] [^|]", "^ $ anchors", "( ) groups and |"],
)
table(
    [
        ["Symbol", "Matches", "Example"],
        ["<code>\\d</code>", "one digit 0–9", "<code>\\d\\d</code> → <code>42</code>"],
        ["<code>\\w</code>", "letter, digit or _", "<code>\\w+</code> → a word"],
        ["<code>\\s</code>", "space, tab, newline", "<code>\\s+</code> → a run of spaces"],
        ["<code>.</code>", "any one character", "<code>c.t</code> → cat, cot, c t"],
        ["<code>\\.  \\$  \\|</code>", "a real . $ | (escaped)", "<code>\\$\\d+</code> → $45"],
        ["<code>[abc]</code>", "one of a, b, c", "<code>[aeiou]</code> → a vowel"],
        ["<code>[^|]</code>", "anything except |", "<code>[^|]+</code> → one field"],
        ["<code>+</code>", "1 or more of the thing before", "<code>\\d+</code> → 2024"],
        ["<code>*</code>", "0 or more", "<code>\\s*</code> → maybe spaces"],
        ["<code>?</code>", "0 or 1 (optional)", "<code>colou?r</code>"],
        ["<code>{4}</code>", "exactly 4", "<code>\\d{4}</code> → a year"],
        ["<code>^  $</code>", "start / end of the text", "<code>^ID</code>"],
        ["<code>( )</code>", "a <b>group</b>: the part you want back", "<code>(\\d+) kg</code>"],
        ["<code>a|b</code>", "a or b", "<code>(PAID|UNPAID)</code>"],
    ],
    cls="k",
)

sec(
    "rxfun",
    "The four functions",
    "L02",
    what="<code>search</code> finds the first match, <code>findall</code> finds all, <code>sub</code> replaces, <code>split</code> cuts.",
    how="<code>re.function(pattern, text)</code>; <code>sub</code> also takes the replacement.",
    index=["re.search", "re.findall", "re.sub", "re.split", ".group(0) / .group(1)", "AttributeError (None.group)"],
)
table(
    [
        ["Function", "Gives back", "If nothing matches"],
        ["<code>re.search(p, t)</code>", "a match object (first match)", "<code>None</code>"],
        ["<code>re.findall(p, t)</code>", "a list of strings (or tuples)", "<code>[]</code>"],
        ["<code>re.sub(p, new, t)</code>", "a new string, every match replaced", "the same text"],
        ["<code>re.split(p, t)</code>", "a list of pieces", "<code>[t]</code>"],
    ]
)
ev(
    [
        "import re",
        "t = 'Box: 12 kg, Bag: 7 kg'",
        ("re.findall(r'\\d+', t)", "['12', '7']", "strings, not ints"),
        ("re.findall(r'\\d', 'a12')", "['1', '2']", "no + → one at a time"),
        ("re.findall(r'\\d', 'abc')", "[]"),
        "m = re.search(r'(\\d+) kg', t)",
        ("m.group(0), m.group(1)", "('12 kg', '12')", "0 = whole, 1 = group"),
        ("int(m.group(1)) * 2", "24", "convert before maths"),
        ("re.search(r'xyz', t)", "None"),
        ("re.sub(r'\\d', '#', 'a1b22')", "'a#b##'", "replaces every match"),
        ("re.sub(r'\\s+', ' ', 'a   b')", "'a b'"),
        ("re.split(r'[;,]\\s*', 'a, b;c')", "['a', 'b', 'c']"),
    ]
)
trap(
    "When <code>search</code> finds nothing it returns <code>None</code>, and <code>None.group()</code> → <b>AttributeError</b>. Check first: <code>if m:</code>."
)

sec(
    "rxgrp",
    "Capturing groups with findall",
    "L02",
    what="brackets in the pattern choose which parts come back.",
    how="0 groups → whole matches. 1 group → just that group. 2+ groups → a list of <b>tuples</b>.",
    index=["findall with groups → tuples", "(cat|dog) alternation"],
)
ev(
    [
        "import re",
        "log = '2024 | PAID; 2025 | UNPAID'",
        ("re.findall(r'\\d{4}', log)", "['2024', '2025']", "no groups"),
        ("re.findall(r'(\\d{4}) \\|', log)", "['2024', '2025']", "one group"),
        ("re.findall(r'(\\d+) \\| (PAID|UNPAID)', log)", "[('2024', 'PAID'), ('2025', 'UNPAID')]", "2 groups → tuples"),
        ("re.findall(r'(cat|dog)s?', 'cats and dog')", "['cat', 'dog']", "only the group"),
    ]
)

sec(
    "rxrec",
    "Recipe: parsing |-separated records",
    "L02 L05",
    what="the course's favourite task: lines like <code>ID | name | status | $total</code>.",
    how="either <code>split</code> on the separator, or one regex with a group per field.",
    index=["parsing records with |", "| PAID | vs UNPAID"],
)
run(
    """
import re
records = ["A1 | Ava | PAID | $12.50",
           "A2 | Ben | UNPAID | $8.00",
           "A3 | Cy | PAID | $4.25"]
paid = 0
for r in records:
    if "| PAID |" in r:          # NOT just "PAID"
        m = re.search(r"\\$(\\d+\\.\\d+)", r)
        paid += float(m.group(1))
print(f"Paid: ${paid:.2f}")
rid, name, status, total = records[1].split(" | ")
print(name, status, total[1:])
""",
    "Paid: $16.75\nBen UNPAID 8.00",
)
trap(
    '<code>"PAID" in line</code> is also True for <code>UNPAID</code>. Include the separators (<code>"| PAID |"</code>) or match <code>(PAID|UNPAID)</code> as a group.'
)
ev(
    [
        "import re",
        ("re.findall(r'[^|]+', 'a|bb|c')", "['a', 'bb', 'c']", "[^|]+ = one field"),
        ("bool(re.search(r'^\\d{3}-\\d{4}$', '555-1234'))", "True", "^ $ = whole text"),
        ("bool(re.search(r'^\\d{3}-\\d{4}$', 'x555-1234'))", "False"),
    ]
)


sec(
    "traps",
    "Top 12 traps",
    "",
    what="the mistakes the questions are built around.",
    how="if an answer looks too easy, check this list.",
    index=["top traps"],
)
ev(
    [
        ("-7 // 2, -7 % 2", "(-4, 1)", "// rounds down"),
        ("7 / 7", "1.0", "/ always gives a float"),
        ("round(2.5)", "2", "halves go to even"),
        ("[3, 1].sort()", "None", "sort() returns None"),
        ("'Hi'.upper() == 'Hi'", "False", "new string; 'Hi' unchanged"),
        ("'PAID' in 'UNPAID'", "True", "check '| PAID |'"),
        ("type({})", "<class 'dict'>", "empty set = set()"),
        ("'5' + 3", "!TypeError", "input() gives a str"),
        ("{'a': 1}['b']", "!KeyError", "use .get or in"),
        ("[1, 2][2]", "!IndexError", "last index = len - 1"),
        ("list(range(1, 4))", "[1, 2, 3]", "stop not included"),
        ("print(print('x'))", "x\nNone", "no return → None"),
    ]
)
p(
    'Also: <code>continue</code> before <code>i += 1</code> → endless loop (7.7); <code>count += 1</code> in a function without <code>global</code> → UnboundLocalError (8.5); <code>"w"</code> erases the file (9.4).'
)

# =====================================================================
# SIDE 5 — L03 Lists and tuples
# =====================================================================
side(5, "LISTS AND TUPLES (L03)")

sec(
    "list",
    "Lists: what they are",
    "L03",
    what="an <b>ordered</b>, <b>changeable</b> collection. It can hold mixed types and duplicates.",
    how="square brackets: <code>[1, 'a', 2.5]</code>. Index and slice exactly like strings.",
    index=["list basics", "list() / [0] * 3"],
)
ev(
    [
        ("list('abc')", "['a', 'b', 'c']"),
        ("list(range(4))", "[0, 1, 2, 3]"),
        ("[0] * 3", "[0, 0, 0]"),
        ("[1, 2] + [3]", "[1, 2, 3]"),
        ("len([4, 9, 1]), sum([4, 9, 1])", "(3, 14)"),
        ("min([4, 9, 1]), max([4, 9, 1])", "(1, 9)"),
        ("3 in [1, 2, 3]", "True"),
    ]
)

sec(
    "lmeth",
    "List methods: what each returns",
    "L03",
    what="actions that <b>change the list itself</b>. Most of them return <code>None</code>.",
    how="<code>lst.method(...)</code> on its own line. Don't write <code>lst = lst.append(x)</code>.",
    index=[
        "append vs extend",
        "insert()",
        "pop() vs remove()",
        "sort() vs sorted()",
        "reverse()",
        "index() / count()",
        "del lst[i]",
    ],
)
table(
    [
        ["Method", "Does", "Returns"],
        ["<code>append(x)</code>", "adds x as <b>one</b> item at the end", "None"],
        ["<code>extend([x, y])</code>", "adds <b>each</b> item at the end", "None"],
        ["<code>insert(i, x)</code>", "puts x at index i, shifts the rest right", "None"],
        ["<code>remove(x)</code>", "deletes the first x <b>by value</b> (ValueError if missing)", "None"],
        ["<code>pop()</code> / <code>pop(i)</code>", "deletes the last / index i item", "<b>that item</b>"],
        ["<code>sort()</code>", "sorts in place (<code>reverse=True</code> for high→low)", "None"],
        ["<code>reverse()</code>", "reverses in place", "None"],
        ["<code>index(x)</code>, <code>count(x)</code>", "position of x / how many x", "an int"],
        ["<code>sorted(lst)</code>", "<i>function</i>: a new sorted list", "<b>new list</b>"],
        ["<code>del lst[i]</code>", "<i>statement</i>: delete by index", "—"],
    ]
)
ev(
    [
        "n = [3, 1, 2]",
        "n.append([4, 5])    # ONE item: a nested list",
        ("n", "[3, 1, 2, [4, 5]]"),
        "n.pop()",
        "n.extend([4, 5])    # each item separately",
        ("n", "[3, 1, 2, 4, 5]"),
        ("n.pop(0), n", "(3, [1, 2, 4, 5])", "pop returns the item"),
        ("print(n.sort())", "None", "sorts in place, returns None"),
        ("n", "[1, 2, 4, 5]"),
        ("sorted([3, 1, 2], reverse=True)", "[3, 2, 1]"),
        ("n.remove(9)", "!ValueError", "9 is not in the list"),
        ("n[10]", "!IndexError"),
    ]
)
trap(
    "Removing items from a list <b>while looping over it</b> skips items. Build a new list instead: <code>[x for x in lst if x &gt;= 0]</code>."
)

sec(
    "lloop",
    "Looping over a list",
    "L03 L05",
    what="three ways to visit every item, depending on what you need.",
    how="value only → <code>for x in lst</code>; index too → <code>range(len(lst))</code> or <code>enumerate</code>.",
    index=["for x in list", "enumerate()", "range(len(lst))"],
)
run(
    """
temps = [28, 33, 31]
for t in temps:                       # the values
    print(t, end=" ")
print()
for i in range(len(temps)):           # the positions
    print(f"Day {i + 1}: {temps[i]}")
for i, t in enumerate(temps):         # both
    print(i, t, end=" | ")
""",
    "28 33 31 \nDay 1: 28\nDay 2: 33\nDay 3: 31\n0 28 | 1 33 | 2 31 |",
)
trap(
    "Changing the loop variable (<code>t = t + 1</code>) does <b>not</b> change the list. Use <code>temps[i] = ...</code> to change an item."
)

sec(
    "comp",
    "List comprehensions",
    "L03",
    what="a one-line way to <b>build a new list</b> from another one.",
    how="<code>[expression for item in list if condition]</code>. The <code>if</code> part is optional.",
    index=["list comprehension", "comprehension with if/else"],
)
ev(
    [
        ("[x * x for x in range(5)]", "[0, 1, 4, 9, 16]"),
        ("[x for x in [5, -2, 8] if x > 0]", "[5, 8]", "a filter"),
        ("[w.upper() for w in ['a', 'b']]", "['A', 'B']"),
        ("['even' if x % 2 == 0 else 'odd' for x in [1, 2]]", "['odd', 'even']", "if/else goes FIRST"),
    ]
)

sec(
    "range",
    "range() and random",
    "L03",
    what="<code>range</code> makes a sequence of whole numbers; <code>random.randint</code> picks one at random.",
    how="<code>range(stop)</code>, <code>range(start, stop)</code>, <code>range(start, stop, step)</code>; <b>stop is never included</b>.",
    index=["range(start, stop, step)", "random.randint(a, b)"],
)
ev(
    [
        ("list(range(5))", "[0, 1, 2, 3, 4]"),
        ("list(range(2, 9, 3))", "[2, 5, 8]"),
        ("list(range(5, 0, -2))", "[5, 3, 1]", "counting down"),
        ("list(range(3, 3))", "[]", "empty: start = stop"),
    ]
)
remember(
    "<code>random.randint(1, 6)</code> includes <b>both</b> 1 and 6 (unlike <code>range</code>). Needs <code>import random</code>."
)

sec(
    "nested",
    "Nested lists (tables)",
    "L03",
    what="a list of lists, like rows of a table.",
    how="<code>grid[row][col]</code>: first pick the row, then the column.",
    index=["nested lists grid[r][c]"],
)
ev(
    [
        "grid = [[1, 2, 3], [4, 5, 6]]",
        ("grid[1]", "[4, 5, 6]", "row 1"),
        ("grid[1][0]", "4", "row 1, column 0"),
        ("len(grid), len(grid[0])", "(2, 3)", "rows, columns"),
    ]
)

sec(
    "tuple",
    "Tuples",
    "L03",
    what="like a list but <b>immutable</b>: it can never change. Used for fixed records like coordinates.",
    how="round brackets, or just commas: <code>t = (4, 5)</code>. A one-item tuple needs a comma: <code>(5,)</code>.",
    index=["tuple basics", "(5,) one-item tuple", "unpacking a, b = t", "swap a, b = b, a"],
)
ev(
    [
        "t = (4, 5, 6)",
        ("t[0], t[-1], t[1:]", "(4, 6, (5, 6))"),
        ("t[0] = 9", "!TypeError", "tuples can't change"),
        ("type((5)), type((5,))", "(<class 'int'>, <class 'tuple'>)", "the comma makes it"),
        ("(1, 2) + (3,)", "(1, 2, 3)"),
        "a, b, c = t       # unpacking: one name per item",
        "x, *rest = t      # *rest takes what is left",
        ("x, rest", "(4, [5, 6])"),
        "a, b = 1, 2",
        "a, b = b, a       # swap in one line",
        ("a, b", "(2, 1)"),
        ("p, q = t", "!ValueError", "3 items, 2 names"),
    ]
)


# =====================================================================
# SIDE 6 — L04 Sets and dictionaries
# =====================================================================
side(6, "SETS AND DICTIONARIES (L04)")

sec(
    "set",
    "Sets",
    "L04",
    what='an <b>unordered</b> collection with <b>no duplicates</b>. Fast for "is this in it?". (<code>frozenset</code> = a set that can\'t change.)',
    how="<code>{1, 2, 3}</code> or <code>set(a_list)</code>. An empty set is <code>set()</code> — <code>{}</code> is an empty dict!",
    index=["set basics", "{} vs set()", "add / remove / discard", "frozenset"],
)
ev(
    [
        ("{3, 1, 3, 2}", "{1, 2, 3}", "duplicates dropped"),
        ("len(set('banana'))", "3", "b, a, n"),
        ("type({}), type(set())", "(<class 'dict'>, <class 'set'>)"),
        "s = {1, 2}",
        "s.add(2)          # already there: nothing happens",
        "s.update([7, 8])  # add several",
        "s.discard(42)     # missing: no error",
        ("s.remove(42)", "!KeyError", "missing: error"),
        ("s[0]", "!TypeError", "no order, so no index"),
    ]
)

sec(
    "setops",
    "Set operations",
    "L04",
    what="compare two sets like in maths (Venn diagrams).",
    how="<code>a &amp; b</code> both · <code>a | b</code> either · <code>a - b</code> only in a · <code>a ^ b</code> in exactly one.",
    index=["& | - ^ set operators", "subset <= / superset >="],
)
svg("""<svg width="300" height="96" viewBox="0 0 300 96" xmlns="http://www.w3.org/2000/svg" font-family="DejaVu Sans" font-size="9">
<circle cx="120" cy="40" r="34" fill="#ddd" fill-opacity=".7" stroke="#111"/><circle cx="180" cy="40" r="34" fill="#bbb" fill-opacity=".6" stroke="#111"/>
<text x="84" y="10" font-weight="bold">a</text><text x="210" y="10" font-weight="bold">b</text>
<text x="92" y="44">a - b</text><text x="137" y="44" font-weight="bold">a &amp; b</text><text x="183" y="44">b - a</text>
<text x="150" y="88" text-anchor="middle" font-size="8.5">a | b = all of it  ·  a ^ b = the two outer parts</text></svg>""")
ev(
    [
        "a = {1, 2, 3}",
        "b = {2, 3, 4}",
        ("a & b, a | b", "({2, 3}, {1, 2, 3, 4})"),
        ("a - b, b - a", "({1}, {4})"),
        ("a ^ b", "{1, 4}"),
        ("{1, 2} <= a, a >= {9}", "(True, False)", "subset / superset"),
        ("sorted(a | b)", "[1, 2, 3, 4]", "sorted() → a list"),
    ]
)

sec(
    "dict",
    "Dictionaries: key → value",
    "L04",
    what="pairs of <b>key → value</b>, like a word and its meaning. Keys are unique.",
    how="<code>d[key]</code> reads (error if missing); <code>d.get(key, default)</code> reads safely.",
    index=["dict basics", "d[key] vs d.get()", "KeyError", "in checks keys"],
)
ev(
    [
        "d = {'tea': 2, 'cake': 4}",
        ("d['tea']", "2"),
        ("d['coffee']", "!KeyError", "missing key"),
        ("d.get('coffee')", "None"),
        ("d.get('coffee', 0)", "0", "default when missing"),
        ("'tea' in d, 2 in d", "(True, False)", "in checks KEYS only"),
        ("{'a': 1, 'a': 2}", "{'a': 2}", "same key: last wins"),
        ("{[1]: 'x'}", "!TypeError", "keys must be immutable"),
    ]
)
remember("Before <code>d[key]</code>, check <code>if key in d:</code> — or use <code>d.get(key, default)</code>.")

sec(
    "dchange",
    "Changing and looping over a dictionary",
    "L04 L05",
    what="add, change, remove pairs; visit every pair.",
    how="<code>d[k] = v</code> adds or overwrites; <code>for k, v in d.items():</code> loops over pairs.",
    index=["d[k] = v / update / del / pop", "keys() values() items()", "zip() into dict"],
)
ev(
    [
        "d = {'a': 1, 'b': 2}",
        "d['c'] = 3              # add",
        "d.update({'a': 9})      # overwrite / add many",
        "del d['b']              # remove",
        ("d", "{'a': 9, 'c': 3}"),
        ("d.pop('c'), d", "(3, {'a': 9})", "pop returns the value"),
        ("list({'x': 1, 'y': 2})", "['x', 'y']", "looping gives KEYS"),
        ("list({'x': 1}.items())", "[('x', 1)]"),
        ("dict(zip(['x', 'y'], [1, 2]))", "{'x': 1, 'y': 2}", "pair two lists"),
    ]
)

sec(
    "drecipe",
    "Recipes: counting and grouping",
    "L04",
    what="the two dictionary patterns that appear again and again.",
    how="count: <code>d[k] = d.get(k, 0) + 1</code>. Group: make an empty list the first time, then append.",
    index=["counting with a dict", "grouping into lists", "nested dicts d[a][b]"],
)
run(
    """
words = "a b a c a".split()
counts = {}
for w in words:
    counts[w] = counts.get(w, 0) + 1
print(counts)

pairs = [("Ava", "CS"), ("Ben", "MATH"), ("Cy", "CS")]
by_course = {}
for name, course in pairs:
    if course not in by_course:
        by_course[course] = []   # first time: empty
    by_course[course].append(name)
print(by_course)
campus = {"A": {"rooms": 12}}
print(campus["A"]["rooms"])   # one [ ] per level
""",
    "{'a': 3, 'b': 1, 'c': 1}\n{'CS': ['Ava', 'Cy'], 'MATH': ['Ben']}\n12",
)

sec(
    "mut",
    "Mutable vs immutable · alias vs copy",
    "L01 L03",
    what="<b>mutable</b> = can be changed in place (list, dict, set). <b>Immutable</b> = can never change (int, float, str, bool, tuple).",
    how="<code>b = a</code> gives the <b>same</b> object a second name (an <b>alias</b>). <code>a.copy()</code> makes a separate one.",
    index=["mutable / immutable", "alias vs copy (b = a)", ".copy()"],
)
diagram("""\
b = a          a ─┐
               b ─┴─► [1, 2, 3]   one list, two names
c = a.copy()   c ───► [1, 2, 3]   a separate list""")
ev(
    [
        "a = [1, 2]",
        "b = a",
        "c = a.copy()",
        "b.append(3)     # changes the ONE shared list",
        ("a, c", "([1, 2, 3], [1, 2])"),
        "s = 'hi'",
        "t = s + '!'        # a NEW string; s is untouched",
        ("s, t", "('hi', 'hi!')"),
    ]
)
trap(
    "Changing a string or tuple in place is an error: <code>s[0] = 'H'</code> → <b>TypeError</b>. Methods like <code>s.upper()</code> return a <b>new</b> string; write <code>s = s.upper()</code> to keep it."
)


sec(
    "choose",
    "Which structure? list vs tuple vs set vs dict",
    "L03 L04",
    what="pick the structure by what you need to do with the data.",
    how="order + changes → list · fixed record → tuple · unique / membership → set · look up by name → dict.",
    index=["choosing a data structure"],
)
table(
    [
        ["", "list", "tuple", "set", "dict"],
        ["Write", "<code>[1, 2]</code>", "<code>(1, 2)</code>", "<code>{1, 2}</code>", "<code>{'k': 1}</code>"],
        ["Empty", "<code>[]</code>", "<code>()</code>", "<code>set()</code>", "<code>{}</code>"],
        ["Ordered", "yes", "yes", "<b>no</b>", "yes (added order)"],
        ["Changeable", "yes", "<b>no</b>", "yes", "yes"],
        ["Duplicates", "yes", "yes", "<b>no</b>", "keys: no"],
        ["Get item by", "index", "index", "<code>in</code> only", "key"],
        ["Use for", "queues, sequences", "coordinates, records", "unique tags, voters", "phone book, stock"],
    ]
)

# =====================================================================
# SIDE 7 — L05 Control flow
# =====================================================================
side(7, "DECISIONS AND LOOPS (L05)")

sec(
    "if",
    "if / elif / else",
    "L05",
    what="choose which code runs. Python checks the tests <b>top to bottom</b> and runs only the <b>first</b> True one.",
    how="<code>if</code> → any number of <code>elif</code> → optional <code>else</code> (no condition) at the end.",
    index=["if / elif / else", "elif order", "separate ifs"],
)
run(
    """
score = 85
if score >= 90:
    print("A")
elif score >= 80:       # only reached if score < 90
    print("B")
else:
    print("C or lower")
if score >= 80:
    print("pass")       # separate ifs: EACH is checked
if score >= 50:
    print("over half")
""",
    "B\npass\nover half",
)
trap(
    "Put the <b>strictest</b> test first. With <code>if score &gt;= 50</code> first, an 85 would never reach the B branch."
)

sec(
    "tern",
    "Ternary (one-line if)",
    "L05",
    what="pick one of two values in a single line.",
    how="<code>value_if_true if condition else value_if_false</code>",
    index=["ternary a if c else b"],
)
ev(["age = 20", ("'adult' if age >= 18 else 'minor'", "'adult'")])

sec(
    "match",
    "match / case",
    "L05",
    what="compare one value against several <b>patterns</b> (like a switch). The first matching case runs; there is no fall-through.",
    how='<code>case 1 | 2:</code> either · <code>case (x, 0):</code> shape + capture · <code>case {"type": t}:</code> dict key · <code>case n if n &lt; 0:</code> guard · <code>case _:</code> anything else. No match and no <code>_</code> → nothing happens.',
    index=["match / case", "case _ wildcard", "guard (case x if ...)"],
)
run(
    """
def describe(x):
    match x:
        case 0:
            return "zero"
        case 1 | 2:
            return "small"
        case (a, 0):
            return f"x-axis at {a}"
        case {"type": t}:
            return f"type {t}"
        case n if n < 0:
            return "negative"
        case _:
            return "other"
for v in [0, 2, (5, 0), {"type": "go"}, -3, 9]:
    print(describe(v), end=" | ")
""",
    "zero | small | x-axis at 5 | type go | negative | other |",
)

sec(
    "for",
    "for loops",
    "L05",
    what="repeat once for <b>each item</b> of a sequence (list, string, range, dict, file). You know the items in advance.",
    how="<code>for item in sequence:</code> then an indented body.",
    index=["for loop", "loop over a dict .items()", "nested loops"],
)
run(
    """
for ch in "hi":
    print(ch, end=" ")
for k, v in {"a": 1, "b": 2}.items():
    print(k, v, end=" ")
for i in range(1, 3):
    for j in range(1, 3):
        print(i * j, end=" ")   # inner loop: full run
""",
    "h i a 1 b 2 1 2 2 4",
)
p("The loop variable keeps its <b>last</b> value after the loop ends.")

sec(
    "while",
    "while loops",
    "L05",
    what="repeat <b>while</b> a condition is True. Use it when you don't know how many times in advance.",
    how="something inside the loop must change the condition, or it never stops (<b>endless loop</b>).",
    index=["while loop", "endless loop", "sentinel -1 loop"],
)
p(
    "<b>Sentinel</b> (stop value): read once before the loop, read again as the loop's <b>last</b> line, so the stop value is never processed:"
)
run(
    """
total = 0
score = int(input())
while score != -1:
    total += score
    score = int(input())      # read the NEXT one last
print(total)
""",
    "150",
    stdin="70\n80\n-1\n",
)

sec(
    "brk",
    "break and continue",
    "L05",
    what="<code>break</code> leaves the loop completely. <code>continue</code> skips the rest of <b>this pass</b> and goes to the next.",
    how="both are usually inside an <code>if</code>.",
    index=["break vs continue"],
)
run(
    """
for i in range(1, 8):
    if i % 2 == 0:
        continue          # skip even numbers
    if i > 5:
        break             # stop the whole loop
    print(i, end=" ")
""",
    "1 3 5",
)

sec(
    "queue",
    "The queue pattern (while + index + continue)",
    "L05",
    what="process a list item by item with an index, skipping some and stopping at a marker.",
    how="<b>read the item and increase the index FIRST</b>, before any <code>continue</code>.",
    index=["queue pattern i += 1 before continue", "IndexError with <= len"],
)
run(
    """
queue = ["tea", "", "cake", "STOP", "tea"]
i = 0
served = 0
while i < len(queue):     # <, not <=
    item = queue[i]
    i += 1                # move on straight away
    if item == "":
        continue          # skip a cancelled order
    if item == "STOP":
        break
    served += 1
print(served, i)
""",
    "2 4",
)
trap(
    "If <code>i += 1</code> comes after the <code>continue</code>, the same item is read forever → <b>endless loop</b>. <code>while i &lt;= len(q)</code> reads one past the end → <b>IndexError</b>."
)

sec(
    "patterns",
    "Loop patterns to recognise",
    "L05",
    what="small building blocks that most loop questions are made of.",
    how="set the starting value <b>before</b> the loop; update it <b>inside</b>.",
    index=["counter / accumulator / flag / max", "trace table"],
)
table(
    [
        ["Pattern", "Start", "Inside the loop"],
        ["counter", "<code>count = 0</code>", "<code>count += 1</code> (often inside an if)"],
        ["accumulator", "<code>total = 0</code>", "<code>total += x</code>"],
        ["flag", "<code>found = False</code>", "<code>found = True</code> (maybe <code>break</code>)"],
        ["best so far", "<code>best = None</code>", "<code>if best is None or x &gt; best: best = x</code>"],
        ["build a list", "<code>keep = []</code>", "<code>keep.append(x)</code>"],
    ]
)
remember(
    "To <b>trace</b> a loop: one column per variable, one row per pass. Check the loop condition before each new row."
)

# =====================================================================
# SIDE 8 — L06 Functions
# =====================================================================
side(8, "FUNCTIONS (L06)")

sec(
    "def",
    "Defining and calling a function",
    "L06",
    what="a named block of code you can reuse. It takes inputs (<b>parameters</b>) and can send back a result with <code>return</code>.",
    how="define once with <code>def</code>, call many times with brackets: <code>area(3, 4)</code>.",
    index=["def / calling a function", "parameter vs argument", "docstring"],
)
diagram("""\
def area(w, h=2):       <- name, parameters (h: default)
    \"\"\"Return w * h.\"\"\"   <- docstring: what it does
    result = w * h       <- body (indented)
    return result        <- send the value back

a = area(3, 4)           <- call: 3 and 4 are the ARGUMENTS""")
p("<b>Parameter</b> = the name in the <code>def</code> line. <b>Argument</b> = the value you pass when calling.")

sec(
    "ret",
    "return vs print",
    "L06",
    what="<code>return</code> hands a value back to the caller. <code>print</code> only shows it on screen.",
    how="a function with <b>no return</b> gives back <code>None</code>. <code>return</code> ends the function at once, even inside a loop.",
    index=["return vs print", "function returns None", "return several values (tuple)"],
)
run(
    """
def show(x):
    print(x * 2)          # prints, returns None
def give(x):
    return x * 2          # returns the value
a = show(5)
b = give(5)
print(a, b)
def first_even(nums):
    for n in nums:
        if n % 2 == 0:
            return n      # leaves at once
    return -1
print(first_even([3, 8, 6]), first_even([1]))
def lo_hi(nums):
    return min(nums), max(nums)   # a tuple
low, high = lo_hi([4, 9, 1])
print(low, high)
""",
    "10\nNone 10\n8 -1\n1 9",
)

sec(
    "args",
    "Default and keyword arguments",
    "L06",
    what="a <b>default</b> is used when the caller leaves that argument out. A <b>keyword</b> argument is passed by name.",
    how="positional arguments match by order; keyword ones by name, in any order. Defaults go <b>after</b> the others.",
    index=["default arguments", "keyword arguments", "TypeError: wrong number of arguments", "keyword-only (*)"],
)
ev(
    [
        "def area(w, h=2): return w * h",
        ("area(3)", "6", "h uses its default 2"),
        ("area(3, 4)", "12"),
        ("area(h=5, w=1)", "5", "by name, any order"),
        ("area()", "!TypeError", "w is required"),
        ("area(1, 2, 3)", "!TypeError", "too many"),
    ]
)
p(
    "<code>def f(a=1, b):</code> is a <b>SyntaxError</b>: a parameter with a default can't come before one without. "
    "A lone <code>*</code> makes everything after it keyword-only: <code>def f(x, *, gift=False)</code> must be called <code>f(1, gift=True)</code>."
)

sec(
    "star",
    "*args and **kwargs",
    "L06",
    what="accept <b>any number</b> of extra arguments.",
    how="<code>*args</code> collects extra positional values into a <b>tuple</b>; <code>**kwargs</code> collects extra keyword values into a <b>dict</b>.",
    index=["*args / **kwargs"],
)
ev(
    [
        "def stats(*args, **kwargs): return args, kwargs",
        ("stats(4, 5, unit='m')", "((4, 5), {'unit': 'm'})"),
        "def total(*nums): return sum(nums)",
        ("total(), total(1, 2, 3)", "(0, 6)"),
    ]
)

sec(
    "scope",
    "Scope: local and global",
    "L06",
    what="<b>local</b> = made inside a function, exists only while it runs. <b>Global</b> = made at the top level of the file.",
    how="a function may <b>read</b> a global. To <b>change</b> one, write <code>global name</code> first.",
    index=["scope local / global", "global keyword", "UnboundLocalError", "NameError (local used outside)"],
)
run(
    """
count = 0
def bump():
    global count          # without this: UnboundLocalError
    count += 1
bump(); bump()
print(count)
""",
    "2",
)
run(
    """
def make():
    x = 5                 # local
make()
print(x)
""",
    error="NameError",
)
table(
    [
        ["Error", "When"],
        ["<code>NameError</code>", "using a name that doesn't exist here (e.g. a local, outside its function)"],
        [
            "<code>UnboundLocalError</code>",
            "a function <b>assigns</b> to a name (so it is local) but reads it first, e.g. <code>count += 1</code> without <code>global</code>",
        ],
    ]
)

sec(
    "lists-arg",
    "Passing a list into a function",
    "L06",
    what="the function gets the <b>same</b> list object, not a copy.",
    how="changing it inside (<code>append</code>, <code>lst[0] = …</code>) changes the caller's list too.",
    index=["list passed to a function changes"],
)
run(
    """
def add_one(items):
    items.append(1)
nums = []
add_one(nums)
add_one(nums)
print(nums)
""",
    "[1, 1]",
)

sec(
    "lambda",
    "lambda, sorted(key=), map and filter",
    "L06 L09",
    what="<code>lambda</code> is a tiny nameless function written in one expression.",
    how="<code>lambda x: x * 2</code>. Mostly used as the <code>key</code> of <code>sorted</code> or with <code>map</code> / <code>filter</code>.",
    index=["lambda", "sorted(key=...)"],
)
ev(
    [
        "sq = lambda x: x * x",
        ("sq(4)", "16"),
        ("sorted(['bb', 'a', 'ccc'], key=len)", "['a', 'bb', 'ccc']"),
        "pts = [('Ana', 90), ('Bo', 72)]",
        ("sorted(pts, key=lambda p: p[1])", "[('Bo', 72), ('Ana', 90)]", "sort by score"),
        ("max(pts, key=lambda p: p[1])", "('Ana', 90)"),
    ]
)

sec(
    "hints",
    "Docstrings, type hints, and two advanced ideas",
    "L06",
    what="extras that document a function, plus generators and decorators (marked <b>advanced</b> in the course).",
    how="type hints are <b>notes only</b>: Python does not check them.",
    index=["type hints", "generator (yield)", "decorator (@)"],
)
ev(["def double(x: int) -> int: return x * 2", ("double('ab')", "'abab'", "hints are not enforced")])
ul(
    [
        "<b>Generator</b>: uses <code>yield</code> to give values one at a time, pausing in between. Saves memory; can be endless.",
        "<b>Decorator</b>: <code>@name</code> above a <code>def</code> wraps the function with extra behaviour, e.g. <code>@functools.lru_cache</code> remembers results.",
    ]
)

# =====================================================================
# SIDE 9 — L07 Errors and modules · L08 Files
# =====================================================================
side(9, "ERRORS AND EXCEPTIONS (L07) · FILES (L08)")

sec(
    "errs",
    "The errors you will meet",
    "L07",
    what="when Python can't continue it raises an <b>exception</b> with a name and a message. Read the <b>last line</b> of the error first.",
    how="a <b>SyntaxError</b> stops the file before anything runs; the others happen while it runs.",
    index=[
        "error table",
        "SyntaxError / IndentationError",
        "AttributeError",
        "ZeroDivisionError",
        "FileNotFoundError",
        "ImportError / ModuleNotFoundError",
    ],
)
table(
    [
        ["Error", "Typical cause", "Example"],
        ["<code>SyntaxError</code>", "not valid Python", "<code>if x &gt; 3</code> (no colon)"],
        ["<code>IndentationError</code>", "block not indented", "body of an if at the margin"],
        ["<code>NameError</code>", "unknown name / typo", '<code>prnt("hi")</code>'],
        [
            "<code>TypeError</code>",
            "wrong type for the job",
            "<code>'5' + 3</code>, <code>t[0] = 9</code>, wrong arg count",
        ],
        ["<code>ValueError</code>", "right type, bad value", "<code>int('abc')</code>, <code>list.remove(9)</code>"],
        ["<code>IndexError</code>", "index past the end", "<code>[1, 2][2]</code>"],
        ["<code>KeyError</code>", "missing dict key / set.remove", "<code>d['nope']</code>"],
        ["<code>AttributeError</code>", "no such method", "<code>None.group()</code>"],
        ["<code>ZeroDivisionError</code>", "<code>/ // %</code> by 0", "<code>5 % 0</code>"],
        ["<code>FileNotFoundError</code>", "reading a missing file", "<code>open('x.txt')</code>"],
    ]
)

sec(
    "try",
    "try / except / else / finally",
    "L07",
    what="handle an error so the program keeps going instead of crashing.",
    how="put risky code in <code>try</code>; name the error you expect in <code>except</code> (<code>except (ValueError, TypeError):</code> catches either; a bare <code>except:</code> hides real bugs).",
    index=["try / except", "else / finally order", "except (A, B) as e"],
)
diagram("""\
try ──no error──► else ────► finally ──► carry on
 │
 └──error X──► except X ──► finally ──► carry on
  (rest of try is SKIPPED; only the FIRST match runs)""")
run(
    """
def parse(s):
    try:
        n = int(s)
        print(10 / n)
    except ValueError:
        print("not a number")
    except ZeroDivisionError as e:
        print("error:", e)
    else:
        print("ok")          # only if no error
    finally:
        print("done")        # always
parse("5"); parse("x"); parse("0")
""",
    "2.0\nok\ndone\nnot a number\ndone\nerror: division by zero\ndone",
)

sec(
    "raise",
    "raise: signalling your own error",
    "L07",
    what="stop a function on purpose when its input makes no sense.",
    how='<code>raise ValueError("message")</code>; the caller can catch it and print the message.',
    index=["raise ValueError(...)"],
)
run(
    """
def set_speed(v):
    if v < 0:
        raise ValueError("speed must be >= 0")
    return v
try:
    set_speed(-1)
except ValueError as e:
    print(e)
""",
    "speed must be >= 0",
)

sec(
    "files",
    "Text files with open()",
    "L08",
    what="save data so it lasts after the program ends, and read it back.",
    how='<code>with open(name, mode, encoding="utf-8") as f:</code> — <code>with</code> closes the file for you. <code>f.read()</code> = whole file as one str; <code>for line in f</code> = one line at a time.',
    index=["file modes r / w / a", "with open()", "write needs \\n", "read lines strip().split()"],
)
table(
    [
        ["Mode", "Does", "If the file is missing"],
        ['<code>"r"</code> (default)', "read", "<b>FileNotFoundError</b>"],
        ['<code>"w"</code>', "write — <b>erases</b> what was there", "creates it"],
        ['<code>"a"</code>', "append to the end", "creates it"],
    ]
)
run(
    """
with open("g.txt", "w", encoding="utf-8") as f:
    f.write("Ava|91\\n")          # write adds NO newline
    f.write("Ben|78\\n")
with open("g.txt", "a", encoding="utf-8") as f:
    f.write("Cy|85\\n")
total = 0
with open("g.txt", encoding="utf-8") as f:
    for line in f:               # one line at a time
        name, score = line.strip().split("|")
        total += int(score)      # file text is a str
print(total)
""",
    "254",
)

sec(
    "csvjson",
    "CSV and JSON files",
    "L08",
    what="<b>CSV</b> = rows and columns separated by commas. <b>JSON</b> = nested key/value data, like dicts and lists.",
    how='<code>csv.writer</code>/<code>csv.reader</code> (open with <code>newline=""</code>); <code>json.dump(data, f)</code>/<code>json.load(f)</code>.',
    index=["csv writer / reader", "csv values are str", "json.dump / json.load"],
)
run(
    """
import csv, json
with open("d.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["item", "qty"])
    w.writerows([["bolt", 5], ["nut", 7]])
with open("d.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.reader(f))
print(rows)                      # header + values as str
data = {"name": "pump", "psi": [30, 45]}
with open("d.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=4)
with open("d.json", encoding="utf-8") as f:
    back = json.load(f)
print(back["psi"][1] + 1)        # JSON keeps numbers
""",
    "[['item', 'qty'], ['bolt', '5'], ['nut', '7']]\n46",
)
trap(
    "CSV gives back <b>strings</b> and includes the <b>header row</b>: skip it (<code>rows[1:]</code>) and convert with <code>int()</code>."
)

sec(
    "pathlib",
    "pathlib",
    "L08",
    what="file paths as objects that work on every operating system.",
    how="<code>from pathlib import Path</code>; join parts with <code>/</code>.",
    index=["pathlib Path name / stem / suffix"],
)
ev(
    [
        "from pathlib import Path",
        "p = Path('reports') / 'jan.txt'",
        ("p.name, p.stem, p.suffix", "('jan.txt', 'jan', '.txt')"),
        ("str(p.parent), p.exists()", "('reports', False)"),
        "p.parent.mkdir(parents=True, exist_ok=True)",
        "p.write_text('hi')",
        ("p.read_text()", "'hi'"),
        ("[q.name for q in Path('reports').glob('*.txt')]", "['jan.txt']"),
    ]
)

# =====================================================================
# SIDE 10 — L07 modules · L09 libraries · L10 · theory and glossary
# =====================================================================
side(10, "MODULES · LIBRARIES · THEORY (L07, L09–11)")

sec(
    "mods",
    "Modules, packages and pip",
    "L07",
    what="a <b>module</b> is one <code>.py</code> file. A <b>package</b> is a folder of modules with <code>__init__.py</code>.",
    how="<code>import</code> it, then use <code>module.name</code> (or import the name directly).",
    index=["import / from ... import / as", "__name__ == '__main__'", "package __init__.py", "pip install"],
)
code("""
import math                # use math.sqrt(16)
from math import sqrt, pi  # use sqrt(16) directly
import numpy as np         # an alias: np.array(...)
from shop.prices import tax  # package shop/, prices.py

if __name__ == "__main__":  # True only when run directly,
    main()                  # not when imported
""")
table(
    [
        ["Kind of module", "Examples", "Get it"],
        ["standard library", "math, random, re, csv, json, datetime", "built in: just import"],
        ["third-party", "numpy, pandas, matplotlib", "<code>pip install numpy</code> (Colab: <code>!pip</code>)"],
        ["user-defined", "your own <code>utilities.py</code>", "same folder: <code>import utilities</code>"],
    ]
)


sec(
    "iter",
    "itertools: ready-made loops",
    "L09",
    what="tools that produce combinations and groupings for you.",
    how="<code>import itertools</code>, then wrap the result in <code>list()</code> to see it.",
    index=["itertools product / permutations / combinations", "itertools chain / groupby / cycle"],
)
ev(
    [
        "from itertools import product, permutations",
        "from itertools import combinations, chain, groupby",
        ("list(chain([1, 2], [3]))", "[1, 2, 3]", "join iterables"),
        ("list(product('ab', [1, 2]))", "[('a', 1), ('a', 2), ('b', 1), ('b', 2)]", "every pair"),
        ("len(list(permutations('abc', 2)))", "6", "order matters: ab ≠ ba"),
        ("list(combinations('abc', 2))", "[('a', 'b'), ('a', 'c'), ('b', 'c')]", "order ignored"),
        ("[k for k, g in groupby('aabbba')]", "['a', 'b', 'a']", "only NEIGHBOURS group"),
    ]
)
p(
    "<code>itertools.cycle(x)</code> repeats forever (stop it with <code>break</code>). Sort before <code>groupby</code> to group all equal items."
)

sec(
    "func",
    "map, filter, reduce and functools",
    "L09",
    what="apply a function to every item, keep some items, or combine them all into one value.",
    how="<code>map(f, items)</code>, <code>filter(test, items)</code> → wrap in <code>list()</code>; <code>reduce</code> comes from <code>functools</code>.",
    index=["map / filter / reduce", "functools.partial / lru_cache"],
)
ev(
    [
        "from functools import reduce, partial",
        ("list(map(int, '4 5 6'.split()))", "[4, 5, 6]"),
        ("list(map(lambda x: x * 2, [1, 2, 3]))", "[2, 4, 6]"),
        ("list(filter(lambda x: x > 1, [1, 2, 3]))", "[2, 3]"),
        ("reduce(lambda a, b: a + b, [1, 2, 3, 4])", "10", "((1+2)+3)+4"),
        ("reduce(lambda a, b: a * b, [2, 3], 10)", "60", "starts from 10"),
        "square = partial(pow, exp=2)   # fix some arguments",
        ("square(5)", "25"),
    ]
)
p("<code>@functools.lru_cache</code> above a function remembers its results, so repeated calls are instant.")

sec(
    "dt",
    "datetime, time, calendar",
    "L09",
    what="dates and times you can format, read from text, compare and do maths with.",
    how="<code>strftime</code> = date → text; <code>strptime</code> = text → date; <code>timedelta</code> = a length of time.",
    index=[
        "datetime strftime / strptime",
        "timedelta / date maths",
        "weekday() Monday = 0",
        "calendar.isleap",
        "time.time / sleep / perf_counter",
    ],
)
ev(
    [
        "from datetime import datetime, date, timedelta",
        "d = datetime(2024, 8, 19, 14, 30)",
        ("d.strftime('%m/%d/%Y %I:%M %p')", "'08/19/2024 02:30 PM'"),
        ("d.strftime('%A %d %B %Y')", "'Monday 19 August 2024'"),
        "e = datetime.strptime('12-31-2024', '%m-%d-%Y')",
        ("(e - d).days", "133", "difference in days"),
        ("d.weekday()", "0", "Monday = 0, Sunday = 6"),
        ("date(2026, 12, 5) + timedelta(days=30)", "datetime.date(2027, 1, 4)"),
        "import calendar",
        ("calendar.isleap(2024), calendar.isleap(1900)", "(True, False)"),
    ]
)
table(
    [
        ["Code", "Gives", "Code", "Gives"],
        ["<code>%Y</code>", "2024", "<code>%H</code>", "14 (24-hour)"],
        ["<code>%m</code>", "08", "<code>%I</code> <code>%p</code>", "02 PM"],
        ["<code>%d</code>", "19", "<code>%M</code> <code>%S</code>", "minutes, seconds"],
        ["<code>%B</code> <code>%b</code>", "August, Aug", "<code>%A</code> <code>%a</code>", "Monday, Mon"],
    ]
)
p(
    "<code>datetime.now()</code>, <code>date.today()</code>. <code>time.time()</code> = seconds since 1970; <code>time.sleep(2)</code> pauses; "
    "<code>time.perf_counter()</code> times code. <code>calendar.monthcalendar(y, m)</code> gives a month as weeks."
)

sec(
    "np",
    "NumPy, Pandas, Matplotlib (advanced, L10)",
    "L10",
    what="third-party libraries for fast number arrays, tables of data, and charts.",
    how="<code>pip install numpy pandas matplotlib</code>, then <code>import numpy as np</code>, <code>import pandas as pd</code>, <code>import matplotlib.pyplot as plt</code>.",
    index=["NumPy arrays", "Pandas DataFrame", "Matplotlib plots"],
)
code("""
a = np.array([1, 2, 3])
a * 2        -> [2 4 6]     maths on EVERY item at once
a[a > 1]     -> [2 3]       keep items where True
np.arange(0, 10, 3) -> [0 3 6 9]     a.mean() -> 2.0
A @ B  or np.dot(A, B)      matrix multiply (* = item by item)
df = pd.read_csv("f.csv")   a table (DataFrame)
df["age"]  one column (Series)   df[df["age"] > 30]  filter
df.head() first rows   df.describe() stats
df.groupby("city")["age"].mean()   average per city
plt.plot(x, y); plt.scatter(x, y); plt.show()
""")

sec(
    "theory",
    "Theory in one line each",
    "L01 L07 L11",
    what="the definitions that open-ended and multiple-choice questions ask about.",
    how="answer with the one-line meaning, then a tiny example.",
    index=["compiler vs interpreter", "bytecode / PVM", "Python history (Guido, 1991)", "glossary"],
)
table(
    [
        ["", "Compiler", "Interpreter (Python)"],
        ["Translates", "whole program first → .exe", "line by line while running"],
        ["Errors found", "before it runs", "when that line runs"],
        ["Speed", "faster", "slower"],
        ["Examples", "C, C++", "Python, JavaScript"],
    ]
)
p(
    "<b>How Python runs a file:</b> <code>.py</code> → compiled to <b>bytecode</b> (<code>.pyc</code>) → the <b>Python Virtual Machine</b> runs it. "
    "That makes it a <b>hybrid</b> (like Java). Python: created by <b>Guido van Rossum</b> (CWI, Netherlands), started 1989, released <b>1991</b>, named after <i>Monty Python</i>. "
    "Popular because it is readable, cross-platform, and has huge libraries."
)
table(
    [
        ["Term", "Plain meaning"],
        ["iterable", "anything a <code>for</code> loop can go through"],
        ["expression / statement", "makes a value (<code>2*x</code>) / does an action (<code>x = 2</code>)"],
        ["argument / parameter", "value passed in / name in the <code>def</code> line"],
        ["exception", "an error raised while the program runs"],
        ["module / package", "one <code>.py</code> file / a folder of modules"],
        ["context manager", "<code>with</code>: sets up and cleans up (closes files)"],
        ["method", "a function attached to a value: <code>s.upper()</code>"],
        ["sentinel", "a stop value, like -1"],
        ["PyPI / pip", "online store of packages / the tool that installs them"],
    ],
    cls="k",
)


# =====================================================================
# SIDE 1 — Start here: key, exam plan, analytical recipes, top traps, contents, index
# (built last, because the contents and index list every other side)
# =====================================================================
side(1, "START HERE: KEY, EXAM PLAN, CONTENTS")

sec(
    "key",
    "How to read this sheet",
    "",
    what="every topic has the same layout: <b>What it is</b> → <b>How to use it</b> → examples → ⚠ trap / ✔ remember.",
    how="find a topic in the <b>contents</b> or the <b>index</b> below; section numbers are <b>side.number</b> (6.3 = side 6, section 3).",
    index=[],
)
p(
    "<code>code</code> <span class='r'>→ result</span> = what Python gives (checked with real Python) · <code>code</code> <span class='err'>→ Error</span> = Python stops · "
    "<span class='cm'># why</span> = the reason · <b>⚠ Trap</b> = common exam mistake · <b>✔ Remember</b> = the rule to keep · <code>L05</code> = lecture."
)

sec(
    "plan",
    "Exam game plan",
    "",
    what="the final is on paper: <b>60%</b> = 32 multiple-choice questions, <b>40%</b> = analytical (3 open-ended questions, answer <b>exactly 2</b>).",
    how="do the multiple choice first; then read all 3 analytical questions and pick the 2 you can explain best.",
    index=["exam format / timing"],
)
ol(
    [
        "<b>Multiple choice:</b> read the whole program and the question in its docstring before the options. Trace it on paper. Wrong options are near-misses (off by one, <code>//</code> vs <code>%</code>, a space, the wrong error).",
        "<b>Analytical:</b> show your working (trace table, the bug and its fix, comments in code). Partial credit comes from clear steps.",
        "Leave 5 minutes to re-check outputs: spaces, quotes, decimals, and whether Python would stop with an error first.",
    ]
)
remember("Short on time? Read the <b>Top 12 traps</b> on side 4 (section 4.6) and the recipes below.")

sec(
    "recipes",
    "Analytical recipes: how to answer each type",
    "",
    what="step-by-step checklists for the 6 kinds of open-ended question.",
    how="follow the steps in order and write each step down; the steps are what earn points.",
    index=[
        "trace a loop (recipe)",
        "find bugs (checklist)",
        "write code on paper (recipe)",
        "explain / compare (sentence starters)",
        "design a solution (recipe)",
        "what if... (recipe)",
    ],
)
table(
    [
        ["Question type", "Steps"],
        [
            "<b>1. Trace and explain</b>",
            "① Table: one column per variable. ② Starting values. ③ One row per loop pass; check the condition before each. ④ Write the output <b>exactly</b>. ⑤ Explain why in one sentence per step.",
        ],
        [
            "<b>2. Find and fix bugs</b>",
            'Check in this order: ① types (<code>input()</code>, file text, CSV = str) ② off-by-one (<code>range</code>, slices, <code>&lt;=</code>) ③ missing key/index ④ <code>print</code> vs <code>return</code> ⑤ loop index vs <code>continue</code> ⑥ indentation ⑦ <code>"w"</code> erases ⑧ result not saved (<code>s.upper()</code>). For each: line → error/wrong output → fix.',
        ],
        [
            "<b>3. Write it on paper</b>",
            "① Write the steps as <code># comments</code>. ② Choose the data structure (6.7). ③ Loop. ④ <code>if</code>s. ⑤ <code>return</code> or print in the <b>exact</b> format. ⑥ Test it by hand on the example.",
        ],
        [
            "<b>4. Explain and compare</b>",
            '"<b>X</b> is …, whereas <b>Y</b> is … . For example, <code>…</code> gives … but <code>…</code> gives … . So use X when … ."',
        ],
        [
            "<b>5. Design a solution</b>",
            "① Data: which structure and why. ② Steps in plain English (numbered). ③ Key code (a function). ④ Show one call and its result.",
        ],
        [
            "<b>6. What if…</b>",
            "For each change: what happens (output / which error / endless loop) <b>+ why</b>, pointing at the exact line.",
        ],
    ]
)


# ---------------------------------------------------------------- contents and index (on side 1)
SHORT = {
    2: "Basics (L01)",
    3: "Strings, input, f-strings (L02)",
    4: "Regex (L02), top traps",
    5: "Lists, tuples (L03)",
    6: "Sets, dicts (L04)",
    7: "Decisions, loops (L05)",
    8: "Functions (L06)",
    9: "Errors (L07), files (L08)",
    10: "Modules, libraries (L07, L09, L10), theory",
}


def keep_table(rows):
    """A table kept in one piece with its heading (it fits in one column)."""
    from sheet10_lib import add as _add

    html_rows = "".join(
        "<tr>" + "".join(f"<{'th' if i == 0 else 'td'}>{c}</{'th' if i == 0 else 'td'}>" for c in r) + "</tr>"
        for i, r in enumerate(rows)
    )
    import sheet10_lib

    head, sheet10_lib._heading = sheet10_lib._heading, None
    _add(f'<div class="keep">{head}<table>{html_rows}</table></div>')


def contents_and_index():
    by_side = {}
    for num, key, title, lec in SECTIONS:
        s = int(num.split(".")[0])
        if s == 1:
            continue
        by_side.setdefault(s, []).append(f"<b>{num}</b> {esc(title)}")
    rows = [[f"<b>Side {s}</b><br>{SHORT[s]}", " · ".join(items)] for s, items in sorted(by_side.items())]
    sec("contents", "Contents", "", what=None)
    keep_table([["Side", "Sections"]] + rows)
    num_of = {key: num for num, key, _, _ in SECTIONS}
    # The contents table lists every topic by name; the index is a short, hand-picked list of things that
    # are hard to find by topic (errors, functions, operators, formats). Labels stay short so none wraps.
    import re as _re

    picks = [
        ("AttributeError", "errs"),
        ("append / extend", "lmeth"),
        ("*args **kwargs", "star"),
        ("break / continue", "brk"),
        ("copy() vs b = a", "mut"),
        ("csv reader/writer", "csvjson"),
        ("d.get(k, 0)", "dict"),
        ("datetime formats", "dt"),
        ("default arguments", "args"),
        ("enumerate()", "lloop"),
        ("f-string formats", "fstr"),
        ("FileNotFoundError", "errs"),
        ("file modes r w a", "files"),
        ("find() vs index()", "smeth"),
        ("global", "scope"),
        ("// and %", "arith"),
        ("IndentationError", "errs"),
        ("IndexError", "idx"),
        ("input() is a str", "input"),
        ("items() keys()", "dchange"),
        ("join()", "smeth"),
        ("json dump/load", "csvjson"),
        ("KeyError", "dict"),
        ("lambda", "lambda"),
        ("map filter reduce", "func"),
        ("match / case", "match"),
        ("NameError", "scope"),
        ("None.group()", "rxfun"),
        ("pop() vs remove()", "lmeth"),
        ("precedence", "prec"),
        ("raise", "raise"),
        ("randint()", "range"),
        ("range()", "range"),
        ("re.findall / search", "rxfun"),
        ("re.sub / split", "rxfun"),
        ("regex groups", "rxgrp"),
        ("return vs print", "ret"),
        ("round()", "conv"),
        ("set operators", "setops"),
        ("slicing [a:b:c]", "idx"),
        ("sort() vs sorted()", "lmeth"),
        ("split() vs split(' ')", "smeth"),
        ("strip()", "smeth"),
        ("SyntaxError", "errs"),
        ("try / except", "try"),
        ("tuple (5,)", "tuple"),
        ("TypeError", "errs"),
        ("UnboundLocalError", "scope"),
        ("ValueError", "errs"),
        ("while + continue", "queue"),
        ("with open()", "files"),
        ("ZeroDivisionError", "errs"),
        ("{} vs set()", "set"),
        (":.2f decimals", "fstr"),
        ("\\n and \\t", "join"),
        ("== vs =", "cmp"),
    ]
    entries = sorted(((t, num_of[k]) for t, k in picks), key=lambda e: _re.sub(r"[^a-z0-9]", "", e[0].lower()) or e[0])
    sec("index", "Index: errors, functions and symbols", "", what=None)
    # rows of 3, so the index can break between rows at a column end
    cells = [f"<div><b>{n}</b> {esc(t)}</div>" for t, n in entries]
    add("".join('<div class="index">' + "".join(cells[i : i + 3]) + "</div>" for i in range(0, len(cells), 3)))


contents_and_index()

if __name__ == "__main__":
    finish(os.path.join(os.path.dirname(os.path.abspath(__file__)), "cs1342-cheatsheet-10.html"))
