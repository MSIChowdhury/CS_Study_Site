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
  // Quiz questions live in tools/examstyle.py (generated into examstyle.js) and are added in exams.js.
  quiz: [],
});
})();
