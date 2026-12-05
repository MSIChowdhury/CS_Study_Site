(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 2, day: 1, minutes: 50,
  title: 'Strings & input()',
  short: 'Indexing, slicing, string methods, reading input correctly.',
  lectures: 'Lecture 2',
  intro: 'Almost every program reads text and prints text. Slicing and string methods also power the "phone number breakdown" and "phrases" style lab questions.',
  sections: [
    { title: 'Strings, indexing & slicing', blocks: [
      'A string is a sequence of characters in quotes. Each character has a <b>position (index)</b> starting at <b>0</b>. Negative indexes count from the end: <code>-1</code> is the last character.',
      { analogy: 'A string is a row of numbered lockers. Locker 0 is the first. Reading from the back, the last locker is -1.' },
      { svg: R`<svg viewBox="0 0 600 150" role="img" aria-label="The word PYTHON with indexes 0 to 5 above and -6 to -1 below">
        <g font-size="14">${'PYTHON'.split('').map((c, i) => `<rect class="${i >= 1 && i < 4 ? 'hl' : 'box'}" x="${120 + i * 60}" y="45" width="56" height="50" rx="6"/><text x="${148 + i * 60}" y="77" text-anchor="middle" class="mono" font-size="20" font-weight="700">${c}</text><text x="${148 + i * 60}" y="35" text-anchor="middle" class="mono">${i}</text><text x="${148 + i * 60}" y="115" text-anchor="middle" class="mono mutedt">${i - 6}</text>`).join('')}
        <text x="60" y="35" text-anchor="middle" class="mutedt">index</text><text x="60" y="115" text-anchor="middle" class="mutedt">negative</text>
        <text x="300" y="142" text-anchor="middle" font-size="13">word[1:4] → "YTH" (start 1, stop BEFORE 4)</text></g></svg>`,
        caption: 'Slices include the start and stop just before the end index.' },
      { table: [['Code', 'Result', 'Rule'],
        ['<code>word[0]</code>', '<code>"P"</code>', 'first character'],
        ['<code>word[-1]</code>', '<code>"N"</code>', 'last character'],
        ['<code>word[1:4]</code>', '<code>"YTH"</code>', 'from 1 up to (not including) 4'],
        ['<code>word[:2]</code>', '<code>"PY"</code>', 'from the start'],
        ['<code>word[3:]</code>', '<code>"HON"</code>', 'to the end'],
        ['<code>word[::-1]</code>', '<code>"NOHTYP"</code>', 'reversed (step -1)'],
        ['<code>len(word)</code>', '<code>6</code>', 'number of characters']] },
      { run: R`phone = "8005551212"
area = phone[:3]
prefix = phone[3:6]
line = phone[6:]
print(f"({area}) {prefix}-{line}")
print(len(phone), phone[-4:])` },
      { trap: '<code>word[6]</code> on a 6-letter word → <code>IndexError</code> (the last index is 5). Slices never raise this: <code>word[2:100]</code> just stops at the end.' },
      { note: 'Strings are <b>immutable</b>: <code>word[0] = "J"</code> is an error. Build a new string instead: <code>"J" + word[1:]</code>.' },
    ] },
    { title: 'String methods you must know', blocks: [
      'Methods are called with a dot: <code>text.lower()</code>. They <b>return a new string</b>; the original stays the same.',
      { table: [['Method', 'Example', 'Result'],
        ['<code>.lower() / .upper()</code>', '<code>"Hello".upper()</code>', '<code>"HELLO"</code>'],
        ['<code>.title()</code>', '<code>"ava brown".title()</code>', '<code>"Ava Brown"</code>'],
        ['<code>.strip()</code>', '<code>"  hi  ".strip()</code>', '<code>"hi"</code> (also removes <code>\\n</code>)'],
        ['<code>.replace(a, b)</code>', '<code>"a-b-c".replace("-", "")</code>', '<code>"abc"</code>'],
        ['<code>.split(sep)</code>', '<code>"a,b,c".split(",")</code>', "<code>['a', 'b', 'c']</code>"],
        ['<code>.split()</code>', '<code>"10 20  30".split()</code>', "<code>['10', '20', '30']</code> (any spaces)"],
        ['<code>sep.join(list)</code>', '<code>", ".join(["a", "b"])</code>', '<code>"a, b"</code>'],
        ['<code>.find(sub)</code>', '<code>"hello".find("l")</code>', '<code>2</code> (or <code>-1</code> if missing)'],
        ['<code>.count(sub)</code>', '<code>"banana".count("a")</code>', '<code>3</code>'],
        ['<code>.startswith() / .endswith()</code>', '<code>"PK-1101".startswith("PK")</code>', '<code>True</code>'],
        ['<code>.isdigit() / .isalpha()</code>', '<code>"123".isdigit()</code>', '<code>True</code>']] },
      { run: R`raw = "  Ava Brown | PEPPERONI | 2  "
clean = raw.strip()
parts = clean.split(" | ")
print(parts)
name, pizza, qty = parts
print(name.upper(), pizza.title(), int(qty) * 14)
print(" + ".join(["Motor", "Gears", "Sensors"]))` },
      { trap: 'Calling a method does not change the variable: <code>name.upper()</code> on its own line does nothing useful. Save it: <code>name = name.upper()</code>.' },
      { h: 'Membership with <code>in</code>' },
      '<code>"fire" in "firetruck"</code> is <code>True</code>. This is how you check if one phrase is inside another.',
      { run: R`phrase1 = "green grass"
phrase2 = "the green grass grows"
if phrase1 == phrase2:
    print("Both phrases match")
elif phrase1 in phrase2:
    print(f"{phrase1} is found within {phrase2}")
elif phrase2 in phrase1:
    print(f"{phrase2} is found within {phrase1}")
else:
    print("No matches")` },
    ] },
    { title: 'Joining, repeating & special characters', blocks: [
      { table: [['Operation', 'Example', 'Result'],
        ['Join with <code>+</code>', '<code>"Hi " + "Ava"</code>', '<code>"Hi Ava"</code>'],
        ['Repeat with <code>*</code>', '<code>"=" * 10</code>', '<code>"=========="</code>'],
        ['New line', '<code>"a\\nb"</code>', 'a and b on two lines'],
        ['Tab', '<code>"a\\tb"</code>', 'a, tab, b'],
        ['Quote inside', '<code>"It\'s"</code> or <code>\'Say "hi"\'</code>', 'mix quote types']] },
      { run: R`print("Order #1\nRoom: 144 sq ft")
print("Name\tScore")
print("-" * 20)
print('He said "ok"', "It's fine")
multi = """Line one
Line two"""
print(multi)` },
      { tip: 'Comparing strings: <code>"apple" &lt; "banana"</code> is True — strings compare in alphabetical (dictionary) order. Capital letters come before lowercase ones.' },
    ] },
    { title: 'Reading input correctly', blocks: [
      '<code>input()</code> pauses, waits for the user to type a line, and <b>always returns a string</b>.',
      { svg: R`<svg viewBox="0 0 640 110" role="img" aria-label="Keyboard text 25 becomes the string '25', int() turns it into the number 25">
        <rect class="box" x="10" y="30" width="140" height="50" rx="8"/><text x="80" y="60" text-anchor="middle">user types 25</text>
        <rect class="bad" x="230" y="30" width="150" height="50" rx="8"/><text x="305" y="52" text-anchor="middle" class="mono">"25"</text><text x="305" y="70" text-anchor="middle" font-size="12">str — can't do maths</text>
        <rect class="good" x="460" y="30" width="170" height="50" rx="8"/><text x="545" y="52" text-anchor="middle" class="mono">25</text><text x="545" y="70" text-anchor="middle" font-size="12">int — ready for maths</text>
        <path class="accline" d="M150 55 H225 M380 55 H455"/><path class="acc" d="M225 55 l-8 -5 v10z M455 55 l-8 -5 v10z"/>
        <text x="190" y="22" text-anchor="middle" font-size="12" class="mono">input()</text><text x="420" y="22" text-anchor="middle" font-size="12" class="mono">int(...)</text></svg>`,
        caption: 'Wrap input() in int() or float() before any arithmetic.' },
      { run: R`length = float(input())
width = float(input())
print(f"Area: {length * width:.1f}")`, stdin: '5\n3.5\n' },
      { h: 'Several values on one line' },
      'Use <code>.split()</code> then convert each piece. This is how zyBooks labs pass input like <code>1.10 15 12</code>.',
      { run: R`price, width, length = input().split()
price = float(price)
width = int(width)
length = int(length)
area = width * length
print(f"Room: {area} sq ft")
print(f"Carpet: ${D}{area * price * 1.2:.2f}")`, stdin: '1.10 15 12\n' },
      { run: R`numbers = [float(x) for x in input().split()]   # any number of values
print(f"{max(numbers):.2f} {sum(numbers) / len(numbers):.2f}")`, stdin: '14.25 25 0 5.75\n' },
      { trap: 'Autograded labs usually want <code>input()</code> with <b>no message</b>. <code>input("Enter a number: ")</code> prints the message, which then appears in your output and the test fails.' },
      { trap: '<code>length * width</code> on two strings → <code>TypeError: can\'t multiply sequence by non-int of type \'str\'</code>. Convert first.' },
    ] },
    { title: 'Neat tables with f-strings', blocks: [
      'Receipts and reports line up columns with width specs: <code>:&lt;16</code> (left), <code>:&gt;8</code> (right), and <code>:&lt;10.2f</code> (left-aligned number with 2 decimals).',
      { run: R`items = [("Apples", 2, 1.50), ("Bananas", 4, 0.80), ("Oranges", 6, 0.75)]
print(f"{'Product':<12}{'Qty':<6}{'Price':>8}")
print("=" * 26)
total = 0
for name, qty, price in items:
    cost = qty * price
    total += cost
    print(f"{name:<12}{qty:<6}{cost:>8.2f}")
print("=" * 26)
print(f"{'Total':<18}${D}{total:>7.2f}")` },
      { tip: 'Count characters carefully. If the expected output has <code>Product</code> followed by spaces up to column 16, the format is <code>{"Product":&lt;16}</code>.' },
    ] },
  ],
  cheat: [
    { code: R`s = "PYTHON"     s[0]  s[-1]  s[1:4] "YTH"  s[:2]  s[3:]  s[::-1]  len(s)
s.lower() s.upper() s.title() s.strip() s.replace("a","b")
s.split(",")  s.split()   ", ".join(lst)   s.find("x") -> -1 if missing
s.count("a")  s.startswith("PK")  s.isdigit()   "sub" in s
"=" * 20    "a\nb" (newline)   "a\tb" (tab)
n = int(input())          # input() is ALWAYS a str
a, b = input().split()    # two values on one line
nums = [float(x) for x in input().split()]
print(f"{name:<16}{qty:>5}{price:>8.2f}")` },
    { list: ['Slices stop <b>before</b> the end index.', 'Methods return new strings — save the result.', 'No prompt text in autograded <code>input()</code>.'] },
  ],
  quiz: [
    { type: 'output', tag: 'slicing', q: 'What is printed?', code: R`word = "ENGINEER"
print(word[2:5], word[-3:])`, answer: 'GIN EER', explain: 'Indexes 2,3,4 → "GIN". The last three characters → "EER".' },
    { type: 'output', tag: 'slicing', q: 'What is printed?', code: R`s = "Python"
print(s[::-1], s[1], len(s))`, answer: 'nohtyP y 6', explain: '<code>[::-1]</code> reverses; index 1 is "y"; there are 6 characters.' },
    { type: 'mcq', tag: 'input()', q: 'The user types <code>7</code>. What is the type of <code>x</code> after <code>x = input()</code>?', options: ['<code>int</code>', '<code>float</code>', '<code>str</code>', 'depends on what is typed'], answer: 2, explain: '<code>input()</code> always returns a string. Use <code>int(input())</code> for a number.' },
    { type: 'output', tag: 'string methods', q: 'What is printed?', code: R`name = "  ava brown  "
name.upper()
print(name.strip().title())`, answer: 'Ava Brown', explain: 'The <code>upper()</code> result was thrown away (not saved). <code>strip()</code> then <code>title()</code> gives "Ava Brown".' },
    { type: 'output', tag: 'string methods', q: 'What is printed?', code: R`parts = "10,20,30".split(",")
print(parts[1] + parts[2])`, answer: '2030', explain: 'The pieces are strings, so <code>+</code> joins them: "20" + "30" = "2030".' },
    { type: 'output', tag: 'string methods', q: 'What is printed?', code: R`print("-".join(["2026", "12", "07"]), "banana".count("an"))`, answer: '2026-12-07 2', explain: '<code>join</code> puts the separator between items. "an" appears twice in "banana".' },
    { type: 'mcq', tag: 'string methods', q: 'What does <code>"hello".find("z")</code> return?', options: ['<code>None</code>', '<code>0</code>', '<code>-1</code>', 'It raises ValueError'], answer: 2, explain: '<code>find</code> returns -1 when the text is missing. (<code>.index()</code> would raise ValueError.)' },
    { type: 'mcq', tag: 'membership', q: 'Which expression is True?', options: ['<code>"truck" in "fire"</code>', '<code>"fire" in "firetruck"</code>', '<code>"Fire" in "firetruck"</code>', '<code>"fire truck" in "firetruck"</code>'], answer: 1, explain: '<code>in</code> checks for an exact, case-sensitive substring.' },
    { type: 'fill', tag: 'input()', q: 'Complete the line so <code>total</code> is a number that can be added.', code: R`total = ____(input())
print(total + 5)`, answers: ['int', 'float'], stdin: '10\n', check: '15', explain: 'Convert the text with <code>int()</code> (or <code>float()</code>) before doing maths.' },
    { type: 'mcq', tag: 'immutability', q: 'What happens with <code>s = "cat"</code> then <code>s[0] = "b"</code>?', options: ['s becomes "bat"', 'TypeError — strings are immutable', 'IndexError', 'Nothing'], answer: 1, explain: 'Strings cannot be changed in place. Use <code>s = "b" + s[1:]</code>.' },
    { type: 'output', tag: 'f-strings', q: 'What is printed? Type the spaces exactly.', code: R`print(f"{'ab':<5}|{7:>3}|")`, answer: 'ab   |  7|', explain: '"ab" padded to 5 on the right of it (left-aligned), 7 right-aligned in width 3.' },
    { type: 'output', tag: 'special characters', q: 'What is printed?', code: R`print("A\nB", end="")
print("C")`, answer: 'A\nBC', explain: '<code>\\n</code> starts a new line. <code>end=""</code> stops print adding its usual newline, so C follows B directly.' },
    { type: 'code', tag: 'slicing', q: 'Read a 10-digit phone number (a string) and print it as <code>(800) 555-1212</code>.', starter: R`phone = input()
`, tests: [{ stdin: '8005551212\n', expected: '(800) 555-1212' }, { stdin: '5125550101\n', expected: '(512) 555-0101' }],
      solution: R`phone = input()
print(f"({phone[:3]}) {phone[3:6]}-{phone[6:]}")`, explain: 'Area code = first 3 characters, prefix = indexes 3–5, line number = index 6 to the end.' },
    { type: 'code', tag: 'input()', q: 'One line of input holds any number of whole numbers separated by spaces. Print how many there are, their sum, and the largest, like the example.', starter: R`line = input()
`, tests: [{ stdin: '4 9 2 7\n', expected: 'Count: 4\nSum: 22\nMax: 9' }, { stdin: '-3 -8\n', expected: 'Count: 2\nSum: -11\nMax: -3' }],
      solution: R`line = input()
numbers = [int(x) for x in line.split()]
print(f"Count: {len(numbers)}")
print(f"Sum: {sum(numbers)}")
print(f"Max: {max(numbers)}")`, explain: 'Split the line into pieces, convert each with <code>int()</code>, then use <code>len</code>, <code>sum</code> and <code>max</code>.' },
    // ---- exam pool ----
    { pool: 'exam', type: 'output', tag: 'string methods', q: 'What is printed?', code: R`code = "pk-1101"
print(code.upper().replace("-", ""), code.startswith("PK"))`, answer: 'PK1101 False', explain: 'The chained methods work on new strings. <code>code</code> itself is still lowercase, so it does not start with "PK".' },
    { pool: 'exam', type: 'mcq', tag: 'input()', q: 'Input is <code>3 4</code> on one line. Which line correctly sets <code>a = 3</code> and <code>b = 4</code> as integers?', options: ['<code>a, b = int(input())</code>', '<code>a, b = input().split()</code>', '<code>a, b = [int(x) for x in input().split()]</code>', '<code>a, b = int(input().split())</code>'], answer: 2, explain: 'Split into two strings, then convert each. Option B leaves them as strings.' },
    { pool: 'exam', type: 'code', tag: 'membership', q: 'Read two phrases (two lines). Print <code>Both phrases match</code> if they are equal, <code>X is found within Y</code> if one is inside the other (X = the shorter one), otherwise <code>No matches</code>.', starter: R`a = input()
b = input()
`, tests: [{ stdin: 'fire\nfiretruck\n', expected: 'fire is found within firetruck' }, { stdin: 'the green grass grows\ngreen grass\n', expected: 'green grass is found within the green grass grows' }, { stdin: 'pick a card\npick a card\n', expected: 'Both phrases match' }, { stdin: 'apples\noranges\n', expected: 'No matches' }],
      solution: R`a = input()
b = input()
if a == b:
    print("Both phrases match")
elif a in b:
    print(f"{a} is found within {b}")
elif b in a:
    print(f"{b} is found within {a}")
else:
    print("No matches")`, explain: 'Check equality first — otherwise equal phrases would also match the <code>in</code> test.' },
    { pool: 'exam', type: 'output', tag: 'slicing', q: 'What is printed?', code: R`s = "abcdefgh"
print(s[1:7:2], s[-2:], s[:-6])`, answer: 'bdf gh ab', explain: 'Step 2 from index 1 up to 7 → b, d, f. Last two → "gh". Everything except the last 6 → "ab".' },
  ],
});
})();
