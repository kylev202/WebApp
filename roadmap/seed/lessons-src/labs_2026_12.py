# Code-lab projects for December's build lessons: briefs, starter files and behaviour tests.
# python3 -I labs_2026_12.py  writes "lab" into lessons/2026-12.json (merge.py leaves it alone).
#
# A test runs your program with set input lines (and arguments, and files), then runs `check`.
# Test names are the brief's "What it must do" list, word for word.
# The workspace for a test is your .py files plus the test's own files (not your other data files).
# In `check`: out (what the last run printed, without your typed answers), outs (every run), err, files (dict),
# crashed, error (last line of the traceback), exit_code, and helpers: expect(cond, msg), no_crash(),
# line_with(word) / last_line_with(word) (whole word, any case), nums(line), shows(word), pos(text).
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, '..', '..', 'lessons', '2026-12.json')
DOCS = 'https://docs.python.org/3/'

WORDS = """The plan for the summer is simple. Study Python every morning before work, and write the code by hand.
Work shifts are on Wednesday, Friday, Saturday morning and Sunday. On work days the plan is short: read one page,
write one small program, and push the code to GitHub. On study days the plan is longer.

Python is the language for the whole year. Data, machine learning and both projects are built in Python,
so the code has to come from memory, not from AI. When the code breaks, read the error, find the line,
and fix it. Then run the program again. A program that runs is better than a perfect plan that never runs.

By the end of the month the goal is a 150-line program, written with no AI, that you can explain line by line.
"""
NATO = ' '.join(w for i, w in enumerate('alpha bravo charlie delta echo foxtrot golf hotel india juliet kilo lima'.split()) for _ in range(12 - i))


def word_counter(memory=False):
    return {
        'id': 'words', 'title': 'Word counter', 'main': 'word_counter.py',
        'files': {
            'word_counter.py': "# Word counter: from memory. Don't open your Week 1 version.\n\n" if memory else
            "# Word counter\n# Read words.txt and print the 10 most common words, each with its count.\n# The brief lists what it must do, and Tests checks each point.\n\n",
            'words.txt': WORDS,
        },
        'goal': 'Read a text file and print its 10 most common words, most common first, each with how many times it appears.',
        'example': '$ python word_counter.py\nthe 16\nis 6\nand 5\nplan 4\ncode 4\n…\n(10 lines in total)',
        'specs': [
            'The file is always called words.txt, in the same folder as your program.',
            'Print one word per line with its count on the same line. The layout is up to you: "the 16", "the: 16" and "16  the" all pass.',
            'Treat Plan, plan and PLAN as the same word. Strip punctuation from the ends of words (. , ! ? ; : " \' ( )), so "plan." counts as "plan".',
            'When two words have the same count, either order is fine.',
        ],
        'need': [
            {'label': 'Reading a file: open() and read()', 'url': DOCS + 'tutorial/inputoutput.html#reading-and-writing-files'},
            {'label': 'str.lower, str.split and str.strip', 'url': DOCS + 'library/stdtypes.html#string-methods'},
            {'label': 'Counting with a dict', 'url': DOCS + 'tutorial/datastructures.html#dictionaries'},
            {'label': 'sorted() with key= and reverse=True', 'url': DOCS + 'howto/sorting.html'},
        ],
        'hints': [
            'Break it into three steps you can print and check one at a time: get a list of clean lowercase words, build a dict of word → count, then sort and print.',
            'counts.get(word, 0) + 1 adds one to a count without a KeyError the first time you see a word.',
            'sorted(counts.items(), key=lambda pair: pair[1], reverse=True) gives (word, count) pairs, biggest count first. Slice it with [:10].',
        ],
        'tests': [
            {'name': 'Prints each word with its count', 'files': {'words.txt': 'apple banana apple cherry banana apple'},
             'check': "for w, n in [('apple', 3), ('banana', 2), ('cherry', 1)]:\n    l = line_with(w)\n    expect(l, f'No line shows the word {w!r}.')\n    expect(n in nums(l), f'The {w!r} line should show {n}. It shows: {l.strip()!r}')"},
            {'name': 'Puts the most common word first', 'files': {'words.txt': 'apple banana apple cherry banana apple'},
             'check': "no_crash()\nexpect(-1 < pos('apple') < pos('banana') < pos('cherry'), 'Expected apple (3), then banana (2), then cherry (1).')"},
            {'name': 'Prints no more than 10 words', 'files': {'words.txt': NATO},
             'check': "no_crash()\nexpect(shows('juliet'), 'The 10th most common word (juliet) is missing.')\nfor w in ['kilo', 'lima']:\n    expect(not shows(w), f'{w!r} is the 11th or 12th most common word, so it should not be printed.')"},
            {'name': 'Counts Plan, plan and PLAN as the same word', 'files': {'words.txt': 'Python python PYTHON java'},
             'check': "l = line_with('python')\nexpect(l, 'No line shows python.')\nexpect(3 in nums(l), f'python appears 3 times (in any case). Your line: {l.strip()!r}')"},
            {'name': 'Strips punctuation from the ends of words', 'files': {'words.txt': 'Run it. Run it again, run!'},
             'check': "l = line_with('run')\nexpect(l, 'No line shows run.')\nexpect(3 in nums(l), f'\"Run\", \"Run\" and \"run!\" are 3 of the same word. Your line: {l.strip()!r}')"},
            {'name': 'Copes with an empty file', 'files': {'words.txt': ''}, 'check': 'no_crash()'},
        ],
    }


