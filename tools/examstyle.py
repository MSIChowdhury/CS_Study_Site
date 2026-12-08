"""Exam-style questions for the revision site.

Each question is multiple choice around a short code scenario, laid out like the
course's Canvas exams: a docstring header (chapter, topic, question, story), then
the code, then four options.

Run:  python3 tools/examstyle.py            (--check: only verify site/js/content/examstyle.js is current)
It runs every snippet with real Python, checks every answer, and writes
site/js/content/examstyle.js. Edit this file, never the generated one.

Question fields
  unit, slot   site unit id; slot is the exam-style test section (None = unit quiz only)
  ch, topic    chapter number and the topic line of the header
  story        lines describing the scenario (a list of strings)
  code         the program
  ask          the question; after=True puts it in a docstring below the code
  options      options[0] is the right answer (shuffled when written out)
  explain      HTML shown after answering
  out          expected stdout (checked); kind="out" also requires options[0] == out
  raises       exception name the program must raise
  hangs        True if the program must never finish
  checks       expressions that must be True after the program runs
  falses       expressions that must be False (the wrong statements)
  stdin        typed input
  norun        don't run it (NumPy/Pandas questions, or theory with code that can't run alone)
Options and text may use {line:PREFIX}: the number of the first code line starting with PREFIX.
"""

import html
import json
import os
import random
import subprocess
import sys
import tempfile
import textwrap

HERE = os.path.dirname(os.path.abspath(__file__))
OUT_FILE = os.path.join(HERE, "..", "site", "js", "content", "examstyle.js")

CHAPTERS = {
    1: "Introduction to Python",
    2: "Strings",
    3: "Data Structures I - Lists and Tuples",
    4: "Data Structures II - Dictionaries and Sets",
    5: "Control Flow",
    6: "Functions",
    7: "Error Handling and Exceptions, Packages and Modules",
    8: "File Handling",
    9: "Inbuilt Libraries",
    10: "Numerical Python, Data Analysis and Visualization",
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


Q = []


def q(**kw):
    Q.append(kw)


def d(s):
    return textwrap.dedent(s).strip("\n")


# ---------------------------------------------------------------- Chapter 01
CH1 = "Basic Syntax, Arithmetic, Boolean Operations"
q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="arithmetic",
    story=["A parking garage stores a ticket number as one integer."],
    ask="Which of the statements is accurate?",
    code=d("""
    ticket = 58316
    a = ticket // 100
    b = ticket % 100

    print(a - b)
  """),
    options=[
        "The output is 567",
        "{line:a =} keeps the last two digits",
        "{line:b =} removes the last two digits",
        "None of the above",
    ],
    out="567",
    checks=["a == 583", "b == 16"],
    explain="<code>// 100</code> drops the last two digits (583). <code>% 100</code> keeps only the last two digits (16). 583 − 16 = 567.",
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="boolean",
    story=["A login check combines three conditions."],
    ask="What is the output?",
    kind="out",
    code=d("""
    attempts = 5
    locked = 0

    print(attempts > 3 and not locked or attempts < 0)
  """),
    options=["True", "False", "5", "0"],
    out="True",
    explain="<code>not 0</code> is True, so <code>True and True</code> is True. <code>or</code> then gives True without needing the right side.",
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="types",
    story=["A shop reads a price as text and multiplies it by a quantity."],
    ask="What is the output?",
    kind="out",
    code=d("""
    price = "12"
    qty = 3

    print(price * qty)
  """),
    options=["121212", "36", "TypeError", "12 12 12"],
    out="121212",
    explain='<code>price</code> is a string. A string times an int repeats it, so the text "12" appears 3 times. Convert first with <code>int(price)</code> to get 36.',
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="arithmetic",
    story=["Friends split a $17 bill between 4 people."],
    ask="What is the output?",
    kind="out",
    code=d("""
    total = 17
    people = 4

    each = total / people
    whole = total // people
    left = total % people

    print(each, whole, left)
  """),
    options=["4.25 4 1", "4 4 1", "4.25 4.25 1", "4.25 4 0.25"],
    out="4.25 4 1",
    explain="<code>/</code> always gives a float (4.25). <code>//</code> is whole-number division (4). <code>%</code> is the remainder (1).",
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="augmented assignment",
    story=["A phone battery level changes during the day."],
    ask="What is the output?",
    kind="out",
    code=d("""
    battery = 80
    battery -= 15
    battery *= 2
    battery //= 3

    print(battery)
  """),
    options=["43", "43.333333333333336", "41", "45"],
    out="43",
    explain="80 − 15 = 65, then 65 × 2 = 130, then 130 // 3 = 43. <code>//=</code> keeps a whole number.",
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="mutable vs immutable",
    story=["A program tidies a name and a list of scores."],
    ask="Which of the statements is accurate?",
    code=d("""
    name = "sam"
    scores = [3, 1, 2]

    name.upper()
    scores.sort()

    print(name, scores)
  """),
    options=[
        "The output is sam [1, 2, 3]",
        '{line:name.upper} changes name to "SAM"',
        "{line:scores.sort} leaves scores unchanged",
        "None of the above",
    ],
    out="sam [1, 2, 3]",
    checks=["name == 'sam'"],
    falses=["scores == [3, 1, 2]"],
    explain="Strings are immutable: <code>upper()</code> returns a new string, which is thrown away here. Lists are mutable: <code>sort()</code> changes the list itself.",
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="comparison",
    story=["A thermostat compares a reading with a range and with text."],
    ask="What is the output?",
    kind="out",
    code=d("""
    temp = 72

    print(60 <= temp < 75, temp == "72")
  """),
    options=["True False", "True True", "False False", "TypeError"],
    out="True False",
    explain='Chained comparisons work like maths: 60 ≤ 72 &lt; 75 is True. An int is never equal to a string, so <code>72 == "72"</code> is False (no error for <code>==</code>).',
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="math module",
    story=["An engineer computes the area of a circular pipe and rounds two readings."],
    ask="What is the output?",
    kind="out",
    code=d("""
    import math

    r = 3
    area = math.pi * r ** 2

    print(round(area, 1), math.floor(2.9), math.ceil(2.1))
  """),
    options=["28.3 2 3", "28.3 3 3", "28.27 2 3", "18.8 2 3"],
    out="28.3 2 3",
    explain="π × 3² ≈ 28.27, rounded to 1 decimal is 28.3. <code>floor</code> rounds down (2) and <code>ceil</code> rounds up (3).",
)

q(
    unit=1,
    slot="ch1",
    ch=1,
    topic=CH1,
    tag="operator precedence",
    story=["A calculator app evaluates one long expression."],
    ask="What is the output?",
    kind="out",
    code=d("""
    result = 10 - 4 // 3 * 2 + 2 ** 3

    print(result)
  """),
    options=["16", "12", "4", "24"],
    out="16",
    explain="<code>**</code> first: 2 ** 3 = 8. Then <code>//</code> and <code>*</code> left to right: 4 // 3 = 1, 1 * 2 = 2. Finally 10 − 2 + 8 = 16.",
)

# ---------------------------------------------------------------- Chapter 02
CH2 = "Basic Strings, f-Strings, string methods"
q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="slicing",
    story=["A shipping label code holds a state, a year and a city."],
    ask="What is the output?",
    kind="out",
    code=d("""
    code = "TX-2026-AUS"
    year = code[3:7]
    city = code[-3:]

    print(year, city)  # Output?
  """),
    options=["2026 AUS", "-202 AUS", "2026 -AUS", "026- AUS"],
    out="2026 AUS",
    explain='Indexes 3 to 6 are "2026" (the stop index 7 is not included). <code>[-3:]</code> is the last three characters.',
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="f-strings",
    story=["A receipt line shows an item and its total price."],
    ask="What is the output?",
    kind="out",
    code=d("""
    item = "Notebook"
    price = 3.5
    qty = 4

    print(f"{item}: ${price * qty:.2f}")  # Output?
  """),
    options=["Notebook: $14.00", "Notebook: $14.0", "Notebook: ${14.00}", "item: $14.00"],
    out="Notebook: $14.00",
    explain="Inside <code>{}</code> Python works out 3.5 × 4 = 14.0, and <code>:.2f</code> shows two decimals. The <code>$</code> is plain text.",
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="string methods",
    story=["A sign-up form cleans the name a user typed."],
    ask="What is the output?",
    kind="out",
    code=d("""
    raw = "  maria LOPEZ "
    clean = raw.strip().title()

    print(f"Hello, {clean}!")  # Output?
  """),
    options=["Hello, Maria Lopez!", "Hello,   Maria Lopez !", "Hello, maria lopez!", "Hello, Maria LOPEZ!"],
    out="Hello, Maria Lopez!",
    explain="<code>strip()</code> removes the outside spaces, and <code>title()</code> makes each word start with a capital and the rest lowercase.",
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="split and join",
    story=["A blog stores its tags as one comma-separated string."],
    ask="What is the output?",
    kind="out",
    code=d("""
    tags = "python,data,ai"
    parts = tags.split(",")

    print(" | ".join(parts).upper())  # Output?
  """),
    options=["PYTHON | DATA | AI", "['PYTHON', 'DATA', 'AI']", "PYTHON,DATA,AI", "PYTHON | DATA | AI |"],
    out="PYTHON | DATA | AI",
    explain='<code>split(",")</code> makes a list of 3 words. <code>join</code> puts <code>" | "</code> only <b>between</b> them, then <code>upper()</code> capitalises the result.',
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="string methods",
    story=["A word game counts patterns in a phrase."],
    ask="What is the output?",
    kind="out",
    code=d("""
    msg = "banana bandana"

    print(msg.count("an"), msg.find("band"))  # Output?
  """),
    options=["4 7", "3 7", "4 8", "2 7"],
    out="4 7",
    explain='"an" appears twice in banana and twice in bandana. <code>find</code> returns the index where "band" starts: 6 letters + 1 space = index 7.',
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="input()",
    story=["A ticket kiosk asks how many tickets to buy.", "The user types 5."],
    ask="What is the output?",
    kind="out",
    stdin="5\n",
    code=d("""
    n = input()

    print(n * 2)  # Output?
  """),
    options=["55", "10", "TypeError", "5 5"],
    out="55",
    explain='<code>input()</code> always returns a string, so <code>"5" * 2</code> is "55". Use <code>int(input())</code> to get a number.',
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="immutability",
    story=["A developer tries to capitalise the first letter of a word."],
    ask="What happens when this runs?",
    code=d("""
    word = "python"
    word[0] = "P"

    print(word)
  """),
    options=[
        "A TypeError, because a string cannot be changed in place",
        "It prints Python",
        "It prints Pthon",
        "It prints python",
    ],
    raises="TypeError",
    explain='Strings are immutable. Build a new string instead: <code>word = "P" + word[1:]</code> or <code>word.capitalize()</code>.',
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="string methods",
    story=["A date string is turned into a compact ID."],
    ask="What is the output?",
    kind="out",
    code=d("""
    date = "2026-12-05"
    compact = date.replace("-", "")

    print(len(date), len(compact), compact[4:6])  # Output?
  """),
    options=["10 8 12", "10 8 20", "10 10 12", "8 10 12"],
    out="10 8 12",
    explain='The two dashes are removed, so 10 characters become 8: "20261205". Indexes 4 and 5 are "12".',
)

q(
    unit=2,
    slot="strings",
    ch=2,
    topic=CH2,
    tag="string methods",
    story=["A portal checks that a student email is a university address."],
    ask="What is the output?",
    kind="out",
    code=d("""
    email = "Ava.Kim@TXSTATE.edu"

    print(email.lower().endswith("txstate.edu"), "@" in email)  # Output?
  """),
    options=["True True", "False True", "True False", "False False"],
    out="True True",
    explain='After <code>lower()</code> the email ends with "txstate.edu". <code>in</code> checks whether "@" appears anywhere in the string.',
)

# ---------------------------------------------------------------- Chapter 02: regex (unit 6)
RX = "Regular expressions"
q(
    unit=6,
    slot=None,
    ch=2,
    topic=RX,
    tag="re.findall",
    story=["A help desk pulls phone numbers out of a message."],
    ask="What is the output?",
    kind="out",
    code=d("""
    import re

    text = "Call 555-1234 or 555-98765"
    phones = re.findall(r"\\d{3}-\\d{4}", text)

    print(phones)  # Output?
  """),
    options=["['555-1234', '555-9876']", "['555-1234']", "['555-1234', '555-98765']", "[]"],
    out="['555-1234', '555-9876']",
    explain="<code>\\d{4}</code> takes exactly 4 digits, so the second match stops at 555-9876. Nothing stops a match from ending in the middle of a longer number.",
)

q(
    unit=6,
    slot=None,
    ch=2,
    topic=RX,
    tag="capturing groups",
    story=["A script finds the school part of an email address."],
    ask="What is the output?",
    kind="out",
    code=d("""
    import re

    m = re.search(r"(\\w+)@(\\w+)\\.edu", "Contact: kim@txstate.edu")

    print(m.group(2))  # Output?
  """),
    options=["txstate", "kim", "kim@txstate.edu", "edu"],
    out="txstate",
    explain="Group 1 is the part before @ (kim). Group 2 is the part between @ and .edu (txstate). <code>group(0)</code> would be the whole match.",
)

q(
    unit=6,
    slot=None,
    ch=2,
    topic=RX,
    tag="re.search",
    story=["An invoice system counts paid records."],
    ask="Which of the statements is accurate?",
    code=d("""
    import re

    records = ["A1 | PAID | 20", "A2 | UNPAID | 35", "A3 | PAID | 15"]
    count = 0
    for r in records:
        if re.search(r"PAID", r):
            count += 1

    print(count)
  """),
    options=["count is 3, because PAID also matches inside UNPAID", "count is 2", "count is 1", "None of the above"],
    out="3",
    checks=["count == 3"],
    explain='<code>re.search</code> finds the pattern anywhere, including inside "UNPAID". Search for <code>r"\\| PAID \\|"</code> (with the bars) to count only real PAID records.',
)

q(
    unit=6,
    slot=None,
    ch=2,
    topic=RX,
    tag="re.sub",
    story=["A text cleaner squeezes repeated spaces."],
    ask="What is the output?",
    kind="out",
    code=d("""
    import re

    messy = "too    many   spaces"

    print(re.sub(r"\\s+", " ", messy))  # Output?
  """),
    options=["too many spaces", "toomanyspaces", "too    many   spaces", "too_many_spaces"],
    out="too many spaces",
    explain="<code>\\s+</code> matches one or more spaces in a row, and each run is replaced by a single space.",
)

q(
    unit=6,
    slot=None,
    ch=2,
    topic=RX,
    tag="re.split",
    story=["A form splits a list of colours typed by a user."],
    ask="What is the output?",
    kind="out",
    code=d("""
    import re

    colours = re.split(r"[,;]\\s*", "red, green;blue ;  pink")

    print(colours)  # Output?
  """),
    options=[
        "['red', 'green', 'blue ', 'pink']",
        "['red', 'green', 'blue', 'pink']",
        "['red, green', 'blue ;  pink']",
        "['red', ' green', 'blue ', '  pink']",
    ],
    out="['red', 'green', 'blue ', 'pink']",
    explain='The pattern eats a comma or semicolon and the spaces <b>after</b> it. The space before ";" stays, so "blue " keeps its trailing space.',
)

# ---------------------------------------------------------------- Chapter 03: lists (unit 4)
q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="nested lists",
    story=[
        "A library keeps a list of books.",
        "Each sublist contains [ID, Title, Copies].",
        "A librarian lends out one copy.",
    ],
    ask="Which of the following statements is accurate?",
    after=True,
    code=d("""
    books = [
        [11, "Dune", 3],
        [12, "Emma", 2],
        [13, "Ulysses", 5]
    ]

    books[1][2] -= 1
    pick = books[-1]
  """),
    options=["Emma now has 1 copy", "Dune now has 2 copies", "pick is the book Emma", "None of the above"],
    checks=["books[1][2] == 1"],
    falses=["books[0][2] == 2", "pick[1] == 'Emma'"],
    explain="<code>books[1]</code> is the second book (Emma) and <code>[2]</code> is its copies, so 2 becomes 1. <code>books[-1]</code> is the last book, Ulysses.",
)

q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="append vs extend",
    story=["A shopping cart adds items in two different ways."],
    ask="What is the output?",
    kind="out",
    code=d("""
    cart = ["pen"]
    cart.append(["ink", "pad"])
    cart.extend(["tape"])

    print(len(cart), cart[1])  # Output?
  """),
    options=["3 ['ink', 'pad']", "4 ink", "4 ['ink', 'pad']", "3 ink"],
    out="3 ['ink', 'pad']",
    explain="<code>append</code> adds its argument as <b>one</b> item, even if it is a list. <code>extend</code> adds each item separately. So the cart is ['pen', ['ink', 'pad'], 'tape'].",
)

q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="pop and remove",
    story=["A clinic serves the first patient and one patient leaves the queue."],
    ask="What is the output?",
    kind="out",
    code=d("""
    queue = ["Ana", "Ben", "Cy", "Dee"]
    first = queue.pop(0)
    queue.remove("Dee")

    print(first, queue)  # Output?
  """),
    options=["Ana ['Ben', 'Cy']", "Dee ['Ana', 'Ben', 'Cy']", "Ana ['Ben', 'Cy', 'Dee']", "0 ['Ben', 'Cy']"],
    out="Ana ['Ben', 'Cy']",
    explain='<code>pop(0)</code> removes and returns the item at index 0. <code>remove("Dee")</code> deletes by value.',
)

