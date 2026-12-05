(function () {
const R = String.raw, D = '$';
const unitsIn = (ids) => CS.units.filter((u) => ids.includes(u.id));
const scenario = (q) => Object.assign({ unit: 'Scenario', unitTitle: 'Scenario problem' }, q);

function checkpoint(ids) {
  return () => {
    const units = unitsIn(ids);
    const qs = units.flatMap((u) => CS.pickFromUnit(u, 3, { noCode: true }));
    const codeUnits = CS.shuffle(units.filter((u) => u.quiz.some((q) => q.type === 'code' && q.pool !== 'exam'))).slice(0, 2);
    return CS.shuffle(qs).concat(codeUnits.flatMap((u) => CS.pickFromUnit(u, 1, { onlyCode: true })));
  };
}

function mock(half, own) {
  return () => {
    const units = CS.units.filter((u) => !u.optional);
    const qs = [];
    for (const u of units) {
      const examPool = u.quiz.filter((q) => q.pool === 'exam');
      examPool.forEach((q, i) => { if (i % 2 === half) qs.push(Object.assign({}, q, { unit: u.id, unitTitle: `Unit ${u.id}` })); });
      qs.push(...CS.pickFromUnit(u, 1, { noCode: true }));
    }
    const nonCode = CS.shuffle(qs.filter((q) => q.type !== 'code'));
    const code = qs.filter((q) => q.type === 'code');
    return nonCode.concat(code, own.map(scenario));
  };
}

// ---------- Mock 1 scenario: bike rentals ----------
const bikeData = R`RATES = {"CITY": 5, "MOUNTAIN": 8, "EBIKE": 12}   # dollars per hour
LATE_FEE = 10`;
const mock1Own = [
  { type: 'code', tag: 'functions', q: 'Bike rental desk, part A. Complete <code>rental_cost(bike_type, hours, late=False)</code>. It <b>returns</b> the hourly rate × hours, plus <code>LATE_FEE</code> once if <code>late</code> is True. It returns <code>0</code> if the bike type is not in <code>RATES</code> or hours is 0 or less. Do not print inside the function.',
    starter: bikeData + R`

def rental_cost(bike_type, hours, late=False):
    # your code here
    pass
`,
    tests: [
      { append: R`print(rental_cost("CITY", 2))`, expected: '10', label: 'rental_cost("CITY", 2)' },
      { append: R`print(rental_cost("EBIKE", 3, late=True))`, expected: '46', label: 'rental_cost("EBIKE", 3, late=True)' },
      { append: R`print(rental_cost("SCOOTER", 1))`, expected: '0', label: 'unknown bike type' },
      { append: R`print(rental_cost("MOUNTAIN", 0))`, expected: '0', label: 'zero hours' }],
    solution: bikeData + R`

def rental_cost(bike_type, hours, late=False):
    if bike_type not in RATES or hours <= 0:
        return 0
    cost = RATES[bike_type] * hours
    if late:
        cost += LATE_FEE
    return cost`,
    explain: 'Check the key exists <b>before</b> reading <code>RATES[bike_type]</code>, and return early for invalid input. The late fee is added once, not per hour.' },
  { type: 'code', tag: 'regex + loops', q: 'Bike rental desk, part B. Using the log below, print one line per rental in the form <code>R-301 Maya: $24</code> (cost = rate × hours, plus the late fee if the status is <code>LATE</code>). Then print the total revenue and the number of late returns exactly as in the example.',
    starter: R`import re
` + bikeData + R`
log = """
R-301 | Maya | MOUNTAIN | 3 | RETURNED
R-302 | Noah | CITY | 2 | LATE
R-303 | Liam | EBIKE | 1 | RETURNED
R-304 | Zoe | CITY | 4 | RETURNED
R-305 | Ava | EBIKE | 2 | LATE
"""
# your code here
`,
    tests: [{ expected: `R-301 Maya: ${D}24\nR-302 Noah: ${D}20\nR-303 Liam: ${D}12\nR-304 Zoe: ${D}20\nR-305 Ava: ${D}34\nTotal revenue: ${D}110\nLate returns: 2` }],
    solution: R`import re
` + bikeData + R`
log = """
R-301 | Maya | MOUNTAIN | 3 | RETURNED
R-302 | Noah | CITY | 2 | LATE
R-303 | Liam | EBIKE | 1 | RETURNED
R-304 | Zoe | CITY | 4 | RETURNED
R-305 | Ava | EBIKE | 2 | LATE
"""
records = re.findall(r"(R-\d{3}) \| (\w+) \| (\w+) \| (\d+) \| (\w+)", log)
total = 0
late_count = 0
for rental_id, name, bike, hours, status in records:
    cost = RATES[bike] * int(hours)
    if status == "LATE":
        cost += LATE_FEE
        late_count += 1
    total += cost
    print(f"{rental_id} {name}: ${D}{cost}")
print(f"Total revenue: ${D}{total}")
print(f"Late returns: {late_count}")`,
    explain: 'Capture the five fields with groups, convert hours with <code>int()</code>, keep a running total and a counter. (Splitting each line on <code>" | "</code> also works.)' },
];

// ---------- Mock 2 scenario: gym classes ----------
const gymData = R`capacity = {"YOGA": 2, "SPIN": 3, "BOX": 1}
queue = [("Ava", "YOGA", 1), ("Noah", "SPIN", 2), ("Mia", "YOGA", 2),
         ("Liam", "DANCE", 1), ("Zoe", "BOX", 1), ("Ethan", "SPIN", 0),
         ("CLOSED", "", 0), ("Ivy", "SPIN", 1)]`;
const gymPrint = R`booked, left, rejected = process(queue, capacity)
print("Booked:", ", ".join(booked))
print("Rejected:", rejected)
print("Spots left:", left)
print("Original:", capacity)`;
const mock2Own = [
  { type: 'code', tag: 'while loops + dicts', q: 'Gym front desk, part A. Complete <code>process(queue, capacity)</code>. Work on a <b>copy</b> of <code>capacity</code>. Use a <code>while</code> loop over the queue. Stop at the name <code>"CLOSED"</code>. Reject (count it) a request if the class is unknown, the spots asked for are 0 or less, or there are not enough spots left. Otherwise take the spots and add the name to the booked list. Return <code>booked, remaining, rejected</code>. The printing code is given — do not change it.',
    starter: gymData + R`

def process(queue, capacity):
    remaining = capacity.copy()
    booked = []
    rejected = 0
    index = 0
    # your while loop here
    return booked, remaining, rejected

` + gymPrint,
    tests: [{ expected: "Booked: Ava, Noah, Zoe\nRejected: 3\nSpots left: {'YOGA': 1, 'SPIN': 1, 'BOX': 0}\nOriginal: {'YOGA': 2, 'SPIN': 3, 'BOX': 1}" },
      { append: R`print(process([("A", "BOX", 1), ("B", "BOX", 1), ("C", "YOGA", 2)], capacity))`, label: 'a second queue',
        expected: "Booked: Ava, Noah, Zoe\nRejected: 3\nSpots left: {'YOGA': 1, 'SPIN': 1, 'BOX': 0}\nOriginal: {'YOGA': 2, 'SPIN': 3, 'BOX': 1}\n(['A', 'C'], {'YOGA': 0, 'SPIN': 3, 'BOX': 0}, 1)" }],
    solution: gymData + R`

def process(queue, capacity):
    remaining = capacity.copy()
    booked = []
    rejected = 0
    index = 0
    while index < len(queue):
        name, gym_class, spots = queue[index]
        index += 1
        if name == "CLOSED":
            break
        if gym_class not in remaining or spots <= 0 or spots > remaining[gym_class]:
            rejected += 1
            continue
        remaining[gym_class] -= spots
        booked.append(name)
    return booked, remaining, rejected

` + gymPrint,
    explain: 'Increase <code>index</code> straight after reading the tuple so <code>continue</code> can never cause an endless loop. Checking <code>gym_class not in remaining</code> first avoids a KeyError. Working on <code>.copy()</code> keeps the original dictionary unchanged.' },
  { type: 'code', tag: 'files', q: 'Gym front desk, part B. Complete two functions. <code>save_scores(scores, filename)</code> writes one line per tuple as <code>name,score</code> and <b>returns</b> how many lines it wrote. <code>read_top(filename, minimum)</code> reads the file back and <b>returns</b> an alphabetically sorted list of names whose score is at least <code>minimum</code>. Use <code>with open(...)</code>.',
    starter: R`scores = [("Maya", 88), ("Noah", 72), ("Liam", 95), ("Ava", 60)]

def save_scores(scores, filename):
    pass

def read_top(filename, minimum):
    pass

print(save_scores(scores, "scores.txt"))
print(read_top("scores.txt", 75))
print(read_top("scores.txt", 100))`,
    tests: [{ expected: "4\n['Liam', 'Maya']\n[]" },
      { append: R`print(save_scores([("Zed", 50)], "scores.txt"), read_top("scores.txt", 0))`, label: 'file is overwritten, not appended', expected: "4\n['Liam', 'Maya']\n[]\n1 ['Zed']" }],
    solution: R`scores = [("Maya", 88), ("Noah", 72), ("Liam", 95), ("Ava", 60)]

def save_scores(scores, filename):
    count = 0
    with open(filename, "w", encoding="utf-8") as file:
        for name, score in scores:
            file.write(f"{name},{score}\n")
            count += 1
    return count

def read_top(filename, minimum):
    names = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            name, score = line.strip().split(",")
            if int(score) >= minimum:
                names.append(name)
    return sorted(names)

print(save_scores(scores, "scores.txt"))
print(read_top("scores.txt", 75))
print(read_top("scores.txt", 100))`,
    explain: 'Write mode <code>"w"</code> replaces the file each time. End every line with <code>\\n</code>. When reading, <code>.strip()</code> removes the newline and <code>.split(",")</code> separates the fields; convert the score with <code>int()</code> before comparing.' },
];

// ---------- Exam-style tests (laid out like the course's Canvas exams) ----------
// The exam-style questions also join each unit's quiz pool.
const styleQs = CS.examStyle || [];
for (const q of styleQs) {
  const u = CS.units.find((x) => x.id === q.unit);
  if (u) u.quiz.push(q);
}
const CHAPTER_TAGS = { 1: 'Ch 01 Introduction to Python', 2: 'Ch 02 Strings', 3: 'Ch 03 Lists and Tuples', 4: 'Ch 04 Dictionaries and Sets', 5: 'Ch 05 Control Flow', 6: 'Ch 06 Functions' };
// [section, how many questions, points for each]; 31 questions + 1 free = 100 points.
const STYLE_LAYOUT = [
  ['ch1', [4, 4]], ['strings', [3, 3, 3]], ['lists', [3, 3, 3]], ['tuples', [3, 3]], ['dicts', [3, 3, 3]], ['sets', [3, 3]],
  ['match', [3, 3]], ['cond', [3, 3]], ['for', [3, 3, 3]], ['while', [3, 3, 3]], ['functions', [4, 4, 4, 3, 3, 3]],
];
const freebie = { type: 'mcq', style: true, lines: true, tag: 'Misc', q: '', points: 2, answer: 0, options: ['Good luck :)'],
  code: '"""\nMisc\n\nQuestion 1:\nThat was the last question. Good luck on the final!\n"""', explain: 'Free points.' };
function styleTest(half) {
  return () => {
    const qs = [];
    for (const [slot, points] of STYLE_LAYOUT) {
      // Test 1 draws from every other question of each section and test 2 from the rest, so they never overlap.
      const pool = styleQs.filter((q) => q.slot === slot).filter((_, i) => i % 2 === half);
      CS.shuffle(pool).slice(0, points.length).forEach((q, i) => qs.push(Object.assign({}, q, { tag: CHAPTER_TAGS[q.ch], points: points[i] })));
    }
    return qs.concat(freebie);
  };
}
const styleIntro = '<p>32 multiple-choice questions on Chapters 1–6, laid out like the course exams: every question is a short code scenario with numbered lines, and the question is in the docstring at the top or bottom. It is scored out of <b>100 points</b> and marked when you submit, with a breakdown by chapter.</p><ul><li>Read the whole snippet before the options. Many wrong options are near-misses: the wrong slice end, <code>//</code> instead of <code>%</code>, a missing space.</li><li>"Which statement is accurate?" questions can refer to line numbers.</li><li>Each retake picks new questions from the same half of the question bank.</li></ul>';

CS.exams = {
  cp1: { kind: 'Checkpoint 1', title: 'Checkpoint 1: Day 1 review', blurb: 'Mixed questions from Units 1–5, with feedback.', mode: 'practice',
    intro: '<p>About 17 questions mixing Units 1–5, including two coding tasks. You get feedback after each answer. Score <b>80%+</b> before starting Day 2.</p>',
    build: checkpoint([1, 2, 3, 4, 5]) },
  cp2: { kind: 'Checkpoint 2', title: 'Checkpoint 2: Day 2 review', blurb: 'Mixed questions from Units 6–9, with feedback.', mode: 'practice',
    intro: '<p>About 14 questions mixing Units 6–9, including two coding tasks. Feedback after each answer. Score <b>80%+</b> before the mock finals.</p>',
    build: checkpoint([6, 7, 8, 9]) },
  style1: { kind: 'Exam-style test 1', title: 'Exam-style test 1', blurb: '32 multiple-choice code questions, Chapters 1–6, out of 100.', mode: 'exam', breakdown: 'tag', points: true,
    intro: styleIntro, passNext: 'Now take Exam-style test 2.', build: styleTest(0) },
  style2: { kind: 'Exam-style test 2', title: 'Exam-style test 2', blurb: 'Different questions, same layout, out of 100.', mode: 'exam', breakdown: 'tag', points: true,
    intro: styleIntro, passNext: 'Now take the mock finals.', build: styleTest(1) },
  mock1: { kind: 'Mock final 1', title: 'Mock final exam 1', blurb: '75 minutes, all units, marked at the end.', mode: 'exam', minutes: 75, own: mock1Own,
    intro: '<p>A full practice final: about 29 questions from every unit, ending with a two-part coding scenario (bike rentals). You have <b>75 minutes</b>. Answers are only marked when you submit — just like the real exam.</p><ul><li>Do the quick questions first, then the coding tasks.</li><li>You can jump between questions with the numbered buttons.</li><li>Use <b>Run my code</b> to test your programs before submitting.</li></ul>',
    passNext: 'Now take Mock final 2.', build: mock(0, mock1Own) },
  mock2: { kind: 'Mock final 2', title: 'Mock final exam 2', blurb: '75 minutes, all units, different questions.', mode: 'exam', minutes: 75, own: mock2Own,
    intro: '<p>A second full practice final with different questions and a new coding scenario (gym front desk: a <code>while</code> loop queue and files). <b>75 minutes</b>, marked when you submit.</p>',
    passNext: 'You are ready. Skim the cheat sheets before the exam.', build: mock(1, mock2Own) },
};

CS.examTips = [
  { h: 'The 2-day plan' },
  { table: [['When', 'What', 'Time'],
    ['Day 1 morning', 'Units 1–3: basics, strings & input, decisions & loops', '~3 h'],
    ['Day 1 afternoon', 'Units 4–5: lists & tuples, dictionaries & sets → Checkpoint 1', '~3.5 h'],
    ['Day 2 morning', 'Units 6–7: regular expressions, functions', '~3 h'],
    ['Day 2 afternoon', 'Units 8–9: errors & modules, files & libraries → Checkpoint 2', '~2.5 h'],
    ['Day 2 evening', 'Mock final 1 → fix weak topics → Mock final 2 → cheat sheets', '~3 h']] },
  { tip: 'Take a 10-minute break every hour. Short, active practice (running code, answering quizzes) beats re-reading.' },
  { h: 'During the exam' },
  { list: [
    'Read the <b>expected output</b> first. Copy its labels, spaces and punctuation exactly — autograders compare character by character.',
    'Do the questions you are sure about first. Come back to hard ones.',
    'For coding tasks, build in small steps and run after each one (like the zyBooks "incremental development" labs).',
    'Never change the provided setup data. Work on <code>.copy()</code> of dictionaries and lists.',
    'Restart and run all cells top to bottom before submitting a notebook.',
  ] },
  { h: 'The ten most common lost marks' },
  { steps: [
    'Forgetting <code>input()</code> returns a string → convert with <code>int()</code> / <code>float()</code>.',
    'Printing a prompt inside <code>input("...")</code> when the expected output has none.',
    'Wrong decimals: use <code>:.2f</code> for money.',
    '<code>=</code> instead of <code>==</code> in conditions.',
    'Off-by-one in <code>range()</code> and slices — the stop value is <b>not included</b>.',
    '<code>numbers = numbers.append(x)</code> — <code>append</code> returns None.',
    '<code>KeyError</code>: check <code>key in d</code> (or use <code>.get</code>) before <code>d[key]</code>.',
    'A <code>while</code> loop whose index is never increased (endless loop), especially after <code>continue</code>.',
    'A function that <b>prints</b> instead of <b>returning</b> a value.',
    'Regex: <code>"PAID"</code> also matches inside <code>"UNPAID"</code> — include the surrounding <code>| </code> or use word boundaries.',
  ] },
  { exam: 'The labs are built as one story with a dataset that later problems reuse. Exam coding tasks usually look the same: <b>parse text → store in lists/dicts → loop and decide → function → save to a file</b>. The mock finals follow that shape.' },
];
})();
