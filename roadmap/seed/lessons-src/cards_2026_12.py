# December 2026, every lesson. Card kinds: idea | example | try | mistake | real. Q = quizzes, E = explain it back.
# /teach format (roadmap/.unslop/content.md, round 6): each card can end in a quick check; "try" cards are partly finished
# examples with a blank; E[lid] = {q, pts, read}. Answers in a question are about the same length, and the right one moves around.
C = {}; Q = {}; E = {}
def ck(q, a, ok, why): return dict(q=q, a=a, ok=ok, why=why)

C['w01-1'] = [
 dict(k='idea', h='Every value has a type', src=0,
  p="Say you log a shift: 7.5 hours, your name, and a list of shift lengths. Python sees three kinds of value there: a **float** (7.5), a **str** (text in quotes) and a **list**. Whole numbers are **int**.\n\nThe type decides what you can do with a value. You can add numbers, join strings with `+`, and grab list items by position, starting from 0. `shifts[-1]` counts from the end.\n\nOne catch: `/` always gives you a float. If you want a whole number, use `//`.",
  code='hours = 7.5\nname = "Kyle"\nshifts = [4, 6, 5]\nprint(17 / 5, 17 // 5)\nprint(shifts[0], shifts[-1])', out='',
  check=ck("What does `[8, 3, 9, 2][-2]` give?", ["3", "9", "2"], 1, "-1 is the last item, so -2 is the one just before it: 9.")),
 dict(k='idea', h='Decide with if, repeat with for', src=2,
  p="Most programs come down to two moves: make a decision, and repeat a step.\n\n`if` / `elif` / `else` runs a block only when its condition is true. `for` walks through every item in a list, one at a time. `range(n)` gives you 0 up to n - 1, so `range(3)` is 0, 1, 2.\n\nHow does Python know what's inside the block? **Indentation**. The indented lines are the block, so those spaces really matter.",
  code='for h in shifts:\n    if h >= 6:\n        print(h, "long shift")\n    else:\n        print(h, "short shift")\n\nfor i in range(3):\n    print(i)', out='',
  check=ck("What's the last number `for i in range(4): print(i)` prints?", ["4", "3", "5"], 1, "range(4) stops before 4, so it prints 0, 1, 2 and 3.")),
 dict(k='idea', h='while repeats until something changes', src=1,
  p="Sometimes you don't know how many rounds you need. Say you keep adding 6-hour shifts until you pass 20 hours. That's a job for **while**: it repeats as long as its condition is true.\n\n`break` jumps out of the loop early, and `continue` skips to the next round.\n\nThe classic trap: if nothing inside the loop changes the condition, it never stops. That's an **infinite loop**.",
  code='total = 0\nwhile total < 20:\n    total += 6\nprint(total)', out='',
  check=ck("`n = 1`, then `while n < 10: n = n * 2`. What is n after the loop?", ["8", "10", "16"], 2, "n goes 1, 2, 4, 8, 16. At 16, n < 10 is false, so the loop stops.")),
 dict(k='idea', h='Functions package a step you reuse', src=3,
  p="If you work out pay in five places, write it once as a **function**. `def` gives a block of code a name.\n\n**Parameters** are its inputs. They can have defaults, like `rate=28.0`, so a caller can leave them out or pass another value by name.\n\n`return` sends a value back to whoever called it. Leave it out and the function quietly returns **None**.",
  code='def pay(hours, rate=28.0):\n    return hours * rate\n\nprint(pay(5))\nprint(pay(5, rate=30))', out='',
  check=ck("`def bonus(x): x * 2` has no `return`. What is `bonus(5)`?", ["None", "10", "An error"], 0, "Without return, a function gives back None, even if it did some maths on the way.")),
 dict(k='try', h='Finish the function', src=3,
  p="This function should label a shift as long or short, but one word is missing. Work out what goes in the blank before you look at the options.",
  code='def label(hours):\n    if hours >= 6:\n        ____ "long"\n    return "short"\n\nlabel(8)   # should give "long"',
  check=ck("What goes in the blank?", ["print", "break", "return"], 2, "return hands \"long\" back and ends the function. With print, it would show \"long\" and then still return \"short\".")),
]
Q['w01-1'] = [
 dict(q="What does `17 // 5` give in Python?", a=["3", "3.4", "2", "4"], ok=0, why="// is floor division: it drops the part after the decimal point."),
 dict(q="What does `range(3)` produce when you loop over it?", a=["1, 2, 3", "0, 1, 2, 3", "3, 2, 1", "0, 1, 2"], ok=3, why="range(n) starts at 0 and stops before n."),
 dict(q="A function has no `return`. What does calling it give back?", a=["0", "None", "An error", "An empty string"], ok=1, why="Every Python function returns None unless it returns something else."),
 dict(q="In `def pay(hours, rate=28.0)`, what is `rate=28.0`?", a=["A global variable", "A required argument", "A type hint for rate", "A default value"], ok=3, why="If the caller leaves rate out, it is 28.0."),
]
E['w01-1'] = dict(read=0, q="A friend asks what the difference is between `print` and `return` inside a function. How would you explain it?",
 pts=["`print` shows a value on the screen, and that's all it does.", "`return` hands a value back to the code that called the function, so it can be stored or used.", "A function with no `return` gives back `None`."])

C['w01-2'] = [
 dict(k='idea', h='Lists: ordered and changeable', src=0,
  p="Think of your uni marks for the semester. They come in an order, the same mark can show up twice, and you'll add more later. That's a **list**.\n\nA list keeps items in order and lets you change it: `append` adds to the end, `insert` puts an item at a position, `remove` takes one out, and `sort` puts them in order.",
  code='marks = [72, 65, 80]\nmarks.append(91)\nmarks.sort()\nprint(marks)', out='',
  check=ck("`a = [3, 1, 2]`, then `a.append(0)`, then `a.sort()`. What is `a`?", ["[0, 1, 2, 3]", "[3, 1, 2, 0]", "[1, 2, 3, 0]"], 0, "append adds 0 to the end, then sort puts all four in order.")),
 dict(k='idea', h='Tuples: small fixed records', src=3,
  p="A **tuple** is like a list you can't change once it's made. Use it for a small record that belongs together, like (date, hours) for one shift, or to return two values from a function.\n\nYou can **unpack** a tuple straight into names: `date, hours = shift`.\n\nBecause a tuple never changes, it can be a dictionary key. A list can't.",
  code='shift = ("2026-12-03", 6)\ndate, hours = shift\nprint(date)\nprint(hours)', out='',
  check=ck("Which of these can you NOT do with `t = (1, 2)`?", ["read t[0]", "set t[0] = 5", "a, b = t"], 1, "Tuples can't be changed after they're made, so assigning to t[0] raises an error.")),
 dict(k='idea', h='Dicts look things up by key', src=1,
  p="Now you want the mark for COS20007. Searching a list item by item would be slow and clumsy. A **dictionary** maps **keys** to **values**: ask for the key and you get the value straight back, however big the dict gets.\n\n`d[key]` crashes if the key isn't there. `d.get(key, default)` gives you the default instead. `.items()` lets you loop over keys and values together.",
  code='units = {"COS10009": 74, "COS20007": 81}\nprint(units["COS20007"])\nprint(units.get("MAT1", 0))\nfor code, mark in units.items():\n    print(code, mark)', out='',
  check=ck("`d = {\"a\": 1}`. What does `d.get(\"b\", 0)` give?", ["KeyError", "None", "0"], 2, "The key is missing, so get() returns the default you passed: 0.")),
 dict(k='idea', h='Sets keep one of each', src=2,
  p="A **set** keeps only unique items. Put \"Mon\" in twice and it's stored once.\n\nChecking whether something is in a set is fast, which makes sets perfect for \"have I seen this before?\" questions.",
  code='days = {"Mon", "Tue", "Mon"}\nprint(len(days))\nprint("Tue" in days)', out='',
  check=ck("What is `len(set([1, 1, 2, 2, 2]))`?", ["5", "2", "3"], 1, "The set keeps one 1 and one 2, so its length is 2.")),
 dict(k='idea', h='Comprehensions build a collection in one line', src=0,
  p="A **comprehension** is a loop and a filter squashed into one line. Read `[h for h in hours if h > 5]` as: give me each h from hours, but only if it's over 5.\n\nThe same idea builds dicts with `{key: value for ...}` and sets with `{x for ...}`.",
  code='hours = [4, 6, 8]\nlong = [h for h in hours if h > 5]\nsq = {n: n * n for n in range(4)}\nprint(long)\nprint(sq)', out='',
  check=ck("What does `[x * 10 for x in [1, 2, 3] if x != 2]` give?", ["[10, 20, 30]", "[10, 30]", "[1, 3]"], 1, "It skips 2, then multiplies what's left by 10.")),
]
Q['w01-2'] = [
 dict(q="You need to look up a unit's mark by its unit code, fast. Which type fits best?", a=["list", "tuple", "set", "dict"], ok=3, why="A dict maps a key (the code) to a value (the mark) with fast lookups."),
 dict(q="What is `len({\"Mon\", \"Tue\", \"Mon\"})`?", a=["3", "1", "2", "An error"], ok=2, why="Sets keep only unique items, so \"Mon\" is stored once."),
 dict(q="Which of these can be a dictionary key?", a=["(1, 2)", "[1, 2]", "{1, 2}", "{\"a\": 1}"], ok=0, why="Keys must never change. Tuples can't change; lists, sets and dicts can."),
 dict(q="What does `[h for h in [4, 6, 8] if h > 5]` give?", a=["[4]", "[6, 8]", "[4, 6, 8]", "[True, True]"], ok=1, why="The comprehension keeps only the items where the condition is true."),
]
E['w01-2'] = dict(read=0, q="When would you pick a dict over a list? Explain it with an example of your own.",
 pts=["A list keeps items in order, and you find things by position.", "A dict looks things up by a key, like a unit code to its mark.", "Dict lookups stay fast however big it gets; searching a list gets slower as it grows."])