q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="slicing",
    story=["A weather station stores a week of temperatures."],
    ask="What is the output?",
    kind="out",
    code=d("""
    temps = [61, 64, 70, 73, 68, 59, 55]

    print(temps[2:5], temps[::3])  # Output?
  """),
    options=[
        "[70, 73, 68] [61, 73, 55]",
        "[64, 70, 73] [61, 73, 55]",
        "[70, 73, 68, 59] [61, 70, 59]",
        "[70, 73, 68] [70, 59]",
    ],
    out="[70, 73, 68] [61, 73, 55]",
    explain="<code>[2:5]</code> is indexes 2, 3, 4. <code>[::3]</code> starts at index 0 and takes every 3rd item: indexes 0, 3, 6.",
)

q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="sort",
    story=["A teacher sorts exam scores and saves the result."],
    ask="What is the output?",
    kind="out",
    code=d("""
    scores = [88, 72, 95]
    result = scores.sort()

    print(result, scores)  # Output?
  """),
    options=["None [72, 88, 95]", "[72, 88, 95] [72, 88, 95]", "[72, 88, 95] [88, 72, 95]", "None [95, 88, 72]"],
    out="None [72, 88, 95]",
    explain="<code>sort()</code> changes the list in place and returns <code>None</code>. Use <code>sorted(scores)</code> if you want a new sorted list back.",
)

q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="list comprehension",
    story=["A store finds the items that cost under $10."],
    ask="What is the output?",
    kind="out",
    code=d("""
    prices = [4.0, 12.5, 30.0, 8.25]
    cheap = [p for p in prices if p < 10]

    print(len(cheap), sum(cheap))  # Output?
  """),
    options=["2 12.25", "3 24.75", "2 16.5", "4 54.75"],
    out="2 12.25",
    explain="Only 4.0 and 8.25 are under 10. Their sum is 12.25.",
)

q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="copy vs alias",
    story=["A designer copies a colour palette two ways, then adds a colour."],
    ask="Which of the following statements is accurate?",
    after=True,
    code=d("""
    a = ["red", "green"]
    b = a
    c = a.copy()

    b.append("blue")
  """),
    options=[
        "a has 3 colours and c has 2",
        "a and c both have 3 colours",
        "a has 2 colours and b has 3",
        "None of the above",
    ],
    checks=["len(a) == 3 and len(c) == 2"],
    falses=["len(c) == 3", "len(a) == 2"],
    explain="<code>b = a</code> does not copy: both names point to the same list, so appending through <code>b</code> changes <code>a</code>. <code>a.copy()</code> made a separate list.",
)

q(
    unit=4,
    slot="lists",
    ch=3,
    topic="Lists",
    tag="insert and index",
    story=["A recipe app adds a missing step."],
    ask="What is the output?",
    kind="out",
    code=d("""
    steps = ["wash", "dry"]
    steps.insert(1, "rinse")

    print(steps.index("dry"))  # Output?
  """),
    options=["2", "1", "3", "ValueError"],
    out="2",
    explain='<code>insert(1, ...)</code> puts "rinse" at index 1, pushing "dry" to index 2.',
)

# ---------------------------------------------------------------- Chapter 03: tuples (unit 4)
q(
    unit=4,
    slot="tuples",
    ch=3,
    topic="Tuples",
    tag="unpacking",
    story=["A flight board unpacks a flight record stored as a tuple."],
    ask="What is the output?",
    kind="out",
    code=d("""
    flight = ("AA204", "AUS", "JFK", 185)
    code, origin, dest, minutes = flight

    print(dest, minutes // 60)  # Output?
  """),
    options=["JFK 3", "AUS 3", "JFK 3.08", "JFK 185"],
    out="JFK 3",
    explain="Unpacking matches by position, so <code>dest</code> is the third value. 185 // 60 is 3 whole hours.",
)

q(
    unit=4,
    slot="tuples",
    ch=3,
    topic="Tuples",
    tag="immutability",
    story=["A video app stores a screen size as a tuple and tries to change it."],
    ask="What happens when this runs?",
    code=d("""
    size = (1920, 1080)
    size[0] = 1280

    print(size)
  """),
    options=[
        "A TypeError, because tuples cannot be changed",
        "It prints (1280, 1080)",
        "It prints (1920, 1280)",
        "An IndexError",
    ],
    raises="TypeError",
    explain="Tuples are immutable. To change one, build a new tuple: <code>size = (1280, size[1])</code>.",
)

q(
    unit=4,
    slot="tuples",
    ch=3,
    topic="Tuples",
    tag="tuple operations",
    story=["A schedule adds one more day to a tuple of days."],
    ask="What is the output?",
    kind="out",
    code=d("""
    week = ("Mon", "Tue", "Wed")
    more = week + ("Thu",)

    print(len(more), more.count("Mon"), week[-1])  # Output?
  """),
    options=["4 1 Wed", "4 1 Thu", "3 1 Wed", "4 0 Wed"],
    out="4 1 Wed",
    explain='<code>+</code> builds a new tuple of 4 days. <code>week</code> itself is unchanged, so its last item is still "Wed".',
)

q(
    unit=4,
    slot="tuples",
    ch=3,
    topic="Tuples",
    tag="tuple syntax",
    story=["A developer writes two values that look alike."],
    ask="What is the output?",
    kind="out",
    code=d("""
    a = ("solo")
    b = ("solo",)

    print(type(a), type(b))  # Output?
  """),
    options=[
        "<class 'str'> <class 'tuple'>",
        "<class 'tuple'> <class 'tuple'>",
        "<class 'str'> <class 'str'>",
        "<class 'tuple'> <class 'str'>",
    ],
    out="<class 'str'> <class 'tuple'>",
    explain='Brackets alone just group. It is the <b>comma</b> that makes a tuple, so a one-item tuple needs <code>("solo",)</code>.',
)

q(
    unit=4,
    slot="tuples",
    ch=3,
    topic="Tuples",
    tag="lists of tuples",
    story=["A class stores (name, score) pairs."],
    ask="What is the output?",
    kind="out",
    code=d("""
    scores = [("Cy", 85), ("Ana", 91), ("Ben", 78)]

    print(scores[2][0], sorted(scores)[0][1])  # Output?
  """),
    options=["Ben 91", "Ben 85", "78 Ana", "Cy 91"],
    out="Ben 91",
    explain="<code>scores[2][0]</code> is the name in the third pair. <code>sorted</code> orders tuples by their first item (the name), so Ana comes first and her score is 91.",
)

q(
    unit=4,
    slot="tuples",
    ch=3,
    topic="Tuples",
    tag="tuple assignment",
    story=["A program updates two counters on one line."],
    ask="What is the output?",
    kind="out",
    code=d("""
    a, b = 5, 9
    a, b = b, a + b

    print(a, b)  # Output?
  """),
    options=["9 14", "9 18", "5 14", "14 9"],
    out="9 14",
    explain="The right side is worked out first with the old values: (9, 5 + 9). Then both are assigned at once.",
)

# ---------------------------------------------------------------- Chapter 04: dictionaries (unit 5)
q(
    unit=5,
    slot="dicts",
    ch=4,
    topic="Dictionaries",
    tag="get",
    story=["A fruit stand checks its stock, including a fruit it does not sell."],
    ask="What is the output?",
    kind="out",
    code=d("""
    stock = {"apple": 5, "pear": 0}

    print(stock.get("kiwi", 0) + stock.get("apple", 0), "pear" in stock)  # Output?
  """),
    options=["5 True", "5 False", "KeyError", "None True"],
    out="5 True",
    explain='<code>get</code> returns the default (0) for a missing key instead of crashing. <code>in</code> checks keys, and "pear" is a key even though its value is 0.',
)

q(
    unit=5,
    slot="dicts",
    ch=4,
    topic="Dictionaries",
    tag="missing keys",
    story=["A gradebook looks up a student who has no grade yet."],
    ask="What happens when this runs?",
    code=d("""
    grades = {"S1": 90}

    print(grades["S2"])
  """),
    options=["A KeyError", "It prints None", "It prints 0", "It prints {}"],
    raises="KeyError",
    explain='Square brackets with a missing key raise <code>KeyError</code>. Check <code>"S2" in grades</code> first, or use <code>grades.get("S2")</code>.',
)

q(
    unit=5,
    slot="dicts",
    ch=4,
    topic="Dictionaries",
    tag="update and del",
    story=["An app changes a user's settings."],
    ask="What is the final dictionary?",
    kind="out",
    code=d("""
    settings = {"theme": "dark", "font": 12}
    settings.update({"font": 14, "lang": "en"})
    del settings["theme"]

    print(settings)  # Output?
  """),
    options=[
        "{'font': 14, 'lang': 'en'}",
        "{'theme': 'dark', 'font': 14, 'lang': 'en'}",
        "{'font': 12, 'lang': 'en'}",
        "{'font': 14}",
    ],
    out="{'font': 14, 'lang': 'en'}",
    explain='<code>update</code> changes "font" and adds "lang". <code>del</code> then removes "theme".',
)

q(
    unit=5,
    slot="dicts",
    ch=4,
    topic="Dictionaries",
    tag="items()",
    story=["A class election finds everyone tied for the most votes."],
    ask="What is the output?",
    kind="out",
    code=d("""
    votes = {"Ana": 12, "Ben": 7, "Cy": 12}
    top = max(votes.values())
    winners = [name for name, v in votes.items() if v == top]

    print(winners)  # Output?
  """),
    options=["['Ana', 'Cy']", "['Ana']", "['Cy']", "[12, 12]"],
    out="['Ana', 'Cy']",
    explain="<code>items()</code> gives each (key, value) pair. Both Ana and Cy have the top value, 12.",
)

q(
    unit=5,
    slot="dicts",
    ch=4,
    topic="Dictionaries",
    tag="nested dictionaries",
    story=["A registrar tracks a course's room and open seats.", "Five students enrol."],
    ask="What is the output?",
    kind="out",
    code=d("""
    course = {"CS1342": {"room": "DERR 231", "seats": 40}}
    course["CS1342"]["seats"] -= 5

    print(course["CS1342"]["seats"], len(course))  # Output?
  """),
    options=["35 1", "35 2", "40 1", "KeyError"],
    out="35 1",
    explain="The first key picks the inner dictionary, the second key picks its seats. The outer dictionary has only one key.",
)

q(
    unit=5,
    slot="dicts",
    ch=4,
    topic="Dictionaries",
    tag="zip",
    story=["A coach pairs names with ages, but one age is missing."],
    ask="What is the output?",
    kind="out",
    code=d("""
    names = ["Ana", "Ben", "Cy"]
    ages = [19, 21]
    roster = dict(zip(names, ages))

    print(roster)  # Output?
  """),
    options=[
        "{'Ana': 19, 'Ben': 21}",
        "{'Ana': 19, 'Ben': 21, 'Cy': None}",
        "ValueError",
        "{'Ana': 19, 'Ben': 21, 'Cy': 0}",
    ],
    out="{'Ana': 19, 'Ben': 21}",
    explain="<code>zip</code> stops at the shorter list, so Cy is left out.",
)

q(
    unit=5,
    slot="dicts",
    ch=4,
    topic="Dictionaries",
    tag="copy vs alias",
    story=["A cafe tests a price change on two versions of its menu."],
    ask="What is the output?",
    kind="out",
    code=d("""
    menu = {"tea": 3}
    same = menu
    test = menu.copy()

    same["tea"] = 4
    test["tea"] = 5

    print(menu["tea"])  # Output?
  """),
    options=["4", "3", "5", "KeyError"],
    out="4",
    explain="<code>same</code> is another name for <code>menu</code>, so its change shows up. <code>test</code> is a separate copy and does not affect <code>menu</code>.",
)

# ---------------------------------------------------------------- Chapter 04: sets (unit 5)
q(
    unit=5,
    slot="sets",
    ch=4,
    topic="Sets",
    tag="set operations",
    story=["A school stores the members of two clubs as sets."],
    ask="What is the coordinator trying to find out?",
    after=True,
    code=d("""
    robotics = {"Ana", "Ben", "Cy", "Dee"}
    chess = {"Ben", "Dee", "Eli"}

    only_robotics = robotics - chess
  """),
    options=[
        "Students in robotics who are not in chess",
        "Students in both clubs",
        "Students in either club",
        "Students in exactly one club",
    ],
    checks=["only_robotics == {'Ana', 'Cy'}"],
    explain="Difference <code>a - b</code> keeps the items of <code>a</code> that are not in <code>b</code>. Both clubs would be <code>&amp;</code>, either club <code>|</code>, exactly one <code>^</code>.",
)

q(
    unit=5,
    slot="sets",
    ch=4,
    topic="Sets",
    tag="set operations",
    story=["A lab compares sensor IDs from two days."],
    ask="What is the output?",
    kind="out",
    code=d("""
    monday = {1, 2, 3, 4}
    tuesday = {3, 4, 5}

    print(len(monday ^ tuesday), len(monday | tuesday))  # Output?
  """),
    options=["3 5", "2 5", "3 7", "5 3"],
    out="3 5",
    explain="<code>^</code> keeps IDs seen on only one day: 1, 2, 5. <code>|</code> combines both days without repeats: 1 to 5.",
)

q(
    unit=5,
    slot="sets",
    ch=4,
    topic="Sets",
    tag="duplicates",
    story=["A door scanner logs student IDs, some more than once."],
    ask="What is the output?",
    kind="out",
    code=d("""
    scans = [104, 101, 104, 103, 101]
    visitors = set(scans)

    print(len(scans), len(visitors))  # Output?
  """),
    options=["5 3", "5 5", "3 3", "5 2"],
    out="5 3",
    explain="A set keeps each value once, so the 5 scans come from 3 different students.",
)

q(
    unit=5,
    slot="sets",
    ch=4,
    topic="Sets",
    tag="empty set",
    story=["A student wants to start with an empty set of tags."],
    ask="Which of the following statements is accurate?",
    after=True,
    code=d("""
    tags = {}
  """),
    options=[
        "tags is an empty dictionary, not a set",
        "tags is an empty set",
        "This line raises a SyntaxError",
        "None of the above",
    ],
    checks=["type(tags) == dict"],
    explain="<code>{}</code> is an empty dictionary. An empty set is written <code>set()</code>.",
)

q(
    unit=5,
    slot="sets",
    ch=4,
    topic="Sets",
    tag="add",
    story=["A paint shop records each colour sold today."],
    ask="What is the output?",
    kind="out",
    code=d("""
    sold = {"red"}
    for c in ["blue", "red", "green", "blue"]:
        sold.add(c)

    print(len(sold), "blue" in sold)  # Output?
  """),
    options=["3 True", "5 True", "4 True", "3 False"],
    out="3 True",
    explain="Adding a colour that is already in the set does nothing, so only red, blue and green remain.",
)

# ---------------------------------------------------------------- Chapter 05: match (unit 3)
q(
    unit=3,
    slot="match",
    ch=5,
    topic="Match",
    tag="match",
    story=["A robot accepts several words for the same command.", "Consider the following program:"],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    cmd = "halt"

    match cmd:
        case "go" | "start":
            msg = "Moving"
        case "stop" | "halt":
            msg = "Stopping"
        case _:
            msg = "Unknown command"

    print(msg)
  """),
    options=["Stopping", "Moving", "Unknown command", "Invalid match pattern"],
    out="Stopping",
    explain='<code>|</code> in a case means "or", so "halt" matches the second case.',
)

q(
    unit=3,
    slot="match",
    ch=5,
    topic="Match",
    tag="match",
    story=["A store system handles orders stored as (action, amount) tuples."],
    ask="What is the value of `result`?",
    after=True,
    kind="out",
    code=d("""
    order = ("refund", 25)

    match order:
        case ("buy", amount):
            result = f"Charge ${amount}"
        case ("refund", amount):
            result = f"Refund ${amount}"
        case _:
            result = "Unknown order"

    print(result)
  """),
    options=["Refund $25", "Charge $25", "Unknown order", "Refund $amount"],
    out="Refund $25",
    explain="The tuple pattern checks the first item and captures the second into <code>amount</code>.",
)

q(
    unit=3,
    slot="match",
    ch=5,
    topic="Match",
    tag="match",
    story=["A planner prints a message for the day of the week."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    day = "Monday"

    match day:
        case "monday":
            note = "Start of the week"
        case "friday":
            note = "Almost weekend"
        case _:
            note = "Midweek"

    print(note)
  """),
    options=["Midweek", "Start of the week", "Almost weekend", "Nothing is printed"],
    out="Midweek",
    explain='String matching is case-sensitive: "Monday" is not "monday", so the wildcard <code>_</code> catches it.',
)

