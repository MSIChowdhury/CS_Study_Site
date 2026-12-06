(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 3, day: 1, minutes: 70,
  title: 'Decisions & Loops',
  short: 'if/elif/else, match, for, while, range, break and continue.',
  lectures: 'Lecture 5',
  intro: 'Control flow is in every lab problem from PL3 onwards: classify items, count things, process a queue with <code>while</code>, skip bad requests with <code>continue</code>, stop with <code>break</code>. It is the most-tested skill.',
  sections: [
    { title: 'if / elif / else', blocks: [
      'An <code>if</code> runs a block only when its condition is True. <code>elif</code> ("else if") adds more checks. <code>else</code> catches everything left.',
      { svg: R`<svg viewBox="0 0 640 230" role="img" aria-label="Flowchart: check score >= 90, else >= 80, else >= 70, else F">
        <g font-size="13">
        <rect class="hl" x="20" y="20" width="130" height="44" rx="22"/><text x="85" y="47" text-anchor="middle" class="mono">score ≥ 90?</text>
        <rect class="hl" x="20" y="95" width="130" height="44" rx="22"/><text x="85" y="122" text-anchor="middle" class="mono">score ≥ 80?</text>
        <rect class="hl" x="20" y="170" width="130" height="44" rx="22"/><text x="85" y="197" text-anchor="middle" class="mono">score ≥ 70?</text>
        <rect class="good" x="260" y="20" width="110" height="44" rx="8"/><text x="315" y="47" text-anchor="middle">Grade A</text>
        <rect class="good" x="260" y="95" width="110" height="44" rx="8"/><text x="315" y="122" text-anchor="middle">Grade B</text>
        <rect class="good" x="260" y="170" width="110" height="44" rx="8"/><text x="315" y="197" text-anchor="middle">Grade C</text>
        <rect class="bad" x="440" y="170" width="110" height="44" rx="8"/><text x="495" y="197" text-anchor="middle">Grade F</text>
        <path class="accline" d="M150 42 H255 M150 117 H255 M150 192 H255"/><path class="line" d="M85 64 V92 M85 139 V167 M150 205 H 420 V192 H436"/>
        <text x="200" y="36" text-anchor="middle" class="mutedt">True</text><text x="200" y="111" text-anchor="middle" class="mutedt">True</text><text x="200" y="186" text-anchor="middle" class="mutedt">True</text>
        <text x="100" y="82" class="mutedt">False</text><text x="100" y="157" class="mutedt">False</text><text x="300" y="222" class="mutedt">False → else</text>
        <text x="600" y="60" text-anchor="end" font-size="12" class="mutedt">Python stops at the</text><text x="600" y="76" text-anchor="end" font-size="12" class="mutedt">FIRST True branch</text></g></svg>`,
        caption: 'Only one branch of an if/elif/else chain runs — the first one whose condition is True.' },
      { run: R`score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"
print("Grade:", grade)` },
      { trap: 'Order matters. If you test <code>score >= 70</code> first, a 95 would get a "C". Put the strictest test first.' },
      { h: 'Separate ifs vs one chain' },
      'Several separate <code>if</code> statements are <b>all</b> checked — more than one can run. An <code>if/elif</code> chain runs <b>at most one</b>.',
      { run: R`temperature = 30
if temperature > 25:
    print("warm")
if temperature > 20:
    print("nice day")        # also runs!
print("---")
if temperature > 25:
    print("warm")
elif temperature > 20:
    print("nice day")        # skipped` },
      { h: 'Nested decisions' },
      { run: R`performance = "Good"
years = 5
if performance == "Excellent":
    bonus = 1000 if years > 3 else 500
elif performance == "Good":
    if years > 3:
        bonus = 600
    else:
        bonus = 300
else:
    bonus = 100
print(f"Bonus: ${D}{bonus}")` },
      { tip: 'Each block starts with a colon <code>:</code> and its lines are indented 4 spaces. <code>else</code> has no condition.' },
    ] },
    { title: 'Ternary operator & match', blocks: [
      'The <b>ternary</b> (one-line if) chooses between two values: <code>value_if_true if condition else value_if_false</code>.',
      { run: R`total = 120
discount = 0.1 * total if total > 100 else 0
result = "Pass" if 72 >= 50 else "Fail"
print(discount, result)` },
      { h: 'match / case (Python 3.10+)' },
      'Compares one value against several patterns, like a switch. <code>case _:</code> is the default. <code>|</code> means "or".',
      { run: R`status = 404
match status:
    case 200:
        print("OK")
    case 404:
        print("Not Found")
    case 500 | 503:
        print("Server Error")
    case _:
        print("Unknown")` },
      { note: 'Anything <code>match</code> does can be written with <code>if/elif/else</code>. Use whichever you find clearer.' },
    ] },
    { title: 'for loops & range()', blocks: [
      'A <code>for</code> loop repeats its block <b>once for each item</b> in a sequence: a range of numbers, a string, a list, a dictionary.',
      { analogy: 'A teacher calling the register: for each student in the list, say their name. When the list ends, the loop ends.' },
      { svg: R`<svg viewBox="0 0 640 140" role="img" aria-label="range(2, 10, 3) produces 2, 5, 8 and stops before 10">
        <g font-size="13">${Array.from({ length: 11 }, (_, i) => `<rect class="${[2, 5, 8].includes(i) ? 'hl' : 'box'}" x="${30 + i * 54}" y="45" width="46" height="40" rx="6"/><text x="${53 + i * 54}" y="70" text-anchor="middle" class="mono">${i}</text>`).join('')}
        <text x="320" y="25" text-anchor="middle" class="mono" font-size="15">range(2, 10, 3)  →  2, 5, 8</text>
        <text x="575" y="110" text-anchor="middle" class="mutedt">10 is NOT included</text>
        <path class="accline" d="M76 95 q27 18 54 0" transform="translate(77 0)"/><path class="accline" d="M76 95 q27 18 54 0" transform="translate(239 0)"/></g></svg>`,
        caption: 'range(start, stop, step): starts at start, adds step, stops before stop.' },
      { table: [['Code', 'Numbers'],
        ['<code>range(5)</code>', '0, 1, 2, 3, 4'],
        ['<code>range(2, 6)</code>', '2, 3, 4, 5'],
        ['<code>range(1, 11, 2)</code>', '1, 3, 5, 7, 9'],
        ['<code>range(5, 0, -1)</code>', '5, 4, 3, 2, 1']] },
      { run: R`for i in range(1, 4):
    print("Round", i)
for letter in "abc":
    print(letter.upper(), end=" ")
print()
for name in ["Ava", "Noah"]:
    print("Hi", name)` },
      { h: 'The accumulator pattern' },
      'Start a total (or counter) <b>before</b> the loop, update it <b>inside</b>, print it <b>after</b>.',
      { run: R`prices = [12, 14, 13, 16]
total = 0
count_big = 0
for p in prices:
    total += p
    if p >= 14:
        count_big += 1
print("Total:", total, "Big:", count_big, "Average:", total / len(prices))` },
      { run: R`low, high, x = 1, 10, 2
print(f"Multiples of {x}: ", end="")
for n in range(low + 1, high):        # between low and high, exclusive
    if n % x == 0:
        print(n, end=",")
print()` },
      { h: 'Tracking the biggest (or smallest)' },
      { run: R`menu = {"Margherita": 12, "Pepperoni": 15, "Veggie": 13, "BBQ Chicken": 16}
highest_price = -1
highest_pizza = ""
for pizza, price in menu.items():
    if price > highest_price:
        highest_price = price
        highest_pizza = pizza
print(highest_pizza, highest_price)` },
      { trap: 'Putting <code>total = 0</code> <b>inside</b> the loop resets it every time. Put the final <code>print</code> <b>outside</b> (not indented) or it prints on every pass.' },
    ] },
    { title: 'while loops', blocks: [
      'A <code>while</code> loop repeats <b>as long as its condition stays True</b>. Use it when you don\'t know in advance how many times to repeat.',
      { svg: R`<svg viewBox="0 0 640 170" role="img" aria-label="While loop: check condition, run body, update, back to condition; when False, exit">
        <rect class="hl" x="30" y="60" width="170" height="50" rx="25"/><text x="115" y="90" text-anchor="middle" class="mono" font-size="14">count &gt; 0 ?</text>
        <rect class="box" x="270" y="20" width="160" height="44" rx="8"/><text x="350" y="47" text-anchor="middle" class="mono" font-size="13">print(count)</text>
        <rect class="box" x="270" y="105" width="160" height="44" rx="8"/><text x="350" y="132" text-anchor="middle" class="mono" font-size="13">count -= 1</text>
        <rect class="good" x="500" y="60" width="120" height="50" rx="8"/><text x="560" y="90" text-anchor="middle">after loop</text>
        <path class="accline" d="M200 80 C 235 60 240 42 265 42 M350 64 V100 M270 127 C 220 127 200 110 160 112"/>
        <path class="line" d="M200 92 C 300 92 400 92 495 88"/>
        <text x="225" y="40" font-size="12" class="mutedt">True</text><text x="440" y="84" font-size="12" class="mutedt">False</text>
        <text x="350" y="162" text-anchor="middle" font-size="12" class="mutedt">the update moves you toward False — without it, the loop never ends</text></svg>`,
        caption: 'Every while loop needs something inside that eventually makes the condition False.' },
      { run: R`count = 5
while count > 0:
    print(count)
    count -= 1
print("Lift off!")` },
      { h: 'Reading until a stop value (sentinel)' },
      { run: R`total = 0
number = int(input())
while number != 0:
    total += number
    number = int(input())
print("Total sum:", total)`, stdin: '2\n5\n1\n3\n0\n' },
      { h: 'Processing a queue with an index' },
      'Labs use this pattern a lot. Read the item at <code>index</code>, then <b>increase the index immediately</b>.',
      { run: R`requests = [("Maya", 2), ("Noah", 1), ("Liam", 4)]
index = 0
while index < len(requests):
    name, qty = requests[index]
    index += 1                      # increase straight away
    print(f"Processing {name}: {qty}")
print("Processed", index, "requests")` },
      { trap: 'An endless loop: forgetting to update the variable in the condition (e.g. no <code>index += 1</code>). If a cell never finishes, that is usually why.' },
    ] },
    { title: 'break & continue', blocks: [
      { table: [['Statement', 'What it does', 'Use it to…'],
        ['<code>break</code>', 'ends the whole loop immediately', 'stop at a "CLOSE"/"STOP" marker, or after finding what you were searching for'],
        ['<code>continue</code>', 'skips the rest of <b>this</b> round and goes to the next item', 'skip invalid or duplicate requests']] },
      { analogy: 'Checking tickets at a gate: a fake ticket → <code>continue</code> (turn that person away, check the next). The event is full → <code>break</code> (close the gate completely).' },
      { run: R`visitors = ["Maya", "Noah", "Ethan", "Sofia", "Noah", "STOP", "Zoe"]
allowed = {"Maya", "Noah", "Sofia", "Zoe"}
checked_in = set()
for name in visitors:
    if name == "STOP":
        print("Desk closed.")
        break
    if name not in allowed:
        print("Not eligible:", name)
        continue
    if name in checked_in:
        print("Already checked in:", name)
        continue
    checked_in.add(name)
    print("Welcome:", name)
print(checked_in)` },
      { h: 'The full lab pattern: while + continue + break' },
      { run: R`stock = {"laptop": 3, "tablet": 1}
queue = [("Ava", "laptop", 2), ("Ben", "camera", 1), ("Cy", "tablet", 0),
         ("Di", "tablet", 2), ("CLOSE", "", 0), ("Ed", "laptop", 1)]
remaining = stock.copy()
approved = 0
index = 0
while index < len(queue):
    name, item, qty = queue[index]
    index += 1                                  # BEFORE any continue
    if name == "CLOSE":
        break
    if item not in remaining:
        print("Rejected", name, "- unknown item")
        continue
    if qty <= 0:
        print("Rejected", name, "- invalid quantity")
        continue
    if qty > remaining[item]:
        print("Rejected", name, "- out of stock")
        continue
    remaining[item] -= qty
    approved += 1
    print("Approved", name, item, qty)
print(approved, remaining, stock)` },
      { exam: 'If <code>index += 1</code> is at the bottom of the loop, every <code>continue</code> jumps over it and the loop never ends. Increase the index right after reading the item.' },
    ] },
    { title: 'Tracing loops by hand', blocks: [
      'Many exam questions ask "what is printed?". Make a small table of the variables and update it line by line.',
      { code: R`total = 0
for i in range(1, 5):
    if i % 2 == 0:
        continue
    total += i * 10
print(total)` },
      { table: [['i', 'i % 2 == 0?', 'action', 'total'],
        ['1', 'False', 'total += 10', '10'],
        ['2', 'True', 'continue (skip)', '10'],
        ['3', 'False', 'total += 30', '40'],
        ['4', 'True', 'continue (skip)', '40']] },
      'Printed: <code>40</code>.',
      { h: 'Nested loops' },
      'The inner loop runs completely for each step of the outer loop.',
      { run: R`for row in range(1, 4):
    line = ""
    for col in range(1, 4):
        line += f"{row * col:4}"
    print(line)` },
    ] },
  ],
  cheat: [
    { code: R`if x > 10:            # strictest test first
    ...
elif x > 5:
    ...
else:
    ...
y = "big" if x > 10 else "small"
match code:
    case 1 | 2: ...
    case _: ...
for i in range(start, stop, step):   # stop NOT included
for k, v in d.items():
total = 0  ->  loop: total += x  ->  print after loop
while index < len(queue):
    item = queue[index]
    index += 1          # before any continue!
    if bad: continue    # skip this one
    if done: break      # stop the loop` },
    { list: ['One if/elif chain runs at most one branch; separate ifs can run several.', 'Every while loop must move toward False.', '<code>break</code> = leave loop · <code>continue</code> = next item.'] },
  ],
  // Quiz questions live in tools/examstyle.py (generated into examstyle.js) and are added in exams.js.
  quiz: [],
});
})();
