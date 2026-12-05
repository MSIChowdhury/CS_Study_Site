(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 9, day: 2, minutes: 70,
  title: 'Files & Standard Libraries',
  short: 'Text, CSV and JSON files; datetime, itertools, functools; map/filter/reduce.',
  lectures: 'Lectures 8–9',
  intro: 'PL4 and EL-02 end with "save the results to a file, then read them back", and HW5 is all files (words in a range, course grade report). JSON appears in every recent lab.',
  sections: [
    { title: 'Opening files with with', blocks: [
      'Open a file with <code>open(filename, mode)</code> inside a <code>with</code> block. The file is <b>closed automatically</b> when the block ends.',
      { table: [['Mode', 'Meaning', 'If the file…'],
        ['<code>"r"</code>', 'read (default)', 'doesn\'t exist → FileNotFoundError'],
        ['<code>"w"</code>', 'write — <b>erases</b> old contents', 'doesn\'t exist → creates it'],
        ['<code>"a"</code>', 'append — adds to the end', 'doesn\'t exist → creates it']] },
      { analogy: '<code>"w"</code> is a fresh sheet of paper (anything written before is gone). <code>"a"</code> is adding lines to the bottom of a notebook. <code>"r"</code> is only reading the notebook.' },
      { run: R`with open("tickets.txt", "w", encoding="utf-8") as file:
    file.write("Ava|Pepperoni|2\n")          # write does NOT add a newline
    file.write("Noah|Margherita|1\n")

with open("tickets.txt", "a", encoding="utf-8") as file:
    file.write("Ethan|Margherita|4\n")

with open("tickets.txt", "r", encoding="utf-8") as file:
    print(file.read())` },
      { trap: '<code>file.write()</code> does not add <code>\\n</code>. Forget it and every record ends up on one line.' },
      { trap: 'Running a cell that uses <code>"a"</code> twice duplicates your records. Labs say: use <code>"w"</code> so re-running gives a fresh file.' },
    ] },
    { title: 'Reading files line by line', blocks: [
      { table: [['Way', 'Gives you'],
        ['<code>file.read()</code>', 'the whole file as one string'],
        ['<code>file.readlines()</code>', 'a list of lines (each still ends with <code>\\n</code>)'],
        ['<code>for line in file:</code>', 'one line at a time (best for big files)']] },
      'Each line still has its newline at the end. <code>.strip()</code> removes it; <code>.split("|")</code> separates the fields.',
      { svg: R`<svg viewBox="0 0 640 120" role="img" aria-label="Raw line with newline, strip removes it, split by bar gives a list of three fields">
        <g font-size="13" class="mono">
        <rect class="box" x="10" y="35" width="190" height="44" rx="8"/><text x="105" y="62" text-anchor="middle">"Ava|Pepperoni|2\n"</text>
        <rect class="box" x="235" y="35" width="175" height="44" rx="8"/><text x="322" y="62" text-anchor="middle">"Ava|Pepperoni|2"</text>
        <rect class="good" x="445" y="35" width="185" height="44" rx="8"/><text x="537" y="62" text-anchor="middle" font-size="12">['Ava','Pepperoni','2']</text>
        <path class="accline" d="M200 57 H230 M410 57 H440"/><path class="acc" d="M230 57 l-8 -5 v10z M440 57 l-8 -5 v10z"/>
        <text x="217" y="25" text-anchor="middle" font-size="12">.strip()</text><text x="425" y="25" text-anchor="middle" font-size="12">.split("|")</text>
        <text x="320" y="105" text-anchor="middle" font-family="var(--sans)" class="mutedt" font-size="12">then convert numbers: int(qty)</text></g></svg>`,
        caption: 'The read-a-record recipe.' },
      { run: R`with open("tickets.txt", "w", encoding="utf-8") as f:
    f.write("Ava|Pepperoni|2\nNoah|Margherita|1\nEthan|Margherita|4\n")

def customers_for_pizza(filename, pizza):
    names = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            customer, pizza_name, qty = line.strip().split("|")
            if pizza_name == pizza:
                names.append(customer)
    return sorted(names)

print(customers_for_pizza("tickets.txt", "Margherita"))
print(customers_for_pizza("tickets.txt", "Veggie"))` },
      { h: 'Handling a missing file' },
      { run: R`try:
    with open("no_such_file.txt", "r") as file:
        content = file.read()
except FileNotFoundError:
    print("Error: The file does not exist.")` },
    ] },
    { title: 'CSV and TSV files', blocks: [
      'A <b>CSV</b> file stores a table with commas between values; <b>TSV</b> uses tabs (<code>\\t</code>). You can split lines yourself, or use the <code>csv</code> module.',
      { run: R`import csv
with open("data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Age", "Department"])
    writer.writerow(["Alice", 30, "HR"])
    writer.writerow(["Bob", 25, "Engineering"])

with open("data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)            # every value is a string` },
      { h: 'A grade report from a TSV file' },
      { run: R`with open("StudentInfo.tsv", "w") as f:
    f.write("Barrett\tEdan\t70\t45\t59\nBradshaw\tReagan\t96\t97\t88\nStern\tBrenda\t90\t86\t45\n")

def letter(avg):
    if avg >= 90: return "A"
    elif avg >= 80: return "B"
    elif avg >= 70: return "C"
    elif avg >= 60: return "D"
    return "F"

rows = []
with open("StudentInfo.tsv") as f:
    for line in f:
        last, first, m1, m2, final = line.strip().split("\t")
        scores = [int(m1), int(m2), int(final)]
        rows.append((last, first, scores, letter(sum(scores) / 3)))

with open("report.txt", "w") as out:
    for last, first, s, grade in rows:
        out.write(f"{last}\t{first}\t{s[0]}\t{s[1]}\t{s[2]}\t{grade}\n")
    n = len(rows)
    out.write(f"\nAverages: midterm1 {sum(r[2][0] for r in rows) / n:.2f}, ")
    out.write(f"midterm2 {sum(r[2][1] for r in rows) / n:.2f}, final {sum(r[2][2] for r in rows) / n:.2f}\n")
print(open("report.txt").read())` },
    ] },
    { title: 'JSON files', blocks: [
      '<b>JSON</b> saves Python dictionaries and lists in a readable text file. <code>json.dump(data, file)</code> writes; <code>json.load(file)</code> reads it back as Python objects.',
      { run: R`import json
summary = {"confirmed": 4, "rejected": 1, "tickets_sold": 6, "revenue": 860}
with open("summary.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=2)

with open("summary.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded, loaded["revenue"] + 100)
print(open("summary.json").read())` },
      { h: 'Updating a JSON file' },
      'There is no "append" for JSON: read it, change the dictionary, then write the whole thing back with <code>"w"</code>.',
      { run: R`import json
with open("profile.json", "w") as f:
    json.dump({"name": "Alice", "age": 30}, f)
with open("profile.json") as f:
    data = json.load(f)
data["skills"] = ["Python", "Data Analysis"]
with open("profile.json", "w") as f:
    json.dump(data, f, indent=4)
print(json.load(open("profile.json")))` },
      { note: 'JSON keys are always strings, and tuples come back as lists.' },
    ] },
    { title: 'pathlib basics', blocks: [
      '<code>pathlib.Path</code> treats file paths as objects — handy for checking files and building paths with <code>/</code>.',
      { run: R`from pathlib import Path
folder = Path("reports")
folder.mkdir(exist_ok=True)               # no error if it already exists
file = folder / "week1.txt"               # join paths with /
file.write_text("Hello, World!")
print(file.exists(), file.name, file.stem, file.suffix, file.parent)
print(file.read_text())
print([p.name for p in folder.glob("*.txt")])` },
      { tip: '<code>glob("*.txt")</code> finds matching files in one folder; <code>rglob</code> also searches sub-folders.' },
    ] },
    { title: 'datetime, time & calendar', blocks: [
      { run: R`from datetime import datetime, timedelta
d = datetime(2026, 12, 7, 11, 0)                 # fixed date so output is predictable
print(d.strftime("%Y-%m-%d %H:%M"))               # format a date as text
print(d.strftime("%A, %B %d, %Y"))
later = d + timedelta(days=30)
print(later.strftime("%m/%d/%Y"), (later - d).days)
parsed = datetime.strptime("08-05-2023", "%m-%d-%Y")   # text -> datetime
print(parsed.year, parsed.month, parsed.weekday())     # weekday: Monday = 0

import calendar, time
print(calendar.isleap(2024))
start = time.perf_counter()
total = sum(range(100000))
print(f"took {time.perf_counter() - start:.4f} s")` },
      { table: [['Code', 'Means', 'Example'],
        ['<code>%Y</code> / <code>%m</code> / <code>%d</code>', 'year / month / day', '2026 / 12 / 07'],
        ['<code>%H:%M:%S</code>', '24-hour time', '14:30:45'],
        ['<code>%I:%M %p</code>', '12-hour time', '02:30 PM'],
        ['<code>%A</code> / <code>%B</code>', 'weekday / month name', 'Monday / December'],
        ['<code>%b</code>', 'short month', 'Dec']] },
      { tip: '<b>strftime</b> = datetime → string (<b>f</b>ormat). <b>strptime</b> = string → datetime (<b>p</b>arse).' },
    ] },
    { title: 'itertools, functools & map/filter/reduce', blocks: [
      { run: R`import itertools, functools
print(list(itertools.chain([1, 2], ["a", "b"])))          # join iterables
print(list(itertools.product(["S", "M"], ["red", "blue"])))
print(list(itertools.combinations(["A", "B", "C"], 2)))

@functools.lru_cache(maxsize=None)      # remember earlier answers
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)
print(fib(50))` },
      { table: [['Function', 'Does', 'Example'],
        ['<code>map(f, items)</code>', 'apply f to every item', '<code>list(map(int, ["1", "2"]))</code> → [1, 2]'],
        ['<code>filter(f, items)</code>', 'keep items where f is True', '<code>list(filter(lambda x: x > 0, nums))</code>'],
        ['<code>reduce(f, items)</code>', 'combine items into one value', '<code>reduce(lambda a, b: a + b, nums)</code>']] },
      { run: R`from functools import reduce
nums = [3, 7, 2, 8]
print(list(map(lambda x: x * 10, nums)))
print(list(filter(lambda x: x % 2 == 0, nums)))
print(reduce(lambda a, b: a if a > b else b, nums))     # max via reduce
prices = list(map(float, "4.5 2.25 10".split()))
print(sum(prices))` },
      { trap: '<code>map</code> and <code>filter</code> return lazy objects. Wrap them in <code>list(...)</code> to see or reuse the values. A list comprehension usually does the same job more readably.' },
    ] },
  ],
  cheat: [
    { code: R`with open("f.txt", "w", encoding="utf-8") as f:   # "r" read  "w" overwrite  "a" append
    f.write(f"{name}|{qty}\n")                      # add \n yourself
with open("f.txt") as f:
    for line in f:
        a, b = line.strip().split("|")
f.read()  f.readlines()
import csv: csv.writer(f).writerow([...])   for row in csv.reader(f):
import json: json.dump(data, f, indent=2)   data = json.load(f)
except FileNotFoundError:
from pathlib import Path: p = Path("dir") / "a.txt"; p.exists(); p.read_text()
datetime.strptime("08-05-2023", "%m-%d-%Y")  d.strftime("%Y-%m-%d")  d + timedelta(days=7)
list(map(int, texts))  list(filter(lambda x: x > 0, nums))  reduce(f, nums)` },
    { list: ['"w" erases, "a" adds — re-running with "a" duplicates.', 'strip() then split().', 'Convert numbers read from files with int()/float().'] },
  ],
  quiz: [
    { type: 'mcq', tag: 'file modes', q: 'A file already contains 3 lines. You open it with <code>"w"</code> and write 1 line. How many lines does it have now?', options: ['4', '3', '1', '0'], answer: 2, explain: 'Write mode erases the old contents first.' },
    { type: 'mcq', tag: 'file modes', q: 'Which mode adds to the end of an existing file?', options: ['<code>"r"</code>', '<code>"w"</code>', '<code>"a"</code>', '<code>"x"</code>'], answer: 2, explain: '"a" = append.' },
    { type: 'output', tag: 'writing files', q: 'What is printed?', code: R`with open("t.txt", "w") as f:
    f.write("A")
    f.write("B\n")
    f.write("C\n")
with open("t.txt") as f:
    print(len(f.readlines()))`, answer: '2', explain: 'write adds no newline, so "A" and "B" share the first line: "AB\\n", "C\\n" → 2 lines.' },
    { type: 'output', tag: 'reading files', q: 'What is printed?', code: R`with open("s.txt", "w") as f:
    f.write("Ava|88\nNoah|72\n")
total = 0
with open("s.txt") as f:
    for line in f:
        name, score = line.strip().split("|")
        total += int(score)
print(total)`, answer: '160', explain: 'Each line is stripped, split on "|", and the score converted to int before adding.' },
    { type: 'mcq', tag: 'reading files', q: 'Why use <code>line.strip()</code> before <code>split("|")</code> when reading lines?', options: ['To make it lowercase', 'To remove the newline at the end of the line', 'To remove the bars', 'It is required by open()'], answer: 1, explain: 'Without strip, the last field would be "2\\n" instead of "2".' },
    { type: 'mcq', tag: 'with', q: 'What is the main benefit of <code>with open(...) as f:</code>?', options: ['It makes reading faster', 'The file is closed automatically', 'It creates a backup', 'It prevents FileNotFoundError'], answer: 1, explain: 'The context manager closes the file when the block ends, even if an error happens.' },
    { type: 'output', tag: 'json', q: 'What is printed?', code: R`import json
data = {"orders": [3, 4], "open": True}
with open("d.json", "w") as f:
    json.dump(data, f)
with open("d.json") as f:
    back = json.load(f)
print(back["orders"][1], back["open"], type(back).__name__)`, answer: '4 True dict', explain: 'JSON round-trips dictionaries and lists back into Python objects.' },
    { type: 'output', tag: 'datetime', q: 'What is printed?', code: R`from datetime import datetime, timedelta
d = datetime(2026, 12, 1)
print((d + timedelta(days=6)).strftime("%m/%d/%Y"))`, answer: '12/07/2026', explain: 'Add 6 days to Dec 1 → Dec 7, then format month/day/year.' },
    { type: 'mcq', tag: 'datetime', q: 'Which function turns the text <code>"08-05-2023"</code> into a datetime?', options: ['<code>datetime.strftime</code>', '<code>datetime.strptime</code>', '<code>datetime.now</code>', '<code>datetime.parse</code>'], answer: 1, explain: 'strPtime = Parse text. strFtime = Format a date as text.' },
    { type: 'output', tag: 'map/filter/reduce', q: 'What is printed?', code: R`from functools import reduce
nums = [1, 2, 3, 4]
print(list(map(lambda x: x * x, nums)), list(filter(lambda x: x > 2, nums)), reduce(lambda a, b: a * b, nums))`, answer: '[1, 4, 9, 16] [3, 4] 24', explain: 'map squares, filter keeps > 2, reduce multiplies everything: 1×2×3×4.' },
    { type: 'fill', tag: 'json', q: 'Fill in the blank to read the dictionary back from the file.', code: R`import json
with open("cfg.json", "w") as f:
    json.dump({"speed": 120}, f)
with open("cfg.json") as f:
    cfg = json.____(f)
print(cfg["speed"])`, answers: ['load'], check: '120', explain: '<code>json.load</code> reads from a file; <code>json.loads</code> would read from a string.' },
    { type: 'output', tag: 'itertools', q: 'What is printed?', code: R`import itertools
print(len(list(itertools.product([1, 2, 3], ["a", "b"]))))`, answer: '6', explain: 'Every pairing of 3 numbers with 2 letters: 3 × 2 = 6.' },
    { type: 'code', tag: 'files', q: 'Complete <code>save_tickets(orders, filename)</code>: write one line per order as <code>Customer|Pizza|Quantity</code> and <b>return</b> the number of lines. Then complete <code>customers_for_pizza(filename, pizza)</code> to return the sorted names who ordered that pizza.', starter: R`approved = [("Ava", "Pepperoni", 2), ("Noah", "Margherita", 1),
            ("Ethan", "Margherita", 4), ("Sofia", "Veggie", 1)]

def save_tickets(orders, filename):
    pass

def customers_for_pizza(filename, pizza):
    pass

print(save_tickets(approved, "tickets.txt"))
print(customers_for_pizza("tickets.txt", "Margherita"))
print(customers_for_pizza("tickets.txt", "BBQ Chicken"))`, tests: [{ expected: "4\n['Ethan', 'Noah']\n[]" }, { append: R`print(open("tickets.txt").read().splitlines()[0])`, expected: "4\n['Ethan', 'Noah']\n[]\nAva|Pepperoni|2", label: 'file format' }],
      solution: R`approved = [("Ava", "Pepperoni", 2), ("Noah", "Margherita", 1),
            ("Ethan", "Margherita", 4), ("Sofia", "Veggie", 1)]

def save_tickets(orders, filename):
    count = 0
    with open(filename, "w", encoding="utf-8") as file:
        for customer, pizza, quantity in orders:
            file.write(f"{customer}|{pizza}|{quantity}\n")
            count += 1
    return count

def customers_for_pizza(filename, pizza):
    names = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            customer, pizza_name, quantity = line.strip().split("|")
            if pizza_name == pizza:
                names.append(customer)
    return sorted(names)

print(save_tickets(approved, "tickets.txt"))
print(customers_for_pizza("tickets.txt", "Margherita"))
print(customers_for_pizza("tickets.txt", "BBQ Chicken"))`, explain: 'Write with "w" and \\n; read with strip + split; return sorted names.' },
    { type: 'code', tag: 'json', q: 'Calculate <code>tickets_sold</code> and <code>revenue</code> from the bookings (price × tickets), build the <code>summary</code> dictionary with keys <code>confirmed</code>, <code>tickets_sold</code>, <code>revenue</code>, save it to <code>summary.json</code> with <code>json.dump</code>, read it back with <code>json.load</code> and print it.', starter: R`import json
prices = {"BX101": 120, "BX202": 175, "BX303": 95}
bookings = [("Ava", "BX101", 2), ("Noah", "BX202", 1), ("Liam", "BX303", 1), ("Zoe", "BX202", 2)]
`, tests: [{ expected: "{'confirmed': 4, 'tickets_sold': 6, 'revenue': 860}" }],
      solution: R`import json
prices = {"BX101": 120, "BX202": 175, "BX303": 95}
bookings = [("Ava", "BX101", 2), ("Noah", "BX202", 1), ("Liam", "BX303", 1), ("Zoe", "BX202", 2)]
tickets_sold = 0
revenue = 0
for name, code, tickets in bookings:
    tickets_sold += tickets
    revenue += prices[code] * tickets
summary = {"confirmed": len(bookings), "tickets_sold": tickets_sold, "revenue": revenue}
with open("summary.json", "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=2)
with open("summary.json", "r", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded)`, explain: 'Count bookings and tickets separately — one booking can hold several tickets. 240 + 175 + 95 + 350 = 860.' },
    // ---- exam pool ----
    { pool: 'exam', type: 'output', tag: 'append mode', q: 'What is printed?', code: R`for run in range(2):
    with open("log.txt", "a") as f:
        f.write("entry\n")
with open("log.txt", "w") as f:
    f.write("fresh\n")
with open("log.txt", "a") as f:
    f.write("more\n")
print(open("log.txt").read().split())`, answer: "['fresh', 'more']", explain: 'The "w" open erased the two entries; then "more" was appended.' },
    { pool: 'exam', type: 'mcq', tag: 'reading files', q: 'What does <code>file.readlines()</code> return?', options: ['One string with the whole file', 'A list of lines, each ending in a newline (except maybe the last)', 'A list of words', 'The number of lines'], answer: 1, explain: 'readlines gives a list of line strings, newlines included.' },
    { pool: 'exam', type: 'code', tag: 'files', q: 'The file <code>words.txt</code> is created for you. Read it with <code>readlines()</code> and, for each word, print <code>word - in range</code> if it is alphabetically between <code>low</code> and <code>high</code> (inclusive), otherwise <code>word - not in range</code>.', starter: R`with open("words.txt", "w") as f:
    f.write("aspiration\nclassified\nfederation\nmillennium\nphilosophy\nzoologists\n")
low = "ammoniated"
high = "millennium"
`, tests: [{ expected: 'aspiration - in range\nclassified - in range\nfederation - in range\nmillennium - in range\nphilosophy - not in range\nzoologists - not in range' }],
      solution: R`with open("words.txt", "w") as f:
    f.write("aspiration\nclassified\nfederation\nmillennium\nphilosophy\nzoologists\n")
low = "ammoniated"
high = "millennium"
with open("words.txt") as file:
    words = file.readlines()
for word in words:
    word = word.strip()
    if low <= word <= high:
        print(f"{word} - in range")
    else:
        print(f"{word} - not in range")`, explain: 'Strings compare alphabetically, so a chained comparison works. Strip the newline first, or "millennium\\n" would compare wrongly.' },
    { pool: 'exam', type: 'output', tag: 'datetime', q: 'What is printed?', code: R`from datetime import datetime
d = datetime.strptime("2024-08-19 14:30", "%Y-%m-%d %H:%M")
print(d.strftime("%d/%m/%Y"), d.strftime("%I:%M %p"))`, answer: '19/08/2024 02:30 PM', explain: 'Parse the text, then reformat as day/month/year and 12-hour time.' },
  ],
});
})();