q(
    unit=3,
    slot="match",
    ch=5,
    topic="Match",
    tag="match",
    story=["A web server turns a status code into a message."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    status = 404

    match status:
        case 200:
            text = "OK"
        case 404:
            text = "Not Found"
        case 500:
            text = "Server Error"
        case _:
            text = "Other"

    print(text)
  """),
    options=["Not Found", "OK", "Other", "Server Error"],
    out="Not Found",
    explain="The value is compared with each case in order, and only the first match runs.",
)

q(
    unit=3,
    slot="match",
    ch=5,
    topic="Match",
    tag="match",
    story=["A developer puts the catch-all case first."],
    ask="What happens when this runs?",
    after=True,
    code=d("""
    size = "M"

    match size:
        case _:
            price = 0
        case "S":
            price = 10
        case "M":
            price = 12

    print(price)
  """),
    options=[
        "A SyntaxError, because the wildcard case makes the later cases unreachable",
        "It prints 12",
        "It prints 0",
        "It prints 10",
    ],
    raises="SyntaxError",
    explain="Python refuses to run a <code>match</code> where <code>case _</code> comes before other cases. The wildcard must be last.",
)

# ---------------------------------------------------------------- Chapter 05: conditionals (unit 3)
q(
    unit=3,
    slot="cond",
    ch=5,
    topic="Conditionals",
    tag="elif order",
    story=["A speed camera sets a fine.", "The following structure is used:"],
    ask="What is the fine?",
    after=True,
    kind="out",
    code=d("""
    speed = 84

    if speed > 60:
        fine = 50
    elif speed > 70:
        fine = 100
    elif speed > 80:
        fine = 200
    else:
        fine = 0

    print(fine)
  """),
    options=["50", "200", "100", "0"],
    out="50",
    explain="Only the <b>first</b> true branch runs. 84 &gt; 60 is already True, so the stricter checks are never reached. Put the biggest threshold first.",
)

q(
    unit=3,
    slot="cond",
    ch=5,
    topic="Conditionals",
    tag="if/elif/else",
    story=["A driving app checks whether someone may drive."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    age = 17
    has_permit = True

    if age >= 18:
        status = "Can drive"
    elif has_permit:
        status = "Can drive with an adult"
    else:
        status = "Cannot drive"

    print(status)
  """),
    options=["Can drive with an adult", "Can drive", "Cannot drive", "Nothing is printed"],
    out="Can drive with an adult",
    explain="17 &gt;= 18 is False, so Python checks the <code>elif</code>, which is True.",
)

q(
    unit=3,
    slot="cond",
    ch=5,
    topic="Conditionals",
    tag="separate ifs",
    story=["A grading script builds a label from two checks."],
    ask="Which of the statements is accurate?",
    after=True,
    code=d("""
    score = 85
    label = ""

    if score >= 80:
        label += "B"
    if score >= 70:
        label += "C"

    print(label)
  """),
    options=[
        "The output is BC, because both if statements run",
        "The output is B",
        "The output is C",
        "None of the above",
    ],
    out="BC",
    explain="These are two separate <code>if</code> statements, not an <code>if/elif</code> chain, so each one is checked.",
)

q(
    unit=3,
    slot="cond",
    ch=5,
    topic="Conditionals",
    tag="ternary",
    story=["A weather app picks a tip with a conditional expression."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    temp = 95

    tip = "Stay inside" if temp > 100 else "Drink water"

    print(tip)
  """),
    options=["Drink water", "Stay inside", "Stay inside Drink water", "True"],
    out="Drink water",
    explain="<code>A if condition else B</code> gives A when the condition is True, otherwise B. 95 &gt; 100 is False.",
)

q(
    unit=3,
    slot="cond",
    ch=5,
    topic="Conditionals",
    tag="truthiness",
    story=["A greeting checks whether a name was entered."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    name = ""

    if name:
        print("Hi", name)
    else:
        print("Name missing")
  """),
    options=["Name missing", "Hi", "Hi name", "Nothing is printed"],
    out="Name missing",
    explain="An empty string counts as False in a condition. Any non-empty string counts as True.",
)

q(
    unit=3,
    slot="cond",
    ch=5,
    topic="Conditionals",
    tag="logical operators",
    story=["A store gives $10 off to members or to orders of $100 or more."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    is_member = False
    total = 120

    if is_member or total >= 100:
        discount = 10
    else:
        discount = 0

    print(total - discount)
  """),
    options=["110", "120", "100", "10"],
    out="110",
    explain="<code>or</code> needs only one side to be True. 120 &gt;= 100 is True, so the discount applies.",
)

# ---------------------------------------------------------------- Chapter 05: for loops (unit 3)
q(
    unit=3,
    slot="for",
    ch=5,
    topic="For Loop",
    tag="range",
    story=["A pedometer adds readings taken every third minute."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    total = 0

    for minute in range(1, 10, 3):
        total += minute

    print(total)
  """),
    options=["12", "15", "22", "45"],
    out="12",
    explain="<code>range(1, 10, 3)</code> gives 1, 4, 7 (it stops before 10). 1 + 4 + 7 = 12.",
)

q(
    unit=3,
    slot="for",
    ch=5,
    topic="For Loop",
    tag="loop purpose",
    story=["A weather service stores tomorrow's highs in a dictionary."],
    ask="What is the main purpose of this loop?",
    after=True,
    code=d("""
    forecast = {"Austin": 101, "Dallas": 98, "El Paso": 104}

    for city, high in forecast.items():
        if high >= 100:
            print(f"Heat alert: {city}")
  """),
    options=[
        "Warning about cities with a high of 100 or more",
        "Setting every high to 100",
        "Removing hot cities from the dictionary",
        "Sorting the cities by temperature",
    ],
    out="Heat alert: Austin\nHeat alert: El Paso",
    explain="The loop only reads each pair and prints a message for the hot ones. It never changes the dictionary.",
)

q(
    unit=3,
    slot="for",
    ch=5,
    topic="For Loop",
    tag="break",
    story=["A security check looks for the first password that is long enough."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    passwords = ["abc", "letmein", "S3cure!", "pass"]
    found = None

    for p in passwords:
        if len(p) >= 7:
            found = p
            break

    print(found)
  """),
    options=["letmein", "S3cure!", "None", "pass"],
    out="letmein",
    explain='Both "letmein" and "S3cure!" have 7 characters, but <code>break</code> stops the loop at the first one.',
)

q(
    unit=3,
    slot="for",
    ch=5,
    topic="For Loop",
    tag="continue",
    story=["A text checker counts the letters in a code, skipping digits."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    count = 0

    for ch in "a1b2c3":
        if ch.isdigit():
            continue
        count += 1

    print(count)
  """),
    options=["3", "6", "0", "4"],
    out="3",
    explain="<code>continue</code> skips the rest of the loop body for digits, so only a, b and c are counted.",
)

q(
    unit=3,
    slot="for",
    ch=5,
    topic="For Loop",
    tag="nested loops",
    story=["A seating chart counts pairs in a triangle layout."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    pairs = 0

    for row in range(4):
        for seat in range(row):
            pairs += 1

    print(pairs)
  """),
    options=["6", "16", "4", "10"],
    out="6",
    explain="The inner loop runs 0, 1, 2, then 3 times, so pairs is 0 + 1 + 2 + 3 = 6.",
)

q(
    unit=3,
    slot="for",
    ch=5,
    topic="For Loop",
    tag="accumulator",
    story=["A word puzzle builds a new word one letter at a time."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    word = ""

    for ch in "stressed":
        word = ch + word

    print(word)
  """),
    options=["desserts", "stressed", "s", "d"],
    out="desserts",
    explain="Each letter is added to the <b>front</b>, so the word comes out reversed.",
)

q(
    unit=3,
    slot="for",
    ch=5,
    topic="For Loop",
    tag="loop variable",
    story=["A store tries to double every price in a list."],
    ask="Which of the following statements is accurate?",
    after=True,
    code=d("""
    prices = [10, 20, 30]

    for p in prices:
        p = p * 2

    print(prices)
  """),
    options=[
        "The list is unchanged, because p is only a copy of each value",
        "The output is [20, 40, 60]",
        "The output is [10, 20, 30, 20, 40, 60]",
        "None of the above",
    ],
    out="[10, 20, 30]",
    explain="Assigning to <code>p</code> only changes the loop variable. To change the list, write to <code>prices[i]</code> or build a new list.",
)

# ---------------------------------------------------------------- Chapter 05: while loops (unit 3)
q(
    unit=3,
    slot="while",
    ch=5,
    topic="While Loop",
    tag="while",
    story=["A phone tries each saved PIN guess until it unlocks."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    guesses = ["1111", "4321", "9999"]
    tries = 0
    unlocked = False

    while tries < len(guesses) and not unlocked:
        if guesses[tries] == "4321":
            unlocked = True
        tries += 1

    print(tries, unlocked)
  """),
    options=["2 True", "1 True", "3 True", "2 False"],
    out="2 True",
    explain="The second guess unlocks the phone. <code>tries</code> still increases after it, so it is 2, and then <code>not unlocked</code> ends the loop.",
)

q(
    unit=3,
    slot="while",
    ch=5,
    topic="While Loop",
    tag="while",
    story=["A file is split into thirds until it is small enough."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    size = 100
    steps = 0

    while size > 1:
        size //= 3
        steps += 1

    print(steps, size)
  """),
    options=["4 1", "3 3", "5 0", "4 0"],
    out="4 1",
    explain="100 → 33 → 11 → 3 → 1 takes 4 steps, then <code>1 &gt; 1</code> is False.",
)

q(
    unit=3,
    slot="while",
    ch=5,
    topic="While Loop",
    tag="endless loop",
    story=["A loop should skip step 2 of a 5-step process."],
    ask="What happens when this runs?",
    after=True,
    code=d("""
    step = 0

    while step < 5:
        if step == 2:
            continue
        step += 1
  """),
    options=[
        "The loop never ends, because step stays at 2",
        "It skips step 2 and stops at 5",
        "It stops when step is 2",
        "It raises an error",
    ],
    hangs=True,
    explain="When <code>step</code> is 2, <code>continue</code> jumps back to the condition before <code>step += 1</code> runs. Increase the counter before any <code>continue</code>.",
)

q(
    unit=3,
    slot="while",
    ch=5,
    topic="While Loop",
    tag="queue",
    story=["A kitchen processes an order queue and skips empty or short codes."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    orders = ["A12", "X", "B07", ""]
    i = 0
    done = 0

    while i < len(orders):
        order = orders[i]
        i += 1
        if len(order) < 3:
            continue
        done += 1

    print(done)
  """),
    options=["2", "4", "3", "1"],
    out="2",
    explain='The index moves on before the <code>continue</code>, so the loop is safe. Only "A12" and "B07" have 3 or more characters.',
)

q(
    unit=3,
    slot="while",
    ch=5,
    topic="While Loop",
    tag="break",
    story=["A savings account gets $25 each month until it reaches $150."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    balance = 50
    month = 0

    while True:
        balance += 25
        month += 1
        if balance >= 150:
            break

    print(month, balance)
  """),
    options=["4 150", "5 175", "4 125", "3 150"],
    out="4 150",
    explain="50 → 75 → 100 → 125 → 150 takes 4 months. <code>break</code> leaves the <code>while True</code> loop.",
)

q(
    unit=3,
    slot="while",
    ch=5,
    topic="While Loop",
    tag="sentinel",
    story=["A cashier types prices and enters -1 to finish.", "The user types 4, 7, then -1."],
    ask="What is printed?",
    after=True,
    kind="out",
    stdin="4\n7\n-1\n",
    code=d("""
    total = 0
    price = int(input())

    while price != -1:
        total += price
        price = int(input())

    print(total)
  """),
    options=["11", "10", "12", "4"],
    out="11",
    explain="The loop adds 4 and 7. When -1 is read, the condition is False, so -1 is never added.",
)

q(
    unit=3,
    slot="while",
    ch=5,
    topic="While Loop",
    tag="counter",
    story=["A rocket launch counts down on one line."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    t = 3

    while t > 0:
        print(t, end=" ")
        t -= 1

    print("Go!")
  """),
    options=["3 2 1 Go!", "3 2 1 0 Go!", "2 1 0 Go!", "Go!"],
    out="3 2 1 Go!",
    explain='The loop prints 3, 2 and 1 with a space after each (<code>end=" "</code>), then stops when <code>t</code> reaches 0.',
)

# ---------------------------------------------------------------- Chapter 06: functions (unit 7)
q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="default arguments",
    story=["A shipping site charges $2 per kg, plus $10 for express."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def ship(weight, express=False):
        cost = weight * 2
        if express:
            cost += 10
        return cost

    print(ship(3), ship(3, True))
  """),
    options=["6 16", "16 16", "6 6", "6 13"],
    out="6 16",
    explain="The first call uses the default <code>express=False</code>. The second passes True, so 10 is added.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="print vs return",
    story=["A greeter function prints a message."],
    ask="What is the value of `result`?",
    after=True,
    code=d("""
    def greet(name):
        print(f"Hi, {name}")

    result = greet("Lee")
  """),
    options=["None", "Hi, Lee", '"Hi, Lee"', "An error, because greet has no return"],
    out="Hi, Lee",
    checks=["result is None"],
    explain="The function prints, but it never returns anything, so the call gives <code>None</code>.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="keyword arguments",
    story=["A hotel books a room. Guests default to 1."],
    ask="What does this function call return?",
    after=True,
    kind="out",
    code=d("""
    def book(room, nights, guests=1):
        return f"{room}: {nights} nights, {guests} guests"

    entry = book(nights=2, room="204")
    print(entry)
  """),
    options=[
        "204: 2 nights, 1 guests",
        "2: 204 nights, 1 guests",
        "An error, because the arguments are out of order",
        "204: 2 nights, None guests",
    ],
    out="204: 2 nights, 1 guests",
    explain="Keyword arguments are matched by name, so their order does not matter. <code>guests</code> uses its default.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="keyword arguments",
    story=["A different call to the same hotel function."],
    ask="What happens when this runs?",
    after=True,
    code=d("""
    def book(room, nights, guests=1):
        return f"{room}: {nights} nights, {guests} guests"

    print(book(room="204", 2))
  """),
    options=[
        "A SyntaxError, because a positional argument follows a keyword argument",
        "It prints 204: 2 nights, 1 guests",
        "It prints 204: None nights, 2 guests",
        "A TypeError, because nights is missing",
    ],
    raises="SyntaxError",
    explain='Positional arguments must come before keyword arguments. <code>book("204", nights=2)</code> would work.',
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="*args",
    story=["A cash register adds any number of item prices."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def total(*items):
        return sum(items), len(items)

    print(total(4, 5, 6))
  """),
    options=["(15, 3)", "15 3", "[15, 3]", "(4, 5, 6)"],
    out="(15, 3)",
    explain="<code>*items</code> collects the arguments into a tuple. Returning two values separated by a comma returns one tuple.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="**kwargs",
    story=["A profile function accepts any extra details as keyword arguments."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def profile(name, **info):
        return f"{name} has {len(info)} extra fields: {', '.join(info)}"

    print(profile("Ana", major="CS", year=2))
  """),
    options=[
        "Ana has 2 extra fields: major, year",
        "Ana has 2 extra fields: CS, 2",
        "Ana has 3 extra fields: name, major, year",
        "A TypeError",
    ],
    out="Ana has 2 extra fields: major, year",
    explain="<code>**info</code> collects the keyword arguments into a dictionary. Joining a dictionary joins its <b>keys</b>.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="scope",
    story=["A function tries to change a counter."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    count = 5

    def reset():
        count = 0
        return count

    reset()
    print(count)
  """),
    options=["5", "0", "None", "An UnboundLocalError"],
    out="5",
    explain="Assigning inside the function creates a new <b>local</b> <code>count</code>. The global one is untouched unless the function says <code>global count</code>.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="global",
    story=["A donation tracker keeps a running total."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    total = 0

    def donate(amount):
        global total
        total += amount

    donate(4)
    donate(6)
    print(total)
  """),
    options=["10", "6", "0", "An error, because total is not defined in donate"],
    out="10",
    explain="<code>global total</code> lets the function change the variable outside it, so both donations are added.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="lambda",
    story=["A dean's list ranks students by GPA."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    students = [("Ana", 3.2), ("Ben", 3.9), ("Cy", 3.5)]

    ranked = sorted(students, key=lambda s: s[1], reverse=True)
    print(ranked[0][0])
  """),
    options=["Ben", "Ana", "Cy", "3.9"],
    out="Ben",
    explain="The <code>key</code> sorts by the GPA (index 1). <code>reverse=True</code> puts the highest first.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="return",
    story=["A form checks an age and returns a category."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def category(age):
        if age < 0:
            return "invalid"
        if age < 18:
            return "minor"
        return "adult"

    print(category(-3), category(18))
  """),
    options=["invalid adult", "invalid minor", "minor adult", "invalid minor adult"],
    out="invalid adult",
    explain="<code>return</code> leaves the function at once. 18 is not &lt; 18, so it reaches the last line.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="returning several values",
    story=["A sensor report finds the lowest and highest readings."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def low_high(readings):
        return min(readings), max(readings)

    lo, hi = low_high([7, 2, 9])
    print(hi - lo)
  """),
    options=["7", "2", "9", "-7"],
    out="7",
    explain="The function returns a tuple (2, 9), which is unpacked into <code>lo</code> and <code>hi</code>. 9 − 2 = 7.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="lists as arguments",
    story=["A function adds a tag to a list it is given."],
    ask="Which of the following statements is accurate?",
    after=True,
    code=d("""
    def add_tag(tags):
        tags.append("new")

    my_tags = ["sale"]
    add_tag(my_tags)

    print(my_tags)
  """),
    options=[
        "my_tags becomes ['sale', 'new'], because the function changes the same list",
        "my_tags stays ['sale'], because the function has no return",
        "The output is None",
        "None of the above",
    ],
    out="['sale', 'new']",
    explain="The function receives the same list object, and <code>append</code> changes it in place. No return is needed.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="type hints",
    story=["An area function has type hints, but is called with a string."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def area(w: int, h: int) -> int:
        \"\"\"Return the area of a rectangle.\"\"\"
        return w * h

    print(area(2, "3"))
  """),
    options=["33", "6", "A TypeError, because h must be an int", "23"],
    out="33",
    explain='Type hints are notes for people and tools. Python does not enforce them, so 2 * "3" repeats the string.',
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="missing return",
    story=["A helper should double a number, but the author forgot something."],
    ask="What happens when this runs?",
    after=True,
    code=d("""
    def double(x):
        x * 2

    print(double(4) + 1)
  """),
    options=["A TypeError, because double returns None", "It prints 9", "It prints 5", "It prints 8"],
    raises="TypeError",
    explain="Without <code>return</code> the function gives <code>None</code>, and <code>None + 1</code> is a TypeError.",
)

