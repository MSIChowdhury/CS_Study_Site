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
  quiz: [
    { type: 'output', tag: 'if/elif', q: 'What is printed?', code: R`x = 75
if x >= 70:
    print("C")
elif x >= 60:
    print("D")
if x >= 50:
    print("Pass")`, answer: 'C\nPass', explain: 'The first chain prints "C" and skips the elif. The separate <code>if</code> below is checked too, so "Pass" also prints.' },
    { type: 'output', tag: 'range', q: 'What is printed?', code: R`print(list(range(3, 12, 4)))`, answer: '[3, 7, 11]', explain: 'Start 3, add 4 each time, stop before 12.' },
    { type: 'mcq', tag: 'range', q: 'How many times does <code>for i in range(2, 10):</code> run its body?', options: ['7', '8', '9', '10'], answer: 1, explain: '2, 3, …, 9 → 8 values (10 − 2).' },
    { type: 'output', tag: 'accumulator', q: 'What is printed?', code: R`total = 0
for n in [4, 7, 10, 3]:
    if n > 5:
        total += n
print(total)`, answer: '17', explain: 'Only 7 and 10 are greater than 5: 7 + 10 = 17.' },
    { type: 'output', tag: 'while', q: 'What is printed?', code: R`n = 10
steps = 0
while n > 1:
    n = n // 2
    steps += 1
print(n, steps)`, answer: '1 3', explain: '10 → 5 → 2 → 1 takes 3 steps, then <code>n > 1</code> is False.' },
    { type: 'output', tag: 'break/continue', q: 'What is printed?', code: R`for n in range(1, 10):
    if n % 3 == 0:
        continue
    if n == 7:
        break
    print(n, end=" ")`, answer: '1 2 4 5', explain: '3 and 6 are skipped by <code>continue</code>; the loop stops at 7 before printing it.' },
    { type: 'mcq', tag: 'break/continue', q: 'In a <code>while</code> loop, <code>index += 1</code> is the last line, and a <code>continue</code> appears earlier. What can happen?', options: ['Nothing — it works fine', 'The loop may never end', 'Python raises a SyntaxError', 'The loop runs one time only'], answer: 1, explain: '<code>continue</code> jumps back to the condition, skipping <code>index += 1</code>, so the same item repeats forever.' },
    { type: 'output', tag: 'ternary', q: 'What is printed?', code: R`total = 80
discount = 10 if total > 100 else 0
print(total - discount, "big" if total >= 80 else "small")`, answer: '80 big', explain: '80 is not > 100, so discount is 0. 80 ≥ 80 is True, so "big".' },
    { type: 'output', tag: 'match', q: 'What is printed?', code: R`command = "STOP"
match command:
    case "start":
        print("Starting")
    case "stop":
        print("Stopping")
    case _:
        print("Unknown")`, answer: 'Unknown', explain: 'Matching is case-sensitive: "STOP" is not "stop", so the wildcard <code>_</code> runs.' },
    { type: 'fill', tag: 'while', q: 'Fill in the blank so the loop counts down 3, 2, 1 and then stops.', code: R`count = 3
while count > 0:
    print(count)
    ____`, answers: ['count -= 1', 'count = count - 1'], check: '3\n2\n1', explain: 'Something must change the condition variable, or the loop never ends.' },
    { type: 'output', tag: 'nested loops', q: 'What is printed?', code: R`count = 0
for i in range(3):
    for j in range(2):
        count += 1
print(count)`, answer: '6', explain: 'The inner loop runs 2 times for each of the 3 outer passes: 3 × 2 = 6.' },
    { type: 'mcq', tag: 'if/elif', q: 'Which order of tests gives correct letter grades (A ≥ 90, B ≥ 80, C ≥ 70)?', options: ['<code>≥ 70</code>, then <code>≥ 80</code>, then <code>≥ 90</code>', '<code>≥ 90</code>, then <code>≥ 80</code>, then <code>≥ 70</code>', 'Any order works with elif', 'Use separate <code>if</code>s in any order'], answer: 1, explain: 'An if/elif chain stops at the first True test, so test the strictest condition first.' },
    { type: 'code', tag: 'accumulator', q: 'Read three integers on separate lines: <code>low</code>, <code>high</code>, <code>x</code>. Print every multiple of <code>x</code> strictly between low and high, each followed by a comma, after the text <code>Multiples of x: </code>. Example below.', starter: R`low = int(input())
high = int(input())
x = int(input())
`, tests: [{ stdin: '1\n10\n2\n', expected: 'Multiples of 2: 2,4,6,8,' }, { stdin: '5\n30\n7\n', expected: 'Multiples of 7: 7,14,21,28,' }, { stdin: '0\n5\n3\n', expected: 'Multiples of 3: 3,' }],
      solution: R`low = int(input())
high = int(input())
x = int(input())
print(f"Multiples of {x}: ", end="")
for n in range(low + 1, high):
    if n % x == 0:
        print(n, end=",")
print()`, explain: '"Between, exclusive" means <code>range(low + 1, high)</code>. <code>n % x == 0</code> tests for a multiple. <code>end=","</code> keeps everything on one line.' },
    { type: 'code', tag: 'while', q: 'Read whole numbers, one per line, until the user enters <code>-1</code>. Print how many numbers were entered (not counting -1) and their average with 2 decimals. Assume at least one number comes before -1.', starter: R`# read the first number, then loop until -1
`, tests: [{ stdin: '10\n20\n30\n-1\n', expected: 'Count: 3\nAverage: 20.00' }, { stdin: '7\n-1\n', expected: 'Count: 1\nAverage: 7.00' }, { stdin: '1\n2\n-1\n', expected: 'Count: 2\nAverage: 1.50' }],
      solution: R`count = 0
total = 0
number = int(input())
while number != -1:
    total += number
    count += 1
    number = int(input())
print(f"Count: {count}")
print(f"Average: {total / count:.2f}")`, explain: 'Read once before the loop, then again at the end of each pass. The sentinel (-1) is never added.' },
    // ---- exam pool ----
    { pool: 'exam', type: 'output', tag: 'break/continue', q: 'What is printed?', code: R`queue = ["A", "", "B", "STOP", "C"]
served = []
for name in queue:
    if name == "":
        continue
    if name == "STOP":
        break
    served.append(name)
print(served, len(queue))`, answer: "['A', 'B'] 5", explain: 'The empty name is skipped, the loop ends at "STOP", so C is never served. The original list still has 5 items.' },
    { pool: 'exam', type: 'mcq', tag: 'loops', q: 'You must keep asking for a password until the user types the correct one. Which loop fits best?', options: ['<code>for i in range(10):</code>', '<code>while password != "secret":</code>', '<code>for char in password:</code>', '<code>if password == "secret":</code>'], answer: 1, explain: 'You don\'t know how many attempts it will take, so use a <code>while</code> loop with the stop condition.' },
    { pool: 'exam', type: 'code', tag: 'if/elif', q: 'Read a test score (int) and whether the student did extracurriculars (<code>yes</code>/<code>no</code>) on two lines. Print the admission status: <code>Accepted with Scholarship</code> if score ≥ 90; else if score ≥ 75: <code>Accepted</code> with extracurriculars, otherwise <code>Waitlisted</code>; below 75: <code>Rejected</code>.', starter: R`score = int(input())
extra = input()
`, tests: [{ stdin: '92\nno\n', expected: 'Accepted with Scholarship' }, { stdin: '85\nyes\n', expected: 'Accepted' }, { stdin: '75\nno\n', expected: 'Waitlisted' }, { stdin: '60\nyes\n', expected: 'Rejected' }],
      solution: R`score = int(input())
extra = input()
if score >= 90:
    print("Accepted with Scholarship")
elif score >= 75:
    if extra == "yes":
        print("Accepted")
    else:
        print("Waitlisted")
else:
    print("Rejected")`, explain: 'A nested if inside the middle branch handles the extracurriculars rule. Note 75 counts (≥).' },
    { pool: 'exam', type: 'output', tag: 'while', q: 'What is printed?', code: R`balance = 100
year = 0
while balance < 150:
    balance = balance * 1.2
    year += 1
print(year, round(balance))`, answer: '3 173', explain: '100 → 120 → 144 → 172.8. After year 3 the balance is ≥ 150; 172.8 rounds to 173.' },
  ],
});
})();
