# Analytical practice problems. Loaded by tools/analytical.py (run that file, not this one).
# Every problem is worth 20 points, like one of the two analytical answers on the final.
# paper=N puts a problem in practice paper N instead of the main list.

# ================================================================ 1. Trace and explain
problem(
    "trace-queue",
    "trace",
    [5],
    15,
    "The parcel conveyor",
    intro=[
        "A sorting machine reads parcel weights (kg) from a list. A weight of 0 is a sensor glitch and is skipped. "
        "A parcel heavier than 8 kg jams the belt and stops the machine."
    ],
    code="""
    items = [4, 7, 0, 9, 2]
    i = 0
    total = 0
    count = 0
    while i < len(items):
        n = items[i]
        i += 1
        if n == 0:
            continue
        if n > 8:
            break
        total += n  # TRACE
        count += 1
    print(total, count, i)
  """,
    code_check=dict(out="11 2 4"),
    parts=[
        "(a) Write the exact output of the program. <b>(6 pts)</b>",
        "(b) Fill in a trace table with the values of <code>i</code>, <code>n</code> and <code>total</code> each time the line <code>total += n</code> has just run. <b>(8 pts)</b>",
        "(c) Explain why the 0 does not stop the loop, and why the last parcel (2 kg) is never added. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      items = [4, 7, 0, 9, 2]
      i = 0
      total = 0
      count = 0
      while i < len(items):
          n = items[i]
          i += 1
          if n == 0:
              continue
          if n > 8:
              break
          total += n
          count += 1
      print(total, count, i)
    """,
            out="11 2 4",
        ),
        h("(b) Trace table"),
        p("Each row is one moment when <code>total += n</code> has just finished. Only two passes get that far."),
        trace(
            """
      items = [4, 7, 0, 9, 2]
      i = 0
      total = 0
      count = 0
      while i < len(items):
          n = items[i]
          i += 1
          if n == 0:
              continue
          if n > 8:
              break
          total += n  # TRACE
          count += 1
    """,
            ["i", "n", "total"],
            [["1", "4", "4"], ["2", "7", "11"]],
        ),
        h("Walking through every pass"),
        ol(
            [
                "<code>i = 0</code>: read <code>n = 4</code>, move <code>i</code> to 1. Not 0, not over 8 → total 4, count 1.",
                "<code>i = 1</code>: read <code>n = 7</code>, <code>i</code> → 2. Added → total 11, count 2.",
                "<code>i = 2</code>: read <code>n = 0</code>, <code>i</code> → 3. <code>continue</code> jumps back to the <code>while</code> test, skipping the adding lines.",
                "<code>i = 3</code>: read <code>n = 9</code>, <code>i</code> → 4. 9 &gt; 8, so <code>break</code> leaves the loop at once.",
                "After the loop: <code>print(total, count, i)</code> → <code>11 2 4</code>.",
            ]
        ),
        h("(c) Explanation"),
        ul(
            [
                "<code>continue</code> only skips <b>the rest of this pass</b>; the loop keeps going. Because <code>i += 1</code> runs <b>before</b> the <code>continue</code>, the index still moves on, so the loop does not get stuck on the 0.",
                "<code>break</code> ends the <b>whole loop</b>. It happens at the 9, which is before the 2 in the list, so the 2 is never read at all.",
            ]
        ),
    ],
    marks=[
        ("(a) correct output <code>11 2 4</code> (2 pts each value)", 6),
        ("(b) two correct rows, 4 pts each (values of i, n, total)", 8),
        ("(c) continue skips one pass and i was already increased", 3),
        ("(c) break stops the whole loop before reaching 2", 3),
    ],
    mistakes=[
        "Writing <code>i</code> as 3 at the end: <code>i</code> was increased when the 9 was read, before the <code>break</code>.",
        "Thinking <code>continue</code> causes an endless loop. It would only if <code>i += 1</code> came <b>after</b> the <code>continue</code>.",
        "Adding the 9 before breaking: the <code>break</code> test comes before <code>total += n</code>.",
    ],
)

problem(
    "trace-scope",
    "trace",
    [6],
    15,
    "The loyalty points function",
    intro=[
        "A café app gives loyalty points. Read the program carefully: it uses a global counter, a default argument and a list that is passed into a function."
    ],
    code="""
    visits = 0

    def add_points(points, history, bonus=5):
        global visits
        visits += 1
        points = points + bonus
        history.append(points)
        return points

    log = []
    p = 10
    q = add_points(p, log)
    r = add_points(q, log, bonus=0)
    print(p, q, r)
    print(log, visits)
  """,
    code_check=dict(out="10 15 15\n[15, 15] 2"),
    parts=[
        "(a) Write the exact output (both lines). <b>(8 pts)</b>",
        "(b) After the first call, <code>p</code> is still 10 but <code>log</code> has changed. Explain why one changes and the other does not. <b>(6 pts)</b>",
        "(c) What would happen if the line <code>global visits</code> were deleted? Name the error and explain it. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      visits = 0

      def add_points(points, history, bonus=5):
          global visits
          visits += 1
          points = points + bonus
          history.append(points)
          return points

      log = []
      p = 10
      q = add_points(p, log)
      r = add_points(q, log, bonus=0)
      print(p, q, r)
      print(log, visits)
    """,
            out="10 15 15\n[15, 15] 2",
        ),
        ol(
            [
                "First call <code>add_points(10, log)</code>: <code>bonus</code> uses its default 5, so <code>points</code> becomes 15. 15 is appended to the list and returned → <code>q = 15</code>. <code>visits</code> → 1.",
                "Second call <code>add_points(15, log, bonus=0)</code>: the keyword argument replaces the default, so points stay 15. Appended and returned → <code>r = 15</code>. <code>visits</code> → 2.",
                "<code>p</code> was never reassigned outside the function, so it is still 10.",
            ]
        ),
        h("(b) Why log changes but p does not"),
        ul(
            [
                "Inside the function, <code>points = points + bonus</code> makes the <b>local</b> name <code>points</code> refer to a new int. Ints are immutable, and the outer name <code>p</code> is a different name, so it still refers to 10.",
                "<code>history</code> and <code>log</code> refer to the <b>same list object</b>. <code>history.append(...)</code> changes that object in place (lists are mutable), so the change is visible through <code>log</code>.",
            ]
        ),
        h("(c) Without global visits"),
        prog(
            """
      visits = 0

      def add_points(points, history, bonus=5):
          visits += 1
          return points + bonus

      add_points(10, [])
    """,
            raises="UnboundLocalError",
            label="no global",
        ),
        p(
            "Because the function <b>assigns</b> to <code>visits</code> (<code>visits += 1</code>), Python treats <code>visits</code> as a local variable for the whole function. "
            "<code>visits += 1</code> must first <b>read</b> the local <code>visits</code>, which has no value yet, so Python raises <b>UnboundLocalError</b>. "
            "Reading a global without assigning to it would be fine; changing it needs <code>global</code>."
        ),
    ],
    marks=[
        ("(a) first line <code>10 15 15</code>", 4),
        ("(a) second line <code>[15, 15] 2</code>", 4),
        ("(b) ints are immutable / local name is rebound", 3),
        ("(b) the list is shared and changed in place", 3),
        ("(c) names UnboundLocalError", 3),
        ("(c) explains assignment makes it local", 3),
    ],
    mistakes=[
        "Printing <code>15 15 15</code>: the function never changes the caller's <code>p</code>.",
        "Using 5 as the bonus in the second call: <code>bonus=0</code> overrides the default.",
        "Saying NameError for (c). The name exists globally; the problem is that it is local inside the function, so it is UnboundLocalError.",
    ],
)

problem(
    "trace-strings",
    "trace",
    [2],
    10,
    "The badge printer",
    intro=[
        "A conference prints name badges from a sign-up line. Trace the string operations carefully: each method returns a <b>new</b> string."
    ],
    code="""
    raw = "  maya LOPEZ, ee-2026  "
    raw.strip()
    name, code = raw.strip().split(", ")
    first, last = name.split()
    badge = f"{last.title()}, {first[0].upper()}."
    year = code[-4:]
    dept = code[:2].upper()
    print(badge)
    print(f"[{dept}|{year:>6}|{len(raw)}]")
  """,
    code_check=dict(out="Lopez, M.\n[EE|  2026|23]"),
    parts=[
        "(a) Write the exact output, including every space. <b>(8 pts)</b>",
        "(b) The second line of the program, <code>raw.strip()</code>, seems to do nothing. Explain why, and how <code>len(raw)</code> shows this. <b>(6 pts)</b>",
        "(c) Explain what <code>{year:&gt;6}</code> does. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      raw = "  maya LOPEZ, ee-2026  "
      raw.strip()
      name, code = raw.strip().split(", ")
      first, last = name.split()
      badge = f"{last.title()}, {first[0].upper()}."
      year = code[-4:]
      dept = code[:2].upper()
      print(badge)
      print(f"[{dept}|{year:>6}|{len(raw)}]")
    """,
            out="Lopez, M.\n[EE|  2026|23]",
        ),
        table(
            [
                ["Expression", "Value"],
                ["<code>raw.strip()</code>", "<code>'maya LOPEZ, ee-2026'</code>"],
                ['<code>.split(", ")</code>', "<code>['maya LOPEZ', 'ee-2026']</code>"],
                ["<code>name.split()</code>", "<code>['maya', 'LOPEZ']</code>"],
                ["<code>last.title()</code>", "<code>'Lopez'</code>"],
                ["<code>first[0].upper()</code>", "<code>'M'</code>"],
                ["<code>code[-4:]</code>", "<code>'2026'</code> (last four characters)"],
                ["<code>code[:2].upper()</code>", "<code>'EE'</code>"],
            ]
        ),
        h("(b) The lonely strip()"),
        p(
            "Strings are <b>immutable</b>. <code>raw.strip()</code> builds a new, trimmed string, but the result is not saved anywhere, so it is thrown away. "
            "<code>raw</code> still has its 2 spaces at each end: 19 visible characters + 4 spaces = <b>23</b>, which is what <code>len(raw)</code> prints. "
            "To keep the result you must write <code>raw = raw.strip()</code>."
        ),
        h("(c) The format spec"),
        p(
            "<code>&gt;6</code> right-aligns the value in a field 6 characters wide. <code>'2026'</code> has 4 characters, so 2 spaces are added on the <b>left</b>: <code>'  2026'</code>. "
            "(<code>&lt;</code> would left-align and <code>^</code> would centre.)"
        ),
    ],
    marks=[
        ("(a) <code>Lopez, M.</code>", 3),
        ("(a) <code>[EE|  2026|23]</code> with both spaces", 5),
        ("(b) result of strip() is not saved; strings are immutable", 4),
        ("(b) 23 includes the 4 spaces", 2),
        ("(c) right-aligned in width 6, padded on the left", 6),
    ],
    mistakes=[
        "Printing <code>19</code> for the length: the first <code>strip()</code> did not change <code>raw</code>.",
        "Writing <code>LOPEZ</code>: <code>title()</code> makes only the first letter of each word capital.",
        "Forgetting the two padding spaces before 2026.",
    ],
)

problem(
    "trace-dict-count",
    "trace",
    [4, 5],
    15,
    "The vote counter",
    intro=["A class votes for a field-trip destination. The program counts the votes and finds the winner."],
    code="""
    votes = ["zoo", "museum", "zoo", "park", "museum", "zoo"]
    counts = {}
    for v in votes:
        if v in counts:
            counts[v] += 1
        else:
            counts[v] = 1  # TRACE

    best = ""
    best_n = 0
    for place, n in counts.items():
        if n > best_n:
            best = place
            best_n = n
    print(counts)
    print(best, best_n, len(set(votes)))
  """,
    code_check=dict(out="{'zoo': 3, 'museum': 2, 'park': 1}\nzoo 3 3"),
    parts=[
        "(a) Write the exact output (both lines). <b>(8 pts)</b>",
        "(b) The <code>else</code> branch runs only some of the time. List the values of <code>v</code> for which it runs, and say why. <b>(6 pts)</b>",
        "(c) What would happen if the first loop were just <code>counts[v] += 1</code> (no if/else)? Explain. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      votes = ["zoo", "museum", "zoo", "park", "museum", "zoo"]
      counts = {}
      for v in votes:
          if v in counts:
              counts[v] += 1
          else:
              counts[v] = 1

      best = ""
      best_n = 0
      for place, n in counts.items():
          if n > best_n:
              best = place
              best_n = n
      print(counts)
      print(best, best_n, len(set(votes)))
    """,
            out="{'zoo': 3, 'museum': 2, 'park': 1}\nzoo 3 3",
        ),
        ul(
            [
                "Dictionaries keep keys in the order they were <b>first added</b>: zoo, museum, park.",
                "The second loop keeps the largest count seen so far: zoo (3) is checked first, and nothing beats it.",
                "<code>set(votes)</code> removes duplicates: {zoo, museum, park} → 3 different places.",
            ]
        ),
        h("(b) When the else branch runs"),
        p("Each row shows <code>v</code> and <code>counts</code> right after <code>counts[v] = 1</code>:"),
        trace(
            """
      votes = ["zoo", "museum", "zoo", "park", "museum", "zoo"]
      counts = {}
      for v in votes:
          if v in counts:
              counts[v] += 1
          else:
              counts[v] = 1  # TRACE
    """,
            ["v", "counts"],
            [
                ["'zoo'", "{'zoo': 1}"],
                ["'museum'", "{'zoo': 1, 'museum': 1}"],
                ["'park'", "{'zoo': 2, 'museum': 1, 'park': 1}"],
            ],
        ),
        p(
            "It runs the <b>first time</b> each place appears (zoo, museum, park), because <code>v in counts</code> is False until that key has been added. Every later vote for the same place goes to the <code>if</code> branch and adds 1."
        ),
        h("(c) Without the check"),
        prog(
            """
      votes = ["zoo", "museum"]
      counts = {}
      for v in votes:
          counts[v] += 1
    """,
            raises="KeyError",
            label="no check",
        ),
        p(
            "<code>counts[v] += 1</code> means <code>counts[v] = counts[v] + 1</code>, which must first <b>read</b> <code>counts['zoo']</code>. The key does not exist yet, so Python raises <b>KeyError: 'zoo'</b> on the very first vote. "
            "A safe one-line version is <code>counts[v] = counts.get(v, 0) + 1</code>."
        ),
    ],
    marks=[
        ("(a) the dictionary in the right order", 4),
        ("(a) <code>zoo 3 3</code>", 4),
        ("(b) zoo, museum, park", 3),
        ("(b) first time each key is seen", 3),
        ("(c) KeyError", 3),
        ("(c) reading a missing key / fix with get or in", 3),
    ],
    mistakes=[
        "Writing the dictionary in alphabetical order. Python keeps insertion order.",
        "Answering 6 for <code>len(set(votes))</code>: a set drops duplicates.",
        "Saying (c) gives 0 for new keys. Plain dictionaries have no default value.",
    ],
)