def todo(memory=False):
    return {
        'id': 'todo', 'title': 'To-do list', 'main': 'todo.py',
        'files': {'todo.py': "# To-do list with todo.json: from memory.\n\n" if memory else
                  "# To-do list\n# Commands: add <task>, list, done <number>, quit. Save the tasks in todo.json.\n\n"},
        'goal': 'A to-do list you control by typing commands. It saves your tasks in todo.json, so they are still there the next time you run it.',
        'example': '$ python todo.py\n> add Read chapter 9\nAdded: Read chapter 9\n> add Push programs to GitHub\nAdded: Push programs to GitHub\n> done 1\n> list\n1. [x] Read chapter 9\n2. [ ] Push programs to GitHub\n> quit',
        'specs': [
            'Keep asking for a command with input() until the user types quit.',
            'add <task> adds a task. list prints every task as "1. [ ] task", with [x] for done ones. done <number> marks that task done (numbers start at 1).',
            'Save to todo.json after every change, and load it when the program starts. If todo.json is not there yet, start with no tasks.',
            'Anything you print besides the list (like "Added: …" or the "> " prompt) is up to you.',
        ],
        'need': [
            {'label': 'input() and while loops', 'url': DOCS + 'tutorial/controlflow.html'},
            {'label': 'json.load and json.dump', 'url': DOCS + 'library/json.html'},
            {'label': 'Catching errors with try/except', 'url': DOCS + 'tutorial/errors.html#handling-exceptions'},
            {'label': 'enumerate(tasks, start=1)', 'url': DOCS + 'library/functions.html#enumerate'},
        ],
        'hints': [
            'Store each task as a dict like {"text": "Read chapter 9", "done": False}, in a list. json.dump can save that list as it is.',
            'Split a command once: command, _, rest = line.partition(" ") gives "add" and "Read chapter 9".',
            'Loading: wrap the json.load in try/except FileNotFoundError and fall back to an empty list. For done, int(rest) can raise ValueError and tasks[i] can raise IndexError: catch both and print a short message.',
        ],
        'tests': [
            {'name': 'add puts a task on the list', 'runs': [{'stdin': ['add Read chapter 9', 'list', 'quit']}],
             'check': "no_crash()\nl = last_line_with('Read chapter 9')\nexpect(l, 'After add and list, the task text is not printed.')\nexpect('[ ]' in l, f'A task that is not done should show [ ]. Your line: {l.strip()!r}')"},
            {'name': 'done <number> marks that task [x]', 'runs': [{'stdin': ['add Read chapter 9', 'add Push to GitHub', 'done 1', 'list', 'quit']}],
             'check': "no_crash()\na, b = last_line_with('Read chapter 9'), last_line_with('Push to GitHub')\nexpect(a and b, 'list should show both tasks.')\nexpect('[x]' in a, f'Task 1 should show [x] after done 1. Your line: {a.strip()!r}')\nexpect('[ ]' in b, f'Task 2 is not done, so it should show [ ]. Your line: {b.strip()!r}')"},
            {'name': 'Saves the tasks in todo.json', 'runs': [{'stdin': ['add Buy a notebook', 'quit']}],
             'check': "no_crash()\nexpect('todo.json' in files, 'No todo.json was written.')\ntry:\n    json.loads(files['todo.json'])\nexcept ValueError:\n    expect(False, 'todo.json is not valid JSON. Use json.dump to write it.')\nexpect('Buy a notebook' in files['todo.json'], 'todo.json does not contain the task you added.')"},
            {'name': 'Remembers tasks from last time', 'runs': [{'stdin': ['add Buy a notebook', 'quit']}, {'stdin': ['list', 'quit']}],
             'check': "no_crash()\nexpect(shows('Buy a notebook'), 'The second run did not list the task saved in the first run. Load todo.json when the program starts.')"},
            {'name': 'Starts empty when todo.json does not exist', 'runs': [{'stdin': ['list', 'quit']}],
             'check': "no_crash()\nexpect(asked == 2, 'It should read commands with input() until quit. It read ' + str(asked) + ' of: list, quit.')"},
            {'name': 'Copes with bad commands', 'runs': [{'stdin': ['done 5', 'done two', 'hello', 'quit']}],
             'check': "no_crash()\nexpect(asked == 4, 'It should keep asking after a bad command, until quit. It read ' + str(asked) + ' of the 4 commands.')"},
        ],
    }