q(
    unit=7,
    slot="functions",
    ch=6,
    topic="",
    tag="calling functions",
    story=["A checkout adds 8% tax using a helper function."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def tax(price):
        return price * 0.08

    def total(price):
        return round(price + tax(price), 2)

    print(total(25))
  """),
    options=["27.0", "27", "2.0", "25.08"],
    out="27.0",
    explain="tax(25) is 2.0, so the total is 27.0. It is a float because 25 * 0.08 is a float.",
)

# ---------------------------------------------------------------- Chapter 07 (unit 8)
CH7 = "Exceptions"
q(
    unit=8,
    slot=None,
    ch=7,
    topic=CH7,
    tag="try/except/else/finally",
    story=["A converter reads a number typed as text."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    try:
        n = int("42")
    except ValueError:
        print("bad", end=" ")
    else:
        print("ok", end=" ")
    finally:
        print("done")
  """),
    options=["ok done", "bad done", "ok", "done"],
    out="ok done",
    explain="No error happened, so <code>else</code> runs. <code>finally</code> runs every time.",
)

q(
    unit=8,
    slot=None,
    ch=7,
    topic=CH7,
    tag="ValueError",
    story=["A survey adds up answers, but some are not numbers."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    answers = ["10", "abc", "5"]
    total = 0

    for a in answers:
        try:
            total += int(a)
        except ValueError:
            print(f"Skipped {a}", end="; ")

    print(total)
  """),
    options=["Skipped abc; 15", "15", "Skipped abc; 10", "A ValueError stops the program"],
    out="Skipped abc; 15",
    explain='<code>int("abc")</code> raises ValueError, which is caught for that answer only. The loop carries on with "5".',
)

q(
    unit=8,
    slot=None,
    ch=7,
    topic=CH7,
    tag="which except runs",
    story=["A program reads past the end of a list."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    try:
        nums = [1, 2]
        print(nums[5])
    except ValueError:
        print("value")
    except IndexError:
        print("index")
    except Exception:
        print("other")
  """),
    options=["index", "value", "other", "index other"],
    out="index",
    explain="Python runs the first <code>except</code> that matches the error type. Only one handler runs.",
)

q(
    unit=8,
    slot=None,
    ch=7,
    topic=CH7,
    tag="raise",
    story=["A bank function refuses withdrawals larger than the balance."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    def withdraw(balance, amount):
        if amount > balance:
            raise ValueError("Insufficient funds")
        return balance - amount

    try:
        withdraw(50, 80)
    except ValueError as e:
        print(e)
  """),
    options=["Insufficient funds", "-30", "ValueError", "Nothing is printed"],
    out="Insufficient funds",
    explain="<code>raise</code> stops the function. <code>except ... as e</code> catches it, and printing <code>e</code> shows its message.",
)

q(
    unit=8,
    slot=None,
    ch=7,
    topic=CH7,
    tag="finally",
    story=["A report divides by a count that turned out to be zero."],
    ask="Which of the following statements is accurate?",
    after=True,
    code=d("""
    count = 0

    try:
        average = 100 / count
    finally:
        print("cleanup")
  """),
    options=[
        "It prints cleanup, then stops with a ZeroDivisionError",
        "It prints cleanup and continues normally",
        "It stops with a ZeroDivisionError without printing anything",
        "None of the above",
    ],
    out="cleanup",
    raises="ZeroDivisionError",
    explain="<code>finally</code> always runs, but without an <code>except</code> the error is not handled, so it still stops the program afterwards.",
)

q(
    unit=8,
    slot=None,
    ch=7,
    topic="Modules",
    tag="imports",
    story=["A script imports one function from math, then uses the module name."],
    ask="What happens when this runs?",
    after=True,
    code=d("""
    from math import floor

    print(floor(2.7))
    print(math.ceil(2.1))
  """),
    options=[
        "It prints 2, then raises a NameError because math was not imported",
        "It prints 2 and 3",
        "It prints 3 and 3",
        "It raises an ImportError",
    ],
    out="2",
    raises="NameError",
    explain="<code>from math import floor</code> only brings in the name <code>floor</code>. To write <code>math.ceil</code>, use <code>import math</code>.",
)

# ---------------------------------------------------------------- Chapter 08 (unit 9)
CH8 = "Text, CSV and JSON files"
q(
    unit=9,
    slot=None,
    ch=8,
    topic=CH8,
    tag="write and append",
    story=["A logger writes two lines, then appends a third."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    with open("log.txt", "w", encoding="utf-8") as f:
        f.write("start\\n")
        f.write("load\\n")

    with open("log.txt", "a", encoding="utf-8") as f:
        f.write("stop\\n")

    with open("log.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()

    print(len(lines), lines[-1].strip())
  """),
    options=["3 stop", "1 stop", "3 stop\\n", "2 load"],
    out="3 stop",
    explain='Mode <code>"a"</code> adds to the end of the file. <code>readlines()</code> keeps each \\n, which <code>strip()</code> removes.',
)

q(
    unit=9,
    slot=None,
    ch=8,
    topic=CH8,
    tag="write mode",
    story=["A program saves a note twice in write mode."],
    ask="Which of the following statements is accurate?",
    after=True,
    code=d("""
    with open("note.txt", "w", encoding="utf-8") as f:
        f.write("first\\n")

    with open("note.txt", "w", encoding="utf-8") as f:
        f.write("second\\n")

    with open("note.txt", encoding="utf-8") as f:
        text = f.read()
  """),
    options=[
        'The file only contains second, because "w" empties the file first',
        "The file contains first and second",
        "The second open raises an error because the file exists",
        "None of the above",
    ],
    checks=["text == 'second\\n'"],
    explain='Opening with <code>"w"</code> creates the file or empties it. Use <code>"a"</code> to add to it.',
)

q(
    unit=9,
    slot=None,
    ch=8,
    topic=CH8,
    tag="reading records",
    story=["A gradebook file stores one name|score record per line."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    with open("grades.txt", "w", encoding="utf-8") as f:
        f.write("Ana|91\\n")
        f.write("Ben|78\\n")

    total = 0
    with open("grades.txt", encoding="utf-8") as f:
        for line in f:
            name, score = line.strip().split("|")
            total += int(score)

    print(total)
  """),
    options=["169", "9178", "A TypeError", "91"],
    out="169",
    explain='Each line is stripped and split on "|". The score is text, so <code>int()</code> is needed before adding.',
)

q(
    unit=9,
    slot=None,
    ch=8,
    topic=CH8,
    tag="json",
    story=["An app saves a profile as JSON and loads it back."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    import json

    profile = {"name": "Ana", "scores": [90, 85]}
    with open("profile.json", "w", encoding="utf-8") as f:
        json.dump(profile, f)

    with open("profile.json", encoding="utf-8") as f:
        loaded = json.load(f)

    print(loaded["scores"][1], type(loaded))
  """),
    options=["85 <class 'dict'>", "85 <class 'str'>", "90 <class 'dict'>", "[90, 85] <class 'dict'>"],
    out="85 <class 'dict'>",
    explain="<code>json.load</code> turns the file back into Python objects: the dictionary and its list come back as they were.",
)