problem(
    "trace-nested-loops",
    "trace",
    [3, 5],
    15,
    "The seating chart",
    intro=[
        "A theatre stores its seats as a nested list: 1 = taken, 0 = free. The program counts free seats per row and finds the first free seat."
    ],
    code="""
    seats = [[1, 0, 1],
             [0, 0, 1],
             [1, 1, 1]]
    first = None
    for r in range(len(seats)):
        free = 0
        for c in range(len(seats[r])):
            if seats[r][c] == 0:
                free += 1
                if first is None:
                    first = (r, c)
        print(f"Row {r + 1}: {free} free")
    print("First free seat:", first)
  """,
    code_check=dict(out="Row 1: 1 free\nRow 2: 2 free\nRow 3: 0 free\nFirst free seat: (0, 1)"),
    parts=[
        "(a) Write the exact output. <b>(8 pts)</b>",
        "(b) How many times does the line <code>if seats[r][c] == 0:</code> run in total? Explain. <b>(4 pts)</b>",
        "(c) Why is <code>free = 0</code> inside the outer loop instead of above it? What would the output be if it were moved above the outer loop? <b>(8 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      seats = [[1, 0, 1],
               [0, 0, 1],
               [1, 1, 1]]
      first = None
      for r in range(len(seats)):
          free = 0
          for c in range(len(seats[r])):
              if seats[r][c] == 0:
                  free += 1
                  if first is None:
                      first = (r, c)
          print(f"Row {r + 1}: {free} free")
      print("First free seat:", first)
    """,
            out="Row 1: 1 free\nRow 2: 2 free\nRow 3: 0 free\nFirst free seat: (0, 1)",
        ),
        ul(
            [
                "<code>seats[r][c]</code> means row <code>r</code>, column <code>c</code>. Indexes start at 0, so the first free seat is row 0, column 1, printed as the tuple <code>(0, 1)</code>.",
                "<code>first is None</code> is only True until the first free seat is found, so later free seats never replace it.",
                "The f-string prints <code>r + 1</code> so the rows are numbered 1–3 for people.",
            ]
        ),
        h("(b) How often the test runs"),
        p(
            "The outer loop runs 3 times (one per row) and the inner loop 3 times per row, so the test runs <b>3 × 3 = 9 times</b>."
        ),
        h("(c) Where free = 0 goes"),
        p(
            "<code>free</code> must start at 0 <b>for every row</b>, so it is reset at the start of each outer pass. If it were set once above the loop, the count would keep growing across rows:"
        ),
        prog(
            """
      seats = [[1, 0, 1],
               [0, 0, 1],
               [1, 1, 1]]
      free = 0
      for r in range(len(seats)):
          for c in range(len(seats[r])):
              if seats[r][c] == 0:
                  free += 1
          print(f"Row {r + 1}: {free} free")
    """,
            out="Row 1: 1 free\nRow 2: 3 free\nRow 3: 3 free",
            label="moved",
        ),
        p(
            "Row 2 would wrongly show 3 (1 from row 1 + 2 of its own), and row 3 would also show 3. This is the accumulator-reset pattern: reset a per-group counter at the start of each group."
        ),
    ],
    marks=[
        ("(a) three row lines", 5),
        ("(a) <code>(0, 1)</code> for the first free seat", 3),
        ("(b) 9 with the 3 × 3 reason", 4),
        ("(c) reset per row explained", 4),
        ("(c) correct wrong output 1, 3, 3", 4),
    ],
    mistakes=[
        "Writing <code>(1, 2)</code> as the first seat: that is the human numbering, but the program stores indexes.",
        "Thinking <code>first</code> ends up as the last free seat: the <code>is None</code> test protects it.",
    ],
)

problem(
    "trace-match",
    "trace",
    [5],
    10,
    "The smart thermostat",
    intro=["A thermostat receives commands as tuples and uses <code>match</code> to decide what to do."],
    code="""
    temp = 20
    commands = [("up", 3), ("down", 1), ("set", 25), ("off",), ("up", -2)]
    for cmd in commands:
        match cmd:
            case ("up", n) if n > 0:
                temp += n
            case ("down", n):
                temp -= n
            case ("set", value):
                temp = value
            case _:
                print("ignored:", cmd)
        print(temp)  # TRACE
  """,
    code_check=dict(out="23\n22\n25\nignored: ('off',)\n25\nignored: ('up', -2)\n25"),
    parts=[
        "(a) Write the exact output. <b>(10 pts)</b>",
        '(b) Explain why <code>("up", -2)</code> is ignored even though its first item is <code>"up"</code>. <b>(5 pts)</b>',
        "(c) Explain what the <code>case _:</code> line does and what happens if it is removed. <b>(5 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      temp = 20
      commands = [("up", 3), ("down", 1), ("set", 25), ("off",), ("up", -2)]
      for cmd in commands:
          match cmd:
              case ("up", n) if n > 0:
                  temp += n
              case ("down", n):
                  temp -= n
              case ("set", value):
                  temp = value
              case _:
                  print("ignored:", cmd)
          print(temp)
    """,
            out="23\n22\n25\nignored: ('off',)\n25\nignored: ('up', -2)\n25",
        ),
        trace(
            """
      temp = 20
      commands = [("up", 3), ("down", 1), ("set", 25), ("off",), ("up", -2)]
      for cmd in commands:
          match cmd:
              case ("up", n) if n > 0:
                  temp += n
              case ("down", n):
                  temp -= n
              case ("set", value):
                  temp = value
              case _:
                  pass
          temp = temp  # TRACE
    """,
            ["cmd", "temp"],
            [
                ["('up', 3)", "23"],
                ["('down', 1)", "22"],
                ["('set', 25)", "25"],
                ["('off',)", "25"],
                ["('up', -2)", "25"],
            ],
        ),
        p(
            "Note that <code>print(temp)</code> runs after <b>every</b> command, including the ignored ones, because it is outside the <code>match</code>."
        ),
        h("(b) The guard"),
        p(
            '<code>case ("up", n) if n &gt; 0</code> has a <b>guard</b>. The shape matches (n becomes −2), but the guard <code>n &gt; 0</code> is False, so that case is skipped. '
            'No other case fits a tuple starting with "up", so it falls through to <code>case _</code>.'
        ),
        h("(c) The wildcard"),
        p(
            "<code>_</code> matches anything, like <code>else</code>. Cases are tried top to bottom and only the first match runs. "
            'Without it, <code>("off",)</code> and <code>("up", -2)</code> would match nothing, so <b>nothing</b> would happen for them (no error): only <code>print(temp)</code> would print 25.'
        ),
    ],
    marks=[
        ("(a) 23, 22, 25", 4),
        ("(a) both ignored lines", 3),
        ("(a) temp printed after every command (7 lines)", 3),
        ("(b) the guard n > 0 fails", 5),
        ("(c) _ matches anything / acts like else", 3),
        ("(c) no error without it", 2),
    ],
    mistakes=[
        "Leaving out the 25 after each ignored line: <code>print(temp)</code> is outside the <code>match</code>.",
        "Thinking <code>match</code> raises an error when nothing matches. It just does nothing.",
    ],
)

problem(
    "trace-regex",
    "trace",
    [2],
    15,
    "The lab sample log",
    intro=[
        "A lab exports a log of samples. A regular expression pulls out the sample ID, the temperature and the status."
    ],
    code="""
    import re
    log = "S-101 temp=21.5C PASS; S-102 temp=8C FAIL; S-103 temp=19.0C PASS"
    rows = re.findall(r"(S-\\d+) temp=(\\d+(?:\\.\\d+)?)C (PASS|FAIL)", log)
    print(len(rows), rows[1])
    total = 0
    for sid, t, status in rows:
        if status == "PASS":
            total += float(t)
    print(f"{total:.1f}")
    print(re.sub(r"\\d", "#", rows[0][0]))
  """,
    code_check=dict(out="3 ('S-102', '8', 'FAIL')\n40.5\nS-###"),
    parts=[
        "(a) Write the exact output. <b>(9 pts)</b>",
        "(b) Explain why <code>findall</code> gives a list of tuples here, and why <code>float(t)</code> is needed. <b>(6 pts)</b>",
        "(c) Explain each part of the pattern <code>(S-\\d+)</code>. <b>(5 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      import re
      log = "S-101 temp=21.5C PASS; S-102 temp=8C FAIL; S-103 temp=19.0C PASS"
      rows = re.findall(r"(S-\\d+) temp=(\\d+(?:\\.\\d+)?)C (PASS|FAIL)", log)
      print(len(rows), rows[1])
      total = 0
      for sid, t, status in rows:
          if status == "PASS":
              total += float(t)
      print(f"{total:.1f}")
      print(re.sub(r"\\d", "#", rows[0][0]))
    """,
            out="3 ('S-102', '8', 'FAIL')\n40.5\nS-###",
        ),
        ul(
            [
                "There are 3 matches. <code>rows[1]</code> is the second one: <code>('S-102', '8', 'FAIL')</code>.",
                "Only the PASS rows are added: 21.5 + 19.0 = 40.5, shown with one decimal.",
                "<code>rows[0][0]</code> is <code>'S-101'</code>; <code>re.sub</code> replaces each digit with <code>#</code>.",
            ]
        ),
        h("(b) Tuples and float()"),
        ul(
            [
                "When a pattern has <b>more than one capturing group</b>, <code>findall</code> returns one tuple per match, holding each group's text. Three groups → tuples of 3, which the <code>for</code> loop unpacks into <code>sid, t, status</code>. (<code>(?:...)</code> is a non-capturing group, so it does not add a fourth item.)",
                "Everything regex captures is a <b>string</b>. <code>'21.5' + '19.0'</code> would not add numbers, so <code>float(t)</code> converts first.",
            ]
        ),
        h("(c) The pattern (S-\\d+)"),
        table(
            [
                ["Piece", "Meaning"],
                ["<code>( )</code>", "a capturing group: this part is returned"],
                ["<code>S-</code>", "the literal characters S and -"],
                ["<code>\\d</code>", "one digit"],
                ["<code>+</code>", "one or more of the thing before it, so \\d+ is a whole number like 101"],
            ]
        ),
    ],
    marks=[
        ("(a) <code>3 ('S-102', '8', 'FAIL')</code>", 3),
        ("(a) <code>40.5</code>", 3),
        ("(a) <code>S-###</code>", 3),
        ("(b) groups → tuples", 3),
        ("(b) captured text is str", 3),
        ("(c) group, literal, \\d, +", 5),
    ],
    mistakes=[
        "Adding the FAIL sample too (48.5).",
        "Writing <code>8.0</code> in the tuple: the captured text is exactly <code>'8'</code>.",
    ],
)

problem(
    "trace-files",
    "trace",
    [8],
    15,
    "The gym check-in file",
    intro=["A gym writes check-ins to a text file, adds one more later, then reads the file back."],
    code="""
    with open("checkins.txt", "w", encoding="utf-8") as f:
        f.write("Ava|3\\n")
        f.write("Ben|5\\n")
    with open("checkins.txt", "a", encoding="utf-8") as f:
        f.write("Cy|2\\n")
    with open("checkins.txt", "w", encoding="utf-8") as f:
        f.write("Dee|4\\n")
    with open("checkins.txt", "a", encoding="utf-8") as f:
        f.write("Eli|1\\n")

    total = 0
    with open("checkins.txt", encoding="utf-8") as f:
        for line in f:
            name, n = line.strip().split("|")
            total += int(n)
            print(name, end=" ")
    print(total)
  """,
    code_check=dict(out="Dee Eli 5"),
    parts=[
        "(a) Write the exact output. <b>(6 pts)</b>",
        "(b) Write what the file <code>checkins.txt</code> contains at the end. Explain what happened to Ava, Ben and Cy. <b>(8 pts)</b>",
        "(c) Why are <code>.strip()</code> and <code>int()</code> needed when reading? <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      with open("checkins.txt", "w", encoding="utf-8") as f:
          f.write("Ava|3\\n")
          f.write("Ben|5\\n")
      with open("checkins.txt", "a", encoding="utf-8") as f:
          f.write("Cy|2\\n")
      with open("checkins.txt", "w", encoding="utf-8") as f:
          f.write("Dee|4\\n")
      with open("checkins.txt", "a", encoding="utf-8") as f:
          f.write("Eli|1\\n")

      total = 0
      with open("checkins.txt", encoding="utf-8") as f:
          for line in f:
              name, n = line.strip().split("|")
              total += int(n)
              print(name, end=" ")
      print(total)
    """,
            out="Dee Eli 5",
            checks=["open('checkins.txt').read() == 'Dee|4\\nEli|1\\n'"],
        ),
        h("(b) The file at the end"),
        code("""
      Dee|4
      Eli|1
    """),
        ol(
            [
                'First <code>"w"</code>: creates the file with Ava and Ben.',
                '<code>"a"</code>: adds Cy at the end → Ava, Ben, Cy.',
                'Second <code>"w"</code>: <b>erases everything</b> and writes Dee. Ava, Ben and Cy are gone.',
                '<code>"a"</code>: adds Eli → Dee, Eli.',
            ]
        ),
        h("(c) strip() and int()"),
        ul(
            [
                "Each line read from a file ends with <code>\\n</code>. Without <code>strip()</code>, <code>n</code> would be <code>'4\\n'</code>. <code>int()</code> happens to accept that, but if the last field were a name it would keep the line break, so always strip lines you read.",
                "Everything read from a text file is a <b>string</b>. <code>total += '4'</code> would raise TypeError, so <code>int(n)</code> converts it to a number.",
            ]
        ),
    ],
    marks=[
        ("(a) <code>Dee Eli 5</code> on one line", 6),
        ("(b) file contents Dee, Eli", 4),
        ("(b) 'w' erases, 'a' appends", 4),
        ("(c) strip removes the newline", 3),
        ("(c) file text is str; int() converts", 3),
    ],
    mistakes=[
        'Listing all five names: the second <code>"w"</code> wipes the file.',
        'Printing each name on its own line: <code>end=" "</code> keeps them on one line, and the total follows.',
    ],
)

# ================================================================ 2. Find and fix the bugs
problem(
    "bugs-average",
    "bugs",
    [1, 2, 5],
    15,
    "The average temperature",
    intro=[
        "This program should read 3 temperatures typed by the user (one per line) and print their average with one decimal, like <code>Average: 21.5</code>. "
        "With the input 20, 22 and 22.5 it should print <code>Average: 21.5</code>. It has <b>three</b> bugs."
    ],
    code="""
    total = 0
    for i in range(1, 3):
        t = input()
        total = total + t
    average = total / 3
    print(f"Average: {average:.1}")
  """,
    code_check=dict(raises="TypeError", stdin="20\n22\n22.5\n"),
    parts=[
        "(a) Find the three bugs. For each, give the line and explain what goes wrong. <b>(12 pts)</b>",
        "(b) Write the corrected program. <b>(8 pts)</b>",
    ],
    answer=[
        h("(a) The bugs"),
        table(
            [
                ["Line", "Bug", "Effect"],
                [
                    "<code>for i in range(1, 3):</code>",
                    "<code>range(1, 3)</code> is 1, 2: only <b>2</b> passes",
                    "only two temperatures are read",
                ],
                [
                    "<code>total = total + t</code>",
                    "<code>input()</code> returns a <b>str</b>",
                    "<code>0 + '20'</code> raises TypeError",
                ],
                [
                    "<code>{average:.1}</code>",
                    "missing the <code>f</code>: <code>.1</code> means 1 significant digit",
                    "would print <code>2e+01</code> instead of <code>21.5</code>",
                ],
            ]
        ),
        p("As written, the program stops at once with the TypeError:"),
        prog(
            """
      total = 0
      for i in range(1, 3):
          t = input()
          total = total + t
      average = total / 3
      print(f"Average: {average:.1}")
    """,
            raises="TypeError",
            stdin="20\n22\n22.5\n",
            label="buggy",
        ),
        h("(b) Fixed program"),
        prog(
            """
      total = 0
      for i in range(3):
          t = float(input())
          total = total + t
      average = total / 3
      print(f"Average: {average:.1f}")
    """,
            out="Average: 21.5",
            stdin="20\n22\n22.5\n",
            label="fixed",
        ),
        p(
            "<code>float()</code> (not <code>int()</code>) is needed because 22.5 has a decimal point: <code>int('22.5')</code> would raise ValueError."
        ),
    ],
    marks=[
        ("range off by one, with explanation", 4),
        ("input is str → TypeError", 4),
        ("format spec needs f", 4),
        ("corrected program prints <code>Average: 21.5</code>", 8),
    ],
    mistakes=[
        "Fixing the input with <code>int()</code>: 22.5 is not a whole number.",
        "Changing <code>range(1, 3)</code> to <code>range(1, 4)</code> also works, but <code>range(3)</code> is the usual way.",
    ],
)

problem(
    "bugs-shop-dict",
    "bugs",
    [4, 5],
    15,
    "The shop restock",
    intro=[
        "A shop keeps its stock in a dictionary. The program should sell items from an order list, skip items it does not sell, "
        "and print the stock afterwards without changing the original <code>STOCK</code> dictionary. It has <b>three</b> bugs."
    ],
    code="""
    STOCK = {"pen": 5, "pad": 2, "ink": 0}
    order = ["pen", "pad", "glue", "pad", "pad"]

    stock = STOCK
    sold = 0
    for item in order:
        if stock[item] >= 0:
            stock[item] -= 1
            sold += 1
    print(sold, stock)
    print(STOCK)
  """,
    code_check=dict(raises="KeyError"),
    parts=[
        "(a) Find the three bugs and explain what each one causes. <b>(12 pts)</b>",
        "(b) Write the corrected program and its output. <b>(8 pts)</b>",
    ],
    answer=[
        h("(a) The bugs"),
        ol(
            [
                "<code>stock = STOCK</code> does <b>not</b> copy the dictionary; both names refer to the same object, so selling would also change <code>STOCK</code>. Use <code>STOCK.copy()</code>.",
                '<code>stock[item]</code> for <code>"glue"</code> raises <b>KeyError</b>, because glue is not a key. Check <code>item in stock</code> first.',
                '<code>stock[item] &gt;= 0</code> lets an item be sold when <b>0</b> are left, so the third <code>"pad"</code> would push pad to −1 (and ink could be sold at 0 too). It must be <code>&gt; 0</code>.',
            ]
        ),
        p("As written, it crashes when it reaches glue:"),
        prog(
            """
      STOCK = {"pen": 5, "pad": 2, "ink": 0}
      order = ["pen", "pad", "glue", "pad", "pad"]

      stock = STOCK
      sold = 0
      for item in order:
          if stock[item] >= 0:
              stock[item] -= 1
              sold += 1
      print(sold, stock)
      print(STOCK)
    """,
            raises="KeyError",
            label="buggy",
        ),
        h("(b) Fixed program"),
        prog(
            """
      STOCK = {"pen": 5, "pad": 2, "ink": 0}
      order = ["pen", "pad", "glue", "pad", "pad"]

      stock = STOCK.copy()
      sold = 0
      for item in order:
          if item in stock and stock[item] > 0:
              stock[item] -= 1
              sold += 1
      print(sold, stock)
      print(STOCK)
    """,
            out="3 {'pen': 4, 'pad': 0, 'ink': 0}\n{'pen': 5, 'pad': 2, 'ink': 0}",
            label="fixed",
        ),
        p(
            "<code>and</code> stops early: when <code>item in stock</code> is False, Python never evaluates <code>stock[item]</code>, so there is no KeyError. "
            "The order of the two tests matters."
        ),
    ],
    marks=[
        ("alias instead of copy", 4),
        ("KeyError on glue, check with in", 4),
        ("&gt;= 0 allows negative stock", 4),
        ("corrected program with correct output", 8),
    ],
    mistakes=[
        "Writing <code>stock[item] &gt; 0 and item in stock</code>: the KeyError still happens because the left side runs first.",
        "Thinking <code>stock = STOCK</code> makes a copy. Only <code>.copy()</code> (or <code>dict(STOCK)</code>) does.",
    ],
)