C['w01-3'] = [
 dict(k='idea', h='Modules split code into files', src=0,
  p="Once a program grows past a screen or two, you split it up. Every `.py` file is a **module**, and any other file can `import` it.\n\nOne catch: importing a file runs it from top to bottom. So code you only want when you run that file yourself goes under `if __name__ == \"__main__\":`. On import, that block is skipped.",
  code='# money.py\ndef gst(x):\n    return x * 0.1\n\nif __name__ == "__main__":\n    print(gst(50))\n\n# main.py\nfrom money import gst',
  check=ck("main.py does `import money`. Does the code under money.py's `if __name__ == \"__main__\":` run?", ["Yes, every time", "No, it's skipped", "Only the first time"], 1, "On import, __name__ is \"money\", not \"__main__\", so that block is skipped.")),
 dict(k='idea', h='f-strings put values into text', src=1,
  p="Gluing text together with `+` gets messy fast. An **f-string** lets you drop values straight into the text: put an `f` before the quotes and each value in `{}`.\n\nAfter a colon you can say how to format it. `:,.2f` means commas for thousands and 2 decimal places.",
  code='total = 1234.5\nhours = 6\nprint(f"Total: ${total:,.2f}")\nprint(f"{hours} hours at ${total / hours:.1f} an hour")', out='',
  check=ck("What does `f\"{3.14159:.2f}\"` give?", ["3.14159", "3.1", "3.14"], 2, ".2f rounds to 2 decimal places.")),
 dict(k='idea', h='Open files with a with block', src=1,
  p="To read or write a file, `open` it inside a **with** block. When the block ends, Python closes the file for you, even if an error happens halfway through.\n\nThe second argument is the mode: `\"w\"` writes (and wipes what was there), `\"a\"` adds to the end, and leaving it out means read.",
  code='with open("notes.txt", "w") as f:\n    f.write("first line\\n")\nwith open("notes.txt") as f:\n    for line in f:\n        print(line.strip())',
  check=ck("A file already has 10 lines. You open it with `\"w\"` and write 1 line. How many lines now?", ["11", "1", "10"], 1, "\"w\" starts the file empty. Use \"a\" when you want to add to the end.")),
 dict(k='idea', h='JSON saves your data between runs', src=3,
  p="Close a program and its variables are gone. To remember things, save them to a file. **JSON** is a text format that looks almost exactly like Python dicts and lists.\n\n`json.dump(data, f)` writes it and `json.load(f)` reads it back. That's how a small to-do app keeps your tasks.",
  code='import json\nwith open("todo.json", "w") as f:\n    json.dump({"tasks": ["study"]}, f)\nwith open("todo.json") as f:\n    data = json.load(f)',
  check=ck("Your to-do app forgets every task when it closes. What's missing?", ["a longer task list", "saving with json.dump", "a nicer f-string"], 1, "Nothing is written to disk, so the tasks vanish with the program. Save them with json.dump, load them with json.load.")),
 dict(k='idea', h='try / except keeps you running', src=4,
  p="Some code can fail for reasons outside your control: the file isn't there, or the user types a word instead of a number. Wrap that code in **try**, and say what to do instead in **except**.\n\nCatch the **specific** error you expect, like `FileNotFoundError`. A bare `except:` hides your real bugs too. `finally` runs no matter what happened.",
  code='try:\n    with open("missing.txt") as f:\n        print(f.read())\nexcept FileNotFoundError:\n    print("No file yet. Create one first.")\nfinally:\n    print("done")', out='',
  check=ck("Why is `except FileNotFoundError:` better than a bare `except:`?", ["It runs a lot faster", "Other bugs still show up", "Python needs the name"], 1, "A bare except swallows every error, including your own mistakes, so you never see them.")),
]
Q['w01-3'] = [
 dict(q="Why open files with a `with` block?", a=["It reads the file faster", "It makes the file read-only", "It closes the file for you", "It's the only way to read"], ok=2, why="with calls close() for you when the block ends, even after an error."),
 dict(q="What does `f\"{1234.5:,.2f}\"` produce?", a=["1234.5", "1234.50", "1,234.5", "1,234.50"], ok=3, why="The comma adds thousands separators and .2f gives 2 decimal places."),
 dict(q="Code under `if __name__ == \"__main__\":` runs when…", a=["the file is run directly", "the file is imported", "every time, always", "never, it's a comment"], ok=0, why="On import, __name__ is the module's name, so the block is skipped."),
 dict(q="Which is better practice?", a=["except: (catch all)", "except Exception: pass", "except FileNotFoundError:", "no try block at all"], ok=2, why="Catch the specific error you expect so real bugs still show up."),
]
E['w01-3'] = dict(read=2, q="Your program crashes when its save file doesn't exist yet. Explain how you'd fix it with try / except.",
 pts=["Put the code that opens the file inside `try`.", "Catch `FileNotFoundError` in `except`, and start with empty data instead.", "Catch only that error, so other bugs still show up."])