def guess(memory=False):
    rig = "import random\n_calls = []\ndef _rigged(a, b):\n    _calls.append((a, b))\n    return 42\nrandom.randint = _rigged"
    return {
        'id': 'guess', 'title': 'Guessing game', 'main': 'guess.py',
        'files': {'guess.py': "# Guessing game: from memory.\n\n" if memory else
                  "# Guessing game\n# Pick a number from 1 to 100 and let the player guess it.\n\n"},
        'goal': 'The computer picks a secret number from 1 to 100. The player guesses until they get it, with "too high" or "too low" after each guess.',
        'example': '$ python guess.py\nGuess a number from 1 to 100: 50\nToo high\nGuess a number from 1 to 100: ten\nType a whole number, like 25.\nGuess a number from 1 to 100: 25\nToo low\nGuess a number from 1 to 100: 37\nGot it in 3 guesses!',
        'specs': [
            'Pick the number with random.randint(1, 100), once, at the start.',
            'After a wrong guess print "too high" or "too low" (any capitals). Stop when the guess is right and say how many guesses it took.',
            'If the player types something that is not a whole number, say so and ask again. It does not count as a guess, and it must not crash.',
            'The tests fix the secret number, so they know which answers are too high or too low.',
        ],
        'need': [
            {'label': 'random.randint', 'url': DOCS + 'library/random.html#random.randint'},
            {'label': 'int() and ValueError', 'url': DOCS + 'tutorial/errors.html#handling-exceptions'},
            {'label': 'while loops and break', 'url': DOCS + 'tutorial/controlflow.html#break-and-continue-statements-and-else-clauses-on-loops'},
        ],
        'hints': [
            'A while True loop that breaks when the guess is right is the simplest shape.',
            'Put only the int(input(...)) line inside try. In except ValueError, print a message and use continue to ask again.',
            'Keep a counter that you add 1 to only after a guess turned into a number.',
        ],
        'tests': [
            {'name': 'Picks the number with random.randint(1, 100)', 'setup': rig, 'runs': [{'stdin': ['42']}],
             'check': "no_crash()\nexpect((1, 100) in _calls, 'random.randint(1, 100) was never called.' if not _calls else f'randint was called with {_calls[0]}, not (1, 100).')"},
            {'name': 'Says too low when the guess is below the number', 'setup': rig, 'runs': [{'stdin': ['10', '42']}],
             'check': "no_crash()\nexpect('too low' in out.lower(), 'The secret was 42 and the guess was 10: expected \"too low\".')"},
            {'name': 'Says too high when the guess is above the number', 'setup': rig, 'runs': [{'stdin': ['90', '42']}],
             'check': "no_crash()\nexpect('too high' in out.lower(), 'The secret was 42 and the guess was 90: expected \"too high\".')"},
            {'name': 'Stops on the right guess and says how many guesses it took', 'setup': rig, 'runs': [{'stdin': ['10', '90', '42']}],
             'check': "no_crash()\nlast = [l for l in out.splitlines() if l.strip()][-1:] or ['']\nexpect(3 in nums(last[0]), f'3 guesses (10, 90, 42). The last line printed was: {last[0].strip()!r}')"},
            {'name': 'Asks again when you type a word, without crashing', 'setup': rig, 'runs': [{'stdin': ['ten', '50', '42']}],
             'check': "no_crash()\nexpect('too high' in out.lower(), 'After \"ten\" it should keep going: 50 should get \"too high\".')"},
            {'name': 'A word does not count as a guess', 'setup': rig, 'runs': [{'stdin': ['ten', '42']}],
             'check': "no_crash()\nexpect(asked == 2, 'It should ask again after \"ten\" and stop after 42.')\nlast = [l for l in out.splitlines() if l.strip()][-1:] or ['']\nexpect(1 in nums(last[0]) and 2 not in nums(last[0]), f'Only 42 was a guess, so it took 1. The last line printed was: {last[0].strip()!r}')"},
        ],
    }