problem(
    "bugs-function",
    "bugs",
    [6],
    15,
    "The shipping cost function",
    intro=[
        "<code>shipping(weight, express=False)</code> should <b>return</b> the cost: $5 for parcels up to 2 kg; above that, $5 plus $2 for every kg over 2. Express adds $10. "
        "The last line should print <code>5 11 21</code>. The program has <b>three</b> bugs."
    ],
    code="""
    def shipping(weight, express=False):
        if weight <= 2:
            cost = 5
        else:
            cost = 5 + weight * 2
        if express:
            cost + 10
        print(cost)

    a = shipping(2)
    b = shipping(5)
    c = shipping(5, express=True)
    print(a, b, c)
  """,
    code_check=dict(out="5\n15\n15\nNone None None"),
    parts=[
        "(a) Write what the program prints now. <b>(5 pts)</b>",
        "(b) Find the three bugs and explain what each one causes. <b>(9 pts)</b>",
        "(c) Write the corrected function. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Current output"),
        prog(
            """
      def shipping(weight, express=False):
          if weight <= 2:
              cost = 5
          else:
              cost = 5 + weight * 2
          if express:
              cost + 10
          print(cost)

      a = shipping(2)
      b = shipping(5)
      c = shipping(5, express=True)
      print(a, b, c)
    """,
            out="5\n15\n15\nNone None None",
            label="buggy",
        ),
        p(
            "Each call <b>prints</b> its cost (5, 15, 15) and then returns <code>None</code>, so the last line prints three Nones."
        ),
        h("(b) The bugs"),
        ol(
            [
                "<code>cost = 5 + weight * 2</code> charges $2 for <b>every</b> kg, not just the kg over 2. For 5 kg it gives 15 instead of 11. It should be <code>5 + (weight - 2) * 2</code>.",
                "<code>cost + 10</code> works out a value and throws it away, so express costs nothing extra. It must be <code>cost += 10</code>.",
                "The function <b>prints</b> instead of <b>returning</b>. Without <code>return</code>, a function gives back <code>None</code>, so <code>a</code>, <code>b</code> and <code>c</code> are all <code>None</code>.",
            ]
        ),
        h("(c) Fixed function"),
        prog(
            """
      def shipping(weight, express=False):
          if weight <= 2:
              cost = 5
          else:
              cost = 5 + (weight - 2) * 2
          if express:
              cost += 10
          return cost

      a = shipping(2)
      b = shipping(5)
      c = shipping(5, express=True)
      print(a, b, c)
    """,
            out="5 11 21",
            label="fixed",
        ),
        p("Check: 5 kg is 3 kg over, so 5 + 3 × 2 = 11; express adds 10 → 21."),
    ],
    marks=[
        ("(a) correct current output (4 lines)", 5),
        ("formula charges every kg", 3),
        ("cost + 10 not saved", 3),
        ("print instead of return → None", 3),
        ("(c) corrected function", 6),
    ],
    mistakes=[
        "Writing <code>5 15 15</code> for the last line of (a): the function returns None, it does not return what it printed.",
        "Fixing the formula as <code>5 + weight - 2 * 2</code>: without brackets, <code>*</code> happens first.",
    ],
)

problem(
    "bugs-while-queue",
    "bugs",
    [5],
    15,
    "The café order queue",
    intro=[
        "A café serves orders from a list. An empty string is a cancelled order and must be skipped. "
        "The program should print how many orders were served (3 here). Instead, it never finishes. It has <b>two</b> bugs."
    ],
    code="""
    orders = ["tea", "", "cake", "", "tea"]
    i = 0
    served = 0
    while i <= len(orders):
        item = orders[i]
        if item == "":
            continue
        served += 1
        i += 1
    print(served)
  """,
    code_check=dict(hangs=True),
    parts=[
        "(a) Explain exactly why the program never finishes. Which value of <code>i</code> does it get stuck on? <b>(7 pts)</b>",
        "(b) There is a second bug that would only show up once the first is fixed. Find it and say which error it would cause. <b>(6 pts)</b>",
        "(c) Write the corrected loop. <b>(7 pts)</b>",
    ],
    answer=[
        h("(a) The endless loop"),
        p(
            'Trace it: <code>i = 0</code> → "tea", served 1, <code>i</code> → 1. Then <code>i = 1</code> → "" → <code>continue</code>. '
            "<code>continue</code> jumps straight back to the <code>while</code> test, <b>skipping <code>i += 1</code></b>. So <code>i</code> stays 1, the same empty order is read again, and again, forever. "
            "It is stuck at <b>i = 1</b>."
        ),
        h("(b) The hidden IndexError"),
        p(
            "<code>while i &lt;= len(orders)</code> allows <code>i = 5</code>, but the last index is 4. <code>orders[5]</code> would raise <b>IndexError</b>. The test must be <code>i &lt; len(orders)</code>."
        ),
        prog(
            """
      orders = ["tea", "", "cake", "", "tea"]
      i = 0
      served = 0
      while i <= len(orders):
          item = orders[i]
          i += 1
          if item == "":
              continue
          served += 1
      print(served)
    """,
            raises="IndexError",
            label="half fixed",
        ),
        h("(c) Corrected loop"),
        prog(
            """
      orders = ["tea", "", "cake", "", "tea"]
      i = 0
      served = 0
      while i < len(orders):
          item = orders[i]
          i += 1
          if item == "":
              continue
          served += 1
      print(served)
    """,
            out="3",
            label="fixed",
        ),
        p(
            "The rule from the course labs: in a <code>while</code> loop over a queue, <b>read the item and move the index immediately</b>, before any <code>continue</code>."
        ),
    ],
    marks=[
        ("(a) continue skips i += 1", 4),
        ("(a) stuck at i = 1", 3),
        ("(b) &lt;= reaches index 5 → IndexError", 6),
        ("(c) i += 1 moved up", 4),
        ("(c) &lt; instead of &lt;=", 3),
    ],
    mistakes=[
        "Saying the loop is endless because of the <code>&lt;=</code>. That causes an IndexError, not an endless loop.",
        "Fixing (a) by adding a second <code>i += 1</code> inside the <code>if</code>: it works, but moving the single increment up is cleaner and can't be forgotten.",
    ],
)

problem(
    "bugs-regex-paid",
    "bugs",
    [2],
    15,
    "The paid invoices total",
    intro=[
        "The program should add up the amounts of the <b>PAID</b> invoices only and print <code>Paid total: $16.75</code>. It has <b>three</b> bugs."
    ],
    code="""
    import re
    records = ["A1 | PAID | $12.50", "A2 | UNPAID | $8.00", "A3 | PAID | $4.25"]
    total = 0
    for r in records:
        if "PAID" in r:
            m = re.search(r"$(\\d+\\.\\d+)", r)
            total += m.group(1)
    print(f"Paid total: ${total:.2f}")
  """,
    code_check=dict(raises="AttributeError"),
    parts=[
        "(a) The program stops with an error on the first record. Name the error and explain why it happens. <b>(6 pts)</b>",
        "(b) Find the other two bugs and explain what each would do. <b>(8 pts)</b>",
        "(c) Write the corrected loop. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) AttributeError"),
        prog(
            """
      import re
      records = ["A1 | PAID | $12.50", "A2 | UNPAID | $8.00", "A3 | PAID | $4.25"]
      total = 0
      for r in records:
          if "PAID" in r:
              m = re.search(r"$(\\d+\\.\\d+)", r)
              total += m.group(1)
      print(f"Paid total: ${total:.2f}")
    """,
            raises="AttributeError",
            label="buggy",
        ),
        p(
            "In a regex, <code>$</code> means <b>end of the text</b>. The pattern asks for digits <i>after</i> the end, which can never match, so <code>re.search</code> returns <code>None</code>. "
            "<code>None.group(1)</code> then raises <b>AttributeError</b>. To match a real dollar sign, escape it: <code>\\$</code>."
        ),
        h("(b) The other bugs"),
        ol(
            [
                '<code>"PAID" in r</code> is also True for <code>"UNPAID"</code>, because PAID is inside UNPAID. The $8.00 would be counted. Check <code>"| PAID |"</code> with the bars.',
                "<code>m.group(1)</code> is a <b>string</b> like <code>'12.50'</code>. <code>0 + '12.50'</code> raises TypeError. Convert with <code>float(m.group(1))</code>.",
            ]
        ),
        h("(c) Corrected loop"),
        prog(
            """
      import re
      records = ["A1 | PAID | $12.50", "A2 | UNPAID | $8.00", "A3 | PAID | $4.25"]
      total = 0
      for r in records:
          if "| PAID |" in r:
              m = re.search(r"\\$(\\d+\\.\\d+)", r)
              total += float(m.group(1))
      print(f"Paid total: ${total:.2f}")
    """,
            out="Paid total: $16.75",
            label="fixed",
        ),
    ],
    marks=[
        ("(a) AttributeError", 2),
        ("(a) $ is an anchor, search returns None", 4),
        ("(b) PAID inside UNPAID", 4),
        ("(b) group is str → float()", 4),
        ("(c) corrected loop", 6),
    ],
    mistakes=[
        "Escaping the dot but not the dollar sign: the anchor is the real problem.",
        "Using <code>int()</code> on <code>'12.50'</code>: that raises ValueError.",
    ],
)

problem(
    "bugs-json",
    "bugs",
    [8],
    10,
    "Saving scores as JSON",
    intro=[
        "The program should save the scores to <code>scores.json</code>, load them back and print <code>90 points</code>. It has <b>three</b> bugs."
    ],
    code="""
    import json
    scores = {"ana": 90, "ben": 72}
    with open("scores.json", "r") as f:
        json.dump(scores, f)
    with open("scores.json") as f:
        data = json.load(f)
    print(data["Ana"] + " points")
  """,
    code_check=dict(raises="FileNotFoundError"),
    parts=[
        "(a) Find the three bugs. For each, name the error it causes and explain it. <b>(12 pts)</b>",
        "(b) Write the corrected program. <b>(8 pts)</b>",
    ],
    answer=[
        h("(a) The bugs, in the order Python would hit them"),
        table(
            [
                ["Bug", "Error", "Why"],
                [
                    '<code>open("scores.json", "r")</code> for writing',
                    "FileNotFoundError",
                    '<code>"r"</code> only reads, and the file does not exist yet. Writing needs <code>"w"</code>.',
                ],
                ['<code>data["Ana"]</code>', "KeyError", 'Keys are case-sensitive: the key is <code>"ana"</code>.'],
                [
                    '<code>data["ana"] + " points"</code>',
                    "TypeError",
                    "90 is an int; you can't <code>+</code> an int and a str. Use an f-string.",
                ],
            ]
        ),
        prog(
            """
      import json
      scores = {"ana": 90, "ben": 72}
      with open("scores.json", "r") as f:
          json.dump(scores, f)
    """,
            raises="FileNotFoundError",
            label="buggy",
        ),
        h("(b) Corrected program"),
        prog(
            """
      import json
      scores = {"ana": 90, "ben": 72}
      with open("scores.json", "w", encoding="utf-8") as f:
          json.dump(scores, f)
      with open("scores.json", encoding="utf-8") as f:
          data = json.load(f)
      print(f"{data['ana']} points")
    """,
            out="90 points",
            label="fixed",
        ),
        p(
            "<code>json.load</code> gives back a real dictionary with the int 90 (JSON keeps numbers as numbers), which is why the f-string is the clean fix."
        ),
    ],
    marks=[
        ("mode r → FileNotFoundError", 4),
        ("Ana → KeyError", 4),
        ("int + str → TypeError", 4),
        ("corrected program", 8),
    ],
    mistakes=[
        'Using <code>"a"</code> to write JSON: appending a second dictionary to a JSON file makes it invalid the next time.'
    ],
)

problem(
    "bugs-try",
    "bugs",
    [7],
    10,
    "The safe divide function",
    intro=[
        "<code>safe_divide(a, b)</code> should return <code>a / b</code>, or print <code>Cannot divide by zero</code> and return <code>None</code> when <code>b</code> is 0. "
        "Expected output: <code>5.0</code>, then the message, then <code>None</code>. It has <b>two</b> bugs."
    ],
    code="""
    def safe_divide(a, b):
        try:
            result = a / b
        except ValueError:
            print("Cannot divide by zero")
        return result

    print(safe_divide(10, 2))
    print(safe_divide(5, 0))
  """,
    code_check=dict(out="5.0", raises="ZeroDivisionError"),
    parts=[
        "(a) What happens when the program runs? <b>(5 pts)</b>",
        "(b) Find both bugs. For the second one, say which error would appear once the first is fixed. <b>(9 pts)</b>",
        "(c) Write the corrected function. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) What happens"),
        prog(
            """
      def safe_divide(a, b):
          try:
              result = a / b
          except ValueError:
              print("Cannot divide by zero")
          return result

      print(safe_divide(10, 2))
      print(safe_divide(5, 0))
    """,
            out="5.0",
            raises="ZeroDivisionError",
            label="buggy",
        ),
        p(
            "The first call works. The second raises <b>ZeroDivisionError</b>, which the <code>except ValueError</code> does not catch, so the program stops."
        ),
        h("(b) The bugs"),
        ol(
            [
                "Wrong exception type: dividing by zero raises <code>ZeroDivisionError</code>, not <code>ValueError</code>. Only a matching <code>except</code> runs.",
                "Even with the right type, <code>result</code> is never set when the division fails, so <code>return result</code> raises <b>UnboundLocalError</b>.",
            ]
        ),
        prog(
            """
      def safe_divide(a, b):
          try:
              result = a / b
          except ZeroDivisionError:
              print("Cannot divide by zero")
          return result

      print(safe_divide(5, 0))
    """,
            out="Cannot divide by zero",
            raises="UnboundLocalError",
            label="half fixed",
        ),
        h("(c) Corrected function"),
        prog(
            """
      def safe_divide(a, b):
          try:
              result = a / b
          except ZeroDivisionError:
              print("Cannot divide by zero")
              return None
          return result

      print(safe_divide(10, 2))
      print(safe_divide(5, 0))
    """,
            out="5.0\nCannot divide by zero\nNone",
            label="fixed",
        ),
    ],
    marks=[
        ("(a) 5.0 then ZeroDivisionError stops it", 5),
        ("(b) wrong exception type", 4),
        ("(b) result unset → UnboundLocalError", 5),
        ("(c) corrected function", 6),
    ],
    mistakes=["Catching everything with a bare <code>except:</code> hides other mistakes; name the error you expect."],
)

problem(
    "bugs-remove-loop",
    "bugs",
    [3],
    10,
    "Cleaning sensor readings",
    intro=[
        "A sensor sometimes reports negative readings, which are errors. The program should remove them and print the average of the rest with two decimals: "
        "<code>Average: 6.50</code>. It has <b>two</b> bugs."
    ],
    code="""
    readings = [5, -2, -3, 8, -1]
    for r in readings:
        if r < 0:
            readings.remove(r)
    print(readings)
    print("Average:", sum(readings) / len(readings))
  """,
    code_check=dict(out="[5, -3, 8]\nAverage: 3.3333333333333335"),
    parts=[
        "(a) Write what it prints now. <b>(6 pts)</b>",
        "(b) Explain why −3 is still in the list. <b>(8 pts)</b>",
        "(c) Write a corrected version (a list comprehension is the simplest fix). <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Current output"),
        prog(
            """
      readings = [5, -2, -3, 8, -1]
      for r in readings:
          if r < 0:
              readings.remove(r)
      print(readings)
      print("Average:", sum(readings) / len(readings))
    """,
            out="[5, -3, 8]\nAverage: 3.3333333333333335",
            label="buggy",
        ),
        h("(b) Why −3 survives"),
        ol(
            [
                "The <code>for</code> loop walks through the list by position: 0, 1, 2, …",
                "Position 1 is −2, which is removed. Everything after it shifts left one place, so −3 moves into position 1.",
                "The loop moves on to position 2, which is now 8. <b>−3 was skipped</b> without ever being checked.",
                "−1 is checked and removed normally.",
            ]
        ),
        p("Rule: don't add or remove items from a list while looping over that same list. Build a new list instead."),
        h("(c) Corrected"),
        prog(
            """
      readings = [5, -2, -3, 8, -1]
      clean = [r for r in readings if r >= 0]
      print(clean)
      print(f"Average: {sum(clean) / len(clean):.2f}")
    """,
            out="[5, 8]\nAverage: 6.50",
            label="fixed",
        ),
        p("The second bug was the formatting: the task asked for two decimals, so <code>:.2f</code> is needed."),
    ],
    marks=[
        ("(a) both lines", 6),
        ("(b) removing shifts items left", 4),
        ("(b) the loop skips the next item", 4),
        ("(c) new list + :.2f", 6),
    ],
    mistakes=["Expecting <code>[5, 8]</code> from the original code.", "Forgetting the two-decimal format."],
)