C['w01-4'] = [
 dict(k='idea', h='A class is a blueprint', src=0,
  p="Say you track work shifts. Each shift has a date, a start and an end, and you keep asking the same question: how many hours? A **class** bundles that data with the functions that use it.\n\nThe data are **attributes** and the functions are **methods**. `__init__` runs when you create an object and sets up its data. `self` is the object itself, so `self.end` means this shift's end.",
  code='class Shift:\n    def __init__(self, date, start, end):\n        self.date = date\n        self.start = start\n        self.end = end\n\n    def hours(self):\n        return self.end - self.start\n\ns = Shift("2026-12-03", 9, 15)\nprint(s.hours())', out='',
  check=ck("`s = Shift(\"Fri\", 10, 14)`. What is `s.hours()`?", ["14", "4", "10"], 1, "hours() returns end minus start: 14 - 10 = 4.")),
 dict(k='idea', h='Lots of objects, one list', src=1,
  p="Once a shift is an object, a week is just a list of shifts. Totalling, sorting or filtering becomes one line, because each object knows how to answer `hours()` for itself.",
  code='week = [Shift("Mon", 9, 15), Shift("Wed", 12, 17)]\nprint(sum(s.hours() for s in week))', out='',
  check=ck("`week = [Shift(\"Mon\", 9, 12), Shift(\"Tue\", 13, 17)]`. What is `sum(s.hours() for s in week)`?", ["4", "7", "29"], 1, "3 hours plus 4 hours is 7.")),
 dict(k='idea', h='Inheritance reuses a class', src=2,
  p="A night shift is still a shift, it just pays more. Instead of copying the whole class, write a **subclass**: `class NightShift(Shift)` gets every attribute and method from `Shift`, and you only add what's different.\n\nIf the subclass needs the parent's version of a method, `super()` calls it.",
  code='class NightShift(Shift):\n    def pay(self, rate):\n        return self.hours() * rate * 1.25\n\nn = NightShift("Sat", 20, 24)\nprint(n.hours())\nprint(n.pay(30))', out='',
  check=ck("Does `NightShift` need its own `hours()` method to answer `n.hours()`?", ["Yes, or it crashes", "No, it inherits it", "Only with super()"], 1, "A subclass gets all its parent's methods, so hours() comes from Shift.")),
 dict(k='try', h='Add a method', src=0,
  p="Add an `is_long()` method that says whether a shift is 6 hours or more. One word is missing. Which one?",
  code='class Shift:\n    ...\n    def is_long(____):\n        return self.hours() >= 6',
  check=ck("What goes in the blank?", ["shift", "self", "Shift"], 1, "Every method takes the object as its first parameter, and by convention it's called self.")),
]
Q['w01-4'] = [
 dict(q="What is `self` inside a method?", a=["The class itself", "The parent class", "The object it was called on", "A keyword for private data"], ok=2, why="Python passes the object as the first argument, named self by convention."),
 dict(q="When does `__init__` run?", a=["When you create an object", "When the class is defined", "When the program ends", "Only when called by name"], ok=0, why="Shift(...) creates an object and calls __init__ to set it up."),
 dict(q="`NightShift(Shift)` means NightShift…", a=["can't call hours()", "is a list of shifts", "replaces Shift for good", "inherits Shift's methods"], ok=3, why="A subclass inherits from its parent and can add more."),
]
E['w01-4'] = dict(read=0, q="Explain what `self` is to someone who has only ever written plain functions.",
 pts=["`self` is the object the method was called on.", "When you write `s.hours()`, Python passes `s` in as `self`.", "That's how one method can work with each object's own data."])

C['w01-5'] = [
 dict(h='Plan before you type', src=0,
  p="Before any code, write three lines for each program in plain words: what goes in, what it does, what comes out. Then list the functions you'll need. Small functions are easier to test and fix.\n\nFor the word counter that might be: read the file, lowercase it, split it into words, count them with a dict, print the top 10."),
 dict(h='Tools you\u2019ll want for this build', src=2,
  p="Three things from the docs that make this week easier:\n- `sorted(..., key=...)` sorts a dict's items by count\n- `random.randint(1, 100)` picks the secret number, and both ends are included\n- `int(input())` inside `try` / `except ValueError` stops a crash when someone types a word",
  code='top = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)[:10]\n\nimport random\nsecret = random.randint(1, 100)\ntry:\n    guess = int(input("Guess: "))\nexcept ValueError:\n    print("Type a number")',
  check=ck("Someone types `ten` when `int(input())` asks for a number. Which error do you catch?", ["TypeError", "ValueError", "KeyError"], 1, "int(\"ten\") can't turn that text into a number, so it raises ValueError.")),
 dict(h='Put it on GitHub', src=3,
  p="Make a repo, commit each program with a clear message, and push. Add a short README that says what each script does: that turns three practice scripts into proof you can code.",
  code='git init\ngit add .\ngit commit -m "Add word counter, to-do list and guessing game"\ngit branch -M main\ngit remote add origin https://github.com/<you>/python-basics.git\ngit push -u origin main'),
]
Q['w01-5'] = [
 dict(q="Which stops `int(input())` crashing when the user types \"ten\"?", a=["an if / else check", "a while True loop", "except ValueError", "wrapping it in str()"], ok=2, why="int(\"ten\") raises ValueError, which you can catch."),
 dict(q="`random.randint(1, 100)` can return…", a=["1 to 99", "0 to 100", "any float", "1 to 100"], ok=3, why="randint includes both ends."),
 dict(q="Why build these without AI?", a=["AI can't write Python", "It shows what you know", "GitHub blocks AI code", "It's quicker that way"], ok=1, why="Struggling a little is what makes a skill stick, and it shows you what you really know."),
]

C['w02-1'] = [
 dict(k='idea', h='Names point at values', src=0,
  p="Here's a surprise that catches everyone. You write `b = a`, change b, and a changes too. Why?\n\nBecause assignment never copies. A variable is a **name** stuck on a value, and `b = a` sticks a second name on the same list.\n\nThis only bites with **mutable** values, the ones you can change in place: lists, dicts and sets. Ints, strings and tuples are **immutable**, so sharing them is harmless.",
  code='a = [1, 2]\nb = a\nb.append(3)\nprint(a)\nprint(a is b)', out='',
  check=ck("`d = {}`, `e = d`, then `e[\"k\"] = 1`. What is `d` now?", ["{}", "{\"k\": 1}", "An error"], 1, "d and e are two names for one dict, so the change shows through both.")),
 dict(k='idea', h='is versus ==, copy versus deepcopy', src=2,
  p="`==` asks: do these have the same value? `is` asks: are these the very same object?\n\nWhen you do want a copy, there are two kinds. `copy.copy()` makes a new outer list, but the lists inside it are still shared. `copy.deepcopy()` copies everything, all the way down.",
  code='import copy\ngrid = [[0, 0], [0, 0]]\nshallow = copy.copy(grid)\ndeep = copy.deepcopy(grid)\ngrid[0][0] = 9\nprint(shallow[0][0], deep[0][0])', out='',
  check=ck("`a = [1, 2]` and `b = [1, 2]`. What are `a == b` and `a is b`?", ["True and True", "True and False", "False and False"], 1, "Same values, so == is True. But they're two separate lists, so is is False.")),
 dict(k='idea', h='Some list operations are slow', src=1,
  p="Adding to the end of a list with `append` is quick: O(1). But `insert(0, x)` has to shift every item along one place, so it's O(n).\n\nSame story for searching. `x in my_list` checks the items one by one, O(n), while `x in my_set` jumps straight there, O(1) on average.\n\nDon't guess which is faster: measure it with `timeit`.",
  code='import timeit\nprint(timeit.timeit("l.append(1)", "l=[]", number=100_000))\nprint(timeit.timeit("l.insert(0, 1)", "l=[]", number=100_000))',
  check=ck("You check `if name in seen:` inside a loop over 100,000 names. What should `seen` be?", ["a list", "a set", "a tuple"], 1, "Membership in a set is O(1) on average; in a list or tuple it's a full scan every time.")),
]
Q['w02-1'] = [
 dict(q="`a = [1]; b = a; b.append(2)`. What is a?", a=["[1]", "[2]", "[1, 2]", "An error"], ok=2, why="a and b name the same list."),
 dict(q="Average cost of `x in some_set`?", a=["O(1)", "O(n)", "O(log n)", "O(n²)"], ok=0, why="Sets are hash tables, so membership is constant time on average."),
 dict(q="Which call is O(n) on a Python list?", a=["append(x)", "len(l)", "l[-1]", "insert(0, x)"], ok=3, why="Inserting at the front moves every other item."),
 dict(q="After `shallow = copy.copy(grid)`, changing `grid[0][0]`…", a=["never affects shallow", "changes shallow too", "raises an error", "deletes the grid"], ok=1, why="A shallow copy shares the inner lists."),
]
E['w02-1'] = dict(read=0, q="Explain why changing b also changed a after `b = a`.",
 pts=["Assignment doesn't copy: it gives the same value a second name.", "a and b point at one list, so a change through either shows in both.", "To get a separate list, copy it: `a.copy()`, or `copy.deepcopy(a)` for nested lists."])

