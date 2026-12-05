(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 7, day: 2, minutes: 70,
  title: 'Functions',
  short: 'def, parameters, return, defaults, keyword arguments, scope, lambda.',
  lectures: 'Lecture 6',
  intro: 'PL4, EL-02 and the zyBooks labs (driving cost, income tax form) all ask you to <b>define and call functions that return values</b>. Later problems reuse your earlier functions, so they must be correct.',
  sections: [
    { title: 'Defining and calling functions', blocks: [
      'A <b>function</b> is a named, reusable block of code. You <b>define</b> it once with <code>def</code>, then <b>call</b> it as many times as you like.',
      { analogy: 'A function is a recipe card. Writing the card (<code>def</code>) doesn\'t cook anything. Cooking happens each time someone <b>follows</b> the card (calls it) — with their own ingredients (arguments).' },
      { svg: R`<svg viewBox="0 0 640 170" role="img" aria-label="Arguments 10 and 9.8 go into calculate_force, which returns 98.0 to the caller">
        <rect class="box" x="10" y="55" width="150" height="60" rx="10"/><text x="85" y="80" text-anchor="middle" class="mono" font-size="13">calculate_force(</text><text x="85" y="100" text-anchor="middle" class="mono" font-size="13">10, 9.8)</text>
        <rect class="hl" x="230" y="25" width="200" height="120" rx="12"/><text x="330" y="50" text-anchor="middle" class="mono" font-size="13" font-weight="700">def calculate_force(</text><text x="330" y="68" text-anchor="middle" class="mono" font-size="13" font-weight="700">mass, acceleration):</text>
        <text x="330" y="98" text-anchor="middle" class="mono" font-size="12">mass = 10</text><text x="330" y="114" text-anchor="middle" class="mono" font-size="12">acceleration = 9.8</text><text x="330" y="134" text-anchor="middle" class="mono" font-size="12">return mass * acceleration</text>
        <rect class="good" x="500" y="55" width="130" height="60" rx="10"/><text x="565" y="82" text-anchor="middle" class="mono" font-size="16" font-weight="700">98.0</text><text x="565" y="102" text-anchor="middle" font-size="12">sent back</text>
        <path class="accline" d="M160 85 H225 M430 85 H495"/><path class="acc" d="M225 85 l-8 -5 v10z M495 85 l-8 -5 v10z"/>
        <text x="192" y="76" text-anchor="middle" font-size="11" class="mutedt">arguments</text><text x="462" y="76" text-anchor="middle" font-size="11" class="mutedt">return</text></svg>`,
        caption: 'Arguments fill the parameters; return sends one result back to where the function was called.' },
      { run: R`def calculate_force(mass, acceleration):
    return mass * acceleration

f1 = calculate_force(10, 9.8)       # call it - the result is stored
f2 = calculate_force(15, 9.8)
print(f"Force 1: {f1} N, Force 2: {f2:.1f} N")` },
      { table: [['Word', 'Meaning'],
        ['parameter', 'the name in the <code>def</code> line (<code>mass</code>)'],
        ['argument', 'the actual value you pass in the call (<code>10</code>)'],
        ['return value', 'what the call evaluates to']] },
      { trap: 'Defining a function does not run it. If nothing happens, check you actually <b>called</b> it — with parentheses: <code>show_menu()</code>, not <code>show_menu</code>.' },
    ] },
    { title: 'return vs print', blocks: [
      '<code>print</code> shows text on the screen. <code>return</code> hands a value back to your code so you can store it, add it, compare it or pass it to another function. Graders that call your function check the <b>returned</b> value.',
      { run: R`def area_print(w, h):
    print(w * h)          # shows it, but gives nothing back

def area_return(w, h):
    return w * h          # gives the value back

a = area_print(3, 4)      # prints 12
b = area_return(3, 4)     # prints nothing
print("a =", a)           # None!
print("b =", b, "b * 2 =", b * 2)` },
      { trap: 'A function with no <code>return</code> returns <code>None</code>. If a lab says "<b>returns</b> the cost", don\'t <code>print</code> inside the function.' },
      { h: 'return ends the function immediately' },
      { run: R`def check_stock(pizza, quantity, stock):
    if pizza not in stock or quantity <= 0:
        return False                  # leave early: nothing below runs
    return quantity <= stock[pizza]   # True or False

stock = {"Margherita": 5, "Veggie": 2}
print(check_stock("Margherita", 5, stock), check_stock("Veggie", 3, stock), check_stock("Hawaiian", 1, stock))

def find_first_even(numbers):
    for n in numbers:
        if n % 2 == 0:
            return n                 # stops the loop AND the function
    return None                      # only reached if no even number
print(find_first_even([1, 3, 8, 10]))` },
      { tip: 'Return several values by separating them with commas — Python packs them into a tuple. Unpack when you call: <code>approved, remaining, count = run_kitchen(queue, stock)</code>.' },
      { run: R`def stats(values):
    return min(values), max(values), sum(values) / len(values)

low, high, avg = stats([4, 9, 2, 7])
print(low, high, avg)` },
    ] },
    { title: 'Default & keyword arguments', blocks: [
      'A <b>default</b> value is used when the caller leaves that argument out. A <b>keyword argument</b> names the parameter in the call, so order no longer matters and the call is easier to read.',
      { run: R`BAG_FEE = 25
FLIGHT_PRICES = {"BX101": 120, "BX303": 95}

def final_cost(flight_code, tickets=1, checked_bag=False):
    total = FLIGHT_PRICES[flight_code] * tickets
    if checked_bag:
        total += tickets * BAG_FEE
    return total

print(final_cost("BX303"))                                # both defaults
print(final_cost("BX101", 2))                             # tickets=2
print(final_cost("BX101", tickets=2, checked_bag=True))   # keyword args
print(final_cost(checked_bag=True, flight_code="BX303"))  # any order with keywords` },
      { trap: 'Parameters with defaults must come <b>after</b> those without: <code>def f(a, b=1)</code> ✔, <code>def f(a=1, b)</code> ✘ SyntaxError.' },
      { exam: 'Typical task: "Define <code>order_cost(pizza, quantity=1, delivery=False)</code> that returns the price plus a delivery fee if delivery is True. Call it with the keyword argument." Practise exactly this shape.' },
    ] },
    { title: 'Scope: local vs global', blocks: [
      'Variables created <b>inside</b> a function are <b>local</b> — they exist only while the function runs. Variables created at the top level are <b>global</b> and can be <b>read</b> inside functions.',
      { svg: R`<svg viewBox="0 0 640 160" role="img" aria-label="Global box containing greeting and counter; inside, a function box with local message that cannot be seen outside">
        <rect class="box" x="10" y="10" width="620" height="140" rx="12"/><text x="25" y="32" font-weight="700">Global scope</text>
        <text x="25" y="58" class="mono" font-size="13">greeting = "Hello"</text><text x="25" y="80" class="mono" font-size="13">counter = 10</text>
        <rect class="hl" x="300" y="30" width="310" height="105" rx="10"/><text x="315" y="52" font-weight="700">inside print_message()</text>
        <text x="315" y="78" class="mono" font-size="13">message = "local"   ✔ visible here</text><text x="315" y="100" class="mono" font-size="13">print(greeting)     ✔ can READ globals</text>
        <text x="315" y="122" class="mono" font-size="13">counter += 1        ✘ UnboundLocalError</text>
        <text x="25" y="128" class="mono" font-size="13" style="fill:var(--bad)">print(message)  ✘ NameError</text></svg>`,
        caption: 'Functions can read globals, but cannot change them (unless declared global), and their locals vanish afterwards.' },
      { run: R`greeting = "Hello"
def print_message():
    message = "I am local"
    print(greeting, "-", message)    # reading a global is fine
print_message()
# print(message)   -> NameError: message only lived inside the function

counter = 10
def increment():
    global counter      # needed to CHANGE a global
    counter += 1
increment()
print(counter)` },
      { tip: 'Cleaner than <code>global</code>: pass values in as arguments and <code>return</code> the new value: <code>counter = increment(counter)</code>.' },
    ] },
    { title: 'Building programs from small functions', blocks: [
      'Labs build up step by step: one function per job, and later functions call earlier ones. This is the income-tax-form style.',
      { run: R`def calc_agi(wages, interest, unemployment):
    return abs(wages) + abs(interest) + abs(unemployment)

def get_deduction(status):
    if status == 0:
        return 6000
    elif status == 1:
        return 12000
    elif status == 2:
        return 24000
    return 6000

def calc_taxable(agi, deduction):
    taxable = agi - deduction
    return taxable if taxable > 0 else 0

agi = calc_agi(20000, 23, 500)
deduction = get_deduction(1)
print(f"AGI: ${D}{agi:,}")
print(f"Deduction: ${D}{deduction:,}")
print(f"Taxable income: ${D}{calc_taxable(agi, deduction):,}")` },
      { h: 'Functions that take a list or dictionary' },
      { run: R`def cheapest_flight(prices):
    lowest_price = float("inf")
    cheapest_code = ""
    for code, price in prices.items():
        if price < lowest_price:
            lowest_price = price
            cheapest_code = code
    return cheapest_code                 # return AFTER the loop

prices = {"BX101": 120, "BX202": 175, "BX303": 95}
best = cheapest_flight(prices)
print(best, prices[best])` },
      { trap: 'Careful: a function that changes a list or dict you passed in changes the caller\'s copy too (they are mutable). Use <code>remaining = stock.copy()</code> inside the function if the original must stay the same.' },
      { h: 'Docstrings' },
      { code: R`def find_average(numbers):
    """Return the average of a list of numbers."""
    return sum(numbers) / len(numbers)
help(find_average)     # shows the docstring` },
    ] },
    { title: '*args, **kwargs & lambda', blocks: [
      '<code>*args</code> collects any number of extra positional arguments into a tuple. <code>**kwargs</code> collects extra keyword arguments into a dictionary.',
      { run: R`def build_machine(*components, **settings):
    print("Components:", components)
    for key, value in settings.items():
        print(f"  {key}: {value}")

build_machine("Motor", "Gears", speed=120, power="High")` },
      { h: 'lambda: tiny one-line functions' },
      '<code>lambda x: x * 2</code> is a function with no name. You will mainly use it as the <code>key</code> for sorting.',
      { run: R`points = [(2, 3), (1, 5), (4, 1)]
print(sorted(points, key=lambda p: p[1]))            # sort by y
orders = [("Ava", 32), ("Noah", 12), ("Mia", 36)]
print(sorted(orders, key=lambda o: o[1], reverse=True))
add = lambda a, b: a + b
print(add(2, 3))` },
      { note: 'Generators (<code>yield</code>) and decorators (<code>@</code>) were marked advanced in the lectures. Recognise them, but focus your time on def / return / defaults.' },
    ] },
  ],
  cheat: [
    { code: R`def name(a, b=1, flag=False):     # defaults LAST
    """Docstring."""
    if bad: return False          # return ends the function
    return a * b                  # one value
    return x, y                   # several -> tuple
result = name(5, flag=True)       # keyword argument
x, y = two_values()               # unpack
global counter                    # only to CHANGE a global
def f(*args, **kwargs):           # args tuple, kwargs dict
sorted(items, key=lambda t: t[1], reverse=True)` },
    { list: ['No return → returns None.', 'print shows; return gives back.', 'Locals disappear after the call.', 'Check <code>key in dict</code> before <code>dict[key]</code> inside functions.'] },
  ],
  quiz: [
    { type: 'output', tag: 'return vs print', q: 'What is printed?', code: R`def double(x):
    print(x * 2)
result = double(4)
print(result)`, answer: '8\nNone', explain: 'The function prints 8 but has no return, so <code>result</code> is None.' },
    { type: 'output', tag: 'return', q: 'What is printed?', code: R`def check(n):
    if n > 10:
        return "big"
    return "small"
    print("done")
print(check(15), check(3))`, answer: 'big small', explain: '<code>return</code> ends the function, so the print after it never runs.' },
    { type: 'output', tag: 'defaults', q: 'What is printed?', code: R`def cost(price, qty=1, delivery=False):
    total = price * qty
    if delivery:
        total += 4
    return total
print(cost(13), cost(14, 2, delivery=True), cost(12, delivery=True))`, answer: '13 32 16', explain: '13×1; 14×2 + 4; 12×1 + 4.' },
    { type: 'mcq', tag: 'defaults', q: 'Which function header is valid?', options: ['<code>def f(a=1, b):</code>', '<code>def f(a, b=1):</code>', '<code>def f(a=1, b, c=2):</code>', '<code>def f(=1):</code>'], answer: 1, explain: 'Parameters with default values must come after the ones without.' },
    { type: 'mcq', tag: 'scope', q: 'A variable <code>message</code> is created inside a function. What happens if you print it outside, after calling the function?', options: ['It prints the last value', 'NameError', 'It prints None', 'It prints an empty string'], answer: 1, explain: 'Local variables only exist while the function runs.' },
    { type: 'output', tag: 'scope', q: 'What is printed?', code: R`x = 5
def change():
    x = 99
    return x
y = change()
print(x, y)`, answer: '5 99', explain: 'The <code>x = 99</code> inside the function is a new local variable; the global x stays 5.' },
    { type: 'output', tag: 'multiple returns', q: 'What is printed?', code: R`def split_name(full):
    first, last = full.split()
    return last, first
a, b = split_name("Ava Brown")
print(a, b)`, answer: 'Brown Ava', explain: 'The function returns a tuple (last, first), unpacked into a and b.' },
    { type: 'output', tag: 'mutable arguments', q: 'What is printed?', code: R`def add_item(items):
    items.append("new")
cart = ["a"]
add_item(cart)
print(cart)`, answer: "['a', 'new']", explain: 'Lists are mutable: the function changed the same list the caller holds.' },
    { type: 'fill', tag: 'return', q: 'Fill in the blank so the function gives back the total instead of printing it.', code: R`def driving_cost(mpg, dollars_per_gallon, miles):
    ____ miles / mpg * dollars_per_gallon
print(f"{driving_cost(20.0, 3.1599, 50.0):.2f}")`, answers: ['return'], check: '7.90', explain: '<code>return</code> sends the value back so the f-string can format it.' },
    { type: 'output', tag: 'lambda', q: 'What is printed?', code: R`pairs = [("Ava", 3), ("Noah", 1), ("Mia", 2)]
print([p[0] for p in sorted(pairs, key=lambda p: p[1])])`, answer: "['Noah', 'Mia', 'Ava']", explain: 'Sorted by the number in each tuple: 1, 2, 3.' },
    { type: 'mcq', tag: 'calling', q: 'You wrote <code>def show_flights():</code> with print statements inside, but nothing appears. Most likely reason?', options: ['print does not work inside functions', 'You never called <code>show_flights()</code>', 'Functions need a return to print', 'The name is too long'], answer: 1, explain: 'Defining a function does not run it; you must call it.' },
    { type: 'output', tag: '*args', q: 'What is printed?', code: R`def total(*nums):
    return sum(nums), len(nums)
print(total(1, 2, 3))`, answer: '(6, 3)', explain: '<code>*nums</code> collects the arguments into a tuple; the function returns a tuple of two values.' },
    { type: 'code', tag: 'functions', q: 'Write <code>driving_cost(miles_per_gallon, dollars_per_gallon, miles_driven)</code> that <b>returns</b> the cost. The main program reads mpg and price per gallon (floats, two lines) and prints the cost for 10, 50 and 400 miles, each with 2 decimals on its own line.', starter: R`def driving_cost(miles_per_gallon, dollars_per_gallon, miles_driven):
    pass

mpg = float(input())
price = float(input())
`, tests: [{ stdin: '20.0\n3.1599\n', expected: '1.58\n7.90\n63.20' }, { stdin: '30.0\n3.9\n', expected: '1.30\n6.50\n52.00' }, { stdin: '20.0\n3.1599\n', append: R`print(round(driving_cost(20.0, 3.1599, 50.0), 5))`, expected: '1.58\n7.90\n63.20\n7.89975', label: 'function returns 7.89975 for (20.0, 3.1599, 50.0)' }],
      solution: R`def driving_cost(miles_per_gallon, dollars_per_gallon, miles_driven):
    return miles_driven / miles_per_gallon * dollars_per_gallon

mpg = float(input())
price = float(input())
for miles in [10, 50, 400]:
    print(f"{driving_cost(mpg, price, miles):.2f}")`, explain: 'Gallons used = miles / mpg; multiply by the price. The function returns the number; the main program formats it.' },
    { type: 'code', tag: 'functions', q: 'Write <code>check_seats(flight_code, tickets, seats)</code>. Return <code>False</code> if the flight is not a key in <code>seats</code> or tickets is 0 or less; otherwise return whether enough seats remain. Do not print inside the function.', starter: R`available_seats = {"BX101": 4, "BX202": 3, "BX303": 2}

def check_seats(flight_code, tickets, seats):
    pass
`, tests: [{ append: R`print(check_seats("BX101", 3, available_seats))`, expected: 'True', label: '("BX101", 3)' }, { append: R`print(check_seats("BX303", 3, available_seats))`, expected: 'False', label: '("BX303", 3)' }, { append: R`print(check_seats("BX999", 1, available_seats))`, expected: 'False', label: 'unknown flight' }, { append: R`print(check_seats("BX202", 0, available_seats), check_seats("BX202", 3, available_seats))`, expected: 'False True', label: 'zero tickets / exact fit' }],
      solution: R`available_seats = {"BX101": 4, "BX202": 3, "BX303": 2}

def check_seats(flight_code, tickets, seats):
    if flight_code not in seats or tickets <= 0:
        return False
    return tickets <= seats[flight_code]`, explain: 'Test the key before reading <code>seats[flight_code]</code>, or BX999 raises a KeyError.' },
    // ---- exam pool ----
    { pool: 'exam', type: 'output', tag: 'functions calling functions', q: 'What is printed?', code: R`def base(price, n):
    return price * n
def final(price, n=1, bag=False):
    total = base(price, n)
    if bag:
        total += 25 * n
    return total
print(final(95), final(120, n=2, bag=True))`, answer: '95 290', explain: '95×1 = 95. 120×2 = 240, plus 2 bags × 25 = 290.' },
    { pool: 'exam', type: 'mcq', tag: 'scope', q: 'What error does this raise? <code>count = 0</code> / <code>def inc(): count += 1</code> / <code>inc()</code>', options: ['NameError', 'UnboundLocalError', 'TypeError', 'No error'], answer: 1, explain: 'Assigning to <code>count</code> makes it local, but it is read before it has a local value. Use <code>global count</code> or pass it in and return it.' },
    { pool: 'exam', type: 'code', tag: 'functions', q: 'Write <code>process_bookings(requests, seats)</code>. Work on a copy of <code>seats</code>. For each <code>(name, code, tickets)</code>, if the flight exists, tickets > 0 and enough seats remain, subtract the seats and add the tuple to <code>confirmed</code>; otherwise count a rejection. Return <code>confirmed, remaining, rejected</code>.', starter: R`available_seats = {"BX101": 4, "BX202": 3, "BX303": 2}
booking_requests = [("Ava", "BX101", 2), ("Noah", "BX202", 1), ("Mia", "BX101", 3),
                    ("Liam", "BX303", 1), ("Zoe", "BX202", 2)]

def process_bookings(requests, seats):
    pass

confirmed, left, rejected = process_bookings(booking_requests, available_seats)
print(confirmed)
print(left, rejected)
print(available_seats)`, tests: [{ expected: "[('Ava', 'BX101', 2), ('Noah', 'BX202', 1), ('Liam', 'BX303', 1), ('Zoe', 'BX202', 2)]\n{'BX101': 2, 'BX202': 0, 'BX303': 1} 1\n{'BX101': 4, 'BX202': 3, 'BX303': 2}" }],
      solution: R`available_seats = {"BX101": 4, "BX202": 3, "BX303": 2}
booking_requests = [("Ava", "BX101", 2), ("Noah", "BX202", 1), ("Mia", "BX101", 3),
                    ("Liam", "BX303", 1), ("Zoe", "BX202", 2)]

def process_bookings(requests, seats):
    remaining = seats.copy()
    confirmed = []
    rejected = 0
    for name, code, tickets in requests:
        if code in remaining and tickets > 0 and tickets <= remaining[code]:
            remaining[code] -= tickets
            confirmed.append((name, code, tickets))
        else:
            rejected += 1
    return confirmed, remaining, rejected

confirmed, left, rejected = process_bookings(booking_requests, available_seats)
print(confirmed)
print(left, rejected)
print(available_seats)`, explain: 'Each request is checked against the <b>updated</b> remaining seats, so Mia is rejected after Ava takes 2 of 4.' },
    { pool: 'exam', type: 'output', tag: 'return', q: 'What is printed?', code: R`def first_over(values, limit):
    for v in values:
        if v > limit:
            return v
print(first_over([3, 8, 12], 5), first_over([1, 2], 5))`, answer: '8 None', explain: 'The first value over 5 is returned immediately. With no match, the loop ends and the function returns None.' },
  ],
});
})();
