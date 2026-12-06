(function () {
const R = String.raw, D = '$';
CS.unit({
  id: 8, day: 2, minutes: 45,
  title: 'Errors, Exceptions & Modules',
  short: 'Reading error messages, try/except/else/finally, raise, import.',
  lectures: 'Lecture 7',
  intro: 'Exam questions ask you to name the error a line causes, predict what a try/except prints, or validate input safely. Modules (import, from … import, as) come up as short MCQs.',
  sections: [
    { title: 'The errors you will meet', blocks: [
      { table: [['Error', 'Cause', 'Example'],
        ['<code>SyntaxError</code>', 'code is not valid Python', 'missing <code>:</code>, unclosed bracket or quote'],
        ['<code>IndentationError</code>', 'wrong indentation', 'nothing indented after <code>if x:</code>'],
        ['<code>NameError</code>', 'name not defined', '<code>print(totl)</code>'],
        ['<code>TypeError</code>', 'operation on the wrong type', '<code>"5" + 3</code>, wrong number of arguments'],
        ['<code>ValueError</code>', 'right type, bad value', '<code>int("abc")</code>'],
        ['<code>IndexError</code>', 'position out of range', '<code>[1, 2, 3][3]</code>'],
        ['<code>KeyError</code>', 'dictionary key missing', '<code>{"a": 1}["b"]</code>'],
        ['<code>AttributeError</code>', 'method doesn\'t exist for that type', '<code>[1, 2].add(3)</code>'],
        ['<code>ZeroDivisionError</code>', 'divide by zero', '<code>10 / 0</code>'],
        ['<code>FileNotFoundError</code>', 'opening a missing file to read', '<code>open("nope.txt")</code>'],
        ['<code>ModuleNotFoundError</code>', 'import of a missing module', '<code>import numpyy</code>'],
        ['<code>UnboundLocalError</code>', 'changing a global inside a function without <code>global</code>', '<code>count += 1</code>']] },
      { analogy: 'An error message is a car\'s dashboard warning light: it names the problem (last line) and tells you where to look (the line number). Read it instead of guessing.' },
      { run: R`numbers = [1, 2, 3]
print(numbers[3])`, error: true },
      { tip: 'Read tracebacks from the <b>bottom</b>: the last line is the error type and message; the line above shows where it happened.' },
    ] },
    { title: 'try / except', blocks: [
      'Put risky code in <code>try</code>. If an error happens, Python jumps to the matching <code>except</code> instead of crashing.',
      { svg: R`<svg viewBox="0 0 640 180" role="img" aria-label="try block: if no error run else then finally; if error run except then finally">
        <g font-size="13">
        <rect class="hl" x="20" y="65" width="120" height="50" rx="10"/><text x="80" y="95" text-anchor="middle" class="mono" font-weight="700">try:</text>
        <rect class="good" x="230" y="15" width="150" height="46" rx="10"/><text x="305" y="43" text-anchor="middle" class="mono">else:</text>
        <rect class="bad" x="230" y="120" width="150" height="46" rx="10"/><text x="305" y="148" text-anchor="middle" class="mono">except Error:</text>
        <rect class="box" x="470" y="65" width="150" height="50" rx="10"/><text x="545" y="95" text-anchor="middle" class="mono">finally:</text>
        <path class="accline" d="M140 80 L225 40 M140 100 L225 140 M380 38 L465 82 M380 143 L465 100"/>
        <text x="170" y="48" class="mutedt" font-size="12">no error</text><text x="160" y="140" class="mutedt" font-size="12">error</text>
        <text x="545" y="140" text-anchor="middle" class="mutedt" font-size="12">always runs</text></g></svg>`,
        caption: 'else runs only when try succeeded; finally runs either way.' },
      { run: R`try:
    result = 10 / 0
    print("This line is skipped")
except ZeroDivisionError:
    print("You can't divide by zero!")
print("The program keeps going")` },
      { h: 'Several exceptions, else and finally' },
      { run: R`for text in ["10", "abc", "0"]:
    try:
        number = int(text)
        answer = 100 / number
    except ValueError:
        print(text, "-> not a number")
    except ZeroDivisionError:
        print(text, "-> cannot divide by zero")
    else:
        print(text, "-> answer is", answer)
    finally:
        print("   checked", text)` },
      { h: 'Keep asking until the input is valid' },
      { run: R`while True:
    text = input()
    try:
        age = int(text)
        break                       # valid -> leave the loop
    except ValueError:
        print("Please enter a whole number")
print("Age:", age)`, stdin: 'twenty\n2O\n20\n' },
      { trap: 'Only catch errors you expect. A bare <code>except:</code> hides real bugs (even typos). Name the error: <code>except ValueError:</code>. Use <code>except (ValueError, TypeError):</code> for two.' },
    ] },
    { title: 'Raising your own errors', blocks: [
      'Use <code>raise</code> to signal that something is wrong — for example a negative age. The caller can catch it.',
      { run: R`def set_age(age):
    if age < 0:
        raise ValueError("Age can't be negative!")
    return age

try:
    set_age(-5)
except ValueError as err:
    print("Problem:", err)` },
      { note: 'You can define your own error type (advanced): <code>class NegativeNumberError(Exception): pass</code>, then <code>raise NegativeNumberError("...")</code>.' },
    ] },
    { title: 'Modules, packages & pip', blocks: [
      'A <b>module</b> is a <code>.py</code> file of reusable code. A <b>package</b> is a folder of modules (often with an <code>__init__.py</code>). Python ships with many modules (the standard library); others are installed with <code>pip</code>.',
      { table: [['Import style', 'Use it as'],
        ['<code>import math</code>', '<code>math.sqrt(16)</code>'],
        ['<code>from math import sqrt, pi</code>', '<code>sqrt(16)</code>, <code>pi</code>'],
        ['<code>import random as rd</code>', '<code>rd.randint(1, 6)</code>'],
        ['<code>from utilities import add as plus</code>', '<code>plus(2, 3)</code>']] },
      { run: R`import math
from random import randint, seed
import statistics as stats
seed(3)
print(math.ceil(0.514), math.pi > 3.14, randint(1, 6))
print(stats.mean([82, 91, 76]))` },
      { h: '__name__ == "__main__"' },
      'Every module has <code>__name__</code>. It is <code>"__main__"</code> when the file is run directly, and the module\'s name when it is imported. Code under <code>if __name__ == "__main__":</code> runs only when you run that file yourself.',
      { code: R`# utilities.py
def add(a, b):
    return a + b

if __name__ == "__main__":
    print("Testing:", add(2, 3))   # not run when another file imports utilities` },
      { h: 'pip' },
      { table: [['Command (in a terminal)', 'Does'],
        ['<code>pip install requests</code>', 'install a package'],
        ['<code>pip install --upgrade numpy</code>', 'upgrade'],
        ['<code>pip uninstall flask</code>', 'remove'],
        ['<code>pip list</code>', 'show installed packages'],
        ['<code>pip freeze &gt; requirements.txt</code>', 'save versions to a file'],
        ['<code>pip install -r requirements.txt</code>', 'install everything listed']] },
      { tip: 'In Colab, run pip with an exclamation mark: <code>!pip install numpy</code>.' },
    ] },
  ],
  cheat: [
    { code: R`try:
    risky()
except ValueError:            # name the error
    ...
except (KeyError, IndexError) as err:
    print(err)
else:                         # only if no error
    ...
finally:                      # always
    ...
raise ValueError("message")
import math   from math import sqrt   import random as rd
if __name__ == "__main__": ...` },
    { list: ['Syntax/Indentation → code shape. Name → undefined. Type → wrong type. Value → bad value.', 'Index → list position. Key → dict key. ZeroDivision → / 0. FileNotFound → missing file.'] },
  ],
  // Quiz questions live in tools/examstyle.py (generated into examstyle.js) and are added in exams.js.
  quiz: [],
});
})();