C['w02-2'] = [
 dict(h='Start from the outside', src=0,
  p="Opening a strange codebase and reading file one, line one, is how you get lost. Start from the outside instead.\n\nRead the **README** first: what problem does it solve, and how do people use it? Then find the **entry point**, usually the package's `__init__.py` or a main function, and list the public functions it offers.",
  check=ck("A repo has 40 files and a README. Where do you start?", ["The biggest file", "The README", "The first file A to Z"], 1, "The README tells you what the code is for and how it's used, which is your map for everything else.")),
 dict(h='Run the tests before reading deeply', src=3,
  p="Clone it, install it in a virtual environment, and run its tests. If they pass, your setup works. And every test is a tiny example of how the code is meant to be used, which is gold when you're trying to understand it.",
  code='git clone https://github.com/theskumar/python-dotenv.git\ncd python-dotenv\npython -m venv .venv && source .venv/bin/activate\npip install -e . pytest\npytest',
  check=ck("Why are the tests useful when you're reading someone else's code?", ["They make it run faster", "They show how it's used", "They delete dead code"], 1, "Each test calls the code the way its authors meant it to be called, with the expected result.")),
 dict(h='Follow one call all the way down', src=0,
  p="Pick one public function, like `load_dotenv()`, and trace it: what does it call, what data passes through, where does it return?\n\nThen write one short paragraph per module: what it does, its main functions, and one thing you didn't know before."),
]
Q['w02-2'] = [
 dict(q="What should you read first in an unfamiliar repo?", a=["The longest file", "The git history", "The licence", "The README"], ok=3, why="The README tells you the purpose and the public API."),
 dict(q="Why run the tests early?", a=["They make the code faster", "They show how code is used", "They rewrite the code for you", "GitHub needs them to pass"], ok=1, why="Passing tests prove your setup works, and each one is a working example of the code."),
 dict(q="A good way to understand a library is to…", a=["read every file A to Z", "trace one function through", "rewrite it from scratch", "only read the comments"], ok=1, why="Following one real path gives you a map of the code."),
]
E['w02-2'] = dict(read=0, q="Explain your plan for understanding a library you've never seen before.",
 pts=["Read the README to learn what it does and how it's used.", "Run the tests to prove your setup works and to see real usage.", "Trace one public function from the call to the return."])

C['w02-3'] = [
 dict(h='Testing yourself beats re-reading', src=0,
  p="Re-reading feels productive because the page looks familiar. But familiar isn't the same as remembered.\n\nPulling an answer out of your own head makes it stick far better. That's **retrieval practice**, one of the best-supported study methods there is. So after reading a module, close it and answer questions about it.",
  check=ck("Which helps you remember a module more?", ["Reading it twice more", "Answering questions on it", "Highlighting key lines"], 1, "Recalling from memory strengthens it; re-reading and highlighting mostly feel good.")),
 dict(h='How to run the quiz', src=0,
  p="Paste one module into a chat with Claude and say “Quiz me on W2-L3”. Ask for one question at a time, and no answers until you reply.\n\nAnswer from memory, then check against the code. Re-read only the parts you missed, then ask for 5 more questions on those.",
  check=ck("You got 3 of 8 questions wrong. What next?", ["Re-read the whole module", "Re-read those, then retest", "Move on to the next one"], 1, "Focus on the gaps: re-read just those parts, then get quizzed on them again.")),
]
Q['w02-3'] = [
 dict(q="Which study method is most effective for remembering code?", a=["Re-reading the file", "Highlighting the code", "Copying it out by hand", "Answering from memory"], ok=3, why="Retrieval practice (testing yourself) beats passive review."),
 dict(q="When you get a question wrong, you should…", a=["re-read it, then get retested", "skip it and keep going", "start the module again", "look it up and move on"], ok=0, why="Focused repeats on weak spots are where the learning happens."),
]
E['w02-3'] = dict(read=0, q="Explain to a friend why quizzing yourself beats re-reading your notes.",
 pts=["Re-reading feels easy because the page looks familiar, not because you remember it.", "Pulling an answer from memory strengthens it: that's retrieval practice.", "Wrong answers show you exactly what to study next."])