q(
    unit=9,
    slot=None,
    ch=8,
    topic=CH8,
    tag="csv",
    story=["A CSV file of scores is written and read back."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    import csv

    with open("scores.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "score"])
        writer.writerow(["Ben", 78])

    with open("scores.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))

    print(rows[1][1] * 2)
  """),
    options=["7878", "156", "['Ben', '78', 'Ben', '78']", "A TypeError"],
    out="7878",
    explain='<code>csv.reader</code> gives every value as a <b>string</b>, so "78" * 2 repeats it. Use <code>int(rows[1][1])</code> to do maths.',
)

# ---------------------------------------------------------------- Chapter 09 (unit 9)
q(
    unit=9,
    slot=None,
    ch=9,
    topic="datetime",
    tag="datetime",
    story=["A library sets a due date 30 days after checkout."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    from datetime import date, timedelta

    checkout = date(2026, 12, 5)
    due = checkout + timedelta(days=30)

    print(due)
  """),
    options=["2027-01-04", "2026-12-35", "2027-01-05", "2026-01-04"],
    out="2027-01-04",
    explain="<code>timedelta</code> handles month and year changes for you: December has 31 days.",
)

q(
    unit=9,
    slot=None,
    ch=9,
    topic="map, filter and reduce",
    tag="map and filter",
    story=["A scoring system keeps the even scores and doubles them."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    scores = [3, 8, 12, 5]

    evens = list(filter(lambda n: n % 2 == 0, scores))
    doubled = list(map(lambda n: n * 2, evens))

    print(doubled)
  """),
    options=["[16, 24]", "[8, 12]", "[6, 16, 24, 10]", "[False, True, True, False]"],
    out="[16, 24]",
    explain="<code>filter</code> keeps items where the function is True (8, 12). <code>map</code> applies a function to every item.",
)

q(
    unit=9,
    slot=None,
    ch=9,
    topic="map, filter and reduce",
    tag="reduce",
    story=["A probability tool multiplies a list of numbers together."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    from functools import reduce

    result = reduce(lambda a, b: a * b, [2, 3, 4])

    print(result)
  """),
    options=["24", "9", "[2, 6, 24]", "234"],
    out="24",
    explain="<code>reduce</code> combines the items two at a time: 2 × 3 = 6, then 6 × 4 = 24.",
)

q(
    unit=9,
    slot=None,
    ch=9,
    topic="itertools",
    tag="itertools",
    story=["A tournament plays every pair of teams once."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    from itertools import combinations

    teams = ["A", "B", "C", "D"]
    games = list(combinations(teams, 2))

    print(len(games), games[0])
  """),
    options=["6 ('A', 'B')", "12 ('A', 'B')", "6 ('A', 'A')", "4 ('A', 'B')"],
    out="6 ('A', 'B')",
    explain="<code>combinations</code> gives each pair once, ignoring order: AB AC AD BC BD CD.",
)

q(
    unit=9,
    slot=None,
    ch=9,
    topic="calendar",
    tag="calendar",
    story=["A planner checks leap years and the length of February."],
    ask="What is printed?",
    after=True,
    kind="out",
    code=d("""
    import calendar

    print(calendar.isleap(2028), calendar.monthrange(2026, 2)[1])
  """),
    options=["True 28", "True 29", "False 28", "False 29"],
    out="True 28",
    explain="2028 is a leap year, but 2026 is not, so February 2026 has 28 days. <code>monthrange</code> returns (first weekday, number of days).",
)


# ================================================================ Unit quiz banks
# Everything below is for the unit quizzes, checkpoints and mock finals only (slot=None),
# so every unit has a pool of about 25 questions in the same exam layout.


def uq(unit, ch, topic, tag, story, ask, code, options, explain, **kw):
    q(
        unit=unit,
        slot=None,
        ch=ch,
        topic=topic,
        tag=tag,
        story=story,
        ask=ask,
        code=d(code),
        options=options,
        explain=explain,
        **kw,
    )


ACC = "Which of the statements is accurate?"
OUT = "What is the output?"
HAPPENS = "What happens when this program runs?"

# ---------------------------------------------------------------- Unit 1: Python basics
B1 = "Basic Syntax, Arithmetic, Boolean Operations"
uq(
    1,
    1,
    B1,
    "arithmetic",
    ["A teacher splits 17 markers into packs of 5."],
    OUT,
    """
    markers = 17
    print(markers // 5, markers % 5)
""",
    ["3 2", "3.4 2", "3 3", "2 3"],
    "<code>//</code> counts whole packs (3) and <code>%</code> gives what is left over (2).",
    kind="out",
    out="3 2",
)

uq(
    1,
    1,
    B1,
    "operator precedence",
    ["A calculator app evaluates one line of maths."],
    OUT,
    """
    result = 10 - 2 * 3 + 4 // 3
    print(result)
""",
    ["5", "25", "8", "9"],
    "<code>*</code> and <code>//</code> go first: 2 * 3 = 6 and 4 // 3 = 1. Then 10 − 6 + 1 = 5.",
    kind="out",
    out="5",
)

uq(
    1,
    1,
    B1,
    "variable names",
    ["A student names three variables for a shopping total."],
    ACC,
    """
    total_cost = 5
    cost2 = 3
    2nd_cost = 4
    print(total_cost + cost2)
""",
    [
        "{line:2nd_cost} is a SyntaxError because a name cannot start with a digit",
        "The output is 8",
        "The output is 12",
        "None of the above",
    ],
    "Names may contain letters, digits and <code>_</code>, but cannot start with a digit. Python refuses to run the whole file.",
    raises="SyntaxError",
)

uq(
    1,
    1,
    B1,
    "augmented assignment",
    ["A game updates a score after each round."],
    OUT,
    """
    score = 5
    score += 3
    score *= 2
    score -= 4
    print(score)
""",
    ["12", "4", "6", "16"],
    "5 → 8 → 16 → 12. Each line updates the value from the line before.",
    kind="out",
    out="12",
)

uq(
    1,
    1,
    B1,
    "types",
    ["A receipt tries to join a label and a number."],
    HAPPENS,
    """
    total = 25
    print("Total: " + total)
""",
    ["A TypeError", "Total: 25", "Total:25", "A ValueError"],
    "You cannot add a str and an int. Use <code>str(total)</code> or an f-string.",
    raises="TypeError",
)

uq(
    1,
    1,
    "f-Strings",
    "f-strings",
    ["A café prints the price of 3 coffees."],
    OUT,
    """
    price = 7.5
    qty = 3
    print(f"${price * qty:.2f}")
""",
    ["$22.50", "$22.5", "$22.500", "$7.50"],
    "7.5 × 3 = 22.5, and <code>:.2f</code> always shows two decimals.",
    kind="out",
    out="$22.50",
)

uq(
    1,
    1,
    "f-Strings",
    "f-strings",
    ["An accountant prints a yearly income."],
    OUT,
    """
    income = 1234567.891
    print(f"{income:,.2f}")
""",
    ["1,234,567.89", "1234567.89", "1,234,567.891", "1,234,568"],
    "<code>,</code> adds thousands separators and <code>.2f</code> rounds to two decimals.",
    kind="out",
    out="1,234,567.89",
)

uq(
    1,
    1,
    B1,
    "comparison",
    ["A thermostat checks if a room is comfortable."],
    OUT,
    """
    temp = 30
    print(temp >= 18 and temp <= 26)
""",
    ["False", "True", "30", "An error"],
    "30 ≥ 18 is True but 30 ≤ 26 is False, and <code>and</code> needs both.",
    kind="out",
    out="False",
)

uq(
    1,
    1,
    "How Python Runs",
    "how Python runs",
    ["A student saves this program as hello.py and runs it."],
    "How does Python run this file?",
    """
    print("Hello")
""",
    [
        "It compiles it to bytecode, then the Python Virtual Machine runs it",
        "It compiles it straight to a .exe file before running",
        "The CPU reads the .py text directly",
        "None of the above",
    ],
    "Python is interpreted: source → bytecode (<code>.pyc</code>) → the Python Virtual Machine runs it line by line.",
)

uq(
    1,
    1,
    "Type Conversion",
    "type conversion",
    ["A sensor value is converted in three ways."],
    OUT,
    """
    reading = 7.9
    print(int(reading), float(3), round(7.25, 1))
""",
    ["7 3.0 7.2", "8 3.0 7.3", "7 3 7.2", "7.9 3.0 7.2"],
    "<code>int()</code> cuts the decimals off (7), <code>float(3)</code> is 3.0, and 7.25 is stored just under 7.25 so it rounds to 7.2.",
    kind="out",
    out="7 3.0 7.2",
)

uq(
    1,
    1,
    B1,
    "logical operators",
    ["Two counters are compared in one condition."],
    OUT,
    """
    a = 10
    b = 20
    print(not (a > b) and b != 20 or a == 10)
""",
    ["True", "False", "None", "An error"],
    "<code>not</code> first, then <code>and</code>, then <code>or</code>: (True and False) or True → True.",
    kind="out",
    out="True",
)

uq(
    1,
    1,
    B1,
    "arithmetic",
    ["A program shows all four kinds of division-related operators."],
    OUT,
    """
    a = 7
    b = 2
    print(a / b, a // b, a % b, a ** b)
""",
    ["3.5 3 1 49", "3 3 1 14", "3.5 3.5 1 49", "3.5 3 1 14"],
    "True division 3.5, floor division 3, remainder 1, and <code>**</code> is a power: 7² = 49.",
    kind="out",
    out="3.5 3 1 49",
)

uq(
    1,
    1,
    B1,
    "comparison",
    ["A speed limit sign checks a range."],
    OUT,
    """
    speed = 15
    print(10 < speed < 20, speed % 2 == 0)
""",
    ["True False", "False False", "True True", "An error"],
    "Chained comparisons work like maths: 10 < 15 and 15 < 20. 15 is odd, so the second is False.",
    kind="out",
    out="True False",
)

uq(
    1,
    1,
    B1,
    "mutable vs immutable",
    ["A program changes a list and a string."],
    ACC,
    """
    data = [1, 2]
    word = "hi"
    data[0] = 9
    print(data, word)
""",
    [
        "Lists are mutable, so {line:data[0]} changes the list in place",
        "{line:data[0]} raises a TypeError",
        "The output is [1, 2] hi",
        "None of the above",
    ],
    'Lists can change in place. Strings can\'t: <code>word[0] = "H"</code> would be a TypeError.',
    checks=["data == [9, 2]"],
    falses=["data == [1, 2]"],
)

uq(
    1,
    1,
    B1,
    "arithmetic",
    ["A program works with negative numbers."],
    OUT,
    """
    print(-7 // 2, -7 % 2)
""",
    ["-4 1", "-3 -1", "-3 1", "-4 -1"],
    "<code>//</code> always rounds <b>down</b>: −3.5 becomes −4. Then −7 = −4 × 2 + 1, so the remainder is 1.",
    kind="out",
    out="-4 1",
)

uq(
    1,
    1,
    B1,
    "operator precedence",
    ["A program uses powers."],
    OUT,
    """
    print(2 ** 3 ** 2, -2 ** 2)
""",
    ["512 -4", "64 4", "512 4", "64 -4"],
    "<code>**</code> works right to left: 3 ** 2 = 9, then 2 ** 9 = 512. <code>-2 ** 2</code> is −(2²) = −4.",
    kind="out",
    out="512 -4",
)

uq(
    1,
    1,
    B1,
    "floats",
    ["A program adds two prices stored as floats."],
    OUT,
    """
    total = 0.1 + 0.2
    print(total == 0.3, round(total, 2) == 0.3)
""",
    ["False True", "True True", "True False", "False False"],
    "Floats are stored approximately: 0.1 + 0.2 is 0.30000000000000004. Round before comparing.",
    kind="out",
    out="False True",
)

uq(
    1,
    1,
    B1,
    "truthiness",
    ["A form checks three values for being empty."],
    OUT,
    """
    print(bool(""), bool("0"), bool([]))
""",
    ["False True False", "False False False", "True True False", "False True True"],
    'Empty things are False. <code>"0"</code> is a string with one character, so it is True.',
    kind="out",
    out="False True False",
)

uq(
    1,
    1,
    B1,
    "print()",
    ["A program prints with custom separators."],
    OUT,
    """
    print("a", "b", sep="-", end="!")
    print("c")
""",
    ["a-b!c", "a-b!\nc", "a b!c", "a-b-!c"],
    '<code>sep</code> goes between items and <code>end</code> replaces the newline, so "c" continues on the same line.',
    kind="out",
    out="a-b!c",
)

uq(
    1,
    1,
    "Type Conversion",
    "ValueError",
    ["A form turns typed text into a number."],
    HAPPENS,
    """
    text = "3.9"
    whole = int(text)
    print(whole)
""",
    ["A ValueError", "3", "4", "A TypeError"],
    "<code>int()</code> can't read a decimal string. Use <code>int(float(text))</code>, which gives 3.",
    raises="ValueError",
)

uq(
    1,
    1,
    B1,
    "dynamic typing",
    ["A variable is given two different values."],
    OUT,
    """
    x = 5
    x = "five"
    print(type(x))
""",
    ["<class 'str'>", "<class 'int'>", "A TypeError", "<class 'five'>"],
    "Python is dynamically typed: the name just points at the newest value, which is a string.",
    kind="out",
    out="<class 'str'>",
)

uq(
    1,
    1,
    B1,
    "math module",
    ["A circle program uses the math module."],
    OUT,
    """
    import math
    print(round(math.pi, 2), math.sqrt(16))
""",
    ["3.14 4.0", "3.14 4", "3.1 4.0", "3.142 4.0"],
    "<code>math.sqrt</code> always returns a float, so it is 4.0, not 4.",
    kind="out",
    out="3.14 4.0",
)

# ---------------------------------------------------------------- Unit 2: strings
S2 = "Basic Strings, f-Strings, string methods"
uq(
    2,
    2,
    S2,
    "slicing",
    ["A label printer cuts pieces out of a word."],
    OUT,
    """
    word = "ENGINEER"
    print(word[2:5], word[-3:])
""",
    ["GIN EER", "GINE EER", "NGI EER", "GIN NEER"],
    "<code>[2:5]</code> is indexes 2, 3, 4 (the end is not included). <code>[-3:]</code> is the last three.",
    kind="out",
    out="GIN EER",
)

uq(
    2,
    2,
    S2,
    "slicing",
    ["A program looks at a word three ways."],
    OUT,
    """
    s = "Python"
    print(s[::-1], s[1], len(s))
""",
    ["nohtyP y 6", "nohtyP P 6", "Python y 6", "nohtyP y 5"],
    "<code>[::-1]</code> reverses, index 1 is the second letter, and there are 6 characters.",
    kind="out",
    out="nohtyP y 6",
)

uq(
    2,
    2,
    "input()",
    "input()",
    ["The user types 7 and presses Enter."],
    OUT,
    """
    x = input()
    print(type(x))
""",
    ["<class 'str'>", "<class 'int'>", "<class 'float'>", "7"],
    "<code>input()</code> always returns a string. Use <code>int(input())</code> for a number.",
    kind="out",
    out="<class 'str'>",
    stdin="7\n",
)

uq(
    2,
    2,
    S2,
    "string methods",
    ["A sign-up form tidies a name."],
    OUT,
    """
    name = "  ava brown  "
    name.upper()
    print(name.strip().title())
""",
    ["Ava Brown", "AVA BROWN", "  Ava Brown  ", "ava brown"],
    'Strings are immutable: the result of <code>upper()</code> was never saved. <code>strip()</code> then <code>title()</code> gives "Ava Brown".',
    kind="out",
    out="Ava Brown",
)

uq(
    2,
    2,
    S2,
    "split and join",
    ["A sensor sends readings as one line of text."],
    OUT,
    """
    parts = "10,20,30".split(",")
    print(parts[1] + parts[2])
""",
    ["2030", "50", "20 30", "A TypeError"],
    'The pieces are strings, so <code>+</code> joins them: "20" + "30" = "2030".',
    kind="out",
    out="2030",
)

uq(
    2,
    2,
    S2,
    "split and join",
    ["A program builds a date and counts letters."],
    OUT,
    """
    date = "-".join(["2026", "12", "07"])
    print(date, "banana".count("an"))
""",
    ["2026-12-07 2", "2026-12-07 3", "-2026-12-07- 2", "20261207 2"],
    '<code>join</code> puts the separator <b>between</b> items. "an" appears twice in "banana".',
    kind="out",
    out="2026-12-07 2",
)

uq(
    2,
    2,
    S2,
    "string methods",
    ["A search box looks for a letter."],
    OUT,
    """
    word = "hello"
    print(word.find("l"), word.find("z"))
""",
    ["2 -1", "3 -1", "2 None", "A ValueError"],
    "<code>find</code> gives the first index (2), or −1 when the text is missing. <code>index()</code> would raise ValueError instead.",
    kind="out",
    out="2 -1",
)

uq(
    2,
    2,
    S2,
    "membership",
    ["A word game checks for hidden words."],
    OUT,
    """
    word = "firetruck"
    print("fire" in word, "Fire" in word)
""",
    ["True False", "True True", "False False", "False True"],
    "<code>in</code> checks for an exact, case-sensitive piece of the string.",
    kind="out",
    out="True False",
)

uq(
    2,
    2,
    S2,
    "immutability",
    ["A program tries to fix a typo."],
    HAPPENS,
    """
    s = "cat"
    s[0] = "b"
    print(s)
""",
    ["A TypeError", "bat", "cat", "An IndexError"],
    'Strings can\'t be changed in place. Build a new one: <code>s = "b" + s[1:]</code>.',
    raises="TypeError",
)

uq(
    2,
    2,
    "f-Strings",
    "f-strings",
    ["A table prints a word and a number in fixed widths."],
    OUT,
    """
    print(f"{'ab':<5}|{7:>3}|")
""",
    ["ab   |  7|", "   ab|7  |", "ab|7|", "ab   |7  |"],
    '<code>&lt;5</code> left-aligns "ab" in 5 spaces; <code>&gt;3</code> right-aligns 7 in 3 spaces.',
    kind="out",
    out="ab   |  7|",
)

uq(
    2,
    2,
    S2,
    "special characters",
    ["A program prints with a newline character."],
    OUT,
    """
    print("A\\nB", end="")
    print("C")
""",
    ["A\nBC", "A\\nBC", "AB\nC", "A\nB\nC"],
    '<code>\\n</code> starts a new line, and <code>end=""</code> stops the first print from adding its own.',
    kind="out",
    out="A\nBC",
)

uq(
    2,
    2,
    S2,
    "string methods",
    ["A product code is cleaned up."],
    OUT,
    """
    code = "pk-1101"
    print(code.upper().replace("-", ""), code.startswith("PK"))
""",
    ["PK1101 False", "PK1101 True", "PK-1101 False", "pk1101 False"],
    'The methods make new strings. <code>code</code> itself is still lowercase, so it does not start with "PK".',
    kind="out",
    out="PK1101 False",
)

uq(
    2,
    2,
    "input()",
    "input()",
    ["The user types 3 4 on one line."],
    OUT,
    """
    a, b = input().split()
    print(a + b)
""",
    ["34", "7", "3 4", "A TypeError"],
    "<code>split()</code> gives strings, so <code>+</code> joins them. Convert with <code>int()</code> to add.",
    kind="out",
    out="34",
    stdin="3 4\n",
)

uq(
    2,
    2,
    S2,
    "slicing",
    ["A program slices with a step."],
    OUT,
    """
    s = "abcdefgh"
    print(s[1:7:2], s[-2:], s[:-6])
""",
    ["bdf gh ab", "bdf gh gh", "ace gh ab", "bdfh gh ab"],
    'From index 1 up to 7, every second letter: b, d, f. Last two: "gh". All but the last 6: "ab".',
    kind="out",
    out="bdf gh ab",
)

uq(
    2,
    2,
    S2,
    "string methods",
    ["A program swaps part of a word."],
    OUT,
    """
    print("banana".replace("an", "AN"))
""",
    ["bANANa", "bANana", "BANANA", "banana"],
    '<code>replace</code> changes <b>every</b> match: both "an" pieces.',
    kind="out",
    out="bANANa",
)

uq(
    2,
    2,
    S2,
    "string methods",
    ["A form strips extra spaces."],
    OUT,
    """
    entry = "  a b  "
    print(entry.strip() + "|")
""",
    ["a b|", "ab|", "  a b|", "a b  |"],
    "<code>strip()</code> removes spaces only from the two <b>ends</b>, not the middle.",
    kind="out",
    out="a b|",
)

uq(
    2,
    2,
    S2,
    "string methods",
    ["A search uses index instead of find."],
    HAPPENS,
    """
    word = "hello"
    print(word.index("z"))
""",
    ["A ValueError", "-1", "None", "An IndexError"],
    "<code>index()</code> raises ValueError when the text is missing; <code>find()</code> returns −1.",
    raises="ValueError",
)

uq(
    2,
    2,
    "input()",
    "input()",
    ["The user types Apple, Banana and presses Enter."],
    OUT,
    """
    fruits = input().split(", ")
    print(len(fruits), fruits[1])
""",
    ["2 Banana", "2  Banana", "1 Banana", "13 p"],
    'Splitting on <code>", "</code> (comma and space) gives two clean pieces.',
    kind="out",
    out="2 Banana",
    stdin="Apple, Banana\n",
)

uq(
    2,
    2,
    S2,
    "repeating strings",
    ["A banner repeats a word."],
    OUT,
    """
    print("Hi" * 3 + "!")
""",
    ["HiHiHi!", "Hi Hi Hi!", "HiHiHi!!!", "A TypeError"],
    "<code>*</code> repeats a string and <code>+</code> joins. <code>*</code> happens first.",
    kind="out",
    out="HiHiHi!",
)

uq(
    2,
    2,
    S2,
    "special characters",
    ["A program measures a string with a tab in it."],
    OUT,
    """
    text = "a\\tb"
    print(len(text))
""",
    ["3", "4", "2", "5"],
    "<code>\\t</code> is <b>one</b> tab character, so the string is a, tab, b.",
    kind="out",
    out="3",
)

# ---------------------------------------------------------------- Unit 4: lists and tuples
L3 = "Lists"
T3 = "Tuples"
uq(
    4,
    3,
    L3,
    "append vs extend",
    ["A to-do list adds two tasks at once."],
    OUT,
    """
    tasks = [3, 1, 2]
    tasks.append([4, 5])
    print(len(tasks), tasks[-1])
""",
    ["4 [4, 5]", "5 5", "5 [4, 5]", "4 5"],
    "<code>append</code> adds its argument as <b>one</b> item, even a list. <code>extend</code> would add 4 and 5 separately.",
    kind="out",
    out="4 [4, 5]",
)

uq(
    4,
    3,
    L3,
    "pop and remove",
    ["A queue serves the first person."],
    OUT,
    """
    line = [5, 6, 7]
    first = line.pop(0)
    print(first, line)
""",
    ["5 [6, 7]", "7 [5, 6]", "0 [6, 7]", "5 [5, 6, 7]"],
    "<code>pop(0)</code> removes the item at index 0 and returns it.",
    kind="out",
    out="5 [6, 7]",
)

uq(
    4,
    3,
    L3,
    "pop and remove",
    ["A cart removes an item that isn't there."],
    HAPPENS,
    """
    cart = ["milk", "eggs"]
    cart.remove("bread")
    print(cart)
""",
    ["A ValueError", "['milk', 'eggs']", "A KeyError", "An IndexError"],
    "<code>remove</code> raises ValueError when the value isn't in the list. Check with <code>in</code> first.",
    raises="ValueError",
)

uq(
    4,
    3,
    L3,
    "sort",
    ["A program saves the result of sort()."],
    OUT,
    """
    nums = [3, 1, 2]
    result = nums.sort()
    print(result, nums)
""",
    ["None [1, 2, 3]", "[1, 2, 3] [1, 2, 3]", "[1, 2, 3] [3, 1, 2]", "None [3, 1, 2]"],
    "<code>sort()</code> changes the list in place and returns <code>None</code>. <code>sorted(nums)</code> returns a new list.",
    kind="out",
    out="None [1, 2, 3]",
)

uq(
    4,
    3,
    L3,
    "indexing",
    ["A program reads past the end of a list."],
    HAPPENS,
    """
    scores = [90, 85, 70]
    print(scores[3])
""",
    ["An IndexError", "70", "None", "A KeyError"],
    "Indexes go 0, 1, 2. The last item is <code>scores[2]</code> or <code>scores[-1]</code>.",
    raises="IndexError",
)

uq(
    4,
    3,
    L3,
    "nested lists",
    ["A seating chart is stored as rows."],
    OUT,
    """
    grid = [[1, 2], [3, 4]]
    print(grid[1][0] + grid[0][1])
""",
    ["5", "4", "3", "7"],
    "<code>grid[1][0]</code> is row 1, column 0 → 3. <code>grid[0][1]</code> → 2. 3 + 2 = 5.",
    kind="out",
    out="5",
)

uq(
    4,
    3,
    L3,
    "list comprehension",
    ["A program doubles the odd numbers."],
    OUT,
    """
    result = [x * 2 for x in range(5) if x % 2 == 1]
    print(result)
""",
    ["[2, 6]", "[1, 3]", "[0, 4, 8]", "[2, 6, 10]"],
    "<code>range(5)</code> is 0–4. The odd ones are 1 and 3; doubled they are 2 and 6.",
    kind="out",
    out="[2, 6]",
)

uq(
    4,
    3,
    L3,
    "range",
    ["A countdown uses a negative step."],
    OUT,
    """
    print(list(range(5, 0, -2)))
""",
    ["[5, 3, 1]", "[5, 3, 1, -1]", "[5, 4, 3, 2, 1]", "[]"],
    "Start at 5 and step −2 while staying above the stop value 0.",
    kind="out",
    out="[5, 3, 1]",
)

uq(
    4,
    3,
    T3,
    "tuple syntax",
    ["A program makes what looks like a one-item tuple."],
    OUT,
    """
    t = (5)
    u = (5,)
    print(type(t), type(u))
""",
    [
        "<class 'int'> <class 'tuple'>",
        "<class 'tuple'> <class 'tuple'>",
        "<class 'int'> <class 'int'>",
        "<class 'tuple'> <class 'int'>",
    ],
    "Brackets alone are just grouping. The <b>comma</b> makes a tuple.",
    kind="out",
    out="<class 'int'> <class 'tuple'>",
)

uq(
    4,
    3,
    T3,
    "unpacking",
    ["A point is unpacked into two names."],
    HAPPENS,
    """
    point = (1, 2, 3)
    x, y = point
    print(x, y)
""",
    ["A ValueError", "1 2", "1 2 3", "A TypeError"],
    "Unpacking needs the same number of names as items: 3 items, 2 names.",
    raises="ValueError",
)

uq(
    4,
    3,
    T3,
    "tuple assignment",
    ["Two players swap places."],
    OUT,
    """
    a, b = 1, 2
    a, b = b, a
    print(a, b)
""",
    ["2 1", "1 2", "2 2", "1 1"],
    "The right side <code>(b, a)</code> is made first, then unpacked, so the swap works in one line.",
    kind="out",
    out="2 1",
)

uq(
    4,
    3,
    L3,
    "copy vs alias",
    ["A program copies a list with a slice."],
    OUT,
    """
    a = [1, 2, 3]
    b = a[:]
    b.append(4)
    print(len(a), len(b))
""",
    ["3 4", "4 4", "3 3", "4 3"],
    "<code>a[:]</code> makes a new list, so changing <code>b</code> does not touch <code>a</code>. <code>b = a</code> would share one list.",
    kind="out",
    out="3 4",
)

uq(
    4,
    3,
    L3,
    "random",
    ["A dice game rolls one die."],
    "Which values can roll be?",
    """
    import random
    roll = random.randint(1, 6)
""",
    [
        "Any whole number from 1 to 6",
        "Any whole number from 1 to 5",
        "Any whole number from 0 to 5",
        "Any number between 1 and 6, including decimals",
    ],
    "<code>randint(a, b)</code> includes <b>both</b> ends, unlike <code>range</code>.",
)

uq(
    4,
    3,
    L3,
    "membership",
    ["A program checks a nested list."],
    OUT,
    """
    data = [1, [3]]
    print(3 in data, [3] in data)
""",
    ["False True", "True True", "True False", "False False"],
    "<code>in</code> only looks at the top-level items: 1 and the list [3].",
    kind="out",
    out="False True",
)

uq(
    4,
    3,
    L3,
    "list functions",
    ["A gradebook summarises scores."],
    OUT,
    """
    scores = [70, 95, 80]
    print(min(scores), max(scores), sum(scores) / len(scores))
""",
    ["70 95 81.66666666666667", "70 95 81", "95 70 81.66666666666667", "70 95 245"],
    "245 / 3 = 81.666…; <code>/</code> always gives a float.",
    kind="out",
    out="70 95 81.66666666666667",
)

uq(
    4,
    3,
    L3,
    "insert and index",
    ["A playlist adds a song at the front."],
    OUT,
    """
    songs = ["b", "c"]
    songs.insert(0, "a")
    print(songs, songs.index("c"))
""",
    ["['a', 'b', 'c'] 2", "['b', 'c', 'a'] 1", "['a', 'b', 'c'] 1", "['a', 'b', 'c'] 3"],
    "<code>insert(0, x)</code> puts x at index 0 and shifts the rest right.",
    kind="out",
    out="['a', 'b', 'c'] 2",
)

uq(
    4,
    3,
    T3,
    "tuple operations",
    ["A program tries to change a tuple."],
    HAPPENS,
    """
    rgb = (255, 0, 0)
    rgb[1] = 128
    print(rgb)
""",
    ["A TypeError", "(255, 128, 0)", "An IndexError", "(255, 0, 0)"],
    "Tuples are immutable. Make a new tuple instead: <code>rgb = (255, 128, 0)</code>.",
    raises="TypeError",
)

# ---------------------------------------------------------------- Unit 5: dictionaries and sets
DI = "Dictionaries"
SE = "Sets"
uq(
    5,
    4,
    SE,
    "duplicates",
    ["A survey stores answers in a set."],
    OUT,
    """
    answers = {3, 1, 3, 2, 1}
    print(len(answers))
""",
    ["3", "5", "2", "4"],
    "A set keeps only one of each value: {1, 2, 3}.",
    kind="out",
    out="3",
)

uq(
    5,
    4,
    SE,
    "empty set",
    ["A program makes an empty container."],
    OUT,
    """
    box = {}
    print(type(box))
""",
    ["<class 'dict'>", "<class 'set'>", "<class 'list'>", "<class 'tuple'>"],
    "<code>{}</code> is an empty <b>dictionary</b>. An empty set is <code>set()</code>.",
    kind="out",
    out="<class 'dict'>",
)

uq(
    5,
    4,
    SE,
    "set operations",
    ["Two clubs compare members."],
    OUT,
    """
    a = {1, 2, 3}
    b = {2, 3, 4}
    print(sorted(a ^ b), sorted(a - b))
""",
    ["[1, 4] [1]", "[2, 3] [1]", "[1, 4] [4]", "[1, 2, 3, 4] [1]"],
    "<code>^</code> is in one set but not both (1 and 4). <code>-</code> is in a but not b (1).",
    kind="out",
    out="[1, 4] [1]",
)

uq(
    5,
    4,
    SE,
    "remove vs discard",
    ["A program removes a value that isn't in a set."],
    HAPPENS,
    """
    tags = {"red", "blue"}
    tags.discard("green")
    tags.remove("green")
    print(tags)
""",
    ["A KeyError on the remove line", "A KeyError on the discard line", "{'red', 'blue'} is printed", "A ValueError"],
    "<code>discard</code> quietly does nothing if the value is missing; <code>remove</code> raises KeyError.",
    raises="KeyError",
)

uq(
    5,
    4,
    SE,
    "indexing",
    ["A program reads the first item of a set."],
    HAPPENS,
    """
    colors = {"red", "blue"}
    print(colors[0])
""",
    ["A TypeError", "red", "blue", "An IndexError"],
    "Sets have no order, so they have no indexes. Loop over them or use <code>in</code>.",
    raises="TypeError",
)

uq(
    5,
    4,
    DI,
    "missing keys",
    ["A price list looks up an item."],
    HAPPENS,
    """
    prices = {"tea": 2, "cake": 4}
    print(prices["coffee"])
""",
    ["A KeyError", "None", "0", "An IndexError"],
    "Reading a missing key with <code>[]</code> raises KeyError. Use <code>.get()</code> or check <code>in</code> first.",
    raises="KeyError",
)

uq(
    5,
    4,
    DI,
    "get",
    ["A stock counter adds one to an item."],
    OUT,
    """
    stock = {"pens": 4}
    print(stock.get("pads", 0) + 1, stock.get("pads"))
""",
    ["1 None", "1 0", "A KeyError", "5 None"],
    "<code>get(key, default)</code> returns the default when the key is missing; without a default it returns None.",
    kind="out",
    out="1 None",
)

uq(
    5,
    4,
    DI,
    "counter",
    ["A program counts words."],
    OUT,
    """
    counts = {}
    for w in "a b a c a".split():
        counts[w] = counts.get(w, 0) + 1
    print(counts)
""",
    ["{'a': 3, 'b': 1, 'c': 1}", "{'a': 1, 'b': 1, 'c': 1}", "{'a': 3}", "A KeyError"],
    "<code>get(w, 0)</code> starts each new word at 0, so no KeyError.",
    kind="out",
    out="{'a': 3, 'b': 1, 'c': 1}",
)

uq(
    5,
    4,
    DI,
    "membership",
    ["A program checks what is in a dictionary."],
    OUT,
    """
    ages = {"ana": 20}
    print(20 in ages, "ana" in ages)
""",
    ["False True", "True True", "True False", "False False"],
    "<code>in</code> checks the <b>keys</b> of a dictionary, not the values.",
    kind="out",
    out="False True",
)

uq(
    5,
    4,
    DI,
    "update and del",
    ["A settings dictionary is changed."],
    OUT,
    """
    s = {"a": 1, "b": 2}
    s.update({"a": 9, "c": 3})
    del s["b"]
    print(s)
""",
    ["{'a': 9, 'c': 3}", "{'a': 1, 'c': 3}", "{'a': 9, 'b': 2, 'c': 3}", "{'c': 3}"],
    "<code>update</code> overwrites existing keys and adds new ones; <code>del</code> removes one.",
    kind="out",
    out="{'a': 9, 'c': 3}",
)

uq(
    5,
    4,
    DI,
    "zip",
    ["Names and scores are paired up."],
    OUT,
    """
    names = ["x", "y"]
    scores = [1, 2]
    print(dict(zip(names, scores)))
""",
    ["{'x': 1, 'y': 2}", "{'x': 'y', 1: 2}", "[('x', 1), ('y', 2)]", "{1: 'x', 2: 'y'}"],
    "<code>zip</code> pairs items by position; <code>dict()</code> turns the pairs into key: value.",
    kind="out",
    out="{'x': 1, 'y': 2}",
)

uq(
    5,
    4,
    DI,
    "duplicate keys",
    ["A dictionary is written with the same key twice."],
    OUT,
    """
    d = {"a": 1, "a": 2}
    print(d)
""",
    ["{'a': 2}", "{'a': 1}", "{'a': 1, 'a': 2}", "A KeyError"],
    "Keys are unique. The later value replaces the earlier one.",
    kind="out",
    out="{'a': 2}",
)

uq(
    5,
    4,
    DI,
    "looping",
    ["A program turns a dictionary into a list."],
    OUT,
    """
    d = {"a": 1, "b": 2}
    print(list(d))
""",
    ["['a', 'b']", "[1, 2]", "[('a', 1), ('b', 2)]", "['a', 1, 'b', 2]"],
    "Looping over a dictionary (or <code>list(d)</code>) gives its <b>keys</b>. Use <code>.items()</code> for pairs.",
    kind="out",
    out="['a', 'b']",
)

uq(
    5,
    4,
    DI,
    "keys",
    ["A program uses a list as a key."],
    HAPPENS,
    """
    spots = {[1, 2]: "A1"}
    print(spots)
""",
    ["A TypeError", "{[1, 2]: 'A1'}", "A KeyError", "{(1, 2): 'A1'}"],
    "Keys must be immutable. A list can change, so use a tuple <code>(1, 2)</code> instead.",
    raises="TypeError",
)

uq(
    5,
    4,
    DI,
    "pop",
    ["A shop sells its last cake."],
    OUT,
    """
    menu = {"tea": 2, "cake": 4}
    price = menu.pop("cake")
    print(price, menu)
""",
    ["4 {'tea': 2}", "cake {'tea': 2}", "4 {'tea': 2, 'cake': 4}", "('cake', 4) {'tea': 2}"],
    "<code>pop(key)</code> removes the key and returns its <b>value</b>.",
    kind="out",
    out="4 {'tea': 2}",
)

uq(
    5,
    4,
    DI,
    "nested dictionaries",
    ["A school stores rooms inside buildings."],
    OUT,
    """
    campus = {"A": {"rooms": 12}, "B": {"rooms": 8}}
    print(campus["B"]["rooms"] + campus["A"]["rooms"])
""",
    ["20", "128", "A KeyError", "8"],
    "Each <code>[...]</code> goes one level deeper: 8 + 12.",
    kind="out",
    out="20",
)

uq(
    5,
    4,
    SE,
    "duplicates",
    ["A program finds the different letters in a word."],
    OUT,
    """
    print(len(set("banana")), len("banana"))
""",
    ["3 6", "6 6", "3 3", "2 6"],
    '<code>set("banana")</code> is {b, a, n}: 3 different letters.',
    kind="out",
    out="3 6",
)

uq(
    5,
    4,
    SE,
    "subset",
    ["A recipe checks the pantry."],
    OUT,
    """
    need = {"egg", "milk"}
    have = {"egg", "milk", "flour"}
    print(need <= have, need & have == need)
""",
    ["True True", "True False", "False True", "False False"],
    "<code>&lt;=</code> means subset: every item in need is in have. So the overlap is all of need.",
    kind="out",
    out="True True",
)

# ---------------------------------------------------------------- Unit 6: regular expressions
uq(
    6,
    2,
    RX,
    "re.findall",
    ["A parser pulls numbers out of a code."],
    OUT,
    """
    import re
    print(re.findall(r"\\d+", "a12b345"))
""",
    ["['12', '345']", "['1', '2', '3', '4', '5']", "[12, 345]", "['12345']"],
    "<code>\\d+</code> matches one or more digits in a row, and findall returns strings.",
    kind="out",
    out="['12', '345']",
)

uq(
    6,
    2,
    RX,
    "re.findall",
    ["The same text, but the pattern has no +."],
    OUT,
    """
    import re
    print(re.findall(r"\\d", "a12"))
""",
    ["['1', '2']", "['12']", "[1, 2]", "['a', '1', '2']"],
    "Without <code>+</code>, <code>\\d</code> matches one digit at a time.",
    kind="out",
    out="['1', '2']",
)

uq(
    6,
    2,
    RX,
    "capturing groups",
    ["An invoice log is searched for IDs and status."],
    OUT,
    """
    import re
    log = "2024 | PAID; 2025 | UNPAID"
    print(re.findall(r"(\\d+) \\| (PAID|UNPAID)", log))
""",
    [
        "[('2024', 'PAID'), ('2025', 'UNPAID')]",
        "['2024 | PAID', '2025 | UNPAID']",
        "[('2024', 'PAID'), ('2025', 'PAID')]",
        "['2024', 'PAID', '2025', 'UNPAID']",
    ],
    "With two groups, findall returns a list of <b>tuples</b>, one per match.",
    kind="out",
    out="[('2024', 'PAID'), ('2025', 'UNPAID')]",
)

uq(
    6,
    2,
    RX,
    "re.search",
    ["A receipt is searched for its total."],
    OUT,
    """
    import re
    m = re.search(r"\\$(\\d+\\.\\d+)", "Total: $45.50 paid")
    print(m.group(), m.group(1))
""",
    ["$45.50 45.50", "45.50 $45.50", "$45.50 $45.50", "Total: $45.50 45.50"],
    "<code>group()</code> (or <code>group(0)</code>) is the whole match; <code>group(1)</code> is the first capturing group.",
    kind="out",
    out="$45.50 45.50",
)

uq(
    6,
    2,
    RX,
    "re.search",
    ["A program searches for a word that isn't there."],
    HAPPENS,
    """
    import re
    m = re.search(r"xyz", "abc")
    print(m.group())
""",
    ["An AttributeError", "xyz", "None", "An empty line"],
    "No match means <code>search</code> returns <code>None</code>, and None has no <code>.group()</code>. Check <code>if m:</code> first.",
    raises="AttributeError",
)

uq(
    6,
    2,
    RX,
    "re.sub",
    ["A program hides the digits in a code."],
    OUT,
    """
    import re
    print(re.sub(r"\\d", "#", "a1b22"))
""",
    ["a#b##", "a#b#", "#####", "a1b22"],
    "<code>sub</code> replaces <b>every</b> match: three digits, three #.",
    kind="out",
    out="a#b##",
)

uq(
    6,
    2,
    RX,
    "re.split",
    ["A list was typed with commas and semicolons."],
    OUT,
    """
    import re
    print(re.split(r"[;,]\\s*", "a, b;c"))
""",
    ["['a', 'b', 'c']", "['a', ' b', 'c']", "['a, b;c']", "['a', 'b;c']"],
    "<code>[;,]</code> matches either character and <code>\\s*</code> eats any spaces after it.",
    kind="out",
    out="['a', 'b', 'c']",
)

uq(
    6,
    2,
    RX,
    "character classes",
    ["A program counts words in a sentence."],
    OUT,
    """
    import re
    print(len(re.findall(r"\\w+", "Hi, it's me")))
""",
    ["4", "3", "11", "5"],
    '<code>\\w</code> is letters, digits and _. The apostrophe splits "it\'s" into "it" and "s": Hi, it, s, me.',
    kind="out",
    out="4",
)

uq(
    6,
    2,
    RX,
    "quantifiers",
    ["A program finds four-digit years."],
    OUT,
    """
    import re
    print(re.findall(r"\\d{4}", "In 2024, 99 and 12345"))
""",
    ["['2024', '1234']", "['2024']", "['2024', '12345']", "['2024', '99', '12345']"],
    '<code>\\d{4}</code> takes exactly four digits each time, so 12345 gives "1234" (the 5 is left over).',
    kind="out",
    out="['2024', '1234']",
)

uq(
    6,
    2,
    RX,
    "anchors",
    ["A program checks how a line starts."],
    OUT,
    """
    import re
    print(re.search(r"^ID", "My ID"), bool(re.search(r"ID$", "My ID")))
""",
    ["None True", "None False", "ID True", "True True"],
    '<code>^</code> means the start of the text and <code>$</code> the end. "My ID" starts with M.',
    kind="out",
    out="None True",
)

uq(
    6,
    2,
    RX,
    "PAID vs UNPAID",
    ["An office counts paid invoices."],
    OUT,
    """
    records = ["A | PAID |", "B | UNPAID |", "C | PAID |"]
    count = 0
    for r in records:
        if "PAID" in r:
            count += 1
    print(count)
""",
    ["3", "2", "1", "0"],
    '"PAID" is also inside "UNPAID". Check <code>"| PAID |"</code> with the bars to count only 2.',
    kind="out",
    out="3",
)

uq(
    6,
    2,
    RX,
    "negated class",
    ["A program splits a record on | with a pattern."],
    OUT,
    """
    import re
    print(re.findall(r"[^|]+", "a|bb|c"))
""",
    ["['a', 'bb', 'c']", "['|', '|']", "['a|bb|c']", "['a', 'b', 'b', 'c']"],
    "<code>[^|]</code> is any character except |, and <code>+</code> takes as many as possible.",
    kind="out",
    out="['a', 'bb', 'c']",
)

uq(
    6,
    2,
    RX,
    "alternation",
    ["A pet shop searches for animals."],
    OUT,
    """
    import re
    print(re.findall(r"(cat|dog)s?", "cats and dog"))
""",
    ["['cat', 'dog']", "['cats', 'dog']", "[('cat', 's'), ('dog', '')]", "['cat']"],
    "<code>|</code> means or. findall returns only the <b>group</b>, so the optional s isn't included.",
    kind="out",
    out="['cat', 'dog']",
)

uq(
    6,
    2,
    RX,
    "converting matches",
    ["A shipping label has a weight in it."],
    OUT,
    """
    import re
    m = re.search(r"(\\d+) kg", "Box: 12 kg")
    print(m.group(1) * 2, int(m.group(1)) * 2)
""",
    ["1212 24", "24 24", "1212 1212", "12 kg12 kg 24"],
    "Captured text is a string; <code>int()</code> is needed before doing maths.",
    kind="out",
    out="1212 24",
)

uq(
    6,
    2,
    RX,
    "dot",
    ["A program looks for three-letter patterns."],
    OUT,
    """
    import re
    print(re.findall(r"c.t", "cat cot c t ct"))
""",
    ["['cat', 'cot', 'c t']", "['cat', 'cot']", "['cat', 'cot', 'ct']", "['c.t']"],
    "<code>.</code> matches any one character, including a space, but not zero characters.",
    kind="out",
    out="['cat', 'cot', 'c t']",
)

uq(
    6,
    2,
    RX,
    "re.split",
    ["A program splits text with uneven spaces."],
    OUT,
    """
    import re
    print(re.split(r"\\s+", "a  b   c"))
""",
    ["['a', 'b', 'c']", "['a', '', 'b', '', '', 'c']", "['a  b   c']", "['a b c']"],
    "<code>\\s+</code> treats any run of spaces as one separator.",
    kind="out",
    out="['a', 'b', 'c']",
)

uq(
    6,
    2,
    RX,
    "optional",
    ["A spell checker accepts two spellings."],
    OUT,
    """
    import re
    print(re.findall(r"colou?r", "color colour colr"))
""",
    ["['color', 'colour']", "['colour']", "['color', 'colour', 'colr']", "['color']"],
    "<code>u?</code> means the u is optional: zero or one of it.",
    kind="out",
    out="['color', 'colour']",
)

uq(
    6,
    2,
    RX,
    "raw strings",
    ["A program compares a normal and a raw string."],
    OUT,
    """
    print(len("\\n"), len(r"\\n"))
""",
    ["1 2", "2 2", "1 1", "2 1"],
    '<code>"\\n"</code> is one newline character. In a raw string the backslash stays: two characters. That is why regex uses <code>r"..."</code>.',
    kind="out",
    out="1 2",
)

uq(
    6,
    2,
    RX,
    "re.sub",
    ["A program tidies extra spaces."],
    OUT,
    """
    import re
    print(re.sub(r"\\s+", " ", "a   b    c"))
""",
    ["a b c", "abc", "a   b    c", "a_b_c"],
    "Every run of spaces becomes one space.",
    kind="out",
    out="a b c",
)

uq(
    6,
    2,
    RX,
    "re.findall",
    ["A program looks for digits in a word with none."],
    OUT,
    """
    import re
    print(re.findall(r"\\d", "abc"))
""",
    ["[]", "None", "['']", "An AttributeError"],
    "findall always returns a list, empty when nothing matches. Only <code>search</code> returns None.",
    kind="out",
    out="[]",
)

uq(
    6,
    2,
    RX,
    "character classes",
    ["A program counts vowels."],
    OUT,
    """
    import re
    print(len(re.findall(r"[aeiou]", "education")))
""",
    ["5", "4", "9", "1"],
    "<code>[aeiou]</code> matches one vowel at a time: e, u, a, i, o.",
    kind="out",
    out="5",
)

# ---------------------------------------------------------------- Unit 7: functions
F6 = "Functions"
uq(
    7,
    6,
    F6,
    "print vs return",
    ["A helper prints a greeting."],
    OUT,
    """
    def greet():
        print("hi")

    r = greet()
    print(r)
""",
    ["hi\nNone", "hi\nhi", "None", "hi"],
    "<code>greet</code> prints but has no <code>return</code>, so it gives back <code>None</code>.",
    kind="out",
    out="hi\nNone",
)

uq(
    7,
    6,
    F6,
    "default arguments",
    ["A tile calculator has a default height."],
    OUT,
    """
    def area(w, h=2):
        return w * h

    print(area(3), area(3, 4), area(h=5, w=1))
""",
    ["6 12 5", "6 12 1", "5 12 5", "6 7 5"],
    "Missing <code>h</code> uses 2. Keyword arguments match by <b>name</b>, so their order doesn't matter.",
    kind="out",
    out="6 12 5",
)

uq(
    7,
    6,
    F6,
    "calling functions",
    ["A function is called with too many values."],
    HAPPENS,
    """
    def area(w, h=2):
        return w * h

    print(area(1, 2, 3))
""",
    ["A TypeError", "2", "6", "A ValueError"],
    "<code>area</code> takes at most 2 arguments, but 3 were given.",
    raises="TypeError",
)

uq(
    7,
    6,
    F6,
    "*args",
    ["A function adds any number of values."],
    OUT,
    """
    def total(*args):
        return len(args), sum(args)

    print(total(4, 5, 6))
""",
    ["(3, 15)", "3 15", "[3, 15]", "(4, 5, 6)"],
    "<code>*args</code> collects the values into a tuple. Returning two values gives a tuple.",
    kind="out",
    out="(3, 15)",
)

uq(
    7,
    6,
    F6,
    "UnboundLocalError",
    ["A counter is changed inside a function."],
    HAPPENS,
    """
    count = 0

    def bump():
        count += 1

    bump()
    print(count)
""",
    ["An UnboundLocalError", "1", "0", "A SyntaxError"],
    "Assigning to <code>count</code> makes it local, so reading it first fails. Add <code>global count</code>.",
    raises="UnboundLocalError",
)

uq(
    7,
    6,
    F6,
    "scope",
    ["A variable made inside a function is used outside."],
    HAPPENS,
    """
    def make():
        x = 5

    make()
    print(x)
""",
    ["A NameError", "5", "None", "0"],
    "Local variables disappear when the function ends.",
    raises="NameError",
)

uq(
    7,
    6,
    F6,
    "lambda",
    ["Words are sorted by length."],
    OUT,
    """
    words = ["bb", "a", "ccc"]
    print(sorted(words, key=lambda w: len(w)))
""",
    ["['a', 'bb', 'ccc']", "['ccc', 'bb', 'a']", "['a', 'bb', 'ccc', 3]", "[1, 2, 3]"],
    "<code>key</code> decides what to sort by: here each word's length.",
    kind="out",
    out="['a', 'bb', 'ccc']",
)

uq(
    7,
    6,
    F6,
    "return",
    ["A search returns as soon as it finds a match."],
    OUT,
    """
    def first_even(nums):
        for n in nums:
            if n % 2 == 0:
                return n
        return -1

    print(first_even([3, 8, 6]), first_even([1]))
""",
    ["8 -1", "6 -1", "8 None", "[8, 6] -1"],
    "<code>return</code> ends the function at once, even inside a loop.",
    kind="out",
    out="8 -1",
)

uq(
    7,
    6,
    F6,
    "lists as arguments",
    ["A function adds to a list it is given."],
    OUT,
    """
    def add(items):
        items.append(1)

    nums = []
    add(nums)
    add(nums)
    print(nums)
""",
    ["[1, 1]", "[]", "[1]", "None"],
    "The function changes the <b>same</b> list object the caller passed in.",
    kind="out",
    out="[1, 1]",
)

uq(
    7,
    6,
    F6,
    "type hints",
    ["A function has type hints."],
    OUT,
    """
    def double(x: int) -> int:
        return x * 2

    print(double("ab"))
""",
    ["abab", "A TypeError", "4", "ab2"],
    "Type hints are notes for people; Python doesn't check them. A string times 2 repeats it.",
    kind="out",
    out="abab",
)

uq(
    7,
    6,
    F6,
    "**kwargs",
    ["A function collects settings by name."],
    OUT,
    """
    def setup(**opts):
        return opts

    print(setup(mode="fast", size=2))
""",
    ["{'mode': 'fast', 'size': 2}", "('fast', 2)", "['mode', 'size']", "A TypeError"],
    "<code>**kwargs</code> collects keyword arguments into a dictionary.",
    kind="out",
    out="{'mode': 'fast', 'size': 2}",
)

# ---------------------------------------------------------------- Unit 8: errors, exceptions, modules
E7 = "Exceptions"
M7 = "Modules"
uq(
    8,
    7,
    E7,
    "try/except",
    ["A form reads an age."],
    OUT,
    """
    text = "ten"
    try:
        age = int(text)
        print("ok")
    except ValueError:
        print("not a number")
""",
    ["not a number", "ok", "ok\nnot a number", "A ValueError"],
    '<code>int("ten")</code> raises ValueError, so Python jumps straight to the except block.',
    kind="out",
    out="not a number",
)

uq(
    8,
    7,
    E7,
    "skipped lines",
    ["A program fails halfway through a try."],
    OUT,
    """
    try:
        print("a")
        x = 1 / 0
        print("b")
    except ZeroDivisionError:
        print("c")
""",
    ["a\nc", "a\nb\nc", "c", "a\nb"],
    "Lines in <code>try</code> after the error are skipped.",
    kind="out",
    out="a\nc",
)

uq(
    8,
    7,
    E7,
    "try/except/else/finally",
    ["A file loader reports what happened."],
    OUT,
    """
    try:
        n = int("5")
    except ValueError:
        print("bad")
    else:
        print("good")
    finally:
        print("done")
""",
    ["good\ndone", "bad\ndone", "good", "done"],
    "<code>else</code> runs only when there was no error; <code>finally</code> runs always.",
    kind="out",
    out="good\ndone",
)

uq(
    8,
    7,
    E7,
    "catching several",
    ["One except catches two kinds of error."],
    OUT,
    """
    for v in ["x", 0]:
        try:
            print(10 / int(v))
        except (ValueError, ZeroDivisionError):
            print("bad")
""",
    ["bad\nbad", "bad", "A ZeroDivisionError", "bad\n0"],
    "A tuple of error types catches any of them.",
    kind="out",
    out="bad\nbad",
)

uq(
    8,
    7,
    E7,
    "raise",
    ["A speed setter rejects negative values."],
    OUT,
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
    ["speed must be >= 0", "ValueError", "-1", "ValueError: speed must be >= 0"],
    "<code>as e</code> gives you the error; printing it shows its message.",
    kind="out",
    out="speed must be >= 0",
)

uq(
    8,
    7,
    E7,
    "raise",
    ["The same check, but nothing catches the error."],
    HAPPENS,
    """
    def set_speed(v):
        if v < 0:
            raise ValueError("speed must be >= 0")
        return v

    print(set_speed(-1))
""",
    ["The program stops with a ValueError", "-1 is printed", "None is printed", "0 is printed"],
    "An error that isn't caught stops the program with a traceback.",
    raises="ValueError",
)

uq(
    8,
    7,
    E7,
    "finally",
    ["A function returns from inside try."],
    OUT,
    """
    def f():
        try:
            return "try"
        finally:
            print("finally")

    print(f())
""",
    ["finally\ntry", "try\nfinally", "try", "finally"],
    "<code>finally</code> runs even when <code>try</code> returns, before the value reaches the caller.",
    kind="out",
    out="finally\ntry",
)

uq(
    8,
    7,
    E7,
    "NameError",
    ["A student mistypes print."],
    HAPPENS,
    """
    prnt("hello")
""",
    ["A NameError", "A SyntaxError", "hello", "A TypeError"],
    "<code>prnt</code> is a name Python has never seen. The code is valid syntax, so it fails while running.",
    raises="NameError",
)

uq(
    8,
    7,
    E7,
    "AttributeError",
    ["A program calls a string method on None."],
    HAPPENS,
    """
    name = None
    print(name.upper())
""",
    ["An AttributeError", "NONE", "None", "A NameError"],
    "<code>None</code> has no <code>upper</code> method. Common after a failed <code>re.search</code>.",
    raises="AttributeError",
)

uq(
    8,
    7,
    E7,
    "ZeroDivisionError",
    ["A program finds a remainder."],
    HAPPENS,
    """
    groups = 0
    print(10 % groups)
""",
    ["A ZeroDivisionError", "0", "10", "A ValueError"],
    "<code>/</code>, <code>//</code> and <code>%</code> by zero all raise ZeroDivisionError.",
    raises="ZeroDivisionError",
)

uq(
    8,
    7,
    E7,
    "IndentationError",
    ["The body of an if is not indented."],
    HAPPENS,
    """
    if True:
    print("x")
""",
    ["An IndentationError", "x", "Nothing is printed", "A NameError"],
    "A block after <code>:</code> must be indented. Python finds this before running anything.",
    raises="IndentationError",
)

uq(
    8,
    7,
    E7,
    "SyntaxError",
    ["An if line is missing something."],
    HAPPENS,
    """
    x = 5
    if x > 3
        print("big")
""",
    ["A SyntaxError", "big", "An IndentationError", "Nothing is printed"],
    "The <code>:</code> at the end of the if line is missing.",
    raises="SyntaxError",
)

uq(
    8,
    7,
    M7,
    "imports",
    ["A program imports one function."],
    OUT,
    """
    from math import sqrt
    print(sqrt(25))
""",
    ["5.0", "5", "A NameError", "25"],
    "<code>from math import sqrt</code> lets you call <code>sqrt</code> directly. It returns a float.",
    kind="out",
    out="5.0",
)

uq(
    8,
    7,
    M7,
    "imports",
    ["A program imports the whole math module."],
    HAPPENS,
    """
    import math
    print(sqrt(4))
""",
    ["A NameError", "2.0", "2", "An ImportError"],
    "After <code>import math</code> you must write <code>math.sqrt(4)</code>.",
    raises="NameError",
)

uq(
    8,
    7,
    M7,
    "aliases",
    ["A program gives a module a short name."],
    OUT,
    """
    import math as m
    print(m.floor(2.7), m.ceil(2.1))
""",
    ["2 3", "3 3", "2 2", "A NameError"],
    "<code>as m</code> is an alias. floor rounds down, ceil rounds up.",
    kind="out",
    out="2 3",
)

uq(
    8,
    7,
    M7,
    "__name__",
    ["This file is run directly, not imported."],
    OUT,
    """
    print(__name__)
""",
    ["__main__", "main", "The file's name", "None"],
    'When a file is run directly, <code>__name__</code> is <code>"__main__"</code>. When imported, it is the module\'s name.',
    kind="out",
    out="__main__",
)

uq(
    8,
    7,
    M7,
    "ModuleNotFoundError",
    ["A student mistypes a module name."],
    HAPPENS,
    """
    import maths
    print(maths.pi)
""",
    ["A ModuleNotFoundError", "3.141592653589793", "A NameError", "A SyntaxError"],
    "There is no module called <code>maths</code>. ModuleNotFoundError is a kind of ImportError.",
    raises="ModuleNotFoundError",
)

uq(
    8,
    7,
    M7,
    "packages",
    ["A project has this folder layout:", "  shop/__init__.py", "  shop/prices.py"],
    "What makes the folder shop a package you can import from?",
    """
    from shop import prices
    print(prices.TAX)
""",
    ["The __init__.py file inside it", "The name of the folder", "Running pip install shop first", "None of the above"],
    "A package is a folder of modules with an <code>__init__.py</code> file.",
    norun=True,
)

uq(
    8,
    7,
    M7,
    "pip",
    ["A Colab notebook needs a third-party library."],
    "Which line installs it?",
    """
    # cell 1
    ???
    # cell 2
    import numpy as np
""",
    ["!pip install numpy", "import pip numpy", "install numpy", "from pip import numpy"],
    "<code>pip</code> installs packages from PyPI. In Colab, start the line with <code>!</code>.",
    norun=True,
)

# ---------------------------------------------------------------- Unit 9: files and libraries
F8 = "Text, CSV and JSON files"
uq(
    9,
    8,
    F8,
    "write mode",
    ["A log file is written twice."],
    OUT,
    """
    with open("log.txt", "w", encoding="utf-8") as f:
        f.write("one\\n")
    with open("log.txt", "w", encoding="utf-8") as f:
        f.write("two\\n")
    with open("log.txt", encoding="utf-8") as f:
        print(f.read().strip())
""",
    ["two", "one\ntwo", "one", "two\none"],
    '<code>"w"</code> erases the file each time it is opened.',
    kind="out",
    out="two",
)

uq(
    9,
    8,
    F8,
    "append mode",
    ["A diary adds an entry each day."],
    OUT,
    """
    for day in ["Mon", "Tue"]:
        with open("diary.txt", "a", encoding="utf-8") as f:
            f.write(day + "\\n")
    with open("diary.txt", encoding="utf-8") as f:
        print(len(f.readlines()))
""",
    ["2", "1", "0", "6"],
    '<code>"a"</code> adds to the end without erasing.',
    kind="out",
    out="2",
)

uq(
    9,
    8,
    F8,
    "FileNotFoundError",
    ["A program reads a file that was never made."],
    HAPPENS,
    """
    with open("missing.txt", encoding="utf-8") as f:
        print(f.read())
""",
    ["A FileNotFoundError", "An empty line", "None", "A NameError"],
    'Read mode <code>"r"</code> (the default) needs the file to exist.',
    raises="FileNotFoundError",
)

uq(
    9,
    8,
    F8,
    "newlines",
    ["Two writes with no newline."],
    OUT,
    """
    with open("t.txt", "w", encoding="utf-8") as f:
        f.write("a")
        f.write("b")
    with open("t.txt", encoding="utf-8") as f:
        print(f.read())
""",
    ["ab", "a\nb", "a b", "b"],
    "<code>write</code> adds nothing for you: put <code>\\n</code> at the end of each line yourself.",
    kind="out",
    out="ab",
)

uq(
    9,
    8,
    F8,
    "reading records",
    ["A file stores one product per line."],
    OUT,
    """
    with open("p.txt", "w", encoding="utf-8") as f:
        f.write("pen|2\\n")
        f.write("pad|5\\n")
    total = 0
    with open("p.txt", encoding="utf-8") as f:
        for line in f:
            name, qty = line.strip().split("|")
            total += int(qty)
    print(total)
""",
    ["7", "25", "A TypeError", "A ValueError"],
    '<code>strip()</code> removes the newline, <code>split("|")</code> separates the fields, and <code>int()</code> converts.',
    kind="out",
    out="7",
)

uq(
    9,
    8,
    F8,
    "csv",
    ["A CSV file is written and counted."],
    OUT,
    """
    import csv
    with open("c.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["item", "qty"])
        w.writerows([["bolt", 5], ["nut", 7]])
    with open("c.csv", newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    print(len(rows), rows[2])
""",
    ["3 ['nut', '7']", "2 ['nut', 7]", "3 ['nut', 7]", "2 ['nut', '7']"],
    "The header is a row too. Every value comes back as a string.",
    kind="out",
    out="3 ['nut', '7']",
)

uq(
    9,
    8,
    F8,
    "json",
    ["A list is saved as JSON and loaded back."],
    OUT,
    """
    import json
    with open("d.json", "w", encoding="utf-8") as f:
        json.dump([1, 2, 3], f)
    with open("d.json", encoding="utf-8") as f:
        data = json.load(f)
    print(type(data), data[-1])
""",
    ["<class 'list'> 3", "<class 'str'> ]", "<class 'dict'> 3", "<class 'list'> 1"],
    "<code>json.load</code> gives back the same kind of Python object that was saved.",
    kind="out",
    out="<class 'list'> 3",
)

uq(
    9,
    8,
    "pathlib",
    "pathlib",
    ["A program looks at the parts of a path."],
    OUT,
    """
    from pathlib import Path
    p = Path("reports") / "jan.txt"
    print(p.name, p.stem, p.suffix)
""",
    ["jan.txt jan .txt", "jan.txt jan txt", "reports jan .txt", "reports/jan.txt jan .txt"],
    "<code>name</code> is the file name, <code>stem</code> without the extension, <code>suffix</code> the extension with its dot.",
    kind="out",
    out="jan.txt jan .txt",
)

uq(
    9,
    9,
    "datetime",
    "strftime",
    ["A report prints a date in US format."],
    OUT,
    """
    from datetime import datetime
    d = datetime(2024, 8, 19, 14, 30)
    print(d.strftime("%m/%d/%Y %I:%M %p"))
""",
    ["08/19/2024 02:30 PM", "19/08/2024 02:30 PM", "08/19/2024 14:30 PM", "8/19/2024 2:30 PM"],
    "<code>%m</code> month, <code>%d</code> day, <code>%Y</code> 4-digit year, <code>%I</code> 12-hour clock, <code>%p</code> AM/PM.",
    kind="out",
    out="08/19/2024 02:30 PM",
)

uq(
    9,
    9,
    "datetime",
    "strptime",
    ["A program reads a date typed as text."],
    OUT,
    """
    from datetime import datetime
    d = datetime.strptime("12-31-2024", "%m-%d-%Y")
    print(d.year, d.month)
""",
    ["2024 12", "2024 31", "12 2024", "A ValueError"],
    "<code>strptime</code> turns text into a datetime using the format you give it.",
    kind="out",
    out="2024 12",
)

uq(
    9,
    9,
    "datetime",
    "date maths",
    ["A program counts days until a deadline."],
    OUT,
    """
    from datetime import date
    start = date(2024, 2, 27)
    end = date(2024, 3, 2)
    print((end - start).days, start.weekday())
""",
    ["4 1", "3 1", "4 2", "5 1"],
    "2024 is a leap year: Feb 27 → 28 → 29 → Mar 1 → 2 is 4 days. Feb 27, 2024 was a Tuesday, and Monday is 0.",
    kind="out",
    out="4 1",
)

uq(
    9,
    9,
    "itertools",
    "product",
    ["A menu pairs every main with every side."],
    OUT,
    """
    from itertools import product
    meals = list(product(["burger", "wrap"], ["fries", "salad", "soup"]))
    print(len(meals), meals[1])
""",
    ["6 ('burger', 'salad')", "5 ('burger', 'salad')", "6 ('wrap', 'fries')", "6 ('burger', 'fries')"],
    "<code>product</code> pairs everything with everything: 2 × 3 = 6, in order.",
    kind="out",
    out="6 ('burger', 'salad')",
)

uq(
    9,
    9,
    "itertools",
    "permutations",
    ["A race with 3 runners awards gold and silver."],
    OUT,
    """
    from itertools import permutations
    print(len(list(permutations("ABC", 2))))
""",
    ["6", "3", "9", "8"],
    "Order matters for permutations: AB and BA are different. 3 × 2 = 6.",
    kind="out",
    out="6",
)

uq(
    9,
    9,
    "itertools",
    "groupby",
    ["A program groups repeated letters."],
    OUT,
    """
    from itertools import groupby
    print([k for k, g in groupby("aabbba")])
""",
    ["['a', 'b', 'a']", "['a', 'b']", "['aa', 'bbb', 'a']", "['a', 'a', 'b', 'b', 'b', 'a']"],
    "<code>groupby</code> only groups items that are <b>next to each other</b>. Sort first to group all a's.",
    kind="out",
    out="['a', 'b', 'a']",
)

uq(
    9,
    9,
    "functools",
    "partial",
    ["A program makes a squaring function from pow."],
    OUT,
    """
    from functools import partial
    square = partial(pow, exp=2)
    print(square(5))
""",
    ["25", "10", "32", "A TypeError"],
    "<code>partial</code> fixes some arguments ahead of time: this is <code>pow(5, exp=2)</code>.",
    kind="out",
    out="25",
)

uq(
    9,
    9,
    "map, filter and reduce",
    "map",
    ["Typed numbers are converted all at once."],
    OUT,
    """
    nums = list(map(int, "4 5 6".split()))
    print(sum(nums))
""",
    ["15", "456", "['4', '5', '6']", "A TypeError"],
    "<code>map(int, ...)</code> applies <code>int</code> to every piece.",
    kind="out",
    out="15",
)

uq(
    9,
    9,
    "time and calendar",
    "calendar",
    ["A program checks two years."],
    OUT,
    """
    import calendar
    print(calendar.isleap(1900), calendar.isleap(2000))
""",
    ["False True", "True True", "False False", "True False"],
    "Years divisible by 100 are only leap years if also divisible by 400.",
    kind="out",
    out="False True",
)

# ---------------------------------------------------------------- Unit 10: NumPy, Pandas, Matplotlib (checked by hand)
NP = "NumPy"
PD = "Pandas"
PL = "Matplotlib"
uq(
    10,
    10,
    NP,
    "element-wise",
    ["An array and a list are both multiplied by 2."],
    OUT,
    """
    import numpy as np
    a = np.array([1, 2, 3])
    b = [1, 2, 3]
    print(a * 2)
    print(b * 2)
""",
    ["[2 4 6]\n[1, 2, 3, 1, 2, 3]", "[2 4 6]\n[2, 4, 6]", "[1 2 3 1 2 3]\n[1, 2, 3, 1, 2, 3]", "A TypeError"],
    "NumPy works element by element; a list times 2 repeats the list.",
    norun=True,
)

uq(
    10,
    10,
    NP,
    "boolean indexing",
    ["A program keeps only the large values."],
    OUT,
    """
    import numpy as np
    a = np.array([4, 9, 1, 7])
    print(a[a > 5])
""",
    ["[9 7]", "[False  True False  True]", "[9, 7]", "[4 9 1 7]"],
    "<code>a &gt; 5</code> makes True/False for each item; using it as an index keeps the True ones.",
    norun=True,
)

uq(
    10,
    10,
    NP,
    "arange",
    ["A program makes evenly spaced values."],
    OUT,
    """
    import numpy as np
    print(np.arange(0, 10, 3))
""",
    ["[0 3 6 9]", "[0 3 6]", "[3 6 9]", "[0, 3, 6, 9]"],
    "<code>arange</code> works like <code>range</code> (stop not included) but returns an array.",
    norun=True,
)

uq(
    10,
    10,
    NP,
    "aggregates",
    ["Sensor readings are summarised."],
    OUT,
    """
    import numpy as np
    r = np.array([2, 4, 6])
    print(r.mean(), r.max())
""",
    ["4.0 6", "4 6", "12 6", "4.0 2"],
    "<code>mean()</code> returns a float; <code>max()</code> the biggest value.",
    norun=True,
)

uq(
    10,
    10,
    NP,
    "reshape",
    ["Six values are arranged in rows."],
    OUT,
    """
    import numpy as np
    a = np.arange(6).reshape(2, 3)
    print(a.shape, a[1, 0])
""",
    ["(2, 3) 3", "(3, 2) 3", "(2, 3) 1", "(2, 3) 4"],
    "2 rows of 3: [[0 1 2] [3 4 5]]. Row 1, column 0 is 3.",
    norun=True,
)

uq(
    10,
    10,
    NP,
    "matrix multiply",
    ["Two matrices A and B are multiplied."],
    ACC,
    """
    import numpy as np
    A = np.array([[1, 2], [3, 4]])
    B = np.array([[1, 0], [0, 1]])
    C = A @ B
    D = A * B
""",
    [
        "{line:C =} is matrix multiplication; {line:D =} multiplies item by item",
        "Both lines do matrix multiplication",
        "{line:C =} raises an error",
        "None of the above",
    ],
    "<code>@</code> (or <code>np.dot</code>) is matrix multiplication; <code>*</code> is element-wise.",
    norun=True,
)

uq(
    10,
    10,
    NP,
    "why NumPy",
    ["An engineer has a million readings to scale."],
    "Why use a NumPy array instead of a list?",
    """
    import numpy as np
    readings = np.zeros(1_000_000)
    scaled = readings * 1.5
""",
    [
        "It does maths on the whole array at once and is much faster for big data",
        "Lists can't hold a million numbers",
        "Arrays can hold mixed types like str and int together",
        "None of the above",
    ],
    "NumPy arrays store one type in a block of memory and run vectorised (whole-array) operations.",
    norun=True,
)

uq(
    10,
    10,
    PD,
    "selecting columns",
    ["A table of people is stored in a DataFrame."],
    ACC,
    """
    import pandas as pd
    df = pd.DataFrame({"name": ["Ava", "Ben"], "age": [31, 25]})
    ages = df["age"]
    older = df[df["age"] > 30]
""",
    [
        "{line:ages} gives a Series (one column); {line:older} keeps only Ava's row",
        "{line:ages} gives a list",
        "{line:older} keeps only Ben's row",
        "None of the above",
    ],
    "One column of a DataFrame is a <b>Series</b>; a True/False condition inside <code>df[...]</code> filters rows.",
    norun=True,
)

uq(
    10,
    10,
    PD,
    "viewing data",
    ["A big CSV is loaded into Pandas."],
    "Which line shows the first 5 rows?",
    """
    import pandas as pd
    df = pd.read_csv("sales.csv")
""",
    ["df.head()", "df.describe()", "df.info()", "df.tail()"],
    "<code>head()</code> shows the first rows, <code>tail()</code> the last, <code>describe()</code> statistics, <code>info()</code> column types.",
    norun=True,
)

uq(
    10,
    10,
    PD,
    "groupby",
    ["Sales are averaged per city."],
    ACC,
    """
    import pandas as pd
    df = pd.read_csv("sales.csv")
    avg = df.groupby("city")["amount"].mean()
""",
    [
        "avg holds one average amount for each city",
        "avg is one number: the average of all amounts",
        "It sorts the table by city",
        "None of the above",
    ],
    "<code>groupby</code> splits rows by city, then <code>mean()</code> is worked out for each group.",
    norun=True,
)

uq(
    10,
    10,
    PL,
    "plots",
    ["A student wants to see if price and rating are related."],
    "Which plot fits best?",
    """
    import matplotlib.pyplot as plt
    plt.???(prices, ratings)
    plt.show()
""",
    [
        "plt.scatter: one dot per product",
        "plt.bar: one bar per product",
        "plt.hist: counts of prices only",
        "None of the above",
    ],
    "A scatter plot shows the relationship between two numeric variables.",
    norun=True,
)

uq(
    10,
    10,
    PL,
    "plots",
    ["A line chart is made but never appears."],
    ACC,
    """
    import matplotlib.pyplot as plt
    plt.plot([1, 2, 3], [2, 4, 1])
    plt.xlabel("day")
    plt.title("Sales")
""",
    [
        "plt.show() is needed to display the chart",
        "plt.plot needs three lists",
        "xlabel must come before plot",
        "None of the above",
    ],
    "<code>plt.show()</code> draws the figure (in Colab it also appears at the end of the cell).",
    norun=True,
)

uq(
    10,
    10,
    NP,
    "installing",
    ["A laptop has plain Python, without NumPy."],
    HAPPENS,
    """
    import numpy as np
    print(np.array([1, 2]))
""",
    ["A ModuleNotFoundError until you run pip install numpy", "[1 2]", "[1, 2]", "A SyntaxError"],
    "NumPy, Pandas and Matplotlib are third-party: install them with <code>pip</code>.",
    norun=True,
)


# ---------------------------------------------------------------- build and check
HARNESS = r"""
import io, json, sys, traceback
spec = json.loads(sys.stdin.read())
sys.stdin = io.StringIO(spec["stdin"])
out = io.StringIO()
real = sys.stdout
sys.stdout = out
ns = {"__name__": "__main__"}
err = None
try:
    exec(compile(spec["code"], "main.py", "exec"), ns)
except BaseException as e:
    err = type(e).__name__
sys.stdout = real
res = {"out": out.getvalue(), "err": err, "checks": [], "falses": []}
for key in ("checks", "falses"):
    for expr in spec[key]:
        try:
            res[key].append(bool(eval(expr, ns)))
        except Exception as e:
            res[key].append("error: " + repr(e))
print(json.dumps(res))
"""


def header(item, number):
    lines = ['"""', f"Chapter {item['ch']:02d}: {CHAPTERS[item['ch']]}"]
    if item.get("topic"):
        lines.append(item["topic"])
    lines += ["", f"Question {number}:"] + item["story"]
    if not item.get("after"):
        lines.append(item["ask"])
    lines.append('"""')
    return lines


def full_code(item, number):
    lines = header(item, number) + item["code"].split("\n")
    if item.get("after"):
        lines += ["", '"""', item["ask"], '"""']
    return "\n".join(lines)


def fill_lines(text, code):
    out = text
    while "{line:" in out:
        start = out.index("{line:")
        end = out.index("}", start)
        prefix = out[start + 6 : end]
        num = next(i for i, line in enumerate(code.split("\n"), 1) if line.strip().startswith(prefix))
        out = out[:start] + f"Line {num}" + out[end + 1 :]
    return out


def run(code, item):
    spec = {
        "code": code,
        "stdin": item.get("stdin", ""),
        "checks": item.get("checks", []),
        "falses": item.get("falses", []),
    }
    with tempfile.TemporaryDirectory() as work:
        try:
            p = subprocess.run(
                [sys.executable, "-I", "-c", HARNESS],
                input=json.dumps(spec),
                capture_output=True,
                text=True,
                cwd=work,
                timeout=3,
            )
        except subprocess.TimeoutExpired:
            return None
    return json.loads(p.stdout)


def main():
    problems = []
    per_topic = {}
    written = []
    for n, item in enumerate(Q):
        key = (item["unit"], item["ch"], item.get("topic"))
        per_topic[key] = per_topic.get(key, 0) + 1
        code = full_code(item, per_topic[key])
        label = f"#{n} unit {item['unit']} {item['tag']}"
        res = None if item.get("norun") else run(code, item)
        if item.get("norun"):
            pass  # needs a library that isn't installed here (NumPy etc.) or is theory only: checked by hand
        elif item.get("hangs"):
            if res is not None:
                problems.append(f"{label}: expected to hang but finished")
        elif res is None:
            problems.append(f"{label}: timed out")
        else:
            if res["err"] != item.get("raises"):
                problems.append(f"{label}: error {res['err']}, expected {item.get('raises')}")
            if "out" in item and res["out"].rstrip("\n") != item["out"]:
                problems.append(f"{label}: printed {res['out']!r}, expected {item['out']!r}")
            if any(c is not True for c in res["checks"]):
                problems.append(f"{label}: check failed {list(zip(item.get('checks', []), res['checks']))}")
            if any(c is not False for c in res["falses"]):
                problems.append(
                    f"{label}: wrong statement is not false {list(zip(item.get('falses', []), res['falses']))}"
                )
        options = [fill_lines(o, code) for o in item["options"]]
        if item.get("kind") == "out":
            if options[0] != item["out"]:
                problems.append(f"{label}: first option {options[0]!r} is not the output {item['out']!r}")
            if item["out"] in options[1:]:
                problems.append(f"{label}: a wrong option equals the output")
        if len(set(options)) != len(options) or len(options) != 4:
            problems.append(f"{label}: options must be 4 different strings")
        order = list(range(4))
        random.Random(f"{item['unit']}-{n}").shuffle(order)
        entry = {
            "type": "mcq",
            "style": True,
            "lines": True,
            "unit": item["unit"],
            "slot": item["slot"],
            "ch": item["ch"],
            "tag": item["tag"],
            "q": "",
            "code": code,
            "options": [html.escape(options[i], quote=False) for i in order],
            "answer": order.index(0),
            "explain": fill_lines(item["explain"], code),
        }
        if item.get("hangs"):
            entry["hangs"] = True
        elif item.get("norun"):
            entry["norun"] = True
        else:
            entry["prints"] = res["out"] if res else ""
            if item.get("raises"):
                entry["fails"] = True
        if item.get("stdin"):
            entry["stdin"] = item["stdin"]
        written.append(entry)

    if problems:
        print("\n".join(problems))
        sys.exit(1)

    slots = {}
    for e in written:
        if e["slot"]:
            slots[e["slot"]] = slots.get(e["slot"], 0) + 1
    text = (
        "/* Exam-style multiple-choice questions. Generated by tools/examstyle.py, which also checks every answer\n"
        "   with real Python. Edit that file and run it again; do not edit this one. */\n"
        "CS.examStyle = " + json.dumps(written, indent=1, ensure_ascii=False) + ";\n"
    )
    if write_or_check(OUT_FILE, text):
        print(f"{len(written)} questions checked and written. Per test section: {slots}")


main()
