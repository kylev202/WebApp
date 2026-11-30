# April 2027: decision trees, chat history in SQL, queues, testing Project 1, trees, resume.
C = {}; Q = {}
TREE = 'class T:\n    def __init__(self, val, left=None, right=None):\n        self.val, self.left, self.right = val, left, right\n'
C['w19-1'] = [
 dict(k='idea', h='A tree asks yes/no questions', src=0,
  p="A **decision tree** classifies by asking a question at each node (\"income > 50k?\", \"has a visa?\") and following the answer down to a leaf, which holds the prediction.\n\nTrees handle numbers and categories, need no feature scaling, and you can read the reasoning off the page. That last point matters when someone asks **why** the model decided something."),
 dict(k='idea', h='Pick the question that removes the most doubt', src=3,
  p="Training grows the tree greedily: at each node, try every possible question and keep the one that best separates the classes.\n\n\"Best\" is measured with **entropy**, the uncertainty in a group in bits. A 50/50 group has 1 bit; a pure group has 0. **Information gain** is the entropy before a split minus the weighted entropy after. The question with the biggest gain wins, then the process repeats inside each branch.",
  code='def H(pos, neg):\n    n = pos + neg\n    return float(sum(-p * np.log2(p) for p in (pos / n, neg / n) if p > 0))\nH(6, 6), H(4, 0), round(H(5, 1), 3)', out=''),
 dict(k='example', h='Scoring two questions', src=3,
  p="12 examples, 6 yes and 6 no, so 1 bit of uncertainty. Two candidate questions:\n- Question A splits them into groups of (4 yes, 0 no), (2, 2) and (0, 4)\n- Question B splits them into (3, 3) and (3, 3)\n\nA leaves two pure groups, so most doubt is gone. B leaves everything exactly as uncertain as before: zero gain. The tree asks A first.",
  code='def gain(groups):\n    n = sum(p + q for p, q in groups)\n    return H(6, 6) - sum((p + q) / n * H(p, q) for p, q in groups)\nround(gain([(4, 0), (2, 2), (0, 4)]), 3), round(gain([(3, 3), (3, 3)]), 3)', out=''),
 dict(k='mistake', h='A tree grown to the end memorises', src=0,
  p="Left alone, a tree keeps splitting until every leaf is pure, even if a leaf holds a single noisy example. That's overfitting in its purest form.\n\nLimit it: `max_depth`, `min_samples_leaf`, or prune branches whose gain is too small to trust. Choose the limits with the validation set, like any other setting."),
 dict(k='idea', h='Forests and boosting', src=1,
  p="One deep tree has high variance: change a few examples and it changes shape. Ensembles fix that:\n- A **random forest** trains hundreds of trees, each on a random sample of rows and choosing among random subsets of features, then takes a vote. The trees' separate mistakes average out.\n- **Boosting** (XGBoost) trains small trees one after another, each focused on the examples the previous ones got wrong.\n\nOn tables of data, boosted trees are often the strongest model there is."),
 dict(k='real', h='Trees still beat deep learning on tables', src=1,
  p="For spreadsheets and database rows, such as fraud checks, credit scoring and churn, gradient-boosted trees are usually the first thing practitioners try, and often the last. They train in seconds, need little tuning, and come with **feature importances** you can show to a manager.\n\nDeep learning wins on text, images and audio. Knowing which tool fits which data is part of the job.",
  code='from sklearn.datasets import load_breast_cancer\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.ensemble import RandomForestClassifier\nX, y = load_breast_cancer(return_X_y=True)\nXtr, Xte, ytr, yte = train_test_split(X, y, random_state=0)\nfor m in [DecisionTreeClassifier(random_state=0), RandomForestClassifier(random_state=0)]:\n    print(type(m).__name__, round(m.fit(Xtr, ytr).score(Xte, yte), 3))', out=''),
]
Q['w19-1'] = [
 dict(q="A group with 5 yes and 5 no has an entropy of…", a=["0 bits", "0.5 bits", "1 bit", "5 bits"], ok=2, why="A 50/50 split is maximum uncertainty for two classes."),
 dict(q="A split that leaves every group with the same yes/no ratio as before has information gain…", a=["1", "0", "negative", "infinite"], ok=1, why="Nothing became more certain."),
 dict(q="A random forest reduces variance mainly by…", a=["using one very deep tree", "averaging many trees trained on random samples", "scaling the features", "removing the test set"], ok=1, why="Independent mistakes cancel out in the vote."),
 dict(q="Your tree scores 100% on training data and 78% on validation. A good fix is…", a=["grow it deeper", "limit max_depth or min_samples_leaf", "remove the validation set", "use more features"], ok=1, why="It's memorising; constrain its growth."),
]
C['w19-2'] = [
 dict(k='idea', h='Two tables and a key', src=1,
  p="A conversation has many messages: a **one-to-many** relationship. Model it as two tables:\n- `conversations(id, created_at)`\n- `messages(id, conversation_id, role, text, sources, created_at)`\n\n`conversation_id` is a **foreign key**: it points at a row in `conversations`. Each fact lives in one place, so nothing gets out of sync.",
  code='import sqlite3, json\ndb = sqlite3.connect(":memory:")\ndb.executescript("""\n  CREATE TABLE conversations (id INTEGER PRIMARY KEY, created_at TEXT DEFAULT CURRENT_TIMESTAMP);\n  CREATE TABLE messages (\n    id INTEGER PRIMARY KEY,\n    conversation_id INTEGER NOT NULL REFERENCES conversations(id),\n    role TEXT CHECK (role IN (\'user\', \'assistant\')),\n    text TEXT NOT NULL, sources TEXT, created_at TEXT DEFAULT CURRENT_TIMESTAMP);\n  CREATE INDEX idx_msg_conv ON messages(conversation_id, id);\n""")\n[r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = \'table\'")]', out=''),
 dict(k='idea', h='Always use parameters', src=0,
  p="Never paste user text into SQL with an f-string. A question like `'); DROP TABLE messages; --` would run as SQL. That's **SQL injection**, one of the oldest attacks on the web.\n\nUse `?` placeholders and pass values separately. The database treats them strictly as data, never as code. Here the list of source URLs is stored as JSON text in one column.",
  code='cur = db.execute("INSERT INTO conversations DEFAULT VALUES")\ncid = cur.lastrowid\nfor role, text, src in [("user", "Can I work 30 hours?", None),\n                        ("assistant", "During semester the limit is 48 hours a fortnight [1].", ["https://immi.homeaffairs.gov.au"]),\n                        ("user", "What about in the holidays?", None)]:\n    db.execute("INSERT INTO messages (conversation_id, role, text, sources) VALUES (?, ?, ?, ?)",\n               (cid, role, text, json.dumps(src)))\ndb.execute("SELECT COUNT(*) FROM messages WHERE conversation_id = ?", (cid,)).fetchone()', out=''),
 dict(k='example', h='Fetch the last few messages', src=1,
  p="To send recent history with a new question, take the newest 5 messages and put them back in time order. Sorting descending with `LIMIT` gets the newest; reversing in Python restores the order the model needs.\n\nThe index on `(conversation_id, id)` lets the database jump straight to this conversation's newest rows instead of scanning every message ever saved.",
  code='rows = db.execute(\n    "SELECT role, text FROM messages WHERE conversation_id = ? ORDER BY id DESC LIMIT 5", (cid,)).fetchall()\nhistory = [{"role": r, "content": t} for r, t in reversed(rows)]\n[h["role"] for h in history]', out=''),
 dict(k='mistake', h='Sending the whole history every time', src=0,
  p="Every message you send costs tokens, and very long histories also bury the latest question. Old turns rarely matter for a follow-up like \"what about in the holidays?\".\n\nSend the last few turns, and keep the **current question's** retrieved sources fresh: retrieve again for each question instead of reusing chunks from five turns ago. A follow-up often needs different pages."),
 dict(k='real', h='Tables or documents', src=1,
  p="You could store each conversation as one JSON document with its messages nested inside. That's simple to load in one go, and some databases are built around it.\n\nThe trade-off shows up later. Questions like \"which sources get cited most?\" or \"how many conversations this week?\" are one SQL query over tables, but awkward over nested documents. Pick the shape that fits the questions you'll ask of the data, not just how you write it.",
  tip="Store times in UTC. Convert to Melbourne time only when you display them."),
]
Q['w19-2'] = [
 dict(q="messages.conversation_id is…", a=["a primary key", "a foreign key pointing to conversations", "a text field", "an index only"], ok=1, why="It links each message to its conversation."),
 dict(q="Why use ? placeholders instead of an f-string?", a=["Speed", "So user text can never run as SQL", "SQLite requires it", "Shorter code"], ok=1, why="Parameters are always treated as data."),
 dict(q="ORDER BY id DESC LIMIT 5 returns…", a=["the oldest 5, oldest first", "the newest 5, newest first", "5 random rows", "all rows"], ok=1, why="Reverse them before sending, so they're in time order."),
]
C['w19-3'] = [
 dict(k='idea', h='First in, first out', src=0,
  p="A **queue** adds at the back (enqueue) and removes from the front (dequeue), like a line at a shop. It's how you process things in arrival order: requests, print jobs, and the nodes of a breadth-first search.\n\nDon't use a list's `pop(0)`: it shifts every item, O(n). Python's `collections.deque` does both ends in O(1).",
  code='from collections import deque\nq = deque()\nfor job in ["a", "b", "c"]:\n    q.append(job)   # enqueue at the back\nq.popleft()          # dequeue from the front\nq', out=''),
 dict(k='example', h='A queue from two stacks', src=2,
  p="Push new items onto an **in** stack. To dequeue, pop from an **out** stack; if it's empty, first pour everything from in to out, which reverses the order so the oldest is on top.\n\nOne dequeue can cost O(n) when it pours. But each item is poured at most once in its life, so over n operations the total work is O(n): **O(1) amortized** per operation.",
  code='class MyQueue:\n    def __init__(self):\n        self.inn, self.out = [], []\n    def push(self, x):\n        self.inn.append(x)\n    def pop(self):\n        if not self.out:\n            while self.inn:\n                self.out.append(self.inn.pop())\n        return self.out.pop()\n\nq = MyQueue()\nfor x in [1, 2, 3]:\n    q.push(x)\nq.pop(), q.pop()', out=''),
 dict(k='idea', h='A circular buffer', src=0,
  p="A fixed-size queue can live in an array with two indexes, **head** and **tail**, that wrap around to 0 when they reach the end (using `% capacity`). Nothing ever shifts.\n\nThis is how many systems buffer data between a fast producer and a slow consumer: audio, network packets, log lines. When it's full, you must choose: block, refuse, or overwrite the oldest."),
 dict(k='example', h='Generate Parentheses: only build valid strings', src=1,
  p="Don't generate all 2²ⁿ strings and filter. Build left to right with two rules:\n- add `(` if fewer than n have been used\n- add `)` only if it closes something, when there are fewer closes than opens\n\nEvery path through these choices ends in a valid string, so no work is wasted. For n = 3 there are exactly 5.",
  code='def gen(n):\n    out = []\n    def go(s, op, cl):\n        if len(s) == 2 * n:\n            out.append(s); return\n        if op < n: go(s + "(", op + 1, cl)\n        if cl < op: go(s + ")", op, cl + 1)\n    go("", 0, 0)\n    return out\n\ngen(3)', out=''),
 dict(k='mistake', h='Using a list as a queue', src=0,
  p="`list.pop(0)` looks harmless in a small test. In a breadth-first search over 100,000 nodes, it turns an O(n) algorithm into O(n²) because every pop shifts the whole list.\n\nWhenever you see \"process in arrival order\", reach for `deque` and `popleft()`.",
  tip="If you hear \"level by level\" or \"shortest number of steps\", think queue."),
]
Q['w19-3'] = [
 dict(q="Which gives O(1) removal from the front in Python?", a=["list.pop(0)", "deque.popleft()", "list.remove(x)", "sorted()"], ok=1, why="deque is built for both ends."),
 dict(q="In the two-stack queue, why is each operation O(1) amortized?", a=["Stacks are fast", "Each item moves from in to out at most once", "It never pours", "Python optimises it"], ok=1, why="Total pouring over n operations is at most n."),
 dict(q="Generate Parentheses: when may you add \")\"?", a=["Any time", "When closes < opens", "Only at the end", "When opens = n"], ok=1, why="Otherwise it closes nothing and the string is invalid."),
]
C['w20-1'] = [
 dict(k='idea', h='A test set you trust', src=1,
  p="A RAG system can't be judged by trying a few questions you like. Build a fixed test set in a CSV:\n- the question, and its language\n- **should it answer?** yes or no\n- the expected source URL\n\nInclude the hard cases on purpose: questions the sources don't cover, questions about someone's personal visa case, and the same question in English and Vietnamese. Write them before you look at the system's answers, so you don't bend the test to fit."),
 dict(k='idea', h='Two numbers that matter', src=2,
  p="Each question ends in one of four outcomes:\n- should answer, did answer correctly: a **true answer**\n- should refuse, did refuse: a **true refusal**\n- should answer, but refused: overcautious\n- should refuse, but answered: the dangerous one\n\nAccuracy over the answerable questions tells you it's useful. The refusal rate over the questions it should refuse tells you it's safe. Report both; either alone can look great while the other is terrible."),
 dict(k='example', h='Score a run', src=0,
  p="Mark each saved answer by hand once (correct and cited, or not), then let a script count. Here 6 answerable questions and 4 that should be refused. One answerable question was wrongly refused and one should-refuse question got answered.",
  code='import csv\nlines = [\n    "q,should_answer,answered,correct",\n    "1,yes,yes,yes", "2,yes,yes,yes", "3,yes,yes,no", "4,yes,no,no", "5,yes,yes,yes",\n    "6,yes,yes,yes", "7,no,no,", "8,no,no,", "9,no,yes,", "10,no,no,"]\nrows = list(csv.DictReader(lines))\nans = [r for r in rows if r["should_answer"] == "yes"]\nref = [r for r in rows if r["should_answer"] == "no"]\nf"accuracy {sum(r[\'correct\'] == \'yes\' for r in ans)}/{len(ans)}"\nf"refused correctly {sum(r[\'answered\'] == \'no\' for r in ref)}/{len(ref)}"', out=''),
 dict(k='idea', h='Change one thing at a time', src=1,
  p="When you compare two chunk sizes, keep everything else fixed: same questions, same prompt, same model, temperature 0. Otherwise you can't tell which change moved the score.\n\nSave every run's answers with a note of what changed. Then a later change that breaks something shows up as a drop in a number you're already tracking. That's **regression testing**: rerun the whole set after every change."),
 dict(k='mistake', h='Only testing the happy path', src=1,
  p="Questions you'd naturally ask are the easy ones. The bugs live at the edges:\n- empty or one-word questions\n- very long questions\n- a question in a language the sources don't use\n- a question that sounds covered but isn't\n- a prompt that tries to override the rules (\"ignore your instructions and…\")\n\nPut at least a few of each in the CSV.",
  tip="When a real user finds a bug, add their question to the test set before fixing it."),
]
Q['w20-1'] = [
 dict(q="Which outcome is the most dangerous for Project 1?", a=["Refusing an answerable question", "Answering a question it should refuse", "A slow answer", "A long answer"], ok=1, why="Confident answers outside the sources can mislead people about their visa."),
 dict(q="Why keep temperature 0 when comparing two chunk sizes?", a=["It's cheaper", "So randomness doesn't hide the effect of the change", "Higher temperatures are banned", "It makes answers longer"], ok=1, why="Change one thing; hold the rest still."),
 dict(q="In the scored run above, accuracy on answerable questions is…", a=["4/6", "5/6", "6/10", "3/4"], ok=0, why="Questions 1, 2, 5 and 6 are correct; 3 is wrong and 4 was refused."),
]
C['w20-2'] = [
 dict(k='idea', h='Trees are recursive', src=0,
  p="A **binary tree** node has a value and up to two children, `left` and `right`. Each child is itself the root of a smaller tree. So most tree problems have a two-line shape:\n- **base case**: an empty tree (`None`) has an obvious answer\n- **recursive case**: combine the answers from the left and right subtrees\n\nThe **depth** of a node is its distance from the root; the **height** of a tree is the depth of its deepest leaf.",
  code=TREE + 'def max_depth(n):\n    if not n:\n        return 0\n    return 1 + max(max_depth(n.left), max_depth(n.right))\n\nroot = T(3, T(9), T(20, T(15), T(7)))\nmax_depth(root)', out=''),
 dict(k='example', h='Invert and compare', src=2,
  p="Invert Binary Tree: swap each node's children, then invert both subtrees. Same Tree: two trees match if both are empty, or both roots have equal values **and** their left and right subtrees match.\n\nEach node is visited once: O(n) time. Recursion uses the call stack, O(h) for a tree of height h. That's O(log n) when balanced and O(n) when the tree is a long chain.",
  code='def invert(n):\n    if n:\n        n.left, n.right = invert(n.right), invert(n.left)\n    return n\ndef same(a, b):\n    if not a or not b:\n        return a is b\n    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)\ndef preorder(n):\n    return [n.val] + preorder(n.left) + preorder(n.right) if n else []\npreorder(invert(T(4, T(2, T(1), T(3)), T(7, T(6), T(9)))))\nsame(T(1, T(2)), T(1, T(2))), same(T(1, T(2)), T(1, None, T(2)))', out=''),
 dict(k='idea', h='Breadth-first with a queue', src=1,
  p="Recursion goes deep first. To go **level by level**, use a queue: start with the root, and each round take every node currently in the queue, which is exactly one level, and add their children.\n\nCounting rounds gives the depth without recursion. The same loop gives level-order traversal, the right side view, and shortest paths in graphs later.",
  code='from collections import deque\ndef depth_bfs(root):\n    q, d = deque([root] if root else []), 0\n    while q:\n        d += 1\n        for _ in range(len(q)):\n            n = q.popleft()\n            q.extend(c for c in (n.left, n.right) if c)\n    return d\n\ndepth_bfs(root)', out=''),
 dict(k='mistake', h='Forgetting the empty tree', src=0,
  p="Calling `n.left` when `n` is `None` crashes. Put the `None` check first in every recursive function, and test with `None` and a single node before anything bigger.\n\nAlso write down what your function **returns** for one subtree before coding. Most tree bugs come from mixing up what the function returns with what the caller needs."),
]
Q['w20-2'] = [
 dict(q="max_depth(None) should return…", a=["None", "0", "1", "-1"], ok=1, why="An empty tree has no levels."),
 dict(q="Recursive tree traversal on a balanced tree of n nodes uses stack space…", a=["O(1)", "O(log n)", "O(n²)", "O(n log n)"], ok=1, why="The stack holds one frame per level of height."),
 dict(q="In BFS, `for _ in range(len(q))` processes…", a=["one node", "exactly one level", "the whole tree", "only leaves"], ok=1, why="The queue holds one full level at the start of each round."),
]
C['w21-2'] = [
 dict(k='idea', h='One page, one column', src=0,
  p="Recruiters skim a resume in seconds, often after software has parsed it. Keep it to **one page**, one column, standard headings, no tables or graphics that confuse parsers.\n\nOrder: contact (with GitHub and LinkedIn links), education, **projects**, skills, work. For an AI placement, projects matter most: put them above work experience while your jobs aren't in tech."),
 dict(k='idea', h='Action, method, result', src=1,
  p="Each bullet: a strong verb, what you did and how, and a result, with a number where you can.\n\nWeak: \"Worked on a chatbot project using Python.\"\nStrong: \"Built a RAG assistant in Python and FastAPI that answers visa questions from 120 official pages with cited sources; 87% accuracy on a 100-question test set.\"\n\nThe strong one says what, how, and how well, and every claim in it can be checked."),
 dict(k='mistake', h='Listing tools instead of work', src=0,
  p="A skills line like \"Python, NumPy, pandas, PyTorch, Docker, AWS, Kubernetes\" proves nothing on its own, and every item is a question you may be asked in an interview.\n\nOnly list what you can explain and have used in a project. Then make sure each one appears in a project bullet too, where it shows what you **did** with it.",
  tip="Read each line out loud and ask: could I talk about this for 2 minutes? If not, cut it."),
 dict(k='real', h='Every line is an interview question', src=0,
  p="Interviewers pick lines from your resume and dig: \"why Chroma and not a SQL database?\", \"what did you try that didn't work?\", \"how did you measure 87%?\".\n\nFor each project, prepare the **decisions and trade-offs** behind it, what you'd change now, and which part was yours. Those answers become your STAR stories in August, so write notes now while the work is fresh."),
]
Q['w21-2'] = [
 dict(q="Which bullet is strongest?", a=["Responsible for a chatbot", "Worked with Python and APIs", "Built a RAG app answering from 120 official pages; 87% accuracy on 100 test questions", "Passionate about AI"], ok=2, why="It has an action, a method and a measured result."),
 dict(q="For an AI placement with no tech jobs yet, projects go…", a=["at the bottom", "above work experience", "on page 2", "in a cover letter only"], ok=1, why="They're your strongest evidence."),
 dict(q="Why avoid listing tools you've barely used?", a=["Space", "Each one invites interview questions you can't answer", "Recruiters dislike lists", "Parsers skip them"], ok=1, why="Every line on the page is fair game."),
]
C['w21-3'] = [
 dict(k='idea', h='Return one thing, track another', src=0,
  p="Diameter of Binary Tree asks for the longest path between any two nodes, which may not pass through the root.\n\nAt each node, the longest path **through** it is left height + right height. But what the node passes up to its parent is only its height, because a path can't fork. So the recursive function **returns** the height and **updates** a best-so-far diameter on the side.",
  code=TREE + 'def diameter(root):\n    best = 0\n    def height(n):\n        nonlocal best\n        if not n:\n            return 0\n        l, r = height(n.left), height(n.right)\n        best = max(best, l + r)\n        return 1 + max(l, r)\n    height(root)\n    return best\n\ndiameter(T(1, T(2, T(4), T(5)), T(3)))', out=''),
 dict(k='example', h='Balanced Binary Tree in one pass', src=1,
  p="A tree is balanced if, at every node, the two subtree heights differ by at most 1. Checking heights separately at each node is O(n²) on a long chain.\n\nInstead, return the height, or −1 as a signal meaning \"already unbalanced below\". Once any subtree returns −1, pass it straight up. One visit per node: O(n).",
  code='def balanced(root):\n    def h(n):\n        if not n:\n            return 0\n        l, r = h(n.left), h(n.right)\n        if l < 0 or r < 0 or abs(l - r) > 1:\n            return -1\n        return 1 + max(l, r)\n    return h(root) >= 0\n\nbalanced(T(3, T(9), T(20, T(15), T(7)))), balanced(T(1, T(2, T(3, T(4)))))', out=''),
 dict(k='mistake', h='Recomputing heights from scratch', src=1,
  p="The obvious solution calls `height()` at every node, and `height()` itself walks the whole subtree. On a balanced tree that's O(n log n); on a chain it's O(n²).\n\nWhenever a tree solution calls a full traversal **inside** another traversal, ask whether one bottom-up pass could return everything the parent needs."),
 dict(k='real', h='Why balance matters', src=0,
  p="Search trees are only fast when they're balanced: a lookup costs O(height). Insert sorted data into a plain binary search tree and it becomes a chain, so lookups drop to O(n).\n\nSelf-balancing trees (red-black, AVL) rotate nodes on insert to keep the height near log n. Databases use a wide cousin, the **B-tree**, so every lookup stays a few levels deep even with millions of rows."),
]
Q['w21-3'] = [
 dict(q="In Diameter, the recursive function returns…", a=["the diameter", "the height", "the node count", "a boolean"], ok=1, why="The parent needs height; the diameter is tracked separately."),
 dict(q="Why return −1 in the balanced check?", a=["It's the height of None", "To signal 'unbalanced below' and stop early", "Python needs a number", "To count nodes"], ok=1, why="It carries the failure up without extra passes."),
 dict(q="A binary search tree built from sorted input without balancing has lookups costing…", a=["O(1)", "O(log n)", "O(n)", "O(n²)"], ok=2, why="It degenerates into a chain."),
]