C['w02-4'] = [
 dict(k='idea', h='Big O: how work grows', src=1,
  p="Say your code takes 1 second on 1,000 items. What about 2,000? A million? **Big O** answers that: it describes how running time (or memory) **grows** as the input size n grows.\n\nIt ignores constants and smaller terms, because once n is big, the biggest term wins:\n- O(2n) is just O(n)\n- O(n² + n) is just O(n²)\n\nStrictly, Big O is an **upper bound**: the work grows no faster than this. When people say a loop \"is O(n)\" they usually mean it grows exactly in step with n, which textbooks write as Θ(n).",
  check=ck("Simplify O(3n² + 5n + 2).", ["O(n)", "O(3n²)", "O(n²)"], 2, "Keep the biggest term and drop its constant: O(n²).")),
 dict(k='example', h='Growth beats a faster computer', src=2,
  p="Here's a classic race. Computer A runs 10 billion instructions a second but uses a sort that needs about 2n² steps. Computer B is 1,000 times slower but uses a sort that needs about 50·n·log₂n steps.\n\nSort 10 million numbers. Who wins? A takes over 5 hours. B finishes in about 20 minutes. The better algorithm beat 1,000 times more hardware, and the gap only widens as n grows.",
  code='import math\nn = 10_000_000\nslow_algo_fast_pc = 2 * n**2 / 1e10\nfast_algo_slow_pc = 50 * n * math.log2(n) / 1e7\nf"computer A: {slow_algo_fast_pc / 3600:.1f} hours"\nf"computer B: {fast_algo_slow_pc / 60:.1f} minutes"', out='',
  check=ck("n grows 10 times. How much more work does an O(n²) sort do?", ["10 times", "100 times", "20 times"], 1, "Work grows with n squared: 10² = 100.")),
 dict(k='idea', h='Count loops: add or multiply', src=0,
  p="You can usually read the cost straight off the shape of the code:\n- One loop over n items: **O(n)**\n- Two loops **one after the other**: add them, O(n + m)\n- A loop **inside** a loop: multiply them, O(n × m), or O(n²) on the same list\n- Halving what's left each step: **O(log n)**\n\nSpace works the same way. A new list of n items is O(n) extra space; a few variables are O(1).",
  code='for x in a: ...          # O(n)\nfor y in b: ...          # + O(m), not times\n\nfor x in a:\n    for y in a: ...      # O(n²)',
  check=ck("A loop over n names, and inside it a loop over the 26 letters. What's the cost?", ["O(n²)", "O(26)", "O(n)"], 2, "26 × n is a constant times n, so it's O(n). Only loops that grow with the input count.")),
 dict(k='idea', h='Why append is O(1) on average', src=2,
  p="A Python list is a **dynamic array**: a block of memory with some spare room. When the room runs out, Python grabs a bigger block and copies everything across. That one append costs O(n).\n\nSo why do people say append is O(1)? The block grows by a constant factor, so those copies are rare. Over n appends the total copying stays under 2n, so averaged over the whole run, each append is **O(1) amortized**. It's an average, not a promise for every single call.",
  code='cap, size, copies = 1, 0, 0\nfor _ in range(1000):\n    if size == cap:\n        copies += size  # move everything to a block twice as big\n        cap *= 2\n    size += 1\nf"{copies} items copied over 1000 appends"', out='',
  check=ck("Is every single `append` call O(1)?", ["Yes, always", "No, a few copy everything", "No, they're all O(n)"], 1, "The append that fills the block copies all n items. It's the average that's O(1).")),
 dict(k='example', h='Move Zeroes with a write index', src=3,
  p="Problem: move every 0 to the end of a list, in place, keeping the other numbers in order.\n\nKeep a **write index** w. Read every item; when it isn't zero, write it at w and move w on. Then fill the rest with zeros.\n\nHow do you know it's right? Before each step, everything left of w is exactly the non-zero items seen so far, in order. That sentence is a **loop invariant**: true at the start, still true after each step, and at the end it proves the answer. O(n) time, O(1) extra space.",
  code='def move_zeroes(nums):\n    w = 0\n    for x in nums:\n        if x != 0:\n            nums[w] = x\n            w += 1\n    for i in range(w, len(nums)):\n        nums[i] = 0\n    return nums\n\nmove_zeroes([0, 1, 0, 3, 12])', out=''),
 dict(k='try', h='Remove Element with the same idea', src=3,
  p="New problem: remove every copy of `val` from `nums` in place and return how many items are left. It's the same write-index pattern. What goes in the blank?",
  code='def remove_element(nums, val):\n    w = 0\n    for x in nums:\n        if ____:\n            nums[w] = x\n            w += 1\n    return w\n\nremove_element([3, 2, 2, 3], 3)   # should give 2',
  check=ck("What goes in the blank?", ["x == val", "x != val", "w < len(nums)"], 1, "Keep every item that isn't val: write it at w and move w on. For [3, 2, 2, 3] that keeps the two 2s.")),
 dict(k='mistake', h='Loops hidden inside one line', src=0,
  p="Some single lines run a loop for you, so a \"one loop\" solution can really be O(n²):\n- `x in my_list` scans the list: O(n). The same test on a set is O(1).\n- `my_list.pop(0)` and `insert(0, x)` shift every item: O(n). `pop()` from the end is O(1).\n- Slicing `a[1:]` copies: O(n) time and space.\n\nWhen you write the Big O comment, look inside each line, not just at the loops.",
  tip="Before optimising, ask what the best possible runtime is. If you must read every item, you can't beat O(n).",
  check=ck("Inside a loop over n items, you call `my_list.pop(0)` each time. What's the total cost?", ["O(n)", "O(n²)", "O(1)"], 1, "pop(0) shifts every item, O(n), and it runs n times: O(n²).")),
]
Q['w02-4'] = [
 dict(q="A loop over n items, followed by a separate loop over the same n items, is…", a=["O(n²)", "O(n)", "O(log n)", "O(n³)"], ok=1, why="Steps one after another add: n + n = 2n, and Big O drops the 2."),
 dict(q="If an O(n²) algorithm takes 1 s for n = 1,000, roughly how long for n = 2,000?", a=["1 s", "2 s", "8 s", "4 s"], ok=3, why="Doubling n means 2² = 4 times the work."),
 dict(q="Appending to a Python list is O(1) amortized because…", a=["copies are rare as it grows", "it never copies anything", "lists are linked lists", "Python sorts it first"], ok=0, why="Total copying over n appends stays under 2n, so the average per append is constant."),
 dict(q="Inside a single for loop over a list, you call `x in other_list` each time. The total is…", a=["O(n)", "O(1)", "O(n × m)", "O(log n)"], ok=2, why="`in` on a list is its own O(m) scan, run n times."),
]
E['w02-4'] = dict(read=1, q="Explain why appending to a Python list is called O(1) amortized.",
 pts=["The list is a block with spare room, so most appends just fill a free slot.", "When it's full, Python copies everything into a block about twice as big: O(n), but only now and then.", "Those copies are rare enough that the average cost per append stays constant."])

C['w03-1'] = [
 dict(k='idea', h='Decorators wrap a function', src=0,
  p="Say you want to time ten different functions. You could paste timing code into each one, or write it once as a **decorator**: a function that takes a function and returns a new one with extra behaviour before or after.\n\n`@timer` above `def f` is just shorthand for `f = timer(f)`. You've already met one: FastAPI's `@app.get` is a decorator.",
  code='import time, functools\ndef timer(fn):\n    @functools.wraps(fn)\n    def wrapper(*args, **kwargs):\n        t = time.perf_counter()\n        out = fn(*args, **kwargs)\n        print(fn.__name__, time.perf_counter() - t)\n        return out\n    return wrapper',
  check=ck("`@log` sits above `def greet():`. What does Python actually do?", ["log = greet(log)", "greet = log(greet)", "log(greet())"], 1, "The decorator receives the function and its return value replaces it.")),
 dict(k='idea', h='Generators make values one at a time', src=1,
  p="A normal function builds its whole answer, then returns it. A function with **yield** returns a **generator** instead: it hands back one value, pauses, and carries on from the same spot when you ask for the next one.\n\nThat's how you can stream a 5 GB log file line by line without ever loading it all into memory.",
  code='def countdown(n):\n    while n > 0:\n        yield n\n        n -= 1\n\nprint(list(countdown(3)))\n\ndef lines(path):\n    with open(path) as f:\n        for line in f:\n            yield line.rstrip()', out='',
  check=ck("`def evens(): yield 0; yield 2`. What is `list(evens())`?", ["0", "[2]", "[0, 2]"], 2, "list() keeps asking the generator for values until it runs out: 0, then 2.")),
 dict(k='idea', h='Context managers set up and clean up', src=2,
  p="You've used `with open(...)` already. That's a **context manager**: it runs setup code, then your block, then cleanup.\n\nYou can write your own. `@contextmanager` turns a generator into one: code before `yield` is the setup, and code after it is the cleanup. Put the cleanup in `finally` so it still runs if your block crashes.",
  code='from contextlib import contextmanager\n@contextmanager\ndef timed(label):\n    t = time.perf_counter()\n    try:\n        yield\n    finally:\n        print(label, time.perf_counter() - t)\n\nwith timed("load"):\n    data = list(lines("big.txt"))',
  check=ck("In a `@contextmanager` function, when does the code after `yield` run?", ["Before the with block", "After the with block", "Only after an error"], 1, "Code before yield runs on the way in, code after it runs on the way out.")),
 dict(k='idea', h='Type hints and async', src=4,
  p="**Type hints** like `def job(n: int) -> int` write down what goes in and what comes out. Python doesn't enforce them while running; a tool like mypy checks them before you run.\n\n`async def` and `await` let one thread juggle lots of tasks that are waiting, like network calls. While one task waits, another runs. `asyncio.gather` starts them together, so three 1-second waits take about 1 second, not 3.",
  code='import asyncio\nasync def job(n: int) -> int:\n    await asyncio.sleep(1)\n    return n\n\nasync def main() -> None:\n    print(await asyncio.gather(job(1), job(2), job(3)))  # ~1 s, not 3\n\nasyncio.run(main())',
  check=ck("Five tasks each `await asyncio.sleep(2)`, run together with `gather`. About how long?", ["10 s", "2 s", "5 s"], 1, "The waits overlap, so it takes about as long as the longest one: 2 s.")),
]
Q['w03-1'] = [
 dict(q="`@timer` above `def f():` is the same as…", a=["f = timer", "timer = f(timer)", "f(timer)", "f = timer(f)"], ok=3, why="The decorator receives the function and returns its replacement."),
 dict(q="Why use a generator to read a 5 GB log file?", a=["It shrinks the file on disk", "It reads lines in parallel", "It keeps one line in memory", "It's the only way to read"], ok=2, why="Generators produce values one at a time, so memory stays small."),
 dict(q="`asyncio.gather` of 3 tasks that each sleep 1 s takes about…", a=["1 s", "3 s", "0 s", "it depends on cores"], ok=0, why="The waits overlap, because await hands control to the other tasks."),
 dict(q="Do Python type hints stop wrong types at runtime?", a=["Yes, always", "Only inside classes", "No, mypy checks them", "Only for int values"], ok=2, why="The interpreter doesn't enforce hints; a checker like mypy does, before you run."),
]
E['w03-1'] = dict(read=0, q="Explain what a decorator is to someone who knows functions but has never seen one.",
 pts=["A decorator is a function that takes a function and returns a new one.", "The new function adds behaviour before or after calling the original.", "`@timer` above `def f` means `f = timer(f)`."])

