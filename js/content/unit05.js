(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 5, day: 1, minutes: 60,
  title: 'Dictionaries & Sets',
  short: 'Key-value lookups, counting, nested data, unique values and set maths.',
  lectures: 'Lecture 4',
  intro: 'Menus, stock levels, prices and inventories are all dictionaries in the labs. Sets answer "who is in both groups / only one group" questions. Both appear in EL-02.',
  sections: [
    { title: 'Sets: unique values', blocks: [
      'A <b>set</b> is an unordered collection with <b>no duplicates</b>. Use curly brackets <code>{1, 2, 3}</code> or <code>set(a_list)</code>.',
      { analogy: 'A party guest list: writing someone down twice still means one guest. And there is no "first" or "second" guest — order doesn\'t matter.' },
      { run: R`names = ["Ava", "Liam", "Ava", "Grace"]
unique = set(names)
print(unique, len(names), len(unique))   # order may vary
seen = set()                    # EMPTY set - {} would make a dictionary!
seen.add("Maya")
seen.add("Maya")
print(seen, len(seen))
print("Maya" in seen)
seen.discard("Zoe")             # no error if missing (remove() would error)
seen.update(["Noah", "Mia"])
print(sorted(seen))` },
      { trap: '<code>{}</code> creates an empty <b>dictionary</b>, not a set. Use <code>set()</code>. Sets have no positions, so <code>my_set[0]</code> is a TypeError.' },
      { tip: 'Converting to a set loses <b>how many times</b> something appeared. To count visits, use the original list: <code>names.count("Ava")</code>.' },
    ] },
    { title: 'Set operations', blocks: [
      { svg: R`<svg viewBox="0 0 640 200" role="img" aria-label="Venn diagram of loyalty and weekend sets showing intersection, differences and union">
        <circle cx="250" cy="100" r="85" class="hl" fill-opacity=".6"/><circle cx="390" cy="100" r="85" class="good" fill-opacity=".6"/>
        <text x="200" y="30" text-anchor="middle" font-weight="700">loyalty</text><text x="440" y="30" text-anchor="middle" font-weight="700">weekend</text>
        <text x="205" y="95" text-anchor="middle" font-size="13">Sofia</text><text x="205" y="115" text-anchor="middle" font-size="13">Daniel</text>
        <text x="320" y="85" text-anchor="middle" font-size="13">Ava</text><text x="320" y="103" text-anchor="middle" font-size="13">Liam</text><text x="320" y="121" text-anchor="middle" font-size="13">Grace</text>
        <text x="435" y="85" text-anchor="middle" font-size="13">Noah</text><text x="435" y="103" text-anchor="middle" font-size="13">Mia</text><text x="435" y="121" text-anchor="middle" font-size="13">Zoe</text>
        <text x="205" y="200" text-anchor="middle" font-size="12" class="mono">loyalty - weekend</text><text x="320" y="200" text-anchor="middle" font-size="12" class="mono">&amp;</text><text x="440" y="200" text-anchor="middle" font-size="12" class="mono">weekend - loyalty</text>
        <text x="600" y="95" text-anchor="end" font-size="12" class="mono">|  = everyone</text><text x="600" y="115" text-anchor="end" font-size="12" class="mono">^  = only one side</text></svg>`,
        caption: '& = in both · | = in either · - = in the first but not the second · ^ = in exactly one.' },
      { table: [['Operator', 'Name', 'Question it answers'],
        ['<code>a &amp; b</code>', 'intersection', 'Who is in <b>both</b>?'],
        ['<code>a | b</code>', 'union', 'Who is in <b>at least one</b>?'],
        ['<code>a - b</code>', 'difference', 'Who is in a but <b>not</b> b? (order matters!)'],
        ['<code>a ^ b</code>', 'symmetric difference', 'Who is in exactly one?'],
        ['<code>a &lt;= b</code>', 'subset', 'Is everything in a also in b?'],
        ['<code>a.isdisjoint(b)</code>', 'disjoint', 'Nothing in common?']] },
      { run: R`loyalty = {"Ava", "Liam", "Sofia", "Grace", "Daniel"}
weekend = {"Ava", "Noah", "Mia", "Liam", "Grace", "Zoe"}
print("Loyal visitors:", sorted(loyalty & weekend))
print("New customers:", sorted(weekend - loyalty))
print("Absent members:", sorted(loyalty - weekend))
print("Everyone:", len(loyalty | weekend))
print("Only one group:", sorted(loyalty ^ weekend))` },
      { tip: 'Sets print in an unpredictable order. Wrap them in <code>sorted()</code> when the expected output needs a fixed order.' },
    ] },
    { title: 'Dictionaries: key → value', blocks: [
      'A <b>dictionary</b> maps unique <b>keys</b> to <b>values</b>: <code>{"Pepperoni": 14, "Veggie": 13}</code>. You look things up by key, not by position.',
      { analogy: 'Your phone\'s contacts: you search by name (the key) and get the number (the value). Two contacts can\'t have exactly the same name.' },
      { svg: R`<svg viewBox="0 0 640 160" role="img" aria-label="Dictionary of pizza prices: each key points to a value">
        <g font-size="14">${[['"Margherita"', 12], ['"Pepperoni"', 14], ['"Veggie"', 13]].map(([k, v], i) => `<rect class="hl" x="120" y="${15 + i * 45}" width="170" height="36" rx="6"/><text x="205" y="${38 + i * 45}" text-anchor="middle" class="mono">${k}</text><path class="accline" d="M290 ${33 + i * 45} H375"/><path class="acc" d="M375 ${33 + i * 45} l-8 -5 v10z"/><rect class="box" x="380" y="${15 + i * 45}" width="90" height="36" rx="6"/><text x="425" y="${38 + i * 45}" text-anchor="middle" class="mono">${v}</text>`).join('')}
        <text x="205" y="155" text-anchor="middle" class="mutedt">keys (unique)</text><text x="425" y="155" text-anchor="middle" class="mutedt">values</text>
        <text x="560" y="78" text-anchor="middle" class="mono" font-size="13">menu["Veggie"]</text><text x="560" y="98" text-anchor="middle" class="mono" font-size="13">→ 13</text></g></svg>`,
        caption: 'Square brackets with a key fetch its value.' },
      { table: [['Task', 'Code'],
        ['Read a value', '<code>menu["Veggie"]</code> (KeyError if missing)'],
        ['Read safely', '<code>menu.get("Calzone")</code> → None, or <code>menu.get("Calzone", 0)</code>'],
        ['Add / replace', '<code>menu["Hawaiian"] = 15</code>'],
        ['Update a number', '<code>menu["Pepperoni"] += 1</code>'],
        ['Remove', '<code>del menu["Veggie"]</code> or <code>menu.pop("Veggie")</code>'],
        ['Is the key there?', '<code>"Calzone" in menu</code>'],
        ['Number of keys', '<code>len(menu)</code>'],
        ['Merge another dict', '<code>menu.update(other)</code>'],
        ['Copy before editing', '<code>working = menu.copy()</code>']] },
      { run: R`menu_prices = {"Margherita": 12, "Pepperoni": 14, "Veggie": 13}
menu = menu_prices.copy()          # never edit the setup data directly
menu["Pepperoni"] += 1
menu["Hawaiian"] = 15
print(len(menu), "Calzone" in menu, menu.get("Calzone", "not on menu"))
print(menu)
print(menu_prices)                 # unchanged` },
      { trap: '<code>menu["Calzone"]</code> on a missing key → <code>KeyError</code>. Check with <code>"Calzone" in menu</code> or use <code>.get()</code> first.' },
      { note: 'Other ways to build a dict: <code>dict(name="Ava", age=20)</code>, <code>dict(zip(keys, values))</code>, and comprehensions like <code>{x: x**2 for x in range(5)}</code>.' },
    ] },
    { title: 'Looping & counting with dictionaries', blocks: [
      { table: [['Loop', 'Gives you'],
        ['<code>for k in d:</code>', 'each key'],
        ['<code>for v in d.values():</code>', 'each value'],
        ['<code>for k, v in d.items():</code>', 'each key AND value (most useful)']] },
      { run: R`stock = {"laptop": 5, "tablet": 2, "camera": 1, "projector": 0}
total = 0
for item, qty in stock.items():
    if qty == 0:
        label = "Unavailable"
    elif qty <= 2:
        label = "Low stock"
    else:
        label = "Available"
    print(f"{item}: {qty} - {label}")
    total += qty
print("Total units:", total)` },
      { h: 'The counting pattern' },
      'To count how often each thing appears, use the thing as the key and add 1 each time.',
      { run: R`pizzas = ["Pepperoni", "Margherita", "Pepperoni", "Veggie", "Pepperoni"]
counts = {}
for p in pizzas:
    if p in counts:
        counts[p] += 1
    else:
        counts[p] = 1
print(counts)
# shorter version with get:
counts2 = {}
for p in pizzas:
    counts2[p] = counts2.get(p, 0) + 1
print(counts2 == counts)
most = max(counts, key=counts.get)        # key with the biggest value
print("Most popular:", most)` },
      { tip: 'Finding the max in a dict by hand: start <code>best_value = -1</code>, <code>best_key = ""</code>, then loop over <code>.items()</code> and update both when you find a bigger value.' },
    ] },
    { title: 'Nested data & choosing a structure', blocks: [
      'Values can be lists or other dictionaries. Use two sets of brackets to reach inside.',
      { run: R`inventory = {
    "Line A": {"screws": 150, "bolts": 80},
    "Line B": {"screws": 100, "bolts": 60},
}
print(inventory["Line A"]["bolts"])
inventory["Line B"]["washers"] = 40
minimums = {"screws": 120, "bolts": 75, "washers": 45}
for line, items in inventory.items():
    status = "Pass"
    for part, qty in items.items():
        if qty < minimums[part]:
            status = "Fail"
            break
    print(line, status)

strength = {"Site A": [32, 34, 33], "Site B": [30, 31, 29, 32]}
for site, values in strength.items():
    print(site, sum(values) / len(values))` },
      { table: [['Use a…', 'when you need…', 'Example'],
        ['list', 'order, duplicates allowed, positions', 'orders in the queue'],
        ['tuple', 'a fixed record that shouldn\'t change', '<code>("Ava", "Pepperoni", 2)</code>'],
        ['set', 'unique items, fast "is it in?" checks, group maths', 'customers who visited'],
        ['dict', 'look up a value by a name/ID', 'price of each pizza']] },
    ] },
  ],
  cheat: [
    { code: R`s = set()   s = set(lst)   s.add(x)  s.discard(x)  x in s  len(s)
a & b  (both)   a | b  (either)   a - b  (a not b)   a ^ b  (exactly one)
d = {"k": 1}   d["k"]   d.get("k", 0)   d["new"] = 2   d["k"] += 1
del d["k"]   "k" in d   len(d)   d.copy()   d.update(other)
for k, v in d.items():     for k in d:     for v in d.values():
counts[x] = counts.get(x, 0) + 1          # counting pattern
d["outer"]["inner"]                        # nested dict
max(d, key=d.get)                          # key with largest value` },
    { list: ['<code>{}</code> is an empty dict; empty set is <code>set()</code>.', 'Check <code>key in d</code> before <code>d[key]</code>.', 'Work on <code>.copy()</code> so setup data stays unchanged.', 'Sets remove duplicates and have no order.'] },
  ],
  // Quiz questions live in tools/examstyle.py (generated into examstyle.js) and are added in exams.js.
  quiz: [],
});
})();
