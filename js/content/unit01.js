(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 1, day: 1, minutes: 55,
  title: 'Python Basics',
  short: 'Variables, data types, arithmetic, Booleans and f-strings.',
  lectures: 'Lecture 1',
  intro: 'Every exam question uses these basics. Getting <code>//</code>, <code>%</code>, data types and f-string formatting automatic will save you minutes on every problem.',
  sections: [
    { title: 'How Python runs your code', blocks: [
      'Python is a <b>high-level, interpreted</b> language. You write readable instructions in a <code>.py</code> file, and Python runs them <b>top to bottom, one line at a time</b>.',
      { analogy: 'Think of a live interpreter at a conference. You say a sentence, they translate it right away. A <b>compiler</b> is like translating a whole book first and only then letting people read it.' },
      { svg: R`<svg viewBox="0 0 640 130" role="img" aria-label="Source code is compiled to bytecode, run by the Python Virtual Machine, then by the CPU">
        <rect class="hl" x="10" y="35" width="130" height="60" rx="10"/><text x="75" y="62" text-anchor="middle" font-weight="700">Your code</text><text x="75" y="82" text-anchor="middle" class="mono" font-size="12">main.py</text>
        <rect class="box" x="175" y="35" width="130" height="60" rx="10"/><text x="240" y="62" text-anchor="middle" font-weight="700">Bytecode</text><text x="240" y="82" text-anchor="middle" font-size="12" class="mutedt">.pyc (automatic)</text>
        <rect class="box" x="340" y="35" width="130" height="60" rx="10"/><text x="405" y="62" text-anchor="middle" font-weight="700">Python VM</text><text x="405" y="82" text-anchor="middle" font-size="12" class="mutedt">runs line by line</text>
        <rect class="good" x="505" y="35" width="125" height="60" rx="10"/><text x="567" y="62" text-anchor="middle" font-weight="700">CPU</text><text x="567" y="82" text-anchor="middle" font-size="12" class="mutedt">machine code</text>
        <path class="accline" d="M140 65 H170 M305 65 H335 M470 65 H500"/><path class="acc" d="M170 65 l-8 -5 v10z M335 65 l-8 -5 v10z M500 65 l-8 -5 v10z"/>
        <text x="320" y="20" text-anchor="middle" font-size="13" class="mutedt">Interpreted: errors appear when Python reaches that line</text></svg>`,
        caption: 'What happens when you press Run.' },
      { table: [['Compiled (C, C++)', 'Interpreted (Python)', 'Hybrid (Java, C#)'],
        ['Whole program translated first', 'Translated & run line by line', 'Compiled to bytecode, run by a VM'],
        ['Fast to run', 'Slower, but easy to debug', 'In between']] },
      { h: 'The rules of Python syntax' },
      { list: [
        '<b>Indentation matters.</b> Lines inside an <code>if</code>, loop or function are indented (4 spaces). Python uses indentation instead of <code>{ }</code>.',
        '<b>Case-sensitive:</b> <code>total</code>, <code>Total</code> and <code>TOTAL</code> are three different names.',
        '<b>Comments</b> start with <code>#</code> and are ignored. Triple quotes <code>"""..."""</code> make multi-line strings / docstrings.',
        '<b>Brackets and quotes must balance:</b> every <code>(</code> needs a <code>)</code>, every <code>"</code> needs a closing <code>"</code>.',
      ] },
      { run: R`# This is a comment - Python ignores it
print("Hello, engineers!")
print("Line 2 runs after line 1")
if True:
    print("I am indented, so I belong to the if")
print("I am back outside")` },
      { exam: 'Python is <b>interpreted</b> and <b>dynamically typed</b> (you never write the type of a variable). These two facts come up as quick MCQs.' },
    ] },
    { title: 'Variables & data types', blocks: [
      'A <b>variable</b> is a name that points to a value. You create one with <code>=</code> (assignment). Python works out the type for you.',
      { analogy: 'A variable is a <b>name tag</b> stuck on a box. <code>age = 25</code> puts the tag "age" on a box holding 25. Reassigning moves the tag to a new box.' },
      { svg: R`<svg viewBox="0 0 640 150" role="img" aria-label="Name tags pointing to boxes of different types">
        <g font-size="13">
        <rect class="hl" x="20" y="20" width="90" height="30" rx="6"/><text x="65" y="40" text-anchor="middle" class="mono">age</text>
        <rect class="box" x="20" y="80" width="90" height="50" rx="8"/><text x="65" y="105" text-anchor="middle" class="mono" font-size="16">25</text><text x="65" y="123" text-anchor="middle" class="mutedt">int</text>
        <rect class="hl" x="140" y="20" width="90" height="30" rx="6"/><text x="185" y="40" text-anchor="middle" class="mono">height</text>
        <rect class="box" x="140" y="80" width="90" height="50" rx="8"/><text x="185" y="105" text-anchor="middle" class="mono" font-size="16">5.9</text><text x="185" y="123" text-anchor="middle" class="mutedt">float</text>
        <rect class="hl" x="260" y="20" width="110" height="30" rx="6"/><text x="315" y="40" text-anchor="middle" class="mono">name</text>
        <rect class="box" x="260" y="80" width="110" height="50" rx="8"/><text x="315" y="105" text-anchor="middle" class="mono" font-size="16">"Alice"</text><text x="315" y="123" text-anchor="middle" class="mutedt">str</text>
        <rect class="hl" x="400" y="20" width="100" height="30" rx="6"/><text x="450" y="40" text-anchor="middle" class="mono">is_open</text>
        <rect class="box" x="400" y="80" width="100" height="50" rx="8"/><text x="450" y="105" text-anchor="middle" class="mono" font-size="16">True</text><text x="450" y="123" text-anchor="middle" class="mutedt">bool</text>
        <rect class="hl" x="530" y="20" width="90" height="30" rx="6"/><text x="575" y="40" text-anchor="middle" class="mono">result</text>
        <rect class="box" x="530" y="80" width="90" height="50" rx="8"/><text x="575" y="105" text-anchor="middle" class="mono" font-size="16">None</text><text x="575" y="123" text-anchor="middle" class="mutedt">NoneType</text>
        <path class="accline" d="M65 50 V78 M185 50 V78 M315 50 V78 M450 50 V78 M575 50 V78"/></g></svg>`,
        caption: 'Five core types. Strings need quotes, Booleans are exactly True / False (capital letter).' },
      { table: [['Type', 'What it holds', 'Example'],
        ['<code>int</code>', 'whole numbers', '<code>2026</code>, <code>-7</code>'],
        ['<code>float</code>', 'numbers with a decimal point', '<code>475.0</code>, <code>9.81</code>'],
        ['<code>str</code>', 'text, in quotes', '<code>"Pizza King"</code>'],
        ['<code>bool</code>', 'True or False', '<code>True</code>'],
        ['<code>None</code>', '"no value yet"', '<code>None</code>']] },
      { run: R`store_name = "Pizza King"
year_opened = 2019
oven_temp = 475.0
store_open = False
print(type(store_name), type(year_opened), type(oven_temp), type(store_open))
store_open = True          # reassign: the tag now points to True
print(store_open)` },
      { h: 'Naming rules' },
      { list: ['Letters, digits and <code>_</code> only. No spaces, no <code>-</code>.', 'Cannot start with a digit: <code>2nd_value</code> ✘, <code>second_value</code> ✔.', 'Use clear <code>snake_case</code> names: <code>total_cost</code>, not <code>tc</code>.'] },
      { trap: 'Using a variable before giving it a value gives <code>NameError: name \'x\' is not defined</code>. A typo in a name (<code>totl</code>) causes the same error.' },
    ] },
    { title: 'Arithmetic: / vs // vs %', blocks: [
      { table: [['Operator', 'Meaning', 'Example', 'Result'],
        ['<code>+ - *</code>', 'add, subtract, multiply', '<code>6 * 3</code>', '<code>18</code>'],
        ['<code>/</code>', 'true division — <b>always a float</b>', '<code>10 / 2</code>', '<code>5.0</code>'],
        ['<code>//</code>', 'floor division (whole part, rounds down)', '<code>17 // 5</code>', '<code>3</code>'],
        ['<code>%</code>', 'modulus (remainder)', '<code>17 % 5</code>', '<code>2</code>'],
        ['<code>**</code>', 'power', '<code>2 ** 3</code>', '<code>8</code>']] },
      { analogy: 'You have <b>46 cookies</b> and boxes that hold <b>8</b>. <code>46 // 8 = 5</code> full boxes. <code>46 % 8 = 6</code> cookies left over. Since 6 are left, you need <b>one more box</b>: 6 boxes in total.' },
      { svg: R`<svg viewBox="0 0 640 120" role="img" aria-label="46 items packed into boxes of 8: 5 full boxes and 6 left over">
        <g>${Array.from({ length: 5 }, (_, i) => `<rect class="good" x="${10 + i * 95}" y="25" width="85" height="50" rx="8"/><text x="${52 + i * 95}" y="56" text-anchor="middle" font-weight="700">8</text>`).join('')}
        <rect class="bad" x="${10 + 5 * 95}" y="25" width="85" height="50" rx="8" stroke-dasharray="5 4"/><text x="${52 + 5 * 95}" y="56" text-anchor="middle" font-weight="700">6</text>
        <text x="235" y="100" text-anchor="middle" font-size="14">46 // 8 = 5 full boxes</text><text x="527" y="100" text-anchor="middle" font-size="14">46 % 8 = 6 left over</text>
        <text x="320" y="16" text-anchor="middle" font-size="13" class="mutedt">boxes to order = 5 + (1 because remainder &gt; 0) = 6</text></g></svg>`,
        caption: 'The "how many boxes / crates / pizzas to order" pattern appears in labs and exams.' },
      { run: R`total_slices = 46 * 3       # 46 guests, 3 slices each
SLICES_PER_PIZZA = 8
full_pizzas = total_slices // SLICES_PER_PIZZA
extra_slices = total_slices % SLICES_PER_PIZZA
pizzas_to_order = full_pizzas + (1 if extra_slices > 0 else 0)
print(total_slices, full_pizzas, extra_slices, pizzas_to_order)` },
      { h: 'Order of operations' },
      'Same as maths: <code>**</code> first, then <code>* / // %</code>, then <code>+ -</code>. Use brackets when in doubt: <code>(a + b) / 2</code>.',
      { h: 'Augmented assignment' },
      'Short ways to update a variable: <code>x += 3</code> means <code>x = x + 3</code>. Also <code>-=</code>, <code>*=</code>, <code>/=</code>, <code>//=</code>, <code>%=</code>.',
      { run: R`finished = 320
shipped = 45
finished += 85      # produced 85 more
finished -= 5       # 5 failed inspection
shipped += 30
print(finished, shipped)
import math
print(math.sqrt(16), math.ceil(2.1), math.floor(2.9), round(3.14159, 2))` },
      { trap: '<code>/</code> gives a float even when it divides evenly: <code>10 / 2</code> is <code>5.0</code>, not <code>5</code>. Use <code>//</code> when you need a whole number.' },
      { tip: '<code>math.ceil(x)</code> rounds <b>up</b> — another way to get "cans of paint needed" or "boxes to order".' },
    ] },
    { title: 'Converting between types', blocks: [
      'Use <code>int()</code>, <code>float()</code>, <code>str()</code> and <code>bool()</code> to convert. This matters most with <code>input()</code>, which always gives you text.',
      { table: [['Code', 'Result', 'Note'],
        ['<code>int("42")</code>', '<code>42</code>', 'text → whole number'],
        ['<code>int(5.9)</code>', '<code>5</code>', 'chops off the decimals (does not round)'],
        ['<code>float("2.5")</code>', '<code>2.5</code>', ''],
        ['<code>float(3)</code>', '<code>3.0</code>', ''],
        ['<code>str(25)</code>', '<code>"25"</code>', 'number → text'],
        ['<code>int("abc")</code>', '<code>ValueError</code>', 'not a number']] },
      { run: R`age = 25
message = "Your age is " + str(age)   # must convert before joining with +
print(message)
print(int(5.9), round(5.9), float(3), 7 + 2.0)` },
      { trap: '<code>"Your age is " + 25</code> → <code>TypeError: can only concatenate str (not "int") to str</code>. Convert with <code>str()</code>, or better, use an f-string.' },
      { note: 'Mixing <code>int</code> and <code>float</code> in maths is fine — Python converts automatically: <code>7 + 2.0</code> is <code>9.0</code>.' },
    ] },
    { title: 'Comparisons & Boolean logic', blocks: [
      'Comparisons give <code>True</code> or <code>False</code>: <code>==</code> equal, <code>!=</code> not equal, <code>&lt; &gt; &lt;= &gt;=</code>.',
      { trap: '<code>=</code> <b>assigns</b>, <code>==</code> <b>compares</b>. <code>if x = 5:</code> is a SyntaxError.' },
      { table: [['Operator', 'True when…', 'Example'],
        ['<code>and</code>', '<b>both</b> sides are True', 'oven hot <b>and</b> staff present'],
        ['<code>or</code>', '<b>at least one</b> side is True', 'lightning <b>or</b> emergency button'],
        ['<code>not</code>', 'flips True/False', '<b>not</b> fire_alarm']] },
      { analogy: 'A ride lets you on only if you are tall enough <b>and</b> have a ticket (<code>and</code>). The pool closes if there is lightning <b>or</b> too many swimmers (<code>or</code>).' },
      { run: R`oven_temp = 475.0
staff_count = 4
fire_alarm = False
can_open = oven_temp >= 450 and staff_count >= 3 and not fire_alarm
print("Can open:", can_open)

temperature = 22.5
temperature_safe = 18.0 <= temperature <= 26.0    # chained comparison (inclusive range)
print("Safe:", temperature_safe)

swimmers = 92
pause_pool = False or False or swimmers > 80
print("Pause:", pause_pool)` },
      { tip: '"Inclusive" means the boundary counts: use <code>&gt;=</code> and <code>&lt;=</code>. "Between 18 and 26 inclusive" → <code>18 &lt;= t &lt;= 26</code>.' },
      { note: '<b>Short-circuit:</b> <code>and</code> stops at the first False, <code>or</code> stops at the first True. So <code>x != 0 and 10 / x &gt; 1</code> never divides by zero.' },
    ] },
    { title: 'f-strings: printing exactly right', blocks: [
      'Autograded questions compare your output <b>character by character</b>. f-strings make that easy: put <code>f</code> before the quote and variables inside <code>{ }</code>.',
      { table: [['Format', 'Means', 'Example → output'],
        ['<code>{x}</code>', 'insert value', '<code>f"Hi {name}"</code> → <code>Hi Ava</code>'],
        ['<code>{x:.2f}</code>', '2 decimal places', '<code>f"${7.5:.2f}"</code> → <code>$7.50</code>'],
        ['<code>{x:.1f}</code>', '1 decimal place', '<code>475.0</code>'],
        ['<code>{x:,}</code>', 'thousands commas', '<code>20,523</code>'],
        ['<code>{x:,.2f}</code>', 'both', '<code>1,234.50</code>'],
        ['<code>{x:&lt;10}</code>', 'left-align in 10 spaces', 'table columns'],
        ['<code>{x:&gt;10}</code>', 'right-align in 10 spaces', ''],
        ['<code>{x:^10}</code>', 'centre in 10 spaces', ''],
        ['<code>{x=}</code>', 'show name and value', '<code>x=5</code> (debugging)']] },
      { run: R`item = "Apples"
qty = 4
price = 2.5
total = qty * price
print(f"{qty} x {item} @ ${D}{price:.2f} each = ${D}{total:.2f}")
print(f"Tax: ${D}{20523:,}")
print(f"{'Product':<10}{'Qty':>5}")
print(f"{item:<10}{qty:>5}")
print("=" * 15)` },
      { trap: 'To print a dollar sign before a value write <code>f"${total:.2f}"</code> — the <code>$</code> is just text, the <code>{ }</code> part is the value.' },
      { tip: '<code>print(a, b)</code> puts <b>one space</b> between items. <code>print(a, end="")</code> stops the newline. <code>print("=" * 20)</code> prints 20 = signs.' },
    ] },
    { title: 'Mutable vs immutable & reading errors', blocks: [
      '<b>Immutable</b> values cannot change in place: <code>int</code>, <code>float</code>, <code>str</code>, <code>tuple</code>, <code>bool</code>. "Changing" them makes a new value.',
      '<b>Mutable</b> values can change in place: <code>list</code>, <code>dict</code>, <code>set</code>. This is why labs say <code>menu = menu_prices.copy()</code> before editing.',
      { run: R`a = [1, 2, 3]
b = a            # b is the SAME list, just another name tag
b.append(4)
print(a)         # a changed too!
c = a.copy()     # a separate copy
c.append(99)
print(a, c)` },
      { h: 'Errors you must recognise' },
      { table: [['Error', 'Typical cause'],
        ['<code>SyntaxError</code>', 'missing <code>:</code>, unbalanced brackets or quotes, <code>=</code> instead of <code>==</code>'],
        ['<code>IndentationError</code>', 'block not indented after <code>if</code>/<code>for</code>/<code>def</code>'],
        ['<code>NameError</code>', 'variable not defined / typo'],
        ['<code>TypeError</code>', 'wrong type: <code>"5" + 3</code>'],
        ['<code>ValueError</code>', 'right type, bad value: <code>int("abc")</code>'],
        ['<code>ZeroDivisionError</code>', 'dividing by 0']] },
      { run: R`print("Before the error")
total = "5" + 3
print("Never printed")`, error: true },
      { tip: 'Read the <b>last line</b> of the error message first — it names the error and the reason.' },
    ] },
  ],
  cheat: [
    { code: R`x = 10; y = 3.0; name = "Ava"; ok = True; nothing = None
type(x)            # <class 'int'>
7 / 2   # 3.5     7 // 2  # 3     7 % 2  # 1     2 ** 3  # 8
boxes = full + (1 if leftover > 0 else 0)
x += 1  x -= 1  x *= 2
int("42")  float("2.5")  str(25)  int(5.9) -> 5   round(2.567, 2) -> 2.57
safe = 18 <= t <= 26 and not alarm
print(f"${D}{price:.2f}  {n:,}  {word:<10}|{num:>5}")` },
    { list: ['<code>/</code> always float; <code>//</code> whole part; <code>%</code> remainder.', '<code>=</code> assigns, <code>==</code> compares.', 'and = all True · or = any True · not = flip.', 'Mutable: list, dict, set. Immutable: int, float, str, tuple.'] },
  ],
  quiz: [
    { type: 'mcq', tag: 'arithmetic', q: 'What is the type of the result of <code>7 / 2</code>?', options: ['<code>int</code>', '<code>float</code>', '<code>str</code>', 'It causes an error'], answer: 1, explain: '<code>/</code> always produces a float: <code>3.5</code>.' },
    { type: 'output', tag: 'arithmetic', q: 'What is printed?', code: R`print(17 // 5, 17 % 5)`, answer: '3 2', explain: '17 contains 5 three whole times (<code>//</code> → 3) with 2 left over (<code>%</code> → 2). <code>print</code> separates items with a space.' },
    { type: 'output', tag: 'arithmetic', q: 'What is printed?', code: R`print(10 - 2 * 3 + 4 // 3)`, answer: '5', explain: 'Multiplication and floor division first: <code>2*3 = 6</code>, <code>4//3 = 1</code>. Then <code>10 - 6 + 1 = 5</code>.' },
    { type: 'mcq', tag: 'variables', q: 'Which is a valid variable name?', options: ['<code>2nd_total</code>', '<code>total-cost</code>', '<code>total_cost_2</code>', '<code>total cost</code>'], answer: 2, explain: 'Names use letters, digits and underscores, and cannot start with a digit or contain spaces or hyphens.' },
    { type: 'output', tag: 'augmented assignment', q: 'What is printed?', code: R`x = 5
x += 3
x *= 2
x -= 4
print(x)`, answer: '12', explain: '5 → 8 → 16 → 12.' },
    { type: 'mcq', tag: 'type conversion', q: 'What happens when you run <code>print("Total: " + 25)</code>?', options: ['Prints <code>Total: 25</code>', 'TypeError', 'ValueError', 'Prints <code>Total: </code>'], answer: 1, explain: 'You cannot join a str and an int with <code>+</code>. Use <code>str(25)</code> or an f-string.' },
    { type: 'output', tag: 'f-strings', q: 'What is printed?', code: R`price = 7.5
qty = 3
print(f"${D}{price * qty:.2f}")`, answer: `${D}22.50`, explain: '<code>7.5 * 3 = 22.5</code>, shown with two decimals and a literal $ in front.' },
    { type: 'output', tag: 'f-strings', q: 'What is printed?', code: R`income = 1234567.891
print(f"{income:,.2f}")`, answer: '1,234,567.89', explain: '<code>,</code> adds thousands separators, <code>.2f</code> rounds to two decimals.' },
    { type: 'mcq', tag: 'Boolean logic', q: 'With <code>temp = 30</code>, what is <code>temp >= 18 and temp <= 26</code>?', options: ['True', 'False', 'Error', '30'], answer: 1, explain: '30 ≥ 18 is True but 30 ≤ 26 is False. <code>and</code> needs both, so the result is False.' },
    { type: 'fill', tag: 'arithmetic', q: 'Complete the line so it orders one extra box when there are leftover tiles.', code: R`tiles = 986
per_box = 24
full = tiles // per_box
leftover = tiles % per_box
boxes = full + (1 if leftover ____ 0 else 0)
print(boxes)`, answers: ['>', '!='], check: '42', explain: 'An extra box is needed only when the remainder is greater than zero: <code>leftover > 0</code>.' },
    { type: 'mcq', tag: 'how Python runs', q: 'Python (without a JIT) is best described as…', options: ['a compiled, statically typed language', 'an interpreted, dynamically typed language', 'a compiled, dynamically typed language', 'an assembly language'], answer: 1, explain: 'Python is interpreted (run line by line by the Python VM) and dynamically typed (no type declarations).' },
    { type: 'output', tag: 'type conversion', q: 'What is printed?', code: R`print(int(7.9), float(3), round(7.25, 1))`, answer: '7 3.0 7.2', explain: '<code>int()</code> chops decimals (7). <code>float(3)</code> is 3.0. <code>round(7.25, 1)</code> gives 7.2 (floats like 7.25 are stored slightly below .25).' },
    { type: 'output', tag: 'Boolean logic', q: 'What is printed?', code: R`a = 10
b = 20
print(not (a > b) and b != 20 or a == 10)`, answer: 'True', explain: '<code>not (10 > 20)</code> → True; <code>True and (20 != 20 → False)</code> → False; <code>False or (a == 10 → True)</code> → True.' },
    { type: 'code', tag: 'arithmetic', q: 'Read a number of seconds (an int) and print it as hours, minutes and seconds in the form <code>H hours, M minutes, S seconds</code>. Use <code>input()</code> with no prompt message.', starter: R`total = int(input())
# your code here
`, tests: [
      { stdin: '3725\n', expected: '1 hours, 2 minutes, 5 seconds' },
      { stdin: '59\n', expected: '0 hours, 0 minutes, 59 seconds' },
      { stdin: '86399\n', expected: '23 hours, 59 minutes, 59 seconds' }],
      solution: R`total = int(input())
hours = total // 3600
minutes = (total % 3600) // 60
seconds = total % 60
print(f"{hours} hours, {minutes} minutes, {seconds} seconds")`,
      explain: 'Hours = <code>total // 3600</code>. What is left after removing hours is <code>total % 3600</code>; divide that by 60 for minutes. Seconds = <code>total % 60</code>.' },
    { type: 'code', tag: 'f-strings', q: 'Read a price (float) and a quantity (int) on separate lines. Print the subtotal, 8% tax and total, each with 2 decimals, exactly like the example.', starter: R`price = float(input())
qty = int(input())
`, tests: [
      { stdin: '2.50\n4\n', expected: `Subtotal: ${D}10.00\nTax: ${D}0.80\nTotal: ${D}10.80` },
      { stdin: '19.99\n3\n', expected: `Subtotal: ${D}59.97\nTax: ${D}4.80\nTotal: ${D}64.77` }],
      solution: R`price = float(input())
qty = int(input())
subtotal = price * qty
tax = subtotal * 0.08
total = subtotal + tax
print(f"Subtotal: ${D}{subtotal:.2f}")
print(f"Tax: ${D}{tax:.2f}")
print(f"Total: ${D}{total:.2f}")`,
      explain: 'Compute with full precision, then round only when printing with <code>:.2f</code>.' },
    // ---- held back for the mock exams ----
    { pool: 'exam', type: 'output', tag: 'arithmetic', q: 'What is printed?', code: R`a = 7
b = 2
print(a / b, a // b, a % b, a ** b)`, answer: '3.5 3 1 49', explain: 'True division 3.5, floor 3, remainder 1, power 49.' },
    { pool: 'exam', type: 'mcq', tag: 'Boolean logic', q: 'Which expression is True when <code>x = 15</code>?', options: ['<code>x > 20 or x < 10</code>', '<code>10 < x < 20</code>', '<code>not x == 15</code>', '<code>x % 2 == 0</code>'], answer: 1, explain: 'Chained comparison: 10 < 15 and 15 < 20 are both True.' },
    { pool: 'exam', type: 'code', tag: 'arithmetic', q: 'A field trip has <code>students</code> students and buses with <code>seats</code> seats each (both ints, on separate lines). Print the number of buses needed, then the number of empty seats, each on its own line like the example.', starter: R`students = int(input())
seats = int(input())
`, tests: [
      { stdin: '130\n48\n', expected: 'Buses needed: 3\nEmpty seats: 14' },
      { stdin: '96\n48\n', expected: 'Buses needed: 2\nEmpty seats: 0' },
      { stdin: '5\n48\n', expected: 'Buses needed: 1\nEmpty seats: 43' }],
      solution: R`students = int(input())
seats = int(input())
buses = students // seats
if students % seats > 0:
    buses += 1
empty = buses * seats - students
print(f"Buses needed: {buses}")
print(f"Empty seats: {empty}")`,
      explain: 'Full buses with <code>//</code>, add one if there is a remainder, then empty seats = total seats − students.' },
    { pool: 'exam', type: 'mcq', tag: 'mutability', q: 'Which of these types is <b>mutable</b>?', options: ['<code>str</code>', '<code>tuple</code>', '<code>list</code>', '<code>int</code>'], answer: 2, explain: 'Lists (and dicts and sets) can change in place. Strings, tuples and numbers cannot.' },
  ],
});
})();