# ================================================================ 3. Write it on paper
problem(
    "write-boxes",
    "write",
    [1, 6],
    10,
    "Packing water bottles",
    intro=["A charity run has <code>950</code> water bottles. Each box holds <code>24</code>."],
    parts=[
        "(a) Write a function <code>boxes_needed(items, per_box)</code> that <b>returns</b> three values: the number of full boxes, the bottles left over, and the total boxes to order (one extra box only if there are leftovers). Use <code>//</code> and <code>%</code>. <b>(12 pts)</b>",
        "(b) Call it for 950 bottles and print <code>Full: 39, Left: 14, Order: 40</code> using an f-string. <b>(4 pts)</b>",
        "(c) What would it return for 48 bottles? Explain. <b>(4 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      def boxes_needed(items, per_box):
          full = items // per_box        # whole boxes
          left = items % per_box         # bottles that don't fill a box
          total = full
          if left > 0:                   # one more box only for leftovers
              total += 1
          return full, left, total

      full, left, total = boxes_needed(950, 24)
      print(f"Full: {full}, Left: {left}, Order: {total}")
    """,
            out="Full: 39, Left: 14, Order: 40",
            checks=["boxes_needed(48, 24) == (2, 0, 2)", "boxes_needed(1, 24) == (0, 1, 1)"],
        ),
        ul(
            [
                "<code>950 // 24 = 39</code> because 39 × 24 = 936.",
                "<code>950 % 24 = 14</code> because 950 − 936 = 14.",
                "Returning three values returns a tuple, which is unpacked into three names.",
            ]
        ),
        h("(c) 48 bottles"),
        p("<code>(2, 0, 2)</code>: 48 // 24 = 2, 48 % 24 = 0, and since nothing is left over no extra box is added."),
        p("A one-line alternative for the total is <code>total = full + (1 if left &gt; 0 else 0)</code>."),
    ],
    marks=[
        ("uses // for full boxes", 3),
        ("uses % for leftovers", 3),
        ("extra box only when left &gt; 0", 3),
        ("returns all three values", 3),
        ("(b) correct f-string output", 4),
        ("(c) (2, 0, 2) explained", 4),
    ],
    mistakes=[
        "Always adding 1 box: 48 bottles would wrongly need 3.",
        "Printing inside the function instead of returning.",
    ],
)

problem(
    "write-username",
    "write",
    [2],
    10,
    "Usernames from full names",
    intro=[
        "A sign-up form reads a full name typed by the user, for example <code>  ada   lovelace </code> (extra spaces are possible)."
    ],
    parts=[
        "(a) Write a program that reads the name with <code>input()</code> and prints <code>Initials: A.L.</code> and <code>Username: alovelace</code> (first letter of the first name + the whole last name, lowercase). <b>(14 pts)</b>",
        '(b) Explain why <code>split()</code> with no argument is better here than <code>split(" ")</code>. <b>(6 pts)</b>',
    ],
    answer=[
        h("(a) Model answer"),
        prog(
            """
      full = input()
      parts = full.split()                 # handles extra spaces
      first = parts[0]
      last = parts[-1]
      initials = f"{first[0].upper()}.{last[0].upper()}."
      username = (first[0] + last).lower()
      print(f"Initials: {initials}")
      print(f"Username: {username}")
    """,
            out="Initials: A.L.\nUsername: alovelace",
            stdin="  ada   lovelace \n",
        ),
        ul(
            [
                "<code>parts[-1]</code> takes the last word, so a middle name would not break it.",
                "<code>first[0]</code> is the first character; <code>.upper()</code> / <code>.lower()</code> return new strings.",
            ]
        ),
        h('(b) split() vs split(" ")'),
        prog(
            """
      print("  ada   lovelace ".split())
      print("  ada   lovelace ".split(" "))
    """,
            out="['ada', 'lovelace']\n['', '', 'ada', '', '', 'lovelace', '']",
            label="split compare",
        ),
        p(
            "<code>split()</code> treats any run of whitespace as one separator and ignores spaces at the ends. <code>split(\" \")</code> splits at <b>every single space</b>, so extra spaces create empty strings and <code>parts[0]</code> would be <code>''</code>."
        ),
    ],
    marks=[
        ("reads input and splits", 3),
        ("initials with upper and dots", 4),
        ("username lowercase", 4),
        ("exact output format", 3),
        ("(b) empty strings explained", 6),
    ],
    mistakes=[
        "Using <code>parts[1]</code> for the last name: breaks if the user types a middle name.",
        "Forgetting to lowercase the username.",
    ],
)

problem(
    "write-regex-emails",
    "write",
    [2],
    15,
    "Contact list cleanup",
    intro=[
        "A club has its contacts in one messy string:",
        '<code>text = "Ava: ava.k@txstate.edu, Ben: ben22@gmail.com; Cy: cy@txstate.edu"</code>',
    ],
    parts=[
        "(a) Use <code>re.findall</code> with a capturing group to make a list of the email <b>domains</b> (the part after @). <b>(8 pts)</b>",
        "(b) Count how many contacts use <code>txstate.edu</code> and print <code>TXST contacts: 2</code>. <b>(6 pts)</b>",
        "(c) Use <code>re.sub</code> to hide every digit in the text with <code>*</code>, and say what <code>ben22</code> becomes. <b>(6 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      import re
      text = "Ava: ava.k@txstate.edu, Ben: ben22@gmail.com; Cy: cy@txstate.edu"

      domains = re.findall(r"[\\w.]+@([\\w.]+)", text)
      print(domains)

      count = 0
      for dom in domains:
          if dom == "txstate.edu":
              count += 1
      print(f"TXST contacts: {count}")

      hidden = re.sub(r"\\d", "*", text)
      print(hidden)
    """,
            out="['txstate.edu', 'gmail.com', 'txstate.edu']\nTXST contacts: 2\nAva: ava.k@txstate.edu, Ben: ben**@gmail.com; Cy: cy@txstate.edu",
        ),
        table(
            [
                ["Piece", "Meaning"],
                ["<code>[\\w.]+</code>", "one or more letters, digits, _ or dots (the name part)"],
                ["<code>@</code>", "the literal @"],
                ["<code>([\\w.]+)</code>", "the domain, captured as group 1"],
            ]
        ),
        ul(
            [
                "With <b>one</b> group, <code>findall</code> returns a list of just that group's text.",
                '<code>domains.count("txstate.edu")</code> is a shorter way to count.',
                "<code>ben22</code> becomes <code>ben**</code>: <code>re.sub</code> replaces <b>every</b> match.",
            ]
        ),
    ],
    marks=[
        ("pattern matches emails", 4),
        ("group captures only the domain", 4),
        ("count loop or .count()", 4),
        ("exact print", 2),
        ("(c) re.sub with \\d", 4),
        ("(c) ben**", 2),
    ],
    mistakes=[
        "Forgetting <code>.</code> inside the class: <code>ava.k</code> would only match from <code>k</code>.",
        'Not using a raw string <code>r"..."</code> for the pattern.',
    ],
)


problem(
    "write-comprehension",
    "write",
    [3],
    10,
    "Above-average readings",
    intro=["Daily rainfall (mm) for a week: <code>rain = [12, 0, 7, 25, 3, 0, 18]</code>"],
    parts=[
        "(a) Compute the average and use a <b>list comprehension</b> to make <code>wet_days</code>: the readings above the average. <b>(8 pts)</b>",
        '(b) Use another list comprehension to make <code>labels</code>: <code>"dry"</code> for 0 and <code>"wet"</code> otherwise. <b>(6 pts)</b>',
        "(c) Print the average with 1 decimal, <code>wet_days</code>, and how many dry days there were. <b>(6 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      rain = [12, 0, 7, 25, 3, 0, 18]
      average = sum(rain) / len(rain)
      wet_days = [r for r in rain if r > average]
      labels = ["dry" if r == 0 else "wet" for r in rain]
      print(f"Average: {average:.1f}")
      print(wet_days)
      print("Dry days:", labels.count("dry"))
    """,
            out="Average: 9.3\n[12, 25, 18]\nDry days: 2",
        ),
        ul(
            [
                "The average is 65 / 7 = 9.2857…, shown as 9.3.",
                "Filter form: <code>[expression for item in list if condition]</code>.",
                "Choose-a-value form: <code>[A if condition else B for item in list]</code>. The <code>if</code>/<code>else</code> goes <b>before</b> the <code>for</code>.",
            ]
        ),
    ],
    marks=[
        ("average with sum/len", 3),
        ("filter comprehension", 5),
        ("ternary comprehension", 6),
        ("prints with :.1f and dry count", 6),
    ],
    mistakes=[
        "Putting <code>if ... else</code> after the <code>for</code>: that is a SyntaxError.",
        "Using <code>//</code> for the average.",
    ],
)

problem(
    "write-dict-group",
    "write",
    [4, 5],
    15,
    "Students per course",
    intro=[
        "Enrolments are a list of (student, course) tuples:",
        '<code>enrol = [("Ava", "CS"), ("Ben", "MATH"), ("Cy", "CS"), ("Dee", "CS"), ("Eli", "MATH"), ("Fay", "BIO")]</code>',
    ],
    parts=[
        "(a) Build a dictionary <code>by_course</code> that maps each course to a list of its students, in the order they appear. <b>(10 pts)</b>",
        "(b) Print one line per course, in alphabetical course order, like <code>CS (3): Ava, Cy, Dee</code>. <b>(6 pts)</b>",
        "(c) Why is a dictionary a better choice here than a list of lists? <b>(4 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      enrol = [("Ava", "CS"), ("Ben", "MATH"), ("Cy", "CS"), ("Dee", "CS"), ("Eli", "MATH"), ("Fay", "BIO")]
      by_course = {}
      for student, course in enrol:
          if course not in by_course:
              by_course[course] = []        # first time we see this course
          by_course[course].append(student)

      for course in sorted(by_course):
          names = by_course[course]
          print(f"{course} ({len(names)}): {', '.join(names)}")
    """,
            out="BIO (1): Fay\nCS (3): Ava, Cy, Dee\nMATH (2): Ben, Eli",
            checks=["by_course == {'CS': ['Ava', 'Cy', 'Dee'], 'MATH': ['Ben', 'Eli'], 'BIO': ['Fay']}"],
        ),
        ul(
            [
                "Tuple unpacking in the <code>for</code> line gives <code>student</code> and <code>course</code> directly.",
                "A new course needs an empty list <b>before</b> appending, otherwise <code>by_course[course].append</code> raises KeyError.",
                "<code>sorted(by_course)</code> sorts the keys; <code>', '.join(names)</code> puts a comma and space <b>between</b> names.",
            ]
        ),
        h("(c) Why a dictionary"),
        p(
            'You look students up <b>by course name</b>. A dictionary goes straight to the key (<code>by_course["CS"]</code>) and keys are unique, so each course appears once. '
            "With a list of lists you would have to search through every entry to find the right course."
        ),
    ],
    marks=[
        ("loop with tuple unpacking", 2),
        ("create empty list for new key", 4),
        ("append student", 4),
        ("sorted keys and exact format with join", 6),
        ("(c) lookup by key / unique keys", 4),
    ],
    mistakes=["Writing <code>by_course[course] = student</code>: that overwrites instead of collecting a list."],
)

problem(
    "write-sets",
    "write",
    [4],
    10,
    "Workshop attendance",
    intro=[
        "Sign-in sheets from two workshop days:",
        '<code>day1 = ["ana", "ben", "cy", "ana", "dee"]</code>',
        '<code>day2 = ["cy", "eli", "ana", "fay"]</code>',
    ],
    parts=[
        "(a) Using sets, print the people who came on <b>both</b> days, only on day 1, and the total number of different people. Print sorted lists. <b>(12 pts)</b>",
        "(b) Explain why <code>len(day1)</code> and <code>len(set(day1))</code> are different. <b>(4 pts)</b>",
        '(c) Name the set operator for "came on exactly one of the days" and give its result. <b>(4 pts)</b>',
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      day1 = ["ana", "ben", "cy", "ana", "dee"]
      day2 = ["cy", "eli", "ana", "fay"]
      s1 = set(day1)
      s2 = set(day2)
      print("Both:", sorted(s1 & s2))
      print("Only day 1:", sorted(s1 - s2))
      print("Different people:", len(s1 | s2))
      print("Exactly one day:", sorted(s1 ^ s2))
    """,
            out="Both: ['ana', 'cy']\nOnly day 1: ['ben', 'dee']\nDifferent people: 6\nExactly one day: ['ben', 'dee', 'eli', 'fay']",
        ),
        table(
            [
                ["Operator", "Meaning"],
                ["<code>&amp;</code>", "in both (intersection)"],
                ["<code>-</code>", "in the first but not the second"],
                ["<code>|</code>", "in either (union)"],
                ["<code>^</code>", "in exactly one (symmetric difference)"],
            ]
        ),
        h("(b)"),
        p(
            "<code>day1</code> has 5 entries because ana signed twice. A set keeps each value <b>once</b>, so <code>len(set(day1))</code> is 4."
        ),
        p(
            "Sets have no order, so <code>sorted()</code> is used to print them in a predictable order (it returns a list)."
        ),
    ],
    marks=[
        ("both with &amp;", 3),
        ("only day 1 with -", 3),
        ("total with |", 3),
        ("sorted output", 3),
        ("(b) duplicates removed", 4),
        ("(c) ^ and its result", 4),
    ],
    mistakes=[
        "Using <code>day1 - day2</code> on lists: lists don't support <code>-</code> (TypeError). Convert to sets first."
    ],
)

problem(
    "write-sentinel",
    "write",
    [5],
    10,
    "Reading until -1",
    intro=[
        "A teacher types quiz scores one per line and types <code>-1</code> to stop. Example input: 72, 95, 88, -1."
    ],
    parts=[
        "(a) Write a <code>while</code> loop that reads scores until -1, then prints how many scores were entered, the highest, and the average with 1 decimal. <b>(14 pts)</b>",
        "(b) What should the program do if the very first value is -1? Add that check. <b>(6 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      count = 0
      total = 0
      highest = None
      score = int(input())
      while score != -1:
          count += 1
          total += score
          if highest is None or score > highest:
              highest = score
          score = int(input())          # read the next one at the END of the loop

      if count == 0:
          print("No scores entered")
      else:
          print(f"Count: {count}, Highest: {highest}, Average: {total / count:.1f}")
    """,
            out="Count: 3, Highest: 95, Average: 85.0",
            stdin="72\n95\n88\n-1\n",
        ),
        ul(
            [
                "This is the <b>sentinel</b> pattern: read once before the loop, then read again as the <b>last</b> line of the loop, so the test always sees the newest value and -1 is never counted.",
                "Starting <code>highest</code> at <code>None</code> (or at the first score) works for any scores. Starting it at 0 fails if all scores are negative.",
            ]
        ),
        h("(b) First value is -1"),
        prog(
            """
      count = 0
      score = int(input())
      while score != -1:
          count += 1
          score = int(input())
      if count == 0:
          print("No scores entered")
    """,
            out="No scores entered",
            stdin="-1\n",
            label="empty",
        ),
        p("Without the check, <code>total / count</code> would be <code>0 / 0</code> → ZeroDivisionError."),
    ],
    marks=[
        ("read before the loop and at its end", 4),
        ("count and total", 3),
        ("highest kept correctly", 3),
        ("average with :.1f", 4),
        ("(b) count == 0 check, explains ZeroDivisionError", 6),
    ],
    mistakes=[
        "Reading only at the top of the loop: the -1 gets counted.",
        "Forgetting <code>int()</code>: comparing <code>'72' != -1</code> is always True.",
    ],
)

problem(
    "write-grades",
    "write",
    [5, 6],
    15,
    "Letter grades",
    intro=["Grades: A for 90+, B for 80–89, C for 70–79, D for 60–69, F below 60."],
    parts=[
        "(a) Write <code>letter(score)</code> that returns the letter, using <code>if/elif/else</code>. <b>(8 pts)</b>",
        "(b) Write <code>report(*scores)</code> that returns the average (rounded to 1 decimal) and its letter. <b>(6 pts)</b>",
        "(c) Explain why the order of the <code>elif</code> tests matters, with an example of a wrong order. <b>(6 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      def letter(score):
          if score >= 90:
              return "A"
          elif score >= 80:
              return "B"
          elif score >= 70:
              return "C"
          elif score >= 60:
              return "D"
          else:
              return "F"

      def report(*scores):
          average = round(sum(scores) / len(scores), 1)
          return average, letter(average)

      print(letter(90), letter(89.5), letter(59))
      print(report(88, 92, 79))
    """,
            out="A B F\n(86.3, 'B')",
            checks=["report(100) == (100.0, 'A')", "letter(60) == 'D'"],
        ),
        ul(
            [
                'Each <code>elif</code> only runs if every test above it was False, so <code>score &gt;= 80</code> already means "80 to 89".',
                "<code>*scores</code> collects any number of arguments into a tuple, so <code>sum</code> and <code>len</code> work on it.",
            ]
        ),
        h("(c) Order matters"),
        prog(
            """
      def bad_letter(score):
          if score >= 60:
              return "D"
          elif score >= 90:
              return "A"
          else:
              return "F"

      print(bad_letter(95))
    """,
            out="D",
            label="wrong order",
        ),
        p(
            "Python takes the <b>first</b> True branch. 95 ≥ 60 is True, so a 95 gets a D and the A branch is never reached. Test the strictest condition first."
        ),
    ],
    marks=[
        ("all five letters with correct boundaries", 6),
        ("returns, not prints", 2),
        ("*scores average with round", 4),
        ("returns average and letter", 2),
        ("(c) first true branch wins, with example", 6),
    ],
    mistakes=[
        "Writing <code>80 &lt;= score &lt; 90</code> everywhere: correct, but not needed with elif.",
        "Printing inside <code>letter</code> instead of returning.",
    ],
)

problem(
    "write-try-ages",
    "write",
    [7],
    10,
    "Cleaning typed ages",
    intro=['A form collects ages as text: <code>entries = ["21", "abc", "-4", "35", ""]</code>'],
    parts=[
        '(a) Write <code>parse_age(text)</code> that returns the age as an int. It must <b>raise</b> <code>ValueError("age cannot be negative")</code> for negative ages. <b>(8 pts)</b>',
        "(b) Loop over <code>entries</code> with <code>try/except</code>: keep the valid ages, and print the error message for each bad entry. Then print the valid list. <b>(8 pts)</b>",
        "(c) Explain what <code>except ValueError as e</code> gives you. <b>(4 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      def parse_age(text):
          age = int(text)                 # raises ValueError for "abc" or ""
          if age < 0:
              raise ValueError("age cannot be negative")
          return age

      entries = ["21", "abc", "-4", "35", ""]
      valid = []
      for t in entries:
          try:
              valid.append(parse_age(t))
          except ValueError as e:
              print(f"Skipped {t!r}: {e}")
      print(valid)
    """,
            out="Skipped 'abc': invalid literal for int() with base 10: 'abc'\nSkipped '-4': age cannot be negative\nSkipped '': invalid literal for int() with base 10: ''\n[21, 35]",
        ),
        ul(
            [
                "Both kinds of problem are <b>ValueError</b>s: one raised by <code>int()</code>, one raised by us. One <code>except</code> catches both.",
                "<code>{t!r}</code> shows the text with quotes, so an empty entry is visible as <code>''</code>. Printing <code>{t}</code> is fine too.",
            ]
        ),
        h("(c)"),
        p(
            "<code>as e</code> stores the error object in <code>e</code>. Printing it shows its <b>message</b>: Python's own message for int(), or the text we passed to <code>raise</code>."
        ),
    ],
    marks=[
        ("int() conversion", 2),
        ("raise ValueError for negatives", 4),
        ("returns the age", 2),
        ("try/except in the loop", 4),
        ("collects valid ages", 4),
        ("(c) e holds the error and its message", 4),
    ],
    mistakes=[
        "Putting the whole loop inside one <code>try</code>: the first bad entry would stop the loop.",
        "Writing <code>return ValueError(...)</code> instead of <code>raise</code>.",
    ],
)

