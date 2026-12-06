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
      { exam: 'Typical question: a function with a default and a keyword argument is called a few different ways, and you pick what it prints. Work out which parameter each value lands in before reading the options.' },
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
  // Quiz questions live in tools/examstyle.py (generated into examstyle.js) and are added in exams.js.
  quiz: [],
});
})();
