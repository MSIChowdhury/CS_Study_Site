(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 6, day: 2, minutes: 70,
  title: 'Regular Expressions',
  short: 'findall, search, sub, split, capturing groups and parsing records.',
  lectures: 'Lecture 2 (regex) + PL2 / EL labs',
  intro: 'Every evaluation lab so far had a regex section: split a log into lines, extract IDs / emails / phones, capture fields into tuples, hide private data with <code>re.sub</code>. Master the patterns on this page and those marks are yours.',
  sections: [
    { title: 'What regex is for', blocks: [
      'A <b>regular expression</b> (regex) is a pattern that describes text. Instead of searching for exact words, you describe the <i>shape</i>: "PK- followed by 4 digits", "something@something.something".',
      { analogy: 'A regex is a "wanted poster" for text: <i>3 digits, a dash, 3 digits, a dash, 4 digits</i>. Python scans the text and finds everything matching the description.' },
      { svg: R`<svg viewBox="0 0 640 170" role="img" aria-label="Four regex functions: findall returns a list, search returns first match, sub replaces, split cuts">
        <g font-size="13">
        <rect class="hl" x="10" y="10" width="300" height="70" rx="10"/><text x="25" y="35" class="mono" font-weight="700">re.findall(pattern, text)</text><text x="25" y="58">→ list of ALL matches</text>
        <rect class="hl" x="330" y="10" width="300" height="70" rx="10"/><text x="345" y="35" class="mono" font-weight="700">re.search(pattern, text)</text><text x="345" y="58">→ FIRST match object, or None</text>
        <rect class="hl" x="10" y="95" width="300" height="70" rx="10"/><text x="25" y="120" class="mono" font-weight="700">re.sub(pattern, new, text)</text><text x="25" y="143">→ new text with matches replaced</text>
        <rect class="hl" x="330" y="95" width="300" height="70" rx="10"/><text x="345" y="120" class="mono" font-weight="700">re.split(pattern, text)</text><text x="345" y="143">→ list of pieces between matches</text></g></svg>`,
        caption: 'The four functions you need. Always <code>import re</code> first.' },
      { run: R`import re
log = "PK-1101 Ava 512-555-0101 | PK-1102 Noah 737-555-0102"
print(re.findall(r"PK-\d{4}", log))
print(re.search(r"\d{3}-\d{3}-\d{4}", log).group())
print(re.sub(r"\d{3}-\d{3}-\d{4}", "[PHONE HIDDEN]", log))
print(re.split(r"\s*\|\s*", log))` },
      { tip: 'Always write patterns as <b>raw strings</b>: <code>r"\d+"</code>. The <code>r</code> stops Python from treating backslashes specially.' },
    ] },
    { title: 'Pattern building blocks', blocks: [
      { table: [['Symbol', 'Matches', 'Example → matches'],
        ['<code>\\d</code>', 'one digit 0–9', '<code>\\d\\d</code> → "42"'],
        ['<code>\\w</code>', 'letter, digit or _', '<code>\\w+</code> → "Ava_2"'],
        ['<code>\\s</code>', 'space, tab or newline', ''],
        ['<code>.</code>', 'any character except newline', '<code>a.c</code> → "abc", "a7c"'],
        ['<code>[abc]</code>', 'one of these characters', '<code>[aeiou]</code> → a vowel'],
        ['<code>[A-Z]</code>', 'a range', '<code>[A-Z]{2}</code> → "TX"'],
        ['<code>[^|]</code>', 'any character EXCEPT those listed', '<code>[^|]+</code> → one field between bars'],
        ['<code>+</code>', 'one or more of the previous', '<code>\\d+</code> → "7", "2026"'],
        ['<code>*</code>', 'zero or more', '<code>\\s*</code> → optional spaces'],
        ['<code>?</code>', 'zero or one (optional)', '<code>colou?r</code> → color, colour'],
        ['<code>{n}</code>, <code>{m,n}</code>', 'exactly n / between m and n', '<code>\\d{4}</code>, <code>\\d{2,4}</code>'],
        ['<code>A|B</code>', 'A or B (alternation)', '<code>PAID|UNPAID</code>'],
        ['<code>^</code>, <code>$</code>', 'start / end of the text', '<code>^PK</code>'],
        ['<code>\\b</code>', 'word boundary', '<code>\\bPAID\\b</code> → not inside UNPAID'],
        ['<code>( )</code>', 'capture this part', '<code>Total: \\$(\\d+)</code> → "32"']] },
      { h: 'Escaping special characters' },
      'Characters like <code>. $ | ( ) + * ?</code> have special meanings. To match them literally, put a backslash in front: <code>\\$</code>, <code>\\.</code>, <code>\\|</code>.',
      { run: R`import re
text = "Total: $32 | email: ava.brown@txstate.edu"
print(re.findall(r"\$\d+", text))                  # literal dollar sign
print(re.findall(r"[\w.]+@[\w.]+\.\w+", text))     # a simple email pattern
print(re.findall(r"\d{3}-\d{3}-\d{4}", "512-555-0101 and 5125550101"))` },
      { h: 'Common patterns from the labs' },
      { table: [['Thing', 'Pattern'],
        ['Order ID like PK-1101', '<code>PK-\\d{4}</code>'],
        ['Registration ID like REG-2026-201', '<code>REG-\\d{4}-\\d{3}</code>'],
        ['US phone 512-555-0101', '<code>\\d{3}-\\d{3}-\\d{4}</code>'],
        ['Email', '<code>[\\w.-]+@[\\w.-]+\\.\\w+</code>'],
        ['Whole number', '<code>\\d+</code>'],
        ['Decimal number', '<code>\\d+\\.\\d+</code> or <code>[\\d.]+</code>'],
        ['One of a fixed set of words', '<code>Python|AI|Cybersecurity</code>']] },
    ] },
    { title: 'findall and capturing groups', blocks: [
      '<code>re.findall</code> returns a list. What goes into the list depends on parentheses:',
      { table: [['Pattern has…', 'findall returns', 'Example result'],
        ['no groups', 'the whole matches (strings)', "<code>['Score: 82', 'Score: 91']</code>"],
        ['one group', 'just the captured part (strings)', "<code>['82', '91']</code>"],
        ['several groups', 'a list of <b>tuples</b>', "<code>[('Ava', '82'), ('Noah', '91')]</code>"]] },
      { run: R`import re
text = "Ava Score: 82\nNoah Score: 91\nMia Score: 76"
print(re.findall(r"Score: \d+", text))            # no group
score_text = re.findall(r"Score: (\d+)", text)     # one group
print(score_text)
scores = [int(s) for s in score_text]              # convert to numbers!
print(scores, sum(scores) / len(scores), max(scores))
print(re.findall(r"(\w+) Score: (\d+)", text))     # two groups -> tuples` },
      { trap: 'findall gives <b>strings</b>, even for numbers. <code>sum(["82", "91"])</code> fails — convert with a comprehension: <code>[int(s) for s in score_text]</code>.' },
      { h: 'Alternation inside a group' },
      { run: R`import re
log = "Ava | Pepperoni | 2\nNoah | Margherita | 1\nMia | BBQ Chicken | 2\nZoe | Pepperoni | 1"
pizzas = re.findall(r"Margherita|Pepperoni|Veggie|BBQ Chicken", log)
print(pizzas)
for p in ["Margherita", "Pepperoni", "Veggie", "BBQ Chicken"]:
    print(p, pizzas.count(p))` },
      { trap: 'With alternation and <b>no other group</b>, findall returns the matched words. If you wrap it as <code>(Python|AI)</code> that is still one group, so you still get just the words. But "AI" also matches inside other words like "AIRCRAFT" — add <code>\\b</code> when that matters.' },
    ] },
    { title: 'search, sub and split', blocks: [
      { h: 're.search — is it there? where is the first one?' },
      'Returns a <b>match object</b> for the first match, or <code>None</code>. Use it in an <code>if</code>. Get the text with <code>.group()</code>, or a captured part with <code>.group(1)</code>.',
      { run: R`import re
orders = "PK-1101 | PAID\nPK-1103 | UNPAID\nPK-1105 | UNPAID"
match = re.search(r"UNPAID", orders)
if match:
    print("Unpaid orders need follow-up.")
first = re.search(r"(PK-\d{4}) \| UNPAID", orders)
print(first.group(), "->", first.group(1))
print(re.search(r"REFUND", orders))       # None` },
      { h: 're.sub — find and replace' },
      { run: R`import re
text = "Ava | ava@txstate.edu | 512-555-0101"
public = re.sub(r"[\w.-]+@[\w.-]+\.\w+", "[EMAIL REMOVED]", text)
public = re.sub(r"\d{3}-\d{3}-\d{4}", "[PHONE REMOVED]", public)   # apply to the RESULT
print(public)
print(text)                     # the original is unchanged` },
      { h: 're.split — cut wherever the pattern matches' },
      { run: R`import re
raw = """
REG-1 | Arjun

REG-2 | Emily
REG-3 | Carlos
"""
records = re.split(r"\n+", raw.strip())       # one or more newlines
print(records, len(records))
print(re.split(r"\s*,\s*", "a , b,c ,  d"))` },
      { tip: 'Pattern for <code>.strip()</code> + <code>re.split(r"\n+", ...)</code> is the standard way the labs turn a block of text into a list of records — blank lines disappear.' },
    ] },
    { title: 'Parsing whole records', blocks: [
      'Lab records look like <code>PK-1101 | Ava Brown | 512-555-0101 | Pepperoni | 2 | DELIVERY | PAID | Total: $32</code>. To pull several fields at once, write <b>one pattern that walks across the line</b>: capture the fields you want and skip the rest.',
      { svg: R`<svg viewBox="0 0 640 140" role="img" aria-label="Pattern pieces lined up with record fields: capture ID, skip phone with [^|]+, capture total digits">
        <g font-size="12" class="mono">
        ${[['PK-1101', 'hl', '(PK-\\d{4})'], ['Ava Brown', 'hl', '([^|]+?)'], ['512-555-0101', 'box', '[^|]+'], ['Pepperoni', 'hl', '([^|]+?)'], ['2', 'hl', '(\\d+)'], ['$32', 'hl', '\\$(\\d+)']].map(([t, c, p], i) => `<rect class="${c}" x="${8 + i * 105}" y="20" width="100" height="36" rx="6"/><text x="${58 + i * 105}" y="43" text-anchor="middle">${t.replace('$', '&#36;')}</text><text x="${58 + i * 105}" y="85" text-anchor="middle" font-size="11">${p}</text>`).join('')}
        <text x="320" y="120" text-anchor="middle" font-family="var(--sans)" font-size="13" class="mutedt">blue = captured (returned in the tuple) · grey = matched but skipped</text></g></svg>`,
        caption: '<code>[^|]+</code> = "everything up to the next bar". Add <code>?</code> (lazy) or <code>.strip()</code> to avoid trailing spaces.' },
      { run: R`import re
order_text = """
PK-1101 | Ava Brown | 512-555-0101 | Pepperoni | 2 | DELIVERY | PAID | Total: $32
PK-1103 | Mia Chen | 512-555-0103 | BBQ Chicken | 2 | DELIVERY | UNPAID | Total: $36
PK-1104 | Liam Ortiz | 737-555-0104 | Veggie | 3 | PICKUP | PAID | Total: $39
"""
pattern = r"(PK-\d{4}) \| ([^|]+?) \| [^|]+ \| ([^|]+?) \| (\d+) \| (DELIVERY|PICKUP) \| (PAID|UNPAID) \| Total: \$(\d+)"
records = re.findall(pattern, order_text)
print(records[0])
converted = [(oid, name, pizza, int(qty), kind, status, int(total))
             for oid, name, pizza, qty, kind, status, total in records]
paid = [r for r in converted if r[5] == "PAID"]
print(len(paid), sum(r[6] for r in paid))` },
      { trap: '<code>"PAID" in line</code> is also True for UNPAID lines. In regex, capture the status with alternation <code>(PAID|UNPAID)</code> and compare with <code>==</code>, or match <code>\\| PAID \\|</code> including the bars.' },
      { exam: 'Build long patterns <b>one field at a time</b>. Print <code>re.findall(...)</code> after each new piece — if the list suddenly becomes empty, the last piece you added is wrong.' },
      { h: 'Validating with fullmatch' },
      '<code>re.fullmatch(pattern, text)</code> succeeds only if the <b>whole</b> text fits the pattern — perfect for checking a product code.',
      { run: R`import re
for code in ["PRD-1001", "PRD-12", "XPRD-1234", "PRD-12345"]:
    if re.fullmatch(r"PRD-\d{4}", code):
        print("Valid product code:", code)
    else:
        print("Invalid product code:", code)` },
    ] },
  ],
  cheat: [
    { code: R`import re
re.findall(r"PK-\d{4}", text)            # list of matches
re.findall(r"Total: \$(\d+)", text)      # 1 group -> list of the group
re.findall(r"(\w+) (\d+)", text)         # 2+ groups -> list of tuples
m = re.search(r"UNPAID", text)           # match or None ->  if m: m.group()
re.sub(r"\d{3}-\d{3}-\d{4}", "[PHONE]", text)
re.split(r"\n+", text.strip())
re.fullmatch(r"PRD-\d{4}", code)
\d digit  \w word char  \s space  . any  [^|] not a bar
+ 1 or more  * 0 or more  ? optional / lazy  {4} exactly 4
A|B either   \b word edge   \$ \. \| literal symbols
[int(x) for x in re.findall(r"(\d+)", text)]   # convert!` },
    { list: ['Raw strings <code>r"..."</code> always.', 'findall returns strings — convert numbers.', 'Capture with ( ); skip fields with <code>[^|]+</code>.', 'UNPAID contains PAID — match the whole field.'] },
  ],
  quiz: [
    { type: 'output', tag: 'findall', q: 'What is printed?', code: R`import re
print(re.findall(r"\d+", "Order 12 has 3 items costing 45"))`, answer: "['12', '3', '45']", explain: '<code>\\d+</code> matches each run of digits. The results are strings.' },
    { type: 'output', tag: 'capturing groups', q: 'What is printed?', code: R`import re
text = "Total: $32, Total: $12"
print(re.findall(r"Total: \$(\d+)", text))`, answer: "['32', '12']", explain: 'One group → only the captured digits are returned. <code>\\$</code> matches a literal dollar sign.' },
    { type: 'output', tag: 'capturing groups', q: 'What is printed?', code: R`import re
print(re.findall(r"(\w+)=(\d+)", "a=1 b=22"))`, answer: "[('a', '1'), ('b', '22')]", explain: 'Two groups → a list of tuples.' },
    { type: 'mcq', tag: 'search', q: 'What does <code>re.search(r"XYZ", "abc")</code> return?', options: ['<code>[]</code>', '<code>""</code>', '<code>None</code>', 'It raises an error'], answer: 2, explain: 'search returns None when nothing matches, which is falsy in an <code>if</code>.' },
    { type: 'mcq', tag: 'patterns', q: 'Which pattern matches a phone number like <code>512-555-0101</code>?', options: ['<code>\\d{3}-\\d{4}</code>', '<code>\\d{3}-\\d{3}-\\d{4}</code>', '<code>\\w{10}</code>', '<code>[0-9]+</code>'], answer: 1, explain: '3 digits, dash, 3 digits, dash, 4 digits.' },
    { type: 'output', tag: 'sub', q: 'What is printed?', code: R`import re
print(re.sub(r"\s+", "-", "big   red  car"))`, answer: 'big-red-car', explain: 'Each run of whitespace becomes one dash.' },
    { type: 'output', tag: 'split', q: 'What is printed?', code: R`import re
text = "\nA\n\nB\nC\n"
print(re.split(r"\n+", text.strip()))`, answer: "['A', 'B', 'C']", explain: '<code>strip()</code> removes the outer newlines; <code>\\n+</code> treats several newlines as one separator.' },
    { type: 'mcq', tag: 'patterns', q: 'What does <code>[^|]+</code> match?', options: ['One or more bar characters', 'One or more characters that are not a bar', 'The start of a line', 'Any single character'], answer: 1, explain: '<code>[^...]</code> means "any character except these". It moves through one field without crossing a separator.' },
    { type: 'mcq', tag: 'patterns', q: 'Why might <code>re.findall(r"PAID", text)</code> count too many orders?', options: ['PAID is a reserved word', 'It also matches the PAID inside UNPAID', 'findall only returns the first match', 'Capital letters are ignored'], answer: 1, explain: 'Use <code>\\bPAID\\b</code>, include the separators, or capture <code>(PAID|UNPAID)</code> and compare.' },
    { type: 'fill', tag: 'patterns', q: 'Fill in the pattern to extract every order ID like <code>PK-1101</code>.', code: R`import re
log = "PK-1101 Ava, PK-1102 Noah, PK-11 bad"
print(re.findall(r"____", log))`, answers: ['PK-\\d{4}', 'PK-[0-9]{4}', 'PK-\\d\\d\\d\\d'], check: "['PK-1101', 'PK-1102']", explain: '"PK-" followed by exactly four digits. "PK-11" has only two digits, so it is not matched.' },
    { type: 'output', tag: 'converting', q: 'What is printed?', code: R`import re
nums = re.findall(r"\d+", "5 apples, 12 pears")
print(nums[0] + nums[1], int(nums[0]) + int(nums[1]))`, answer: '512 17', explain: 'As strings, + joins them ("512"). Converted to ints they add up to 17.' },
    { type: 'output', tag: 'search', q: 'What is printed?', code: R`import re
m = re.search(r"(\d{3})-(\d{4})", "call 555-1234 now")
print(m.group(), m.group(2))`, answer: '555-1234 1234', explain: '<code>group()</code> is the whole match; <code>group(2)</code> is the second captured part.' },
    { type: 'code', tag: 'findall + comprehension', q: 'From <code>registration_text</code>, extract every score after <code>Score:</code>, convert them to ints with a list comprehension, and print the list, the average (1 decimal) and the highest score, as shown.', starter: R`import re
registration_text = """
REG-2026-201 | Arjun Rao | Python | CONFIRMED | Score: 82
REG-2026-202 | Emily Davis | AI | WAITLIST | Score: 91
REG-2026-203 | Carlos Ruiz | Python | CONFIRMED | Score: 76
REG-2026-204 | Nisha Shah | AI | CONFIRMED | Score: 95
"""
`, tests: [{ expected: '[82, 91, 76, 95]\nAverage: 86.0\nHighest: 95' }],
      solution: R`import re
registration_text = """
REG-2026-201 | Arjun Rao | Python | CONFIRMED | Score: 82
REG-2026-202 | Emily Davis | AI | WAITLIST | Score: 91
REG-2026-203 | Carlos Ruiz | Python | CONFIRMED | Score: 76
REG-2026-204 | Nisha Shah | AI | CONFIRMED | Score: 95
"""
score_text = re.findall(r"Score: (\d+)", registration_text)
scores = [int(s) for s in score_text]
print(scores)
print(f"Average: {sum(scores) / len(scores):.1f}")
print(f"Highest: {max(scores)}")`, explain: 'One capturing group returns just the digits; the comprehension turns them into ints for maths.' },
    { type: 'code', tag: 'capturing groups', q: 'Using one <code>re.findall</code> with capturing groups, list the <b>name and track</b> of every <code>WAITLIST</code> registration. Print each tuple on its own line.', starter: R`import re
registration_text = """
REG-2026-201 | Arjun Rao | Python | CONFIRMED | Score: 82
REG-2026-202 | Emily Davis | AI | WAITLIST | Score: 91
REG-2026-205 | Jacob Wilson | AI | WAITLIST | Score: 68
REG-2026-207 | Daniel Kim | Python | WAITLIST | Score: 79
REG-2026-208 | Sara Ahmed | AI | CONFIRMED | Score: 93
"""
`, tests: [{ expected: "('Emily Davis', 'AI')\n('Jacob Wilson', 'AI')\n('Daniel Kim', 'Python')" }],
      solution: R`import re
registration_text = """
REG-2026-201 | Arjun Rao | Python | CONFIRMED | Score: 82
REG-2026-202 | Emily Davis | AI | WAITLIST | Score: 91
REG-2026-205 | Jacob Wilson | AI | WAITLIST | Score: 68
REG-2026-207 | Daniel Kim | Python | WAITLIST | Score: 79
REG-2026-208 | Sara Ahmed | AI | CONFIRMED | Score: 93
"""
waitlisted = re.findall(r"REG-\d{4}-\d{3} \| ([^|]+?) \| ([^|]+?) \| WAITLIST", registration_text)
for item in waitlisted:
    print(item)`, explain: 'Capture the two fields you need, then require the literal WAITLIST so confirmed rows do not match. The lazy <code>+?</code> stops before the trailing space.' },
    // ---- exam pool ----
    { pool: 'exam', type: 'output', tag: 'sub', q: 'What is printed?', code: R`import re
log = "Ava 512-555-0101, Noah 737-555-0102"
public = re.sub(r"\d{3}-\d{3}-\d{4}", "[HIDDEN]", log)
print(public)
print("512-555-0101" in log)`, answer: 'Ava [HIDDEN], Noah [HIDDEN]\nTrue', explain: '<code>re.sub</code> returns a new string; the original log still contains the phone numbers.' },
    { pool: 'exam', type: 'mcq', tag: 'findall', q: 'How many items does <code>re.findall(r"(\\w+)@(\\w+)\\.com", "a@x.com b@y.com")</code> return, and what type are they?', options: ['4 strings', '2 strings', '2 tuples', '1 tuple'], answer: 2, explain: 'Two matches, each with two groups → 2 tuples: <code>[(\'a\', \'x\'), (\'b\', \'y\')]</code>.' },
    { pool: 'exam', type: 'code', tag: 'parsing records', q: 'Using <code>re.findall</code> with groups, extract the equipment ID, name and status of every item whose status is <code>CHECKED-OUT</code> or <code>MAINTENANCE</code>. Print each as <code>ID - name (STATUS)</code>.', starter: R`import re
equipment_text = """
EQ-701 | Thermal Camera | VISION | AVAILABLE | Units: 14
EQ-702 | Mobile Robot | ROBOTICS | CHECKED-OUT | Units: 6
EQ-704 | Depth Sensor | VISION | MAINTENANCE | Units: 11
EQ-705 | Drone Kit | ROBOTICS | AVAILABLE | Units: 8
EQ-706 | Security Gateway | NETWORKING | CHECKED-OUT | Units: 5
"""
`, tests: [{ expected: 'EQ-702 - Mobile Robot (CHECKED-OUT)\nEQ-704 - Depth Sensor (MAINTENANCE)\nEQ-706 - Security Gateway (CHECKED-OUT)' }],
      solution: R`import re
equipment_text = """
EQ-701 | Thermal Camera | VISION | AVAILABLE | Units: 14
EQ-702 | Mobile Robot | ROBOTICS | CHECKED-OUT | Units: 6
EQ-704 | Depth Sensor | VISION | MAINTENANCE | Units: 11
EQ-705 | Drone Kit | ROBOTICS | AVAILABLE | Units: 8
EQ-706 | Security Gateway | NETWORKING | CHECKED-OUT | Units: 5
"""
items = re.findall(r"(EQ-\d{3}) \| ([^|]+?) \| [^|]+ \| (CHECKED-OUT|MAINTENANCE)", equipment_text)
for eq_id, name, status in items:
    print(f"{eq_id} - {name} ({status})")`, explain: 'Skip the category with <code>[^|]+</code> and use alternation for the two allowed statuses.' },
    { pool: 'exam', type: 'output', tag: 'patterns', q: 'What is printed?', code: R`import re
codes = ["PRD-1001", "PRD-12", "prd-1234"]
print([c for c in codes if re.fullmatch(r"PRD-\d{4}", c)])`, answer: "['PRD-1001']", explain: 'fullmatch requires the whole string to fit; regex is case-sensitive, so "prd-1234" fails.' },
  ],
});
})();