problem(
    "write-files-csv",
    "write",
    [8],
    15,
    "The inventory file",
    intro=[
        'Inventory: <code>items = [("bolt", 120, 0.15), ("nut", 300, 0.05), ("gear", 8, 4.50)]</code> (name, quantity, unit price).'
    ],
    parts=[
        "(a) Write the items to <code>inventory.txt</code>, one per line, as <code>name|qty|price</code>. <b>(6 pts)</b>",
        "(b) Read the file back and print each item's value (qty × price) with 2 decimals, then the total value. <b>(10 pts)</b>",
        "(c) Why must you convert the fields when reading, and why does each written line need <code>\\n</code>? <b>(4 pts)</b>",
    ],
    answer=[
        h("Model answer"),
        prog(
            """
      items = [("bolt", 120, 0.15), ("nut", 300, 0.05), ("gear", 8, 4.50)]

      with open("inventory.txt", "w", encoding="utf-8") as f:
          for name, qty, price in items:
              f.write(f"{name}|{qty}|{price}\\n")

      total = 0
      with open("inventory.txt", encoding="utf-8") as f:
          for line in f:
              name, qty, price = line.strip().split("|")
              value = int(qty) * float(price)
              total += value
              print(f"{name:<6}${value:.2f}")
      print(f"Total: ${total:.2f}")
    """,
            out="bolt  $18.00\nnut   $15.00\ngear  $36.00\nTotal: $69.00",
            checks=["open('inventory.txt').read() == 'bolt|120|0.15\\nnut|300|0.05\\ngear|8|4.5\\n'"],
        ),
        ul(
            [
                "The file holds exactly:<br><code>bolt|120|0.15</code><br><code>nut|300|0.05</code><br><code>gear|8|4.5</code><br>(Python writes 4.50 as 4.5.)",
                "<code>{name:&lt;6}</code> left-aligns the name in 6 characters so the prices line up.",
            ]
        ),
        h("(c)"),
        p(
            "Everything read from a text file is a <b>str</b>; <code>'120' * '0.15'</code> is a TypeError, so <code>int()</code>/<code>float()</code> are needed. "
            "<code>write()</code> adds no line break by itself; without <code>\\n</code> all items would be glued onto one line and <code>for line in f</code> would see just one line."
        ),
    ],
    marks=[
        ("with open 'w' and one line per item", 6),
        ("reads with strip().split('|')", 4),
        ("converts int/float", 3),
        ("value and total with :.2f", 3),
        ("(c) str from files / write adds no newline", 4),
    ],
    mistakes=['Opening the file with <code>"a"</code>: running the program twice would duplicate every item.'],
)

# ================================================================ 4. Explain and compare
problem(
    "explain-mutable",
    "explain",
    [1, 3],
    10,
    "Mutable vs immutable, alias vs copy",
    intro=["A student writes this and is surprised by the output:"],
    code="""
    a = [1, 2, 3]
    b = a
    c = a.copy()
    b.append(4)
    s = "hi"
    t = s
    t = t + "!"
    print(a, c)
    print(s, t)
  """,
    code_check=dict(out="[1, 2, 3, 4] [1, 2, 3]\nhi hi!"),
    parts=[
        "(a) Explain the difference between mutable and immutable types, with two examples of each. <b>(6 pts)</b>",
        "(b) Use the program to explain why <code>a</code> changed but <code>c</code> did not. <b>(8 pts)</b>",
        "(c) Explain why <code>s</code> did not change even though <code>t = s</code>. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Mutable vs immutable"),
        table(
            [
                ["", "Mutable", "Immutable"],
                [
                    "Meaning",
                    "can be changed in place after it is made",
                    'can never change; "changing" makes a new object',
                ],
                ["Examples", "list, dict, set", "int, float, str, bool, tuple"],
                [
                    "Sign",
                    "methods like <code>append</code>, <code>update</code>, <code>add</code> change it and return None",
                    "<code>s[0] = 'x'</code> or <code>t[0] = 1</code> → TypeError",
                ],
            ]
        ),
        h("(b) The list"),
        prog(
            """
      a = [1, 2, 3]
      b = a
      c = a.copy()
      b.append(4)
      s = "hi"
      t = s
      t = t + "!"
      print(a, c)
      print(s, t)
    """,
            out="[1, 2, 3, 4] [1, 2, 3]\nhi hi!",
        ),
        ul(
            [
                "<code>b = a</code> does <b>not</b> copy. It gives the same list a second name (an <b>alias</b>). <code>b.append(4)</code> changes that one list, so <code>a</code> shows it too.",
                "<code>a.copy()</code> makes a <b>new</b> list with the same items, so <code>c</code> is separate and stays <code>[1, 2, 3]</code>.",
            ]
        ),
        h("(c) The string"),
        p(
            'Strings are immutable, so <code>t + "!"</code> cannot change <code>"hi"</code>. It builds a <b>new</b> string, and <code>t = ...</code> moves the name <code>t</code> to it. '
            '<code>s</code> still refers to the original <code>"hi"</code>.'
        ),
    ],
    marks=[
        ("(a) definitions", 3),
        ("(a) correct examples", 3),
        ("(b) alias: same object", 4),
        ("(b) copy: new object", 4),
        ("(c) new string, name moved", 6),
    ],
    mistakes=["Calling tuples mutable because they can hold lists. The tuple itself can't change."],
)

problem(
    "explain-interpreter",
    "explain",
    [1],
    10,
    "How Python runs your program",
    intro=["Computers only understand machine code, so every language must be translated."],
    parts=[
        "(a) Explain the difference between a compiler and an interpreter, including when errors are found and execution speed. Give an example language for each. <b>(8 pts)</b>",
        "(b) Describe the steps Python takes to run a <code>.py</code> file. Why is Python sometimes called a hybrid? <b>(8 pts)</b>",
        "(c) Python is <b>dynamically typed</b>. Explain what that means with a two-line example. <b>(4 pts)</b>",
    ],
    answer=[
        h("(a) Compiler vs interpreter"),
        table(
            [
                ["", "Compiler", "Interpreter"],
                [
                    "How",
                    "translates the <b>whole</b> program to machine code before running (e.g. a .exe)",
                    "translates and runs <b>line by line</b>",
                ],
                ["Errors", "found at compile time, before anything runs", "found when that line runs (runtime)"],
                ["Speed", "very fast to run", "slower (translation overhead)"],
                ["Example", "C, C++", "Python, JavaScript"],
            ]
        ),
        h("(b) How Python runs a file"),
        ol(
            [
                "You write source code in a <code>.py</code> file.",
                "Python compiles it to <b>bytecode</b> (saved as <code>.pyc</code> in <code>__pycache__</code>).",
                "The <b>Python Virtual Machine (PVM)</b> reads the bytecode and executes it instruction by instruction.",
                "The CPU does the actual work.",
            ]
        ),
        p(
            "It is a <b>hybrid</b> because there is a compile step (to bytecode) <b>and</b> an interpreting step (the PVM), like Java's JVM. We still usually call Python interpreted."
        ),
        h("(c) Dynamic typing"),
        prog(
            """
      x = 5
      x = "five"
      print(type(x))
    """,
            out="<class 'str'>",
        ),
        p(
            "You never declare a type. The <b>value</b> has a type, and a name can point at values of different types over time."
        ),
    ],
    marks=[
        ("(a) whole vs line by line", 3),
        ("(a) errors and speed", 3),
        ("(a) examples", 2),
        ("(b) bytecode → PVM steps", 5),
        ("(b) hybrid reason", 3),
        ("(c) example and meaning", 4),
    ],
    mistakes=[
        "Saying Python is compiled to a .exe.",
        "Saying Python has no types: it has types, they are just not declared.",
    ],
)

problem(
    "explain-structures",
    "explain",
    [3, 4],
    15,
    "Choosing a data structure",
    intro=["For each task, choose list, tuple, set or dictionary and justify the choice."],
    parts=[
        "(a) The GPS coordinates of a building, which must never change. <b>(4 pts)</b>",
        "(b) The usernames that have voted, where you need to check quickly whether someone already voted and nobody can vote twice. <b>(4 pts)</b>",
        "(c) A phone book: look up a phone number by a person's name. <b>(4 pts)</b>",
        "(d) A queue of customers, in arrival order, where the same person may appear twice. <b>(4 pts)</b>",
        "(e) Write one line of code to create each of the four. <b>(4 pts)</b>",
    ],
    answer=[
        table(
            [
                ["Task", "Choice", "Why"],
                [
                    "(a) coordinates",
                    "<b>tuple</b>",
                    "ordered and <b>immutable</b>: it can't be changed by mistake, and it could even be a dict key",
                ],
                [
                    "(b) voters",
                    "<b>set</b>",
                    "no duplicates, and <code>name in voters</code> is fast; order doesn't matter",
                ],
                [
                    "(c) phone book",
                    "<b>dictionary</b>",
                    "maps a key (name) to a value (number); look-up by key, keys unique",
                ],
                [
                    "(d) queue",
                    "<b>list</b>",
                    "keeps order, allows duplicates, can grow with <code>append</code> and shrink with <code>pop(0)</code>",
                ],
            ]
        ),
        h("(e) Code"),
        prog(
            """
      location = (29.888, -97.938)
      voters = {"ana", "ben"}
      phone_book = {"Ava": "512-555-0101", "Ben": "512-555-0199"}
      queue = ["Cy", "Dee", "Cy"]
      voters.add("ana")
      print(len(voters), phone_book["Ben"], queue.pop(0), location[0])
    """,
            out="2 512-555-0199 Cy 29.888",
        ),
        p(
            'Note that adding <code>"ana"</code> again does not change the set\'s size. And remember an empty set is <code>set()</code>, not <code>{}</code> (that is an empty dictionary).'
        ),
    ],
    marks=[
        ("(a) tuple + reason", 4),
        ("(b) set + reason", 4),
        ("(c) dict + reason", 4),
        ("(d) list + reason", 4),
        ("(e) correct syntax for all four", 4),
    ],
    mistakes=[
        "Choosing a list for (b): it allows duplicates and checking <code>in</code> means searching the whole list."
    ],
)