W1_INTRO = 'Three small programs, written with only the Python docs, no AI. Each has its own brief and tests: get every test passing, then put all three on GitHub.'
GITHUB = 'When all three pass, put them in a GitHub repository with a short README (steps in this lesson’s details).'

DOWNLOADS = {'downloads/cv.pdf': '', 'downloads/lecture-notes.pdf': '', 'downloads/beach.jpg': '', 'downloads/screenshot.png': '',
             'downloads/song.mp3': '', 'downloads/marks.csv': 'unit,mark\nCOS10009,78\nMAT10001,71\n', 'downloads/notes.txt': 'Buy a notebook for semester 1.\n'}
ORGANISE = {
    'id': 'organise', 'title': 'Folder organiser', 'main': 'organise.py', 'args': 'downloads --dry-run',
    'files': {'organise.py': "# Folder organiser: python organise.py FOLDER [--dry-run]\n# Sort the files in FOLDER into subfolders by type. The brief lists the folders.\n\n", **DOWNLOADS},
    'goal': 'A command-line tool that tidies a folder: every file goes into a subfolder for its type. With --dry-run it only says what it would do.',
    'example': '$ python organise.py downloads --dry-run\ncv.pdf -> pdf/\nbeach.jpg -> images/\nsong.mp3 -> music/\n…\n(dry run: nothing moved)',
    'specs': [
        'Run it as: python organise.py FOLDER [--dry-run]. Type those after "python organise.py" in the Arguments box.',
        'Folders by extension: .pdf → pdf, .jpg .jpeg .png .gif → images, .mp3 .wav → music, .csv .xlsx → data, .txt .md → text, anything else → other.',
        'Print one line for each file, naming the file. With --dry-run, print the same lines and move nothing.',
        'Use argparse, a generator that yields the files, a decorator that logs each move, and type hints (the lesson’s practice list). The tests check what it does, not how.',
    ],
    'need': [
        {'label': 'argparse tutorial', 'url': DOCS + 'howto/argparse.html'},
        {'label': 'pathlib: Path.iterdir, suffix, mkdir', 'url': DOCS + 'library/pathlib.html'},
        {'label': 'shutil.move', 'url': DOCS + 'library/shutil.html#shutil.move'},
        {'label': 'Generators (yield)', 'url': DOCS + 'tutorial/classes.html#generators'},
    ],
    'hints': [
        'Keep a dict from extension to folder name: {".pdf": "pdf", ".jpg": "images", …}. TYPES.get(path.suffix.lower(), "other") picks the folder.',
        'Only move files, not folders: check path.is_file() in your generator. Make a list of the files first, then move them, so you are not changing the folder while you loop over it.',
        'parser.add_argument("folder") and parser.add_argument("--dry-run", action="store_true") give you args.folder and args.dry_run.',
    ],
    'tests': [
        {'name': 'Moves each file into the folder for its type', 'files': DOWNLOADS, 'runs': [{'argv': ['downloads']}],
         'check': "no_crash()\nfor f in ['pdf/cv.pdf', 'images/beach.jpg', 'images/screenshot.png', 'music/song.mp3', 'data/marks.csv', 'text/notes.txt']:\n    expect('downloads/' + f in files, f'Expected downloads/{f} after the run.')\nexpect('downloads/cv.pdf' not in files, 'cv.pdf is still in downloads/: it should have moved.')"},
        {'name': 'Puts unknown types in other/', 'files': {'downloads/setup.exe': ''}, 'runs': [{'argv': ['downloads']}],
         'check': "no_crash()\nexpect('downloads/other/setup.exe' in files, 'setup.exe should end up in downloads/other/.')"},
        {'name': 'Prints a line for each file', 'files': DOWNLOADS, 'runs': [{'argv': ['downloads']}],
         'check': "no_crash()\nfor f in ['cv.pdf', 'beach.jpg', 'song.mp3', 'marks.csv']:\n    expect(f in out, f'Nothing printed about {f}.')"},
        {'name': '--dry-run moves nothing', 'files': DOWNLOADS, 'runs': [{'argv': ['downloads', '--dry-run']}],
         'check': "no_crash()\nexpect('downloads/cv.pdf' in files and not any(k.startswith('downloads/pdf/') for k in files), 'With --dry-run the files must stay where they are.')\nexpect('cv.pdf' in out, 'A dry run should still print what it would move.')"},
        {'name': 'Shows a usage message when the folder is missing', 'runs': [{'argv': []}],
         'check': "expect('usage' in (err + out).lower(), 'With no folder given, argparse should print a usage message. Did you use argparse with a positional folder argument?')"},
        {'name': 'Copes with an empty folder', 'files': {'empty/.keep': ''}, 'runs': [{'argv': ['empty']}], 'check': 'no_crash()'},
    ],
}
BUDGET = {
    'id': 'budget', 'title': 'Your 150-line program', 'main': 'budget.py',
    'files': {'budget.py': "# Your 150-line program, for example a budget tracker.\n# Plan the functions on paper first. Only the Python docs, no AI.\n\n"},
    'goal': 'A program of about 150 lines that you design yourself, for example a budget tracker that saves expenses to JSON and prints a monthly summary.',
    'example': '$ python budget.py\n> add 2026-12-03 food 14.50 lunch\n> add 2026-12-04 transport 5.20 myki\n> summary 2026-12\nfood        14.50\ntransport    5.20\ntotal       19.70\n> quit',
    'specs': [
        'There are no fixed tests: the design is yours. Write down what it must do before you start (5 to 8 points, like the other briefs).',
        'Split it into small functions: load, save, add, summary, and a main loop. Each should fit on one screen.',
        'Save to a JSON file and load it at the start, like the to-do list.',
        'Then get a code review (a friend, or AI only for the review) and fix the top 3 issues yourself.',
    ],
    'need': [
        {'label': 'json', 'url': DOCS + 'library/json.html'},
        {'label': 'datetime: dates and months', 'url': DOCS + 'library/datetime.html'},
        {'label': 'f-strings: lining up columns', 'url': DOCS + 'library/string.html#format-specification-mini-language'},
    ],
    'hints': [
        'Store each expense as a dict with date, category, amount and note. Keep money as a float rounded to 2 places, or in cents as an int.',
        'For the summary, a dict from category to total, filled with totals.get(cat, 0) + amount.',
        'f"{cat:<12}{total:>8.2f}" lines up a name and an amount in columns.',
    ],
    'tests': [],
}