C['w03-2'] = [
 dict(h='argparse reads command-line options', src=0,
  p="You want to run `python organise.py ~/Downloads --dry-run`. **argparse** turns that into named values you can use, `args.folder` and `args.dry_run`, and writes a `--help` page for free.",
  code='import argparse\np = argparse.ArgumentParser(description="Sort files by type")\np.add_argument("folder")\np.add_argument("--dry-run", action="store_true")\nargs = p.parse_args()',
  check=ck("For the `--dry-run` flag, what name does your code read?", ["args.dry-run", "args.dry_run", "args.dryrun"], 1, "argparse swaps the dash for an underscore, because a Python name can't contain a dash.")),
 dict(h='pathlib handles paths', src=1,
  p="**Path** objects join with `/`, give you `.suffix` and `.name`, and can loop over a folder with `.iterdir()`. The same code works on Windows, macOS and Linux.",
  code='from pathlib import Path\nfor f in Path(args.folder).iterdir():\n    if f.is_file():\n        dest = f.parent / f.suffix.lstrip(".").lower()\n        dest.mkdir(exist_ok=True)',
  check=ck("What is `Path(\"report.final.PDF\").suffix`?", ["\".final.PDF\"", "\".PDF\"", "\"pdf\""], 1, "suffix is only the last part after a dot, with the dot, and it keeps the case.")),
 dict(h='Move safely', src=2,
  p="Moving real files is scary, so build in a safety net. Test on a copy of a folder, and add `--dry-run`, which only prints what would happen. `shutil.move` does the real move once you're happy.",
  code='import shutil\nif args.dry_run:\n    print(f"{f.name} -> {dest}")\nelse:\n    shutil.move(str(f), dest / f.name)'),
]
Q['w03-2'] = [
 dict(q="What does `action=\"store_true\"` do for `--dry-run`?", a=["Needs a value after it", "Makes the flag required", "Stores the text 'true'", "True if the flag is given"], ok=3, why="It's a simple on/off switch."),
 dict(q="`Path(\"photo.JPG\").suffix` is…", a=["\"photo\"", "\".JPG\"", "\"JPG\"", "\"jpg\""], ok=1, why="suffix includes the dot and keeps the case."),
 dict(q="Why add a `--dry-run` option?", a=["It makes the tool faster", "argparse needs one flag", "You preview every move", "It removes duplicates"], ok=2, why="It protects real files while you test."),
]

C['w03-3'] = [
 dict(k='idea', h='A hash table turns a key into a slot', src=1,
  p="How does a dict find your key without scanning? A **hash function** turns the key into a number, and the table uses that number to pick one of m slots, often `hash(key) % m`. Finding a key means working out its slot and looking right there.\n\nBut there are far more possible keys than slots, so sometimes two keys land in the same one. That's a **collision**, and every hash table needs a plan for it.",
  code='m = 8\n[k % m for k in [10, 18, 26, 7]]', out='',
  check=ck("With 8 slots and slot = key % 8, which key collides with 3?", ["8", "11", "13"], 1, "11 % 8 is 3, the same slot as 3.")),
 dict(k='idea', h='Collisions and the load factor', src=1,
  p="One plan is **chaining**: each slot holds a short list of the keys that landed there. A lookup goes to the slot, then checks that little list.\n\nThe **load factor** α = n / m is the average list length, and an average lookup costs O(1 + α). Real tables resize, roughly doubling m, whenever α gets too high. That keeps α small and lookups **O(1) on average**. If every key hit one slot, a lookup would be O(n): that's the worst case.",
  check=ck("12 keys in 4 slots, with chaining. What's the load factor?", ["0.33", "48", "3"], 2, "α = n / m = 12 / 4 = 3 keys per slot on average.")),
 dict(k='idea', h='How full is too full', src=2,
  p="Python's `dict` uses a different plan, **open addressing**: on a collision it tries other slots in the same array until it finds a free one. With load factor α, a search for a missing key needs about 1 / (1 − α) tries.\n\nHalf full: 2 tries. 90% full: 10. That's why `dict` grows long before it's full, at about two-thirds.",
  code='[round(1 / (1 - a), 1) for a in [0.5, 0.66, 0.9, 0.99]]', out='',
  check=ck("About how many tries does a missing-key search take at 75% full?", ["1.3", "4", "75"], 1, "1 / (1 − 0.75) = 1 / 0.25 = 4.")),
 dict(k='example', h='Two Sum in one pass', src=0,
  p="Problem: find the two numbers that add up to a target. Checking every pair is O(n²).\n\nBetter: walk the list once and keep a dict from **value to index** for everything you've seen. For each x, the partner you need is `target - x`. If it's already in the dict, you're done.\n\nEach lookup is O(1) on average, so the whole thing is **O(n) time, O(n) space**. You trade memory for speed.",
  code='def two_sum(nums, target):\n    seen = {}\n    for i, x in enumerate(nums):\n        if target - x in seen:\n            return [seen[target - x], i]\n        seen[x] = i\n\ntwo_sum([2, 7, 11, 15], 9)\ntwo_sum([3, 2, 4], 6)', out=''),
 dict(k='try', h='Contains Duplicate with a set', src=2,
  p="Same trick, simpler problem: return True if any number appears twice. Keep a set of what you've seen so far. What goes in the blank?",
  code='def has_dup(nums):\n    seen = set()\n    for x in nums:\n        if ____:\n            return True\n        seen.add(x)\n    return False',
  check=ck("What goes in the blank?", ["x in nums", "x in seen", "x not in seen"], 1, "If x is already in seen, you've met it before. `x in nums` is always true, so it would say True for every list.")),
 dict(k='example', h='Group Anagrams: pick the key', src=2,
  p="Anagrams share the same letters, so give each word a **key** that's the same for all of them, and use a dict of lists.\n\n- Sorted letters: `tuple(sorted(w))` costs O(k log k) per word of length k\n- Letter counts: a 26-number tuple costs O(k) per word\n\nBoth work. The count key is faster for long words; the sorted key is simpler to write.",
  code='from collections import defaultdict\ndef group(words):\n    g = defaultdict(list)\n    for w in words:\n        g[tuple(sorted(w))].append(w)\n    return list(g.values())\n\ngroup(["eat", "tea", "tan", "ate", "nat", "bat"])', out=''),
 dict(k='mistake', h='Keys must not change', src=1,
  p="A key's slot is worked out from its hash when you insert it. If the key could change later, its hash would change too, and the table would look in the wrong slot.\n\nThat's why Python only accepts **hashable** keys: strings, numbers and tuples of them. A list can't be a key, so turn it into a tuple first.",
  code='try:\n    d = {[1, 2]: "x"}\nexcept TypeError as e:\n    print(e)\nd = {(1, 2): "x"}\nd[(1, 2)]', out='',
  check=ck("You want to use the list `[2, 5]` as a dict key. What's the fix?", ["make it a set", "make it a tuple", "sort it first"], 1, "A tuple can't change, so it's hashable. A set can change, so it isn't.")),
]
Q['w03-3'] = [
 dict(q="Two Sum with a dict runs in…", a=["O(n²) time", "O(log n) time", "O(n) time, O(n) space", "O(n) time, O(1) space"], ok=2, why="One pass with O(1) average lookups, and the dict can hold up to n items."),
 dict(q="With chaining, the load factor α = n / m is…", a=["the average keys per slot", "the total number of slots", "the hash value of the key", "always exactly equal to 1"], ok=0, why="n keys spread over m slots: on average α keys per slot."),
 dict(q="Why does a hash table resize before it's full?", a=["To save memory space", "To keep the keys sorted", "Python requires it", "Lookups slow as it fills"], ok=3, why="Open addressing needs about 1 / (1 − α) tries, which explodes near full."),
 dict(q="Which can be a dict key in Python?", a=["[1, 2]", "(1, 2)", "{1, 2}", "{'a': 1}"], ok=1, why="Tuples of hashable values are hashable; lists, sets and dicts can change, so they aren't."),
]
E['w03-3'] = dict(read=1, q="Explain how a dict can find a key without checking every item.",
 pts=["A hash function turns the key into a number that picks a slot.", "The dict looks straight in that slot, so there's no scanning.", "Collisions are handled by chains or probing, and the table resizes to keep lookups O(1) on average."])