problem(
    "explain-if-elif",
    "explain",
    [5],
    10,
    "Separate ifs vs if/elif/else",
    intro=["Two versions of a discount program:"],
    code="""
    total = 120
    # Version 1
    if total >= 100:
        print("10% off")
    if total >= 50:
        print("5% off")
    # Version 2
    if total >= 100:
        print("10% off")
    elif total >= 50:
        print("5% off")
    else:
        print("no discount")
  """,
    code_check=dict(out="10% off\n5% off\n10% off"),
    parts=[
        "(a) Write the output of both versions for <code>total = 120</code>. <b>(6 pts)</b>",
        '(b) Explain the rule that makes them different. Which version is right for "one discount only"? <b>(8 pts)</b>',
        '(c) What does Version 2 print for 30? Rewrite Version 2\'s choice as one line using the ternary operator for just two cases (≥ 100 → "10% off", else "no discount"). <b>(6 pts)</b>',
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      total = 120
      if total >= 100:
          print("10% off")
      if total >= 50:
          print("5% off")
      print("---")
      if total >= 100:
          print("10% off")
      elif total >= 50:
          print("5% off")
      else:
          print("no discount")
    """,
            out="10% off\n5% off\n---\n10% off",
        ),
        h("(b) The rule"),
        ul(
            [
                "Separate <code>if</code>s are <b>independent</b>: each is checked, so several can run. 120 passes both tests.",
                "An <code>if/elif/else</code> chain is <b>exclusive</b>: Python runs the <b>first</b> True branch and skips the rest.",
                "For one discount only, Version 2 is right.",
            ]
        ),
        h("(c)"),
        prog(
            """
      total = 30
      if total >= 100:
          print("10% off")
      elif total >= 50:
          print("5% off")
      else:
          print("no discount")
      message = "10% off" if total >= 100 else "no discount"
      print(message)
    """,
            out="no discount\nno discount",
            label="thirty",
        ),
    ],
    marks=[
        ("(a) both outputs", 6),
        ("(b) independent vs first-true-only", 6),
        ("(b) chooses version 2", 2),
        ("(c) prints no discount", 2),
        ("(c) ternary", 4),
    ],
    mistakes=["Thinking <code>elif</code> is checked even after an earlier branch ran."],
)

problem(
    "explain-return-scope",
    "explain",
    [6],
    15,
    "return vs print, local vs global",
    intro=["Study this program:"],
    code="""
    rate = 0.08

    def tax_print(price):
        print(price * rate)

    def tax_return(price):
        amount = price * rate
        return amount

    a = tax_print(50)
    b = tax_return(50)
    print(a, b)
  """,
    code_check=dict(out="4.0\nNone 4.0"),
    parts=[
        "(a) Write the output and explain why <code>a</code> is <code>None</code>. <b>(8 pts)</b>",
        "(b) <code>rate</code> is used inside both functions without being passed in. Explain why this works, and what changes if a function <b>assigns</b> to <code>rate</code>. <b>(6 pts)</b>",
        "(c) Can the main program use <code>amount</code> after calling <code>tax_return</code>? Explain. <b>(6 pts)</b>",
    ],
    answer=[
        h("(a) Output"),
        prog(
            """
      rate = 0.08

      def tax_print(price):
          print(price * rate)

      def tax_return(price):
          amount = price * rate
          return amount

      a = tax_print(50)
      b = tax_return(50)
      print(a, b)
    """,
            out="4.0\nNone 4.0",
        ),
        p(
            "<code>print</code> only <b>shows</b> a value on the screen; the caller gets nothing back. A function with no <code>return</code> returns <code>None</code>, so <code>a</code> is None. "
            "<code>return</code> hands the value back to the caller so it can be stored and used."
        ),
        h("(b) Reading a global"),
        p(
            "A function can <b>read</b> a global variable. But if it <b>assigns</b> to <code>rate</code> anywhere, <code>rate</code> becomes local to that function; to change the global one you must write <code>global rate</code> first."
        ),
        h("(c) The local variable"),
        prog(
            """
      def tax_return(price):
          amount = price * 0.08
          return amount

      tax_return(50)
      print(amount)
    """,
            raises="NameError",
            label="local",
        ),
        p(
            "<code>amount</code> is <b>local</b>: it exists only while the function runs. Outside, the name is unknown → NameError. Use the returned value instead: <code>b = tax_return(50)</code>."
        ),
    ],
    marks=[
        ("(a) output", 4),
        ("(a) no return → None", 4),
        ("(b) reading works; assigning needs global", 6),
        ("(c) NameError, local scope", 6),
    ],
    mistakes=["Thinking <code>print</code> inside a function also returns the value."],
)

problem(
    "explain-exceptions",
    "explain",
    [7, 8],
    10,
    "try / except / else / finally",
    intro=["A program reads a number from a file. Explain how Python handles errors here."],
    code="""
    def read_number(filename):
        try:
            with open(filename, encoding="utf-8") as f:
                n = int(f.read())
        except FileNotFoundError:
            print("no file")
            n = 0
        except ValueError:
            print("not a number")
            n = 0
        else:
            print("read ok")
        finally:
            print("done")
        return n
  """,
    code_check=dict(out=""),
    parts=[
        "(a) Explain the job of each block: <code>try</code>, each <code>except</code>, <code>else</code>, <code>finally</code>. <b>(8 pts)</b>",
        "(b) Write the output when the file is missing, when it contains <code>abc</code>, and when it contains <code>42</code>. <b>(9 pts)</b>",
        "(c) Why is it better to name the errors than to write a bare <code>except:</code>? <b>(3 pts)</b>",
    ],
    answer=[
        h("(a) The blocks"),
        table(
            [
                ["Block", "Runs when"],
                ["<code>try</code>", "always first; the risky code goes here"],
                [
                    "<code>except X</code>",
                    "only if error X happened in <code>try</code>; the <b>first</b> matching one runs",
                ],
                ["<code>else</code>", "only if <code>try</code> finished with <b>no</b> error"],
                ["<code>finally</code>", "<b>always</b>, error or not (clean-up)"],
            ]
        ),
        h("(b) The three cases"),
        prog(
            """
      def read_number(filename):
          try:
              with open(filename, encoding="utf-8") as f:
                  n = int(f.read())
          except FileNotFoundError:
              print("no file")
              n = 0
          except ValueError:
              print("not a number")
              n = 0
          else:
              print("read ok")
          finally:
              print("done")
          return n

      print(read_number("missing.txt"))
      with open("bad.txt", "w", encoding="utf-8") as f:
          f.write("abc")
      print(read_number("bad.txt"))
      with open("good.txt", "w", encoding="utf-8") as f:
          f.write("42")
      print(read_number("good.txt"))
    """,
            out="no file\ndone\n0\nnot a number\ndone\n0\nread ok\ndone\n42",
        ),
        h("(c) Naming errors"),
        p(
            "A bare <code>except:</code> catches <b>every</b> error, including typos like a misspelled name, so real bugs get hidden behind a friendly message. Naming the error handles only the problem you expect."
        ),
    ],
    marks=[
        ("(a) all four blocks", 8),
        ("(b) missing file", 3),
        ("(b) abc", 3),
        ("(b) 42", 3),
        ("(c) bare except hides bugs", 3),
    ],
    mistakes=[
        'Forgetting that <code>finally</code> prints "done" in every case.',
        "Thinking <code>else</code> runs after an <code>except</code>.",
    ],
)

# ================================================================ 5. Design a solution
problem(
    "design-library",
    "design",
    [4, 6],
    20,
    "Library checkouts",
    intro=[
        "A small library needs a program to lend books. It knows how many copies of each title it has, which people are members, and it must refuse a loan if the person is not a member or no copies are left."
    ],
    parts=[
        "(a) Choose a data structure for the copies, the members and the loan history. Justify each choice. <b>(6 pts)</b>",
        "(b) List the steps of a <code>borrow(title, person)</code> function in plain English. <b>(4 pts)</b>",
        "(c) Write <code>borrow</code> so that it returns a message string, and show three calls with their results. <b>(10 pts)</b>",
    ],
    answer=[
        h("(a) Data structures"),
        table(
            [
                ["Data", "Structure", "Why"],
                ["copies per title", "<b>dict</b> title → int", "look up and change a count by title"],
                ["members", "<b>set</b>", "unique names, fast <code>in</code> check"],
                ["loan history", "<b>list</b> of tuples (person, title)", "keeps the order loans happened"],
            ]
        ),
        h("(b) Steps"),
        ol(
            [
                "If the person is not a member, return a refusal.",
                "If the title is unknown or has 0 copies, return a refusal.",
                "Otherwise subtract one copy, record the loan, and return a success message.",
            ]
        ),
        h("(c) Code"),
        prog(
            """
      copies = {"Dune": 2, "Emma": 0}
      members = {"ava", "ben"}
      loans = []

      def borrow(title, person):
          if person not in members:
              return f"{person} is not a member"
          if copies.get(title, 0) == 0:
              return f"No copies of {title} left"
          copies[title] -= 1
          loans.append((person, title))
          return f"{person} borrowed {title}"

      print(borrow("Dune", "ava"))
      print(borrow("Emma", "ben"))
      print(borrow("Dune", "zoe"))
      print(copies, loans)
    """,
            out="ava borrowed Dune\nNo copies of Emma left\nzoe is not a member\n{'Dune': 1, 'Emma': 0} [('ava', 'Dune')]",
        ),
        ul(
            [
                "<code>copies.get(title, 0)</code> treats an unknown title as 0 copies, so there is no KeyError.",
                "Returning early (guard clauses) keeps each check simple: the success code only runs once every check has passed.",
            ]
        ),
    ],
    marks=[
        ("(a) three sensible structures with reasons", 6),
        ("(b) clear steps in order", 4),
        ("(c) member check", 2),
        ("(c) copies check without KeyError", 3),
        ("(c) update count and history", 3),
        ("(c) returns messages, example calls", 2),
    ],
    mistakes=[
        "Using a list for members and forgetting duplicates.",
        "Subtracting a copy before checking there is one left.",
    ],
)

problem(
    "design-sensor-report",
    "design",
    [2, 4, 5],
    20,
    "The sensor report",
    intro=[
        "A lab logs readings as text, one per line: <code>T1 23.5</code>, <code>T2 19.0</code>, <code>T1 24.1</code>, <code>T3 err</code>, <code>T2 18.4</code>. "
        "Each line is a sensor ID and a temperature, or <code>err</code> when the reading failed. The lab wants each sensor's average and the number of failed readings."
    ],
    parts=[
        "(a) Describe your plan: how you will split each line, which data structure stores the readings, and how you will handle <code>err</code>. <b>(6 pts)</b>",
        "(b) Write the program for the log as a list of strings. Print one line per sensor in ID order like <code>T1: 23.80 (2 readings)</code>, then <code>Failed: 1</code>. <b>(14 pts)</b>",
    ],
    answer=[
        h("(a) Plan"),
        ol(
            [
                "Loop over the lines; split each into <code>sensor, value</code> with <code>split()</code>.",
                'If the value is <code>"err"</code>, add 1 to a failure counter and <code>continue</code>.',
                "Otherwise store <code>float(value)</code> in a <b>dictionary of lists</b>: sensor → list of readings (create the list the first time a sensor appears).",
                "At the end, loop over <code>sorted(...)</code> keys and print <code>sum / len</code> with 2 decimals.",
            ]
        ),
        h("(b) Program"),
        prog(
            """
      log = ["T1 23.5", "T2 19.0", "T1 24.1", "T3 err", "T2 18.4"]
      readings = {}
      failed = 0
      for line in log:
          sensor, value = line.split()
          if value == "err":
              failed += 1
              continue
          if sensor not in readings:
              readings[sensor] = []
          readings[sensor].append(float(value))

      for sensor in sorted(readings):
          values = readings[sensor]
          print(f"{sensor}: {sum(values) / len(values):.2f} ({len(values)} readings)")
      print(f"Failed: {failed}")
    """,
            out="T1: 23.80 (2 readings)\nT2: 18.70 (2 readings)\nFailed: 1",
        ),
        p("T3 has no valid readings, so it never gets a key and is not printed. That also avoids dividing by zero."),
    ],
    marks=[
        ("(a) split, dict of lists, err handling", 6),
        ("(b) split and err counter", 3),
        ("(b) dict of lists built correctly", 4),
        ("(b) float conversion", 2),
        ("(b) sorted output with :.2f", 3),
        ("(b) failed count", 2),
    ],
    mistakes=[
        'Calling <code>float("err")</code>: ValueError.',
        "Storing only the latest reading per sensor instead of a list.",
    ],
)

problem(
    "design-waitlist",
    "design",
    [3, 5, 6],
    20,
    "Event registration with a waitlist",
    intro=[
        'A workshop has 3 seats. Sign-ups arrive in order: <code>["ana", "ben", "ana", "cy", "dee", "eli"]</code>. '
        "A person who already signed up is ignored. Once the seats are full, new people go on a waitlist."
    ],
    parts=[
        "(a) Explain which structures you need and why a <code>while</code> loop over the sign-ups with an index works. <b>(5 pts)</b>",
        "(b) Write <code>register(signups, seats=3)</code> that returns the list of registered people and the waitlist. <b>(11 pts)</b>",
        "(c) Show the result, and the result with <code>seats=5</code> using a keyword argument. <b>(4 pts)</b>",
    ],
    answer=[
        h("(a) Plan"),
        ul(
            [
                "<code>registered</code> and <code>waitlist</code> are lists, to keep arrival order.",
                "To ignore repeats, check <code>name in registered or name in waitlist</code> (a set of seen names would also work).",
                "A <code>while</code> loop with an index processes the queue one by one; read the item and increase the index <b>first</b>, so a <code>continue</code> can never cause an endless loop.",
            ]
        ),
        h("(b) Code and (c) results"),
        prog(
            """
      def register(signups, seats=3):
          registered = []
          waitlist = []
          i = 0
          while i < len(signups):
              name = signups[i]
              i += 1
              if name in registered or name in waitlist:
                  continue                      # repeat sign-up: ignore it
              if len(registered) < seats:
                  registered.append(name)
              else:
                  waitlist.append(name)
          return registered, waitlist

      people = ["ana", "ben", "ana", "cy", "dee", "eli"]
      print(register(people))
      print(register(people, seats=5))
    """,
            out="(['ana', 'ben', 'cy'], ['dee', 'eli'])\n(['ana', 'ben', 'cy', 'dee', 'eli'], [])",
        ),
        p(
            'The default <code>seats=3</code> is used in the first call; <code>seats=5</code> overrides it. The second "ana" is skipped in both.'
        ),
    ],
    marks=[
        ("(a) structures and loop explained", 5),
        ("(b) index increased before continue", 3),
        ("(b) repeat check", 3),
        ("(b) seats vs waitlist", 3),
        ("(b) returns both lists", 2),
        ("(c) both results", 4),
    ],
    mistakes=["Putting <code>i += 1</code> at the bottom after a <code>continue</code>: endless loop on the repeat."],
)

problem(
    "design-parking",
    "design",
    [1, 9],
    15,
    "The parking garage fee",
    intro=[
        'A garage charges $3 per started hour (any part of an hour counts as a full hour), with a daily maximum of $20. Entry and exit times are recorded as text like <code>"2026-12-07 08:15"</code>.'
    ],
    parts=[
        "(a) Explain how you would turn the times into minutes parked, and how <code>//</code> and <code>%</code> give the started hours. <b>(8 pts)</b>",
        "(b) Write <code>fee(entry, exit)</code> and show it for 08:15→10:15, 08:15→10:16 and 08:00→17:30. <b>(12 pts)</b>",
    ],
    answer=[
        h("(a) Plan"),
        ol(
            [
                'Use <code>datetime.strptime(text, "%Y-%m-%d %H:%M")</code> to turn each text into a <code>datetime</code>.',
                "Subtract them: the result is a <code>timedelta</code>. <code>.total_seconds() // 60</code> gives whole minutes.",
                "Full hours = <code>minutes // 60</code>; if <code>minutes % 60 &gt; 0</code>, add one more started hour.",
                "Fee = hours × 3, but never more than 20: <code>min(hours * 3, 20)</code>.",
            ]
        ),
        h("(b) Code"),
        prog(
            """
      from datetime import datetime

      def fee(entry, exit):
          fmt = "%Y-%m-%d %H:%M"
          start = datetime.strptime(entry, fmt)
          end = datetime.strptime(exit, fmt)
          minutes = int((end - start).total_seconds() // 60)
          hours = minutes // 60
          if minutes % 60 > 0:
              hours += 1
          return min(hours * 3, 20)

      print(fee("2026-12-07 08:15", "2026-12-07 10:15"))
      print(fee("2026-12-07 08:15", "2026-12-07 10:16"))
      print(fee("2026-12-07 08:00", "2026-12-07 17:30"))
    """,
            out="6\n9\n20",
        ),
        ul(
            [
                "Exactly 2 hours → 2 hours → $6.",
                "2 hours 1 minute → a third hour has started → $9.",
                "9.5 hours → 10 started hours → $30, capped at $20.",
            ]
        ),
    ],
    marks=[
        ("(a) strptime and subtraction", 3),
        ("(a) // and % for started hours", 3),
        ("(a) daily cap", 2),
        ("(b) correct function", 6),
        ("(b) three correct results", 6),
    ],
    mistakes=[
        "Using <code>/</code> and rounding: 2.0 hours and 2.01 hours need different answers.",
        "Forgetting the $20 cap.",
    ],
)

problem(
    "design-grade-file",
    "design",
    [6, 8],
    15,
    "Saving a grade report",
    intro=[
        'A teacher has <code>scores = {"ava": [88, 92], "ben": [70, 65], "cy": [95, 99]}</code> and wants a file <code>report.txt</code> with one line per student (<code>name|average|PASS or FAIL</code>, pass is 70+), then a printed summary read back <b>from the file</b>.'
    ],
    parts=[
        "(a) Split the job into two or three small functions. Name them and say what each takes and returns. <b>(6 pts)</b>",
        "(b) Write the functions and the calls. Print <code>Passed: 2 of 3</code> using only what you read from the file. <b>(14 pts)</b>",
    ],
    answer=[
        h("(a) Functions"),
        table(
            [
                ["Function", "Takes", "Returns / does"],
                ["<code>average(nums)</code>", "a list of scores", "the average"],
                [
                    "<code>save_report(scores, filename)</code>",
                    "the dict and a file name",
                    "writes one line per student",
                ],
                ["<code>count_passed(filename)</code>", "a file name", "returns (passed, total) read from the file"],
            ]
        ),
        h("(b) Code"),
        prog(
            """
      def average(nums):
          return sum(nums) / len(nums)

      def save_report(scores, filename):
          with open(filename, "w", encoding="utf-8") as f:
              for name, nums in scores.items():
                  avg = average(nums)
                  result = "PASS" if avg >= 70 else "FAIL"
                  f.write(f"{name}|{avg:.1f}|{result}\\n")

      def count_passed(filename):
          passed = 0
          total = 0
          with open(filename, encoding="utf-8") as f:
              for line in f:
                  name, avg, result = line.strip().split("|")
                  total += 1
                  if result == "PASS":
                      passed += 1
          return passed, total

      scores = {"ava": [88, 92], "ben": [70, 65], "cy": [95, 99]}
      save_report(scores, "report.txt")
      passed, total = count_passed("report.txt")
      print(f"Passed: {passed} of {total}")
    """,
            out="Passed: 2 of 3",
            checks=["open('report.txt').read() == 'ava|90.0|PASS\\nben|67.5|FAIL\\ncy|97.0|PASS\\n'"],
        ),
        p(
            "The file contains <code>ava|90.0|PASS</code>, <code>ben|67.5|FAIL</code>, <code>cy|97.0|PASS</code>. Small functions that each do one job are easier to test and reuse, which is why the course splits programs this way."
        ),
    ],
    marks=[
        ("(a) sensible functions with inputs/outputs", 6),
        ("(b) average function", 2),
        ("(b) writes the file correctly", 5),
        ("(b) reads back and counts", 5),
        ("(b) exact summary line", 2),
    ],
    mistakes=[
        "Counting passes from the dictionary instead of the file (the task said to read it back).",
        "Forgetting the <code>\\n</code>.",
    ],
)

# ================================================================ 6. What if…
problem(
    "whatif-loop",
    "whatif",
    [5],
    10,
    "Changing one line of a loop",
    intro=["The original program prints <code>9</code>:"],
    code="""
    nums = [3, 0, 2, 4]
    i = 0
    total = 0
    while i < len(nums):
        n = nums[i]
        i += 1
        if n == 0:
            continue
        total += n
    print(total)
  """,
    code_check=dict(out="9"),
    parts=[
        "For each change (made on its own), say what happens and explain why. <b>(5 pts each)</b>",
        "(a) <code>i += 1</code> is moved to the very end of the loop body.",
        "(b) <code>while i &lt; len(nums)</code> becomes <code>while i &lt;= len(nums)</code>.",
        "(c) <code>continue</code> is replaced by <code>break</code>.",
        "(d) <code>total = 0</code> is moved inside the loop, just after <code>n = nums[i]</code>.",
    ],
    answer=[
        h("(a) Increment at the end → endless loop"),
        prog(
            """
      nums = [3, 0, 2, 4]
      i = 0
      total = 0
      while i < len(nums):
          n = nums[i]
          if n == 0:
              continue
          total += n
          i += 1
      print(total)
    """,
            hangs=True,
            label="a",
        ),
        p("When <code>n</code> is 0, <code>continue</code> skips the increment, so <code>i</code> stays 1 forever."),
        h("(b) &lt;= → IndexError"),
        prog(
            """
      nums = [3, 0, 2, 4]
      i = 0
      total = 0
      while i <= len(nums):
          n = nums[i]
          i += 1
          if n == 0:
              continue
          total += n
      print(total)
    """,
            raises="IndexError",
            label="b",
        ),
        p("<code>i</code> reaches 4, and <code>nums[4]</code> does not exist (indexes are 0–3)."),
        h("(c) break → prints 3"),
        prog(
            """
      nums = [3, 0, 2, 4]
      i = 0
      total = 0
      while i < len(nums):
          n = nums[i]
          i += 1
          if n == 0:
              break
          total += n
      print(total)
    """,
            out="3",
            label="c",
        ),
        p("<code>break</code> ends the whole loop at the 0, so only the 3 was added."),
        h("(d) Reset inside → prints 4"),
        prog(
            """
      nums = [3, 0, 2, 4]
      i = 0
      while i < len(nums):
          n = nums[i]
          total = 0
          i += 1
          if n == 0:
              continue
          total += n
      print(total)
    """,
            out="4",
            label="d",
        ),
        p("<code>total</code> is reset to 0 on every pass, so it only ever holds the last number added (4)."),
    ],
    marks=[
        ("(a) endless loop + reason", 5),
        ("(b) IndexError + reason", 5),
        ("(c) 3 + reason", 5),
        ("(d) 4 + reason", 5),
    ],
    mistakes=["Saying (d) causes an error. <code>total</code> exists because the last pass sets it."],
)

problem(
    "whatif-input",
    "whatif",
    [1, 2, 7],
    10,
    "Unexpected input",
    intro=["This program asks for a number of tickets and prints the price:"],
    code="""
    tickets = int(input())
    price = 12.5 * tickets
    print(f"Pay ${price:.2f}")
  """,
    code_check=dict(out="Pay $37.50", stdin="3\n"),
    parts=[
        "Say what happens, and why, when the user types: <b>(4 pts each)</b>",
        "(a) <code>3</code>",
        "(b) <code>three</code>",
        "(c) <code>2.5</code>",
        "(d) nothing (just presses Enter)",
        "(e) Rewrite the first line so that bad input prints <code>Please type a whole number</code> instead of crashing.",
    ],
    answer=[
        table(
            [
                ["Input", "Result", "Why"],
                ["(a) 3", "<code>Pay $37.50</code>", "12.5 × 3 = 37.5, shown with 2 decimals"],
                ["(b) three", "ValueError", "<code>int()</code> only understands digits"],
                [
                    "(c) 2.5",
                    "ValueError",
                    "<code>int()</code> can't read a decimal string (<code>int(float(...))</code> would)",
                ],
                [
                    "(d) Enter",
                    "ValueError",
                    "<code>input()</code> returns <code>''</code>, and <code>int('')</code> fails",
                ],
            ]
        ),
        prog(
            """
      tickets = int(input())
    """,
            raises="ValueError",
            stdin="three\n",
            label="three",
        ),
        h("(e) With try/except"),
        prog(
            """
      try:
          tickets = int(input())
          price = 12.5 * tickets
          print(f"Pay ${price:.2f}")
      except ValueError:
          print("Please type a whole number")
    """,
            out="Please type a whole number",
            stdin="2.5\n",
            label="safe",
        ),
    ],
    marks=[("(a)", 4), ("(b)", 4), ("(c)", 4), ("(d)", 4), ("(e) try/except ValueError", 4)],
    mistakes=[
        'Saying (c) gives 2. <code>int(2.5)</code> gives 2, but <code>int("2.5")</code> (a string) raises ValueError.'
    ],
)

problem(
    "whatif-files",
    "whatif",
    [8],
    10,
    "File mistakes",
    intro=["A program saves names to <code>team.txt</code> and reads them back:"],
    code="""
    names = ["Ava", "Ben"]
    with open("team.txt", "w", encoding="utf-8") as f:
        for n in names:
            f.write(n + "\\n")
    with open("team.txt", encoding="utf-8") as f:
        print(len(f.readlines()))
  """,
    code_check=dict(out="2"),
    parts=[
        "Each change is made on its own. Say what the program prints (or which error happens) and why. <b>(5 pts each)</b>",
        '(a) <code>"w"</code> is changed to <code>"a"</code> and the program is run <b>twice</b>.',
        '(b) <code>f.write(n + "\\n")</code> becomes <code>f.write(n)</code>.',
        '(c) The reading <code>open</code> uses the name <code>"Team.txt"</code> on a computer where file names are case-sensitive (like Colab).',
        '(d) <code>f.write(n + "\\n")</code> becomes <code>f.write(len(n))</code>.',
    ],
    answer=[
        h("(a) Append, run twice → 4"),
        prog(
            """
      for run in range(2):
          names = ["Ava", "Ben"]
          with open("team.txt", "a", encoding="utf-8") as f:
              for n in names:
                  f.write(n + "\\n")
          with open("team.txt", encoding="utf-8") as f:
              print(len(f.readlines()))
    """,
            out="2\n4",
            label="a",
        ),
        p('<code>"a"</code> keeps what is already there, so the second run adds two more lines: 4.'),
        h("(b) No newline → 1"),
        prog(
            """
      names = ["Ava", "Ben"]
      with open("team.txt", "w", encoding="utf-8") as f:
          for n in names:
              f.write(n)
      with open("team.txt", encoding="utf-8") as f:
          print(len(f.readlines()))
    """,
            out="1",
            label="b",
        ),
        p("The file holds <code>AvaBen</code> on a single line."),
        h("(c) Wrong case → FileNotFoundError"),
        prog(
            """
      with open("team.txt", "w", encoding="utf-8") as f:
          f.write("Ava\\n")
      with open("Team.txt", encoding="utf-8") as f:
          print(f.read())
    """,
            raises="FileNotFoundError",
            label="c",
        ),
        h("(d) Writing an int → TypeError"),
        prog(
            """
      with open("team.txt", "w", encoding="utf-8") as f:
          f.write(len("Ava"))
    """,
            raises="TypeError",
            label="d",
        ),
        p('<code>write()</code> only accepts strings. Use <code>f.write(f"{len(n)}\\n")</code>.'),
    ],
    marks=[("(a)", 5), ("(b)", 5), ("(c)", 5), ("(d)", 5)],
    mistakes=["Saying (b) prints 0: the file has one line with both names."],
)

problem(
    "whatif-collections",
    "whatif",
    [3, 4],
    10,
    "Collection surprises",
    intro=[
        'Start from <code>nums = [3, 1, 2]</code>, <code>t = (3, 1, 2)</code>, <code>d = {"a": 1}</code>, <code>s = {1, 2}</code>. Each line below runs on its own.'
    ],
    parts=[
        "For each line, say what is printed or which error happens, and why. <b>(4 pts each)</b>",
        "(a) <code>print(nums.sort())</code>",
        "(b) <code>t[0] = 9</code>",
        '(c) <code>print(d["b"])</code>',
        "(d) <code>s.add(2); print(len(s))</code>",
        "(e) <code>print(nums[1:], nums[::-1], t[-1])</code>",
    ],
    answer=[
        prog(
            """
      nums = [3, 1, 2]
      print(nums.sort())
    """,
            out="None",
            label="a",
        ),
        p(
            "(a) <code>sort()</code> sorts the list in place and returns <code>None</code>; the list itself is now <code>[1, 2, 3]</code>."
        ),
        prog(
            """
      t = (3, 1, 2)
      t[0] = 9
    """,
            raises="TypeError",
            label="b",
        ),
        p("(b) Tuples are immutable."),
        prog(
            """
      d = {"a": 1}
      print(d["b"])
    """,
            raises="KeyError",
            label="c",
        ),
        p('(c) The key is missing; <code>d.get("b")</code> would give None instead.'),
        prog(
            """
      s = {1, 2}
      s.add(2)
      print(len(s))
    """,
            out="2",
            label="d",
        ),
        p("(d) Sets ignore duplicates."),
        prog(
            """
      nums = [3, 1, 2]
      t = (3, 1, 2)
      print(nums[1:], nums[::-1], t[-1])
    """,
            out="[1, 2] [2, 1, 3] 2",
            label="e",
        ),
        p(
            "(e) <code>[1:]</code> skips the first item, <code>[::-1]</code> reverses, <code>[-1]</code> is the last item."
        ),
    ],
    marks=[("(a)", 4), ("(b)", 4), ("(c)", 4), ("(d)", 4), ("(e)", 4)],
    mistakes=["Printing <code>[1, 2, 3]</code> for (a)."],
)

problem(
    "whatif-args",
    "whatif",
    [6],
    10,
    "Calling a function different ways",
    intro=["Given:"],
    code="""
    def order(item, qty=1, *, gift=False):
        note = " (gift)" if gift else ""
        return f"{qty} x {item}{note}"
  """,
    code_check=dict(out=""),
    parts=[
        "Say what each call returns, or which error happens, and why. <b>(4 pts each)</b>",
        '(a) <code>order("mug")</code>',
        '(b) <code>order("mug", 3)</code>',
        '(c) <code>order(qty=2, item="pen")</code>',
        "(d) <code>order()</code>",
        '(e) <code>order("pen", 2, True)</code> (hint: the <code>*</code> means everything after it must be given by keyword)',
    ],
    answer=[
        prog(
            """
      def order(item, qty=1, *, gift=False):
          note = " (gift)" if gift else ""
          return f"{qty} x {item}{note}"

      print(order("mug"))
      print(order("mug", 3))
      print(order(qty=2, item="pen"))
      print(order("pen", 2, gift=True))
    """,
            out="1 x mug\n3 x mug\n2 x pen\n2 x pen (gift)",
            label="ok calls",
        ),
        ul(
            [
                "(a) <code>qty</code> uses its default 1.",
                "(b) 3 fills <code>qty</code> by position.",
                "(c) keyword arguments can come in any order.",
            ]
        ),
        prog(
            """
      def order(item, qty=1, *, gift=False):
          return item

      order()
    """,
            raises="TypeError",
            label="d",
        ),
        p("(d) <code>item</code> has no default, so it must be given: TypeError (missing argument)."),
        prog(
            """
      def order(item, qty=1, *, gift=False):
          return item

      order("pen", 2, True)
    """,
            raises="TypeError",
            label="e",
        ),
        p(
            '(e) After <code>*</code>, <code>gift</code> is keyword-only, so a third positional value is not allowed: TypeError. <code>order("pen", 2, gift=True)</code> works (last line above).'
        ),
    ],
    marks=[("(a)", 4), ("(b)", 4), ("(c)", 4), ("(d)", 4), ("(e)", 4)],
    mistakes=["Thinking (c) fails because the order of keywords differs from the definition."],
)

# ================================================================ Practice papers (3 questions each, answer 2)
# ---------- Paper 1
problem(
    "p1-trace-bank",
    "trace",
    [5, 6],
    20,
    "Bank account transactions",
    paper=1,
    intro=[
        "A bank processes transactions: positive numbers are deposits, negative are withdrawals. A withdrawal that would make the balance negative is refused."
    ],
    code="""
    def process(balance, moves):
        refused = 0
        for m in moves:
            if balance + m < 0:
                refused += 1
                continue
            balance += m  # TRACE
        return balance, refused

    final, bad = process(50, [20, -100, -30, 15, -60])
    print(f"Balance: {final}, refused: {bad}")
  """,
    code_check=dict(out="Balance: 55, refused: 2"),
    parts=[
        "(a) Write the exact output. <b>(6 pts)</b>",
        "(b) Make a trace table of <code>m</code> and <code>balance</code> each time <code>balance += m</code> runs. <b>(8 pts)</b>",
        "(c) Explain what <code>return balance, refused</code> returns and how the caller uses it. <b>(6 pts)</b>",
    ],
    answer=[
        prog(
            """
      def process(balance, moves):
          refused = 0
          for m in moves:
              if balance + m < 0:
                  refused += 1
                  continue
              balance += m
          return balance, refused

      final, bad = process(50, [20, -100, -30, 15, -60])
      print(f"Balance: {final}, refused: {bad}")
    """,
            out="Balance: 55, refused: 2",
        ),
        trace(
            """
      def process(balance, moves):
          refused = 0
          for m in moves:
              if balance + m < 0:
                  refused += 1
                  continue
              balance += m  # TRACE
          return balance, refused

      process(50, [20, -100, -30, 15, -60])
    """,
            ["m", "balance"],
            [["20", "70"], ["-30", "40"], ["15", "55"]],
        ),
        p("−100 is refused (70 − 100 &lt; 0) and −60 is refused (55 − 60 &lt; 0), so <code>refused</code> is 2."),
        p(
            "(c) It returns a <b>tuple</b> <code>(55, 2)</code>. The caller <b>unpacks</b> it into two names: <code>final, bad = ...</code>."
        ),
    ],
    marks=[("(a) output", 6), ("(b) three correct rows", 8), ("(c) tuple + unpacking", 6)],
    mistakes=["Adding the refused withdrawals anyway: <code>continue</code> skips <code>balance += m</code>."],
)

problem(
    "p1-bugs-temps",
    "bugs",
    [3, 5],
    20,
    "The temperature alert",
    paper=1,
    intro=[
        "The program should print each day above 30°C as <code>Day 2: 33</code> (days numbered from 1) and then the number of hot days. It has <b>three</b> bugs."
    ],
    code="""
    temps = [28, 33, 31, 25, 35]
    hot = 0
    for i in range(1, len(temps)):
        if temps[i] > 30:
            print(f"Day {i}: {temps[i]}")
        hot += 1
    print("Hot days:", hot)
  """,
    code_check=dict(out="Day 1: 33\nDay 2: 31\nDay 4: 35\nHot days: 4"),
    parts=[
        "(a) Write what it prints now. <b>(6 pts)</b>",
        "(b) Find the three bugs. <b>(8 pts)</b>",
        "(c) Write the corrected program and its output. <b>(6 pts)</b>",
    ],
    answer=[
        prog(
            """
      temps = [28, 33, 31, 25, 35]
      hot = 0
      for i in range(1, len(temps)):
          if temps[i] > 30:
              print(f"Day {i}: {temps[i]}")
          hot += 1
      print("Hot days:", hot)
    """,
            out="Day 1: 33\nDay 2: 31\nDay 4: 35\nHot days: 4",
            label="buggy",
        ),
        ol(
            [
                "<code>range(1, len(temps))</code> skips index 0, so day 1 is never checked. Use <code>range(len(temps))</code>.",
                "The day number should be <code>i + 1</code> (indexes start at 0, days at 1).",
                "<code>hot += 1</code> is not indented under the <code>if</code>, so it counts every day checked (4), not the hot ones.",
            ]
        ),
        prog(
            """
      temps = [28, 33, 31, 25, 35]
      hot = 0
      for i in range(len(temps)):
          if temps[i] > 30:
              print(f"Day {i + 1}: {temps[i]}")
              hot += 1
      print("Hot days:", hot)
    """,
            out="Day 2: 33\nDay 3: 31\nDay 5: 35\nHot days: 3",
            label="fixed",
        ),
    ],
    marks=[("(a) output", 6), ("(b) three bugs", 8), ("(c) fixed program and output", 6)],
    mistakes=["Missing the indentation bug: in Python, indentation decides what is inside the <code>if</code>."],
)

problem(
    "p1-write-receipt",
    "write",
    [1, 2, 4],
    20,
    "The receipt",
    paper=1,
    intro=[
        '<code>cart = {"apple": (3, 0.5), "bread": (1, 2.25), "milk": (2, 1.1)}</code> maps item → (quantity, unit price). Tax is 8.25%.'
    ],
    parts=[
        "(a) Loop over the cart and print one line per item: name left-aligned in 8 characters, then the line total with 2 decimals, e.g. <code>apple   $1.50</code>. <b>(10 pts)</b>",
        "(b) Print the subtotal, tax and total, each with 2 decimals. <b>(6 pts)</b>",
        "(c) Why is the tax calculated from the unrounded subtotal and only rounded when printing? <b>(4 pts)</b>",
    ],
    answer=[
        prog(
            """
      cart = {"apple": (3, 0.5), "bread": (1, 2.25), "milk": (2, 1.1)}
      subtotal = 0
      for item, (qty, price) in cart.items():
          line = qty * price
          subtotal += line
          print(f"{item:<8}${line:.2f}")
      tax = subtotal * 0.0825
      print(f"Subtotal: ${subtotal:.2f}")
      print(f"Tax: ${tax:.2f}")
      print(f"Total: ${subtotal + tax:.2f}")
    """,
            out="apple   $1.50\nbread   $2.25\nmilk    $2.20\nSubtotal: $5.95\nTax: $0.49\nTotal: $6.44",
        ),
        ul(
            [
                "<code>for item, (qty, price) in cart.items()</code> unpacks the key and the tuple value in one go. Writing <code>for item, value in cart.items():</code> then <code>qty, price = value</code> is just as good.",
                "<code>:&lt;8</code> pads the name to 8 characters.",
            ]
        ),
        p(
            "(c) Rounding in the middle of a calculation adds small errors that can change the last cent of the total. Keep full precision while calculating and round only for display with <code>:.2f</code>."
        ),
    ],
    marks=[
        ("(a) loop over items with unpacking", 4),
        ("(a) line totals", 3),
        ("(a) :<8 and :.2f format", 3),
        ("(b) three totals", 6),
        ("(c) reason", 4),
    ],
    mistakes=["Calculating tax per line and rounding each one."],
)

# ---------- Paper 2
problem(
    "p2-trace-strings",
    "trace",
    [2, 3],
    20,
    "Word statistics",
    paper=2,
    intro=["A program analyses a short sentence."],
    code="""
    text = "the cat and the hat"
    words = text.split()
    long_words = [w.upper() for w in words if len(w) > 2]
    first_letters = "".join([w[0] for w in words])
    print(len(words), words.count("the"))
    print(long_words[-1], first_letters)
    print(text.replace("the", "a", 1).title())
  """,
    code_check=dict(out="5 2\nHAT tcath\nA Cat And The Hat"),
    parts=[
        "(a) Write the exact output. <b>(12 pts)</b>",
        '(b) Explain the third argument of <code>replace("the", "a", 1)</code>. <b>(4 pts)</b>',
        "(c) Is <code>text</code> changed by the last line? Explain. <b>(4 pts)</b>",
    ],
    answer=[
        prog(
            """
      text = "the cat and the hat"
      words = text.split()
      long_words = [w.upper() for w in words if len(w) > 2]
      first_letters = "".join([w[0] for w in words])
      print(len(words), words.count("the"))
      print(long_words[-1], first_letters)
      print(text.replace("the", "a", 1).title())
    """,
            out="5 2\nHAT tcath\nA Cat And The Hat",
        ),
        ul(
            [
                '5 words; "the" appears twice.',
                "All words have 3 letters, so every word is kept; the last is HAT.",
                "<code>join</code> glues the first letters with no separator: t, c, a, t, h.",
                'Only the first "the" is replaced, then <code>title()</code> capitalises each word.',
            ]
        ),
        p("(b) The 1 limits how many replacements are made: only the first match."),
        p(
            "(c) No. Strings are immutable; <code>replace</code> and <code>title</code> return new strings and <code>text</code> is still the original."
        ),
    ],
    marks=[("(a) line 1", 4), ("(a) line 2", 4), ("(a) line 3", 4), ("(b)", 4), ("(c)", 4)],
    mistakes=['Replacing both "the"s.', 'Thinking the 1 means "replace from index 1".'],
)

problem(
    "p2-whatif-dict",
    "whatif",
    [4, 5],
    20,
    "The class roster",
    paper=2,
    intro=["The original program prints <code>{'Ava': 'A', 'Ben': 'B'} 2</code>:"],
    code="""
    roster = {}
    for name, score in [("Ava", 93), ("Ben", 85)]:
        roster[name] = "A" if score >= 90 else "B"
    print(roster, len(roster))
  """,
    code_check=dict(out="{'Ava': 'A', 'Ben': 'B'} 2"),
    parts=[
        "Each change is on its own. Say what happens and why. <b>(5 pts each)</b>",
        '(a) The list becomes <code>[("Ava", 93), ("Ben", 85), ("Ava", 70)]</code>.',
        '(b) The last line becomes <code>print(roster["Cy"])</code>.',
        '(c) The last line becomes <code>print(roster.get("Cy", "absent"), "Ben" in roster, "B" in roster)</code>.',
        "(d) The first line <code>roster = {}</code> is deleted.",
    ],
    answer=[
        prog(
            """
      roster = {}
      for name, score in [("Ava", 93), ("Ben", 85), ("Ava", 70)]:
          roster[name] = "A" if score >= 90 else "B"
      print(roster, len(roster))
    """,
            out="{'Ava': 'B', 'Ben': 'B'} 2",
            label="a",
        ),
        p(
            "(a) Keys are unique: Ava's second entry <b>overwrites</b> the first. Still 2 keys, and Ava keeps her original position."
        ),
        prog(
            """
      roster = {"Ava": "A", "Ben": "B"}
      print(roster["Cy"])
    """,
            raises="KeyError",
            label="b",
        ),
        p("(b) Cy is not a key."),
        prog(
            """
      roster = {"Ava": "A", "Ben": "B"}
      print(roster.get("Cy", "absent"), "Ben" in roster, "B" in roster)
    """,
            out="absent True False",
            label="c",
        ),
        p(
            '(c) <code>get</code> returns the default; <code>in</code> checks <b>keys</b>, not values, so "B" in roster is False.'
        ),
        prog(
            """
      for name, score in [("Ava", 93)]:
          roster[name] = "A"
    """,
            raises="NameError",
            label="d",
        ),
        p("(d) <code>roster</code> was never created, so using it is a NameError."),
    ],
    marks=[("(a)", 5), ("(b)", 5), ("(c)", 5), ("(d)", 5)],
    mistakes=["Thinking (a) gives 3 entries."],
)

problem(
    "p2-design-quiz",
    "design",
    [5, 6],
    20,
    "A quiz scorer",
    paper=2,
    intro=[
        'A quiz has an answer key <code>key = ["B", "D", "A", "C"]</code>. Each student\'s answers are a string like <code>"BDCC"</code>. A blank is written as <code>-</code>. '
        "Scoring: +4 for right, −1 for wrong, 0 for blank."
    ],
    parts=[
        "(a) Describe how you would compare the answers to the key, one question at a time. <b>(5 pts)</b>",
        "(b) Write <code>score(answers, key)</code>. <b>(10 pts)</b>",
        '(c) Use it for <code>{"ava": "BDCC", "ben": "BD--", "cy": "ACBD"}</code> and print each name and score, best first. <b>(5 pts)</b>',
    ],
    answer=[
        p(
            "(a) Loop over the positions with <code>range(len(key))</code> (or <code>zip</code>), compare <code>answers[i]</code> with <code>key[i]</code>, and use <code>if/elif/else</code> for blank, right and wrong."
        ),
        prog(
            """
      def score(answers, key):
          total = 0
          for i in range(len(key)):
              if answers[i] == "-":
                  continue
              elif answers[i] == key[i]:
                  total += 4
              else:
                  total -= 1
          return total

      key = ["B", "D", "A", "C"]
      results = {"ava": "BDCC", "ben": "BD--", "cy": "ACBD"}
      scores = {}
      for name, ans in results.items():
          scores[name] = score(ans, key)
      for name in sorted(scores, key=lambda n: scores[n], reverse=True):
          print(name, scores[name])
    """,
            out="ava 11\nben 8\ncy -4",
        ),
        ul(
            [
                "ava: B✓ D✓ C✗ C✓ → 4 + 4 − 1 + 4 = 11.",
                "ben: two right, two blanks → 8.",
                "cy: four wrong → −4.",
                "<code>sorted(..., key=lambda n: scores[n], reverse=True)</code> sorts names by their score, highest first. A simple loop that builds the output is also fine.",
            ]
        ),
    ],
    marks=[
        ("(a) position-by-position plan", 5),
        ("(b) blank / right / wrong branches", 6),
        ("(b) returns total", 4),
        ("(c) correct scores", 3),
        ("(c) best first", 2),
    ],
    mistakes=["Checking right before blank works too, but checking blank first makes the intent clear."],
)

# ---------- Paper 3
problem(
    "p3-trace-while",
    "trace",
    [5],
    20,
    "The savings goal",
    paper=3,
    intro=[
        "A student saves money each week. Each week the amount saved goes up by $5. The loop stops when the goal is reached."
    ],
    code="""
    goal = 100
    saved = 0
    week = 0
    amount = 10
    while saved < goal:
        week += 1
        saved += amount
        amount += 5  # TRACE
    print(f"Week {week}: ${saved}")
  """,
    code_check=dict(out="Week 5: $100"),
    parts=[
        "(a) Make a trace table of <code>week</code>, <code>saved</code> and <code>amount</code> after each pass. <b>(10 pts)</b>",
        "(b) Write the output. <b>(4 pts)</b>",
        "(c) What would happen if <code>amount += 5</code> became <code>amount -= 5</code>? Explain. <b>(6 pts)</b>",
    ],
    answer=[
        trace(
            """
      goal = 100
      saved = 0
      week = 0
      amount = 10
      while saved < goal:
          week += 1
          saved += amount
          amount += 5  # TRACE
    """,
            ["week", "saved", "amount"],
            [["1", "10", "15"], ["2", "25", "20"], ["3", "45", "25"], ["4", "70", "30"], ["5", "100", "35"]],
        ),
        prog(
            """
      goal = 100
      saved = 0
      week = 0
      amount = 10
      while saved < goal:
          week += 1
          saved += amount
          amount += 5
      print(f"Week {week}: ${saved}")
    """,
            out="Week 5: $100",
        ),
        p(
            "After week 5, <code>saved</code> is exactly 100, so <code>saved &lt; goal</code> is False and the loop stops."
        ),
        h("(c)"),
        prog(
            """
      goal = 100
      saved = 0
      amount = 10
      while saved < goal:
          saved += amount
          amount -= 5
    """,
            hangs=True,
            label="minus",
        ),
        p(
            "Saved goes 10, 15, 15, 10, 0, −15, … The amount becomes negative, so <code>saved</code> never reaches 100: an <b>endless loop</b>."
        ),
    ],
    marks=[("(a) five correct rows", 10), ("(b) output", 4), ("(c) endless loop with reason", 6)],
    mistakes=["Stopping at week 4: the test happens at the top, before week 5 runs."],
)

problem(
    "p3-bugs-regex-phone",
    "bugs",
    [2],
    20,
    "Phone number checker",
    paper=3,
    intro=[
        "The function should return True only for phone numbers in the form <code>512-555-0101</code> (3 digits, dash, 3 digits, dash, 4 digits) and nothing else. It has <b>two</b> bugs."
    ],
    code="""
    import re

    def valid_phone(text):
        return re.search(r"\\d{3}-\\d{3}-\\d{4}", text)

    for t in ["512-555-0101", "call 512-555-0101 now", "512-5550-101"]:
        print(valid_phone(t))
  """,
    code_check=dict(),
    parts=[
        "(a) What does the function return for the three tests? Why is that not True/False? <b>(8 pts)</b>",
        "(b) Find the two bugs. <b>(6 pts)</b>",
        "(c) Write the corrected function and its output. <b>(6 pts)</b>",
    ],
    answer=[
        p(
            "(a) <code>re.search</code> returns a <b>match object</b> when something matches and <code>None</code> otherwise, so it prints things like <code>&lt;re.Match object; span=(0, 12), match='512-555-0101'&gt;</code> for the first two and <code>None</code> for the third. Those are not True/False values."
        ),
        ol(
            [
                "The second test should be rejected (there is extra text around the number), but <code>search</code> finds the number <b>anywhere</b>. Anchor it with <code>^</code> and <code>$</code>.",
                "The function should return a Boolean: wrap it with <code>bool(...)</code> (or compare <code>is not None</code>).",
            ]
        ),
        prog(
            """
      import re

      def valid_phone(text):
          return bool(re.search(r"^\\d{3}-\\d{3}-\\d{4}$", text))

      for t in ["512-555-0101", "call 512-555-0101 now", "512-5550-101"]:
          print(valid_phone(t))
    """,
            out="True\nFalse\nFalse",
            label="fixed",
        ),
    ],
    marks=[
        ("(a) match object / None", 8),
        ("(b) needs anchors", 3),
        ("(b) needs bool()", 3),
        ("(c) fixed function and output", 6),
    ],
    mistakes=['Only adding <code>^</code>: "512-555-0101 now" would still pass.'],
)

problem(
    "p3-write-functions",
    "write",
    [6, 9],
    20,
    "Unit conversions with functions",
    paper=3,
    intro=["An engineering app converts measurements."],
    parts=[
        '(a) Write <code>convert(value, unit="kg")</code> that returns pounds for <code>"kg"</code> (× 2.20462) and inches for <code>"cm"</code> (÷ 2.54), and raises <code>ValueError</code> for any other unit. <b>(10 pts)</b>',
        "(b) Use <code>map</code> and a <code>lambda</code> to convert the list <code>[10, 25.4, 50]</code> from cm, rounded to 2 decimals. <b>(5 pts)</b>",
        "(c) Show a call that triggers the ValueError and catch it. <b>(5 pts)</b>",
    ],
    answer=[
        prog(
            """
      def convert(value, unit="kg"):
          if unit == "kg":
              return value * 2.20462
          elif unit == "cm":
              return value / 2.54
          else:
              raise ValueError(f"unknown unit: {unit}")

      print(round(convert(18.6), 2))
      inches = list(map(lambda v: round(convert(v, "cm"), 2), [10, 25.4, 50]))
      print(inches)
      try:
          convert(5, "mi")
      except ValueError as e:
          print("Error:", e)
    """,
            out="41.01\n[3.94, 10.0, 19.69]\nError: unknown unit: mi",
        ),
        ul(
            [
                'The default <code>unit="kg"</code> is used when no unit is given.',
                "<code>map</code> applies the lambda to every item; <code>list()</code> turns the result into a list.",
                "<code>raise</code> stops the function; the caller's <code>except</code> receives the message.",
            ]
        ),
    ],
    marks=[
        ("(a) kg and cm branches", 6),
        ("(a) raise ValueError", 4),
        ("(b) map + lambda + round", 5),
        ("(c) try/except", 5),
    ],
    mistakes=['Returning a string like "error" instead of raising.'],
)

# ---------- Paper 4
problem(
    "p4-trace-sets",
    "trace",
    [4],
    20,
    "Club memberships",
    paper=4,
    intro=["Two clubs compare their members."],
    code="""
    robotics = {"ana", "ben", "cy", "dee"}
    chess = {"cy", "eli", "ana"}
    both = robotics & chess
    either = robotics | chess
    only_robotics = robotics - chess
    chess.add("ana")
    chess.discard("zed")
    print(sorted(both), len(either))
    print(sorted(only_robotics), len(chess))
    print("eli" in robotics, (robotics ^ chess) == either - both)
  """,
    code_check=dict(out="['ana', 'cy'] 5\n['ben', 'dee'] 3\nFalse True"),
    parts=[
        "(a) Write the exact output. <b>(12 pts)</b>",
        '(b) Explain why <code>chess.add("ana")</code> and <code>chess.discard("zed")</code> change nothing and cause no error. <b>(4 pts)</b>',
        "(c) Explain the last comparison in words. <b>(4 pts)</b>",
    ],
    answer=[
        prog(
            """
      robotics = {"ana", "ben", "cy", "dee"}
      chess = {"cy", "eli", "ana"}
      both = robotics & chess
      either = robotics | chess
      only_robotics = robotics - chess
      chess.add("ana")
      chess.discard("zed")
      print(sorted(both), len(either))
      print(sorted(only_robotics), len(chess))
      print("eli" in robotics, (robotics ^ chess) == either - both)
    """,
            out="['ana', 'cy'] 5\n['ben', 'dee'] 3\nFalse True",
        ),
        p(
            "(b) ana is already in the set, and sets keep each value once. <code>discard</code> removes a value only if it is there and never raises (unlike <code>remove</code>, which raises KeyError)."
        ),
        p(
            '(c) "In exactly one club" (<code>^</code>) is the same as "in either club, but not in both" (union minus intersection).'
        ),
    ],
    marks=[("(a) line 1", 4), ("(a) line 2", 4), ("(a) line 3", 4), ("(b)", 4), ("(c)", 4)],
    mistakes=["Counting 7 people in <code>either</code>: union removes the duplicates."],
)

problem(
    "p4-bugs-csv",
    "bugs",
    [8],
    20,
    "The CSV grade book",
    paper=4,
    intro=[
        "The program writes a CSV of scores and then prints the average. It should print <code>Average: 84.0</code>. It has <b>two</b> bugs."
    ],
    code="""
    import csv
    rows = [["name", "score"], ["ava", 90], ["ben", 78]]
    with open("grades.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)

    total = 0
    with open("grades.csv", newline="", encoding="utf-8") as f:
        data = list(csv.reader(f))
    for name, score in data:
        total += score
    print("Average:", total / len(data))
  """,
    code_check=dict(raises="TypeError"),
    parts=[
        "(a) Which error happens, on which line, and why? <b>(6 pts)</b>",
        "(b) Find the second bug (it affects both the loop and the average). <b>(6 pts)</b>",
        "(c) Write the corrected reading part. <b>(8 pts)</b>",
    ],
    answer=[
        prog(
            """
      import csv
      rows = [["name", "score"], ["ava", 90], ["ben", 78]]
      with open("grades.csv", "w", newline="", encoding="utf-8") as f:
          csv.writer(f).writerows(rows)

      total = 0
      with open("grades.csv", newline="", encoding="utf-8") as f:
          data = list(csv.reader(f))
      for name, score in data:
          total += score
      print("Average:", total / len(data))
    """,
            raises="TypeError",
            label="buggy",
        ),
        p(
            "(a) <code>total += score</code>: <code>csv.reader</code> gives every value as a <b>string</b>, so <code>0 + 'score'</code> is a TypeError. It even fails on the very first row, which is the header."
        ),
        p(
            '(b) The <b>header row</b> <code>["name", "score"]</code> is treated as data. It must be skipped (<code>data[1:]</code>), and the average must divide by the number of <b>students</b>, not rows.'
        ),
        prog(
            """
      import csv
      rows = [["name", "score"], ["ava", 90], ["ben", 78]]
      with open("grades.csv", "w", newline="", encoding="utf-8") as f:
          csv.writer(f).writerows(rows)

      total = 0
      with open("grades.csv", newline="", encoding="utf-8") as f:
          data = list(csv.reader(f))
      students = data[1:]
      for name, score in students:
          total += int(score)
      print("Average:", total / len(students))
    """,
            out="Average: 84.0",
            label="fixed",
        ),
    ],
    marks=[
        ("(a) TypeError, values are str", 6),
        ("(b) header row counted", 6),
        ("(c) skip header + int() + right count", 8),
    ],
    mistakes=["Skipping the header but still dividing by <code>len(data)</code> (3): gives 56.0."],
)

problem(
    "p4-design-itinerary",
    "design",
    [3, 9],
    20,
    "Trip planner",
    paper=4,
    intro=[
        'A travel app has <code>cities = ["Austin", "Dallas", "Houston"]</code> and <code>days = [2, 1, 3]</code> (nights in each). The trip starts on 2026-12-20.'
    ],
    parts=[
        "(a) Explain how you would pair each city with its nights, and how to work out each arrival date. <b>(6 pts)</b>",
        "(b) Write the program to print each stop as <code>Austin: Dec 20 (2 nights)</code> and the return date. <b>(10 pts)</b>",
        "(c) Use <code>itertools.permutations</code> to say how many different orders the 3 cities could be visited in. <b>(4 pts)</b>",
    ],
    answer=[
        p(
            "(a) <code>zip(cities, days)</code> pairs them in order. Keep a <code>current</code> date; print it for each city, then add <code>timedelta(days=n)</code> to move to the next arrival."
        ),
        prog(
            """
      from datetime import date, timedelta
      from itertools import permutations

      cities = ["Austin", "Dallas", "Houston"]
      days = [2, 1, 3]
      current = date(2026, 12, 20)
      for city, n in zip(cities, days):
          print(f"{city}: {current.strftime('%b %d')} ({n} nights)")
          current += timedelta(days=n)
      print("Home:", current.strftime("%b %d, %Y"))
      print("Possible orders:", len(list(permutations(cities))))
    """,
            out="Austin: Dec 20 (2 nights)\nDallas: Dec 22 (1 nights)\nHouston: Dec 23 (3 nights)\nHome: Dec 26, 2026\nPossible orders: 6",
        ),
        ul(
            [
                "<code>%b</code> is the short month name and <code>%d</code> the day.",
                "Order matters for a route, so permutations: 3 × 2 × 1 = 6.",
                "Printing \"1 nights\" is a small grammar slip; <code>'night' if n == 1 else 'nights'</code> would fix it.",
            ]
        ),
    ],
    marks=[
        ("(a) zip + timedelta plan", 6),
        ("(b) loop with zip", 3),
        ("(b) dates advance correctly", 4),
        ("(b) formatted output", 3),
        ("(c) 6 permutations", 4),
    ],
    mistakes=["Using <code>combinations</code>: that ignores order."],
)

paper(
    1,
    "Practice paper 1",
    ["p1-trace-bank", "p1-bugs-temps", "p1-write-receipt"],
    "Loops, functions, lists, dictionaries and f-strings.",
)
paper(
    2,
    "Practice paper 2",
    ["p2-trace-strings", "p2-whatif-dict", "p2-design-quiz"],
    "Strings, list comprehensions, dictionaries and functions.",
)
paper(
    3,
    "Practice paper 3",
    ["p3-trace-while", "p3-bugs-regex-phone", "p3-write-functions"],
    "while loops, regex, functions, map/lambda and exceptions.",
)
paper(
    4,
    "Practice paper 4",
    ["p4-trace-sets", "p4-bugs-csv", "p4-design-itinerary"],
    "Sets, CSV files, zip, datetime and itertools.",
)