def main():
    L = json.load(open(PATH))
    L['w01-5']['lab'] = {'intro': W1_INTRO, 'outro': GITHUB, 'projects': [word_counter(), todo(), guess()]}
    L['w04-3']['lab'] = {'intro': 'Rewrite the three Week 1 programs without looking at the originals. Same briefs, same tests: compare what you forgot.',
                         'projects': [word_counter(True), todo(True), guess(True)]}
    L['w03-2']['lab'] = {'intro': 'A real command-line tool. This practice folder is a copy, so it is safe to move things: "Start again" puts it back.', 'projects': [ORGANISE]}
    L['w05-1']['lab'] = {'intro': 'Your biggest program so far. No fixed tests this time: write your own brief first.', 'projects': [BUDGET]}
    for lab in (L[k]['lab'] for k in ('w01-5', 'w04-3', 'w03-2', 'w05-1')):
        for p in lab['projects']:
            assert p['main'] in p['files'], p['id']
            for t in p['tests']: compile(t['check'], t['name'], 'exec'); t.setdefault('runs', [{}])
    json.dump(L, open(PATH, 'w'), ensure_ascii=False, indent=1)
    print('labs written:', {k: [p['id'] for p in L[k]['lab']['projects']] for k in ('w01-5', 'w04-3', 'w03-2', 'w05-1')})


if __name__ == '__main__':
    main()
