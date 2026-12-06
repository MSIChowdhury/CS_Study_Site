(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 4, day: 1, minutes: 65,
  title: 'Lists & Tuples',
  short: 'Indexing, slicing, list methods, comprehensions, nested lists, tuples.',
  lectures: 'Lecture 3',
  intro: 'Lists hold every dataset in the labs: orders, records, scores. List comprehensions are required in PL2 and EL-01/02 ("use <b>one</b> list comprehension").',
  sections: [
    { title: 'What a list is', blocks: [
      'A <b>list</b> is an ordered collection in square brackets: <code>[12, 14, 13]</code>. It can hold any types, and it is <b>mutable</b> — you can change it after creating it.',
      { analogy: 'A shopping list: items in order, numbered from the top, and you can add, cross off or change items.' },
      { svg: R`<svg viewBox="0 0 640 140" role="img" aria-label="List of four prices with indexes 0 to 3 and negative indexes">
        <g font-size="14">${[12, 14, 13, 16].map((v, i) => `<rect class="${i === 1 ? 'hl' : 'box'}" x="${120 + i * 100}" y="45" width="92" height="50" rx="8"/><text x="${166 + i * 100}" y="76" text-anchor="middle" class="mono" font-size="18" font-weight="700">${v}</text><text x="${166 + i * 100}" y="35" text-anchor="middle" class="mono">${i}</text><text x="${166 + i * 100}" y="115" text-anchor="middle" class="mono mutedt">${i - 4}</text>`).join('')}
        <text x="60" y="76" text-anchor="middle" class="mono">prices</text>
        <text x="320" y="135" text-anchor="middle" class="mutedt">prices[1] → 14     prices[-1] → 16     prices[1:3] → [14, 13]</text></g></svg>`,
        caption: 'Lists use the same indexing and slicing as strings.' },
      { run: R`prices = [12, 14, 13, 16]
print(prices[0], prices[-1], prices[1:3], len(prices))
prices[0] = 11            # lists CAN be changed
print(prices)
print(14 in prices, sum(prices), max(prices), min(prices))
mixed = [1, "hello", 3.14, True]
empty = []
print(list("abc"), list(range(5)), [0] * 3)` },
      { table: [['Strings and lists both support', 'Example'],
        ['indexing', '<code>x[0]</code>, <code>x[-1]</code>'],
        ['slicing', '<code>x[1:3]</code>'],
        ['<code>+</code> join', '<code>[1, 2] + [3]</code> → <code>[1, 2, 3]</code>'],
        ['<code>*</code> repeat', '<code>[1, 2] * 2</code> → <code>[1, 2, 1, 2]</code>'],
        ['<code>in</code>, <code>len()</code>', '<code>3 in [1, 2, 3]</code>']] },
    ] },
    { title: 'List methods', blocks: [
      { table: [['Method', 'What it does', 'Example (nums = [3, 1, 2])'],
        ['<code>.append(x)</code>', 'add one item at the end', '<code>[3, 1, 2, 4]</code>'],
        ['<code>.extend(lst)</code>', 'add every item of another list', '<code>.extend([4, 5])</code> → <code>[3, 1, 2, 4, 5]</code>'],
        ['<code>.insert(i, x)</code>', 'insert at position i', '<code>.insert(1, 9)</code> → <code>[3, 9, 1, 2]</code>'],
        ['<code>.remove(x)</code>', 'remove the first x', '<code>.remove(1)</code> → <code>[3, 2]</code>'],
        ['<code>.pop()</code> / <code>.pop(i)</code>', 'remove and <b>return</b> last / item i', '<code>.pop()</code> returns 2'],
        ['<code>.sort()</code>', 'sort in place (<code>reverse=True</code> for high→low)', '<code>[1, 2, 3]</code>'],
        ['<code>sorted(lst)</code>', '<b>new</b> sorted list, original unchanged', ''],
        ['<code>.reverse()</code>', 'reverse in place', '<code>[2, 1, 3]</code>'],
        ['<code>.count(x)</code>', 'how many times x appears', ''],
        ['<code>.index(x)</code>', 'position of first x', '<code>.index(1)</code> → 1'],
        ['<code>.copy()</code>', 'a separate copy', '']] },
      { run: R`orders = ["Pepperoni", "Margherita"]
orders.append("Veggie")
orders.extend(["BBQ Chicken", "Pepperoni"])
orders.insert(0, "Hawaiian")
print(orders)
print(orders.count("Pepperoni"), orders.index("Veggie"))
last = orders.pop()
orders.remove("Hawaiian")
print(last, orders)
print(sorted(orders), orders)
orders.sort(reverse=True)
print(orders)` },
      { trap: '<code>numbers = numbers.append(4)</code> sets numbers to <code>None</code>! <code>append</code>, <code>extend</code>, <code>sort</code>, <code>reverse</code> change the list and return None. Just call them: <code>numbers.append(4)</code>.' },
      { tip: '<b>append vs extend:</b> <code>a.append([4, 5])</code> adds ONE item (a nested list) → <code>[1, 2, 3, [4, 5]]</code>. <code>a.extend([4, 5])</code> adds two items → <code>[1, 2, 3, 4, 5]</code>.' },
      { h: 'Copies and shared lists' },
      { run: R`original = [1, 2, 3]
alias = original          # same list, two names
alias[0] = 10
print(original)           # changed!
safe = original.copy()    # or original[:]
safe[0] = 99
print(original, safe)` },
    ] },
    { title: 'Looping over lists', blocks: [
      { run: R`scores = [82, 91, 76, 95, 68]
total = 0
for s in scores:
    total += s
print("Average:", total / len(scores))          # same as sum(scores) / len(scores)

for i, s in enumerate(scores):                  # position AND value
    print(i, s)

names = ["Ava", "Noah", "Mia"]
ages = [20, 22, 19]
for name, age in zip(names, ages):              # two lists side by side
    print(name, age)` },
      { h: 'Filtering into a new list with a loop' },
      { run: R`numbers = [10, -7, 4, -39, -6, 12, -2]
negatives = []
for n in numbers:
    if n < 0:
        negatives.append(n)
negatives.sort(reverse=True)          # highest to lowest
for n in negatives:
    print(n, end=" ")
print()` },
      { tip: '<code>max()</code>, <code>min()</code>, <code>sum()</code>, <code>len()</code> and <code>sorted()</code> work on any list of numbers. <code>lst.index(max(lst))</code> gives the position of the biggest value — handy to find the matching name in a parallel list.' },
    ] },
    { title: 'List comprehensions', blocks: [
      'A list comprehension builds a new list in one line: <code>[expression for item in iterable if condition]</code>.',
      { svg: R`<svg viewBox="0 0 640 150" role="img" aria-label="List comprehension: for each n in nums, if n is even, put n squared in the new list">
        <text x="320" y="30" text-anchor="middle" class="mono" font-size="16">[ <tspan class="acc" font-weight="700">n * n</tspan>  for <tspan font-weight="700">n</tspan> in nums  if <tspan font-weight="700">n % 2 == 0</tspan> ]</text>
        <text x="185" y="55" text-anchor="middle" font-size="12" class="mutedt">① what to keep</text><text x="330" y="55" text-anchor="middle" font-size="12" class="mutedt">② loop</text><text x="470" y="55" text-anchor="middle" font-size="12" class="mutedt">③ filter (optional)</text>
        <g font-size="14">${[1, 2, 3, 4].map((v, i) => `<rect class="${v % 2 === 0 ? 'hl' : 'box'}" x="${60 + i * 60}" y="80" width="50" height="40" rx="6"/><text x="${85 + i * 60}" y="105" text-anchor="middle" class="mono">${v}</text>`).join('')}
        <path class="accline" d="M310 100 H380"/><path class="acc" d="M380 100 l-8 -5 v10z"/>
        ${[4, 16].map((v, i) => `<rect class="good" x="${400 + i * 60}" y="80" width="50" height="40" rx="6"/><text x="${425 + i * 60}" y="105" text-anchor="middle" class="mono">${v}</text>`).join('')}
        <text x="150" y="140" text-anchor="middle" class="mutedt" font-size="12">nums</text><text x="455" y="140" text-anchor="middle" class="mutedt" font-size="12">new list</text></g></svg>`,
        caption: 'Read it as: "n squared, for each n in nums, if n is even".' },
      { run: R`nums = [1, 2, 3, 4]
squares = [n * n for n in nums]                  # transform
evens = [n for n in nums if n % 2 == 0]          # filter
both = [n * n for n in nums if n % 2 == 0]       # filter + transform
print(squares, evens, both)

orders = ["PK-1 | PICKUP | PAID", "PK-2 | DELIVERY | UNPAID", "PK-3 | DELIVERY | PAID"]
paid_delivery = [o for o in orders if "| DELIVERY |" in o and "| PAID" in o]
print(paid_delivery)
totals = [int(t) for t in ["32", "12", "36"]]   # convert strings to ints
print(totals, sum(totals))` },
      { trap: '<code>"PAID" in "UNPAID"</code> is True! When filtering text records, include the separators: <code>"| PAID |"</code> or <code>"| PAID"</code> at the end.' },
      { table: [['Loop version', 'Comprehension version'],
        ['<code>result = []</code><br><code>for x in data:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;if x > 0:</code><br><code>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;result.append(x * 2)</code>', '<code>result = [x * 2 for x in data if x > 0]</code>']] },
    ] },
    { title: 'Nested lists & tuples', blocks: [
      'A <b>nested list</b> (a list of lists) stores a table. <code>table[row][col]</code> picks one cell.',
      { run: R`materials = [
    ["Material", "Density", "Modulus"],
    ["Steel", 7850, 210],
    ["Aluminum", 2700, 69],
    ["Copper", 8960, 110],
]
print(materials[2][1])        # row 2, column 1 -> Aluminum's density
print(materials[3])           # whole row
for name, density, modulus in materials[1:]:   # skip the header row
    print(f"{name:<10}{density:>6}")` },
      { h: 'Tuples' },
      'A <b>tuple</b> is like a list but in round brackets and <b>immutable</b> — it cannot change. Labs store each record as a tuple: <code>("Ava", "Pepperoni", 2)</code>.',
      { run: R`order = ("Ava", "Pepperoni", 2)
print(order[0], len(order))
customer, pizza, qty = order        # unpacking: one variable per item
print(customer, "wants", qty, pizza)
queue = [("Ava", 2), ("Noah", 1)]
for name, n in queue:               # unpack inside the loop
    print(name, n)
point = (3, 4)
# point[0] = 5   -> TypeError: 'tuple' object does not support item assignment` },
      { table: [['', 'List', 'Tuple'],
        ['Brackets', '<code>[1, 2]</code>', '<code>(1, 2)</code>'],
        ['Can change?', 'Yes (mutable)', 'No (immutable)'],
        ['Typical use', 'a collection that grows', 'one fixed record / returning several values']] },
      { trap: 'Unpacking needs the right count: <code>a, b = (1, 2, 3)</code> → <code>ValueError: too many values to unpack</code>.' },
    ] },
    { title: 'random & ranges for lists', blocks: [
      { run: R`import random
random.seed(1)                         # same "random" numbers every run (for testing)
print(random.randint(1, 6))            # 1 to 6 INCLUDING 6
print(random.choice(["red", "green", "blue"]))
rolls = [random.randint(1, 6) for _ in range(5)]
print(rolls)
print(list(range(2, 11, 2)))` },
      { note: '<code>random.randint(a, b)</code> includes both ends, unlike <code>range(a, b)</code>, which stops before b.' },
    ] },
  ],
  cheat: [
    { code: R`lst = [3, 1, 2]   lst[0]  lst[-1]  lst[1:3]  len(lst)  x in lst
lst.append(4)  lst.extend([5, 6])  lst.insert(0, 9)  lst.remove(9)
x = lst.pop()  lst.sort()  lst.sort(reverse=True)  new = sorted(lst)
lst.count(2)  lst.index(2)  copy = lst.copy()
sum(lst)  max(lst)  min(lst)  sum(lst) / len(lst)
[x * 2 for x in data if x > 0]       # comprehension
[int(t) for t in texts]              # convert all
table[row][col]                      # nested list
name, qty = ("Ava", 2)               # tuple unpacking
for i, v in enumerate(lst):   for a, b in zip(l1, l2):
random.randint(1, 6)  # includes 6` },
    { list: ['append/sort return None — never assign their result.', '<code>b = a</code> shares; <code>b = a.copy()</code> copies.', 'Tuples are immutable records.'] },
  ],
  // Quiz questions live in tools/examstyle.py (generated into examstyle.js) and are added in exams.js.
  quiz: [],
});
})();