C['w04-1'] = [
 dict(k='idea', h='A vector is an arrow, or a list of numbers', src=0,
  p="`[3, 2]` means: go 3 right and 2 up. That's a **vector**, and you can picture it as an arrow.\n\nAdding vectors puts the arrows tip to tail. Multiplying by a plain number, a **scalar**, stretches or shrinks the arrow. In NumPy, both work exactly how you'd hope.",
  code='import numpy as np\nv = np.array([3, 2])\nw = np.array([1, -1])\nprint(v + w, 2 * v)', out='',
  check=ck("What is `3 * [1, -2]` as a vector?", ["[3, -6]", "[4, 1]", "[3, -2]"], 0, "A scalar multiplies every part: 3 × 1 = 3 and 3 × −2 = −6.")),
 dict(k='idea', h='Linear combinations and span', src=0,
  p="Take two arrows v and w. Stretch each one by some amount and add them: a·v + b·w. That's a **linear combination**.\n\nEvery point you can reach that way is the **span**. Two arrows that don't lie on the same line can reach every point on the flat 2D plane. Two arrows on the same line only ever reach that line.",
  code='print(2 * v + 3 * w)', out='',
  check=ck("v = [1, 2] and w = [2, 4]. What's their span?", ["The whole plane", "Just one line", "Just one point"], 1, "w is just 2 × v, so they lie on the same line and can only reach that line.")),
 dict(k='idea', h='A matrix moves space', src=1,
  p="A 2x2 **matrix** is a recipe for moving every point in the plane. Its columns tell you where the two basic arrows, [1, 0] and [0, 1], end up, and every other vector follows along.\n\nMultiplying a vector by the matrix (`@` in NumPy) moves it that way. A neural network layer does exactly this, just in many more dimensions.",
  code='A = np.array([[0, -1],\n              [1,  0]])   # rotate 90°\nprint(A @ np.array([1, 0]))', out='',
  check=ck("A matrix has columns [2, 0] and [0, 2]. What does it do to every vector?", ["Rotates it 90°", "Doubles its length", "Flips it over"], 1, "Both basic arrows get twice as long, so every vector does too.")),
 dict(k='try', h='Read the matrix', src=1,
  p="This matrix should flip the plane left to right, so [1, 0] lands on [-1, 0] and [0, 1] stays put. Remember: the first column is where [1, 0] lands. What number goes in the blank?",
  code='A = np.array([[____, 0],\n              [   0, 1]])\n# A @ [1, 0] should give [-1, 0]',
  check=ck("What number goes in the blank?", ["1", "-1", "0"], 1, "The first column must be [-1, 0], so the top-left number is -1.")),
]
Q['w04-1'] = [
 dict(q="What is [3, 2] + [1, -1]?", a=["[3, -2]", "[4, 1]", "[2, 3]", "[4, 3]"], ok=1, why="Add part by part: 3 + 1 and 2 + (−1)."),
 dict(q="The columns of a 2x2 matrix tell you…", a=["the size of the matrix", "the length of a vector", "where [1, 0] and [0, 1] go", "the inverse of the matrix"], ok=2, why="That's the picture from 3Blue1Brown's episode 3."),
 dict(q="In NumPy, which operator does matrix multiplication?", a=["*", "**", "x", "@"], ok=3, why="* multiplies part by part; @ is the matrix product."),
]
E['w04-1'] = dict(read=0, q="Explain what a 2x2 matrix does to a vector, using its columns.",
 pts=["The first column is where [1, 0] lands; the second is where [0, 1] lands.", "Any vector [x, y] lands on x times the first column plus y times the second.", "So the matrix moves the whole plane, and `A @ v` tells you where v ends up."])

C['w04-2'] = [
 dict(k='idea', h='Brute force first, then trim', src=2,
  p="Stuck on a problem? Here's a way in that always works:\n- Say the **brute-force** answer out loud, even if it's slow\n- Give its time and space cost\n- Look for **B**ottlenecks, **U**nnecessary work and **D**uplicated work\n\nThat last step is called **BUD**. The brute force isn't wasted: it gives you something correct to compare against, and in an interview it shows you can always produce a working answer.",
  check=ck("Your brute force sorts the same list again on every pass of a loop. Which BUD letter is that?", ["Bottleneck", "Unnecessary", "Duplicated"], 2, "It's the same work done again and again: sort once, before the loop.")),
 dict(k='idea', h='Know the best you could hope for', src=2,
  p="Ask what the **best conceivable runtime** is. Both problems this week have to look at every number at least once, so nothing can beat O(n).\n\nOnce your solution is O(n), stop squeezing time. The only thing left to improve is **space**: can you drop the extra dict or list and use O(1)?",
  check=ck("Your \"find the largest number\" solution is O(n). Can any algorithm be faster?", ["Yes, binary search", "No, it must read all", "Yes, sort it first"], 1, "Any number you skip could be the largest, so every item has to be read: O(n) is the floor.")),
 dict(k='example', h='Majority Element: three answers', src=0,
  p="The majority element appears more than n/2 times. Three ways to find it:\n- **Sort** and take the middle item: O(n log n), since the majority must cover the middle\n- **Count** with a dict: O(n) time, O(n) space\n- **Boyer–Moore voting**: keep a candidate and a count. A match adds 1, anything else subtracts 1, and at 0 the next item becomes the candidate. The majority can't be cancelled out. O(n) time, **O(1) space**.",
  code='def majority(nums):\n    cand, count = None, 0\n    for x in nums:\n        if count == 0:\n            cand = x\n        count += 1 if x == cand else -1\n    return cand\n\nmajority([2, 2, 1, 1, 1, 2, 2])', out=''),
 dict(k='example', h='Missing Number: sum or XOR', src=1,
  p="The numbers 0..n add up to n(n+1)/2. Subtract the real sum, and the gap is the missing number.\n\nA second trick uses **XOR** (`^`): x ^ x = 0 and x ^ 0 = x. XOR every index and every value together; each number that's present cancels itself out, leaving the missing one. Both are O(n) time, O(1) space. XOR never builds a big total, which matters in languages where integers can overflow.",
  code='def missing_sum(nums):\n    n = len(nums)\n    return n * (n + 1) // 2 - sum(nums)\n\ndef missing_xor(nums):\n    r = len(nums)\n    for i, x in enumerate(nums):\n        r ^= i ^ x\n    return r\n\nmissing_sum([3, 0, 1]), missing_xor([3, 0, 1])', out=''),
 dict(k='try', h='Single Number with XOR', src=2,
  p="Every number appears twice except one. Find it in O(n) time and O(1) space. The XOR trick does it in a few lines. What goes in the blank?",
  code='def single(nums):\n    r = 0\n    for x in nums:\n        ____\n    return r\n\nsingle([4, 1, 2, 1, 2])   # should give 4',
  check=ck("What goes in the blank?", ["r += x", "r ^= x", "r = x"], 1, "Pairs cancel because x ^ x = 0, so after XORing everything only the single number is left.")),
 dict(k='mistake', h='Test the edges, not just the example', src=1,
  p="The example in the problem almost never breaks your code. The edges do. Before you submit, run the smallest and strangest inputs:\n- one item\n- the answer at the very start or very end (missing 0, missing n)\n- all items the same\n\nWrite them as `assert` lines so they run every time you change the code.",
  code='assert missing_sum([1]) == 0      # missing at the start\nassert missing_sum([0]) == 1      # missing at the end\nassert majority([5]) == 5\nassert majority([1, 1, 1]) == 1\n"all edge cases pass"', out='',
  check=ck("Which input is most likely to catch a bug in a Missing Number solution?", ["[3, 0, 1]", "[0]", "[0, 1, 3]"], 1, "[0] is the smallest input and its answer, 1, sits at the very end, where off-by-one bugs live.")),
]
Q['w04-2'] = [
 dict(q="Sum of 0..n is…", a=["n²", "2n", "n(n-1)", "n(n+1)/2"], ok=3, why="Pair the ends: 0 + n, 1 + (n−1), and so on."),
 dict(q="Boyer–Moore voting uses how much extra space?", a=["O(1)", "O(n)", "O(log n)", "O(n²)"], ok=0, why="Just a candidate and a counter."),
 dict(q="Your Missing Number solution is O(n) time. What's left to improve?", a=["Time, down to O(log n)", "Nothing at all", "Space, if it uses a set", "Sort the input first"], ok=2, why="You must read every number, so O(n) is the best possible time. Only space can improve."),
 dict(q="What is `6 ^ 6 ^ 3` in Python?", a=["15", "3", "0", "6"], ok=1, why="6 ^ 6 is 0, and 0 ^ 3 is 3."),
]
E['w04-2'] = dict(read=2, q="Explain how Boyer–Moore voting finds the majority element using O(1) space.",
 pts=["Keep one candidate and a count: a match adds 1, anything else subtracts 1.", "When the count hits 0, the next item becomes the candidate.", "The majority appears more than n/2 times, so it can't be cancelled out and is the candidate at the end."])

C['w04-3'] = [
 dict(h='Rebuilding shows the real gaps', src=0,
  p="Rewriting from a blank folder is a test, not a copy job. Every time you get stuck, you've found something you only thought you knew. Write it down: that list is your revision plan.",
  check=ck("You can't remember how to save to JSON. What's the best move?", ["Open your Week 1 code", "Read the docs, note it", "Leave saving out"], 1, "The docs are allowed, and the note turns the gap into something to revise.")),
 dict(h='Compare, then improve', src=1,
  p="Once each script runs, put it next to your Week 1 version. Is it shorter? Clearer names? Better error handling? Write down 3 things you now do better and 3 you forgot."),
]
Q['w04-3'] = [
 dict(q="What makes this rewrite useful as practice?", a=["It's quicker than new work", "Getting stuck shows gaps", "It fills up your GitHub", "The tests are all new"], ok=1, why="Each place you get stuck is something you only thought you knew."),
 dict(q="Why compare with your Week 1 version?", a=["To copy the missing lines", "Git needs both versions", "To see what you forgot", "It isn't really useful"], ok=2, why="It measures your progress honestly: what you forgot and what you now do better."),
]

C['w05-1'] = [
 dict(h='Design the functions first', src=0,
  p="150 lines sounds like a lot, but it's really six or seven small functions. Sketch them on paper first. A budget tracker might need `load()`, `save()`, `add_expense()` and `monthly_summary()`, each doing one job, with `main()` reading the command and calling the right one.",
  code='def load(path) -> list[dict]: ...\ndef save(path, expenses) -> None: ...\ndef add_expense(expenses, amount, category, date) -> None: ...\ndef monthly_summary(expenses, month) -> dict[str, float]: ...',
  check=ck("Your `add_expense()` also prints the monthly summary. What's wrong with that?", ["Nothing, it saves time", "It does two jobs", "It needs a class"], 1, "One function, one job: printing the summary belongs in monthly_summary().")),
 dict(h='Keep data simple', src=2,
  p="Store each expense as a dict with date, amount and category, keep them in a list, and save the list to JSON. To total by category, use a dict. `date.fromisoformat(\"2026-12-20\")` turns text into a real date you can compare.",
  code='from datetime import date\nexpenses = [\n    {"date": "2026-12-20", "amount": 12.5, "category": "food"},\n    {"date": "2026-12-21", "amount": 30.0, "category": "transport"},\n    {"date": "2026-12-22", "amount": 8.0, "category": "food"},\n]\ntotals = {}\nfor e in expenses:\n    totals[e["category"]] = totals.get(e["category"], 0) + e["amount"]\nprint(totals)\nprint(date.fromisoformat("2026-12-20") < date.fromisoformat("2027-01-02"))', out='',
  check=ck("There's no rent in `totals` yet. What does `totals.get(\"rent\", 0) + 500` give?", ["a KeyError", "None + 500", "500"], 2, "get() returns the default 0 for a missing key, and 0 + 500 is 500.")),
 dict(h='Use the review well', src=1,
  p="When it works, paste it to Claude with “Review my code for W5-L1”. Then fix the top 3 issues yourself, in your own words. Follow PEP 8 for names and layout, so other people can read it easily."),
]
Q['w05-1'] = [
 dict(q="Why plan the functions on paper first?", a=["Python requires it", "It's faster to type", "Each piece gets one job", "Reviewers ask for it"], ok=2, why="Structure first keeps a 150-line program readable."),
 dict(q="PEP 8 recommends function names like…", a=["MonthlySummary", "monthly_summary", "monthlySummary", "MONTHLY_SUMMARY"], ok=1, why="Functions and variables use lowercase with underscores."),
]

C['w05-2'] = [
 dict(h='Spaced repeats beat cramming', src=1,
  p="Solving a problem twice in a row feels great, but the second time is mostly short-term memory. Coming back after a gap of days is what makes it stick. That's **spaced practice**.\n\nThe problems you failed in December are exactly the ones worth repeating now.",
  check=ck("Which plan makes a tricky problem stick best?", ["Solve it 3 times today", "Today, then next week", "Read the answer 3 times"], 1, "The gap makes you dig it out of memory again, and that's what builds long-term recall.")),
 dict(h='Blank editor, no notes', src=0,
  p="Redo each failed problem from scratch. Say the pattern out loud first: hash map? two pointers? Only count it as done when it passes on the first submit."),
]
Q['w05-2'] = [
 dict(q="Which problems are most worth redoing?", a=["Ones you solved quickly", "Brand new random ones", "Only the hard ones", "Ones you failed before"], ok=3, why="Failed problems mark your real gaps."),
 dict(q="Spaced practice means…", a=["practising in long blocks", "coming back after gaps", "a break every 5 minutes", "skipping revision"], ok=1, why="Gaps between repeats strengthen memory."),
]

C['w05-3'] = [
 dict(h='Tick it only if it\u2019s true', src=0,
  p="The checkpoint is a test, not a box to tick. Do each part for real, without notes. If one part fails, that's useful: write the gap in this week's note and plan it into the first week of January."),
]
Q['w05-3'] = [
 dict(q="You can do 4 of the 5 checkpoint parts. What do you do?", a=["Tick it, 4 is close", "Leave it open, plan a fix", "Skip ahead to January", "Delete the checkpoint"], ok=1, why="An honest checkpoint stops small gaps from growing."),
]
