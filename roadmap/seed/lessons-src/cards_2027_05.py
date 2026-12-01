# May 2027: deploy Project 1, trees, traversals, clustering, backtracking.
C = {}; Q = {}
TREE = 'class T:\n    def __init__(self, val, left=None, right=None):\n        self.val, self.left, self.right = val, left, right\n'
C['w23-1'] = [
 dict(k='idea', h='Billing alert first', src=0,
  p="Before launching anything, create a **zero-spend budget** in AWS Budgets with an email alert. Free-tier limits are easy to pass by accident: a second instance left running, a bigger instance type, data leaving AWS.\n\nThe alert costs nothing and turns a surprise bill into an email on day one. Also turn on multi-factor sign-in for the root account, and do daily work as a separate, less powerful user."),
 dict(k='idea', h='A server you rent by the hour', src=1,
  p="An **EC2 instance** is a virtual machine in Amazon's data centre. You pick its size and operating system, connect with SSH, install Docker, and run your container the way you did on your laptop.\n\nThe container gets the API key from an environment file on the server, never from the image. Add `--restart unless-stopped` so it comes back by itself after a crash or a reboot.",
  code='# on the server\nsudo dnf install -y docker && sudo systemctl enable --now docker\ndocker run -d --name project1 --restart unless-stopped \\\n  --env-file .env -p 80:8000 yourname/project1:1.0'),
 dict(k='idea', h='Open only what you need', src=3,
  p="A **security group** is a firewall around the instance. Allow exactly:\n- port 80 (or 443 for HTTPS) from anywhere, for the app\n- port 22 (SSH) from **your IP only**\n\nNothing else. Bots scan the whole internet for open ports within minutes of a server appearing. A database port left open to the world is how data leaks happen."),
 dict(k='mistake', h='One server is one point of failure', src=1,
  p="With one instance, any fault takes the whole service down: a hardware failure, a full disk, a bad deploy, or the process running out of memory. Hardware faults are rare per machine, but they're certain across many machines and many months.\n\nFor a student project, one server is fine, as long as you know it's a **single point of failure** and you can rebuild it quickly. Keep the setup steps in a script in the repo, so a dead server costs you 10 minutes, not a weekend."),
 dict(k='real', h='Know it is up without checking by hand', src=1,
  p="Software that's easy to run is software you can **see**. Add three small things:\n- a `GET /health` endpoint that returns 200 when the app and its database work\n- logs with one line per request: time, path, status code, duration\n- a free uptime checker that calls `/health` every few minutes and emails you when it fails\n\nThen you find out the site is down before your testers do.",
  code='@app.get("/health")\ndef health():\n    db.execute("SELECT 1")\n    return {"status": "ok"}',
  tip="Write down every command you ran on the server. That list becomes your setup script."),
]
Q['w23-1'] = [
 dict(q="What do you set up before launching anything on AWS?", a=["A domain name", "A zero-spend budget with an email alert", "A load balancer", "Nothing"], ok=1, why="It catches surprise costs early."),
 dict(q="Port 22 (SSH) should be open to…", a=["everyone", "your IP only", "port 80", "nobody, ever"], ok=1, why="Bots try SSH logins on every public server."),
 dict(q="Why add --restart unless-stopped?", a=["Faster builds", "The container restarts after a crash or reboot", "It hides the API key", "It opens ports"], ok=1, why="It recovers from the most common faults without you."),
 dict(q="Your app runs on one EC2 instance. That instance is…", a=["highly available", "a single point of failure", "a load balancer", "free forever"], ok=1, why="If it dies, the whole service stops."),
]
C['w23-2'] = [
 dict(k='idea', h='Pass information down', src=0,
  p="Some tree problems need to know about the path **above** a node, not the subtrees below it. Pass that information down as a parameter.\n\nCount Good Nodes: a node is good if no node on the path from the root to it has a bigger value. Carry the maximum seen so far down the recursion. The node is good if its value is at least that maximum; then recurse with the updated maximum.",
  code=TREE + 'def good_nodes(root):\n    def go(n, best):\n        if not n:\n            return 0\n        good = 1 if n.val >= best else 0\n        best = max(best, n.val)\n        return good + go(n.left, best) + go(n.right, best)\n    return go(root, root.val)\n\ngood_nodes(T(3, T(1, T(3)), T(4, T(1), T(5))))', out=''),
 dict(k='example', h='Subtree of Another Tree', src=1,
  p="Is `sub` an exact copy of some subtree of `root`? At each node of `root`, ask the Same Tree question; if it fails, try the left and right children.\n\nIn the worst case that compares about m nodes at each of n positions: **O(n · m)**. Fine for interviews. A faster trick serialises both trees to strings, with markers for empty children, and searches for one string inside the other.",
  code='def same(a, b):\n    if not a or not b:\n        return a is b\n    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)\ndef is_subtree(root, sub):\n    if not root:\n        return False\n    return same(root, sub) or is_subtree(root.left, sub) or is_subtree(root.right, sub)\n\nbig = T(3, T(4, T(1), T(2)), T(5))\nis_subtree(big, T(4, T(1), T(2))), is_subtree(big, T(4, T(1)))', out=''),
 dict(k='example', h='Validate a BST with bounds', src=0,
  p="Every node must be bigger than **all** ancestors it sits right of and smaller than all it sits left of, not just its parent. In the second tree below, 6 is fine as the right child of 4, but it sits in 5's left subtree, where everything must be under 5.\n\nPass an allowed range (low, high) down. Going left, the node's value becomes the new high; going right, it becomes the new low.",
  code='def valid(n, low=float("-inf"), high=float("inf")):\n    if not n:\n        return True\n    if not (low < n.val < high):\n        return False\n    return valid(n.left, low, n.val) and valid(n.right, n.val, high)\n\nvalid(T(5, T(3, T(2), T(4)), T(7))), valid(T(5, T(4, None, T(6)), T(7)))', out=''),
 dict(k='mistake', h='Down or up: decide first', src=0,
  p="Before writing a tree function, decide which way information flows:\n- **down** (parameters): path facts such as the max so far, the depth, or allowed value bounds\n- **up** (return values): subtree facts such as height, size or a sum\n\nMany wrong answers try to compute a path fact from return values, or the reverse. Validate BST, above, is the classic case: it only works with bounds passed **down**."),
]
Q['w23-2'] = [
 dict(q="In Count Good Nodes, the recursion passes down…", a=["the height", "the largest value on the path so far", "the node count", "the subtree sum"], ok=1, why="Whether a node is good depends on the path above it."),
 dict(q="Subtree of Another Tree with the simple approach is…", a=["O(n)", "O(n · m)", "O(log n)", "O(1)"], ok=1, why="A Same Tree check (up to m nodes) at each of n nodes."),
 dict(q="Height is best computed by…", a=["passing it down", "returning it up from children", "a global list", "sorting"], ok=1, why="It's a fact about the subtree below."),
]
C['w24-3'] = [
 dict(k='idea', h='Three depth-first orders', src=2,
  p="Each order says when you visit the node relative to its children:\n- **pre-order**: node, left, right. Good for copying or serialising a tree\n- **in-order**: left, node, right\n- **post-order**: left, right, node. Good when children must be finished first, such as freeing memory or computing sizes\n\nOn a **binary search tree** (left subtree smaller, right subtree bigger), in-order visits the values in sorted order.",
  code=TREE + 'def pre(n): return [n.val] + pre(n.left) + pre(n.right) if n else []\ndef ino(n): return ino(n.left) + [n.val] + ino(n.right) if n else []\ndef post(n): return post(n.left) + post(n.right) + [n.val] if n else []\nbst = T(5, T(3, T(2), T(4)), T(7, None, T(8)))\npre(bst), ino(bst), post(bst)', out=''),
 dict(k='example', h='Kth Smallest in a BST', src=1,
  p="In-order gives sorted order, so the kth value visited is the answer. Do it with an explicit stack and stop the moment you reach k, so you never visit the rest of the tree.\n\nCost is O(h + k): go down the left edge, then step k times. For a balanced tree that's O(log n + k).",
  code='def kth_smallest(root, k):\n    stack, n = [], root\n    while stack or n:\n        while n:\n            stack.append(n); n = n.left\n        n = stack.pop()\n        k -= 1\n        if k == 0:\n            return n.val\n        n = n.right\n\nkth_smallest(bst, 1), kth_smallest(bst, 4)', out=''),
 dict(k='example', h='Right Side View', src=0,
  p="What do you see standing to the right of the tree? The **last** node of every level. That's a level-order (breadth-first) question, so use a queue and take the last node of each round.\n\nA depth-first version also works: visit right before left and record the first node you reach at each new depth.",
  code='from collections import deque\ndef right_view(root):\n    out, q = [], deque([root] if root else [])\n    while q:\n        for i in range(len(q)):\n            n = q.popleft()\n            if i == 0:\n                out.append(n.val)\n            q.extend(c for c in (n.right, n.left) if c)\n    return out\n\nright_view(T(1, T(2, None, T(5)), T(3, None, T(4))))', out=''),
 dict(k='mistake', h='Picking an order at random', src=2,
  p="Choose the traversal from what the problem needs:\n- sorted order from a BST: **in-order**\n- something per level, or the nearest node: **breadth-first**\n- children's results needed first: **post-order**\n- parent's info needed by children: **pre-order**\n\nSay which one and why before coding. That sentence is often what the interviewer is listening for."),
]
Q['w24-3'] = [
 dict(q="In-order traversal of a binary search tree gives…", a=["random order", "sorted order", "level order", "reverse insertion order"], ok=1, why="Left (smaller), node, right (bigger)."),
 dict(q="pre-order of T(5, T(3), T(7)) is…", a=["3 5 7", "5 3 7", "3 7 5", "7 5 3"], ok=1, why="Node first, then left, then right."),
 dict(q="Right Side View takes from each level the…", a=["first node from the left", "last node from the left", "largest value", "leaf"], ok=1, why="The rightmost node blocks the view of the rest."),
]
C['w25-1'] = [
 dict(k='idea', h='No labels, find the groups', src=0,
  p="**Unsupervised learning** gets inputs with no answers attached, and looks for structure: groups of similar items, unusual items, or simpler ways to describe the data.\n\n**Clustering** splits data into groups whose members are close to each other. Examples: grouping users' questions into topics, finding customer segments, or spotting which source pages are near-duplicates."),
 dict(k='idea', h='k-means in two moves', src=1,
  p="Pick k starting centres, then repeat two steps until nothing changes:\n- **assign**: each point joins its nearest centre\n- **update**: each centre moves to the mean of its points\n\nEach step can only lower the total squared distance from points to their centres, so it always settles. But it can settle in a poor arrangement, so run it several times from different random starts and keep the best.",
  code='pts = np.array([[1, 1], [1.5, 2], [1, 0.5], [8, 8], [9, 9.5], [8.5, 8]])\ncent = pts[[0, 1]].astype(float)   # deliberately bad start: both in one group\nfor step in range(3):\n    lab = np.argmin(((pts[:, None] - cent) ** 2).sum(-1), axis=1)\n    cent = np.array([pts[lab == j].mean(0) for j in range(2)])\n    print(step, lab, cent.round(2).tolist())', out=''),
 dict(k='idea', h='Clustering is a soft version of the same idea', src=0,
  p="k-means makes hard choices: each point belongs to exactly one cluster. A **Gaussian mixture** model makes soft ones: each point gets a probability for each cluster, and each cluster has its own centre **and** spread.\n\nIt's trained with the **EM** algorithm, which is k-means' two moves made soft: estimate each point's membership probabilities, then refit each cluster to those weighted points, and repeat."),
 dict(k='example', h='Choosing k', src=2,
  p="Total distance always drops as k grows (with k = n every point is its own centre), so you can't just minimise it. Plot it against k and look for the **elbow**, where adding a cluster stops helping much.\n\nOften the honest answer comes from the use: if you need 3 customer tiers, k = 3. Check by reading a few items from each cluster and asking whether the groups make sense.",
  code='from sklearn.cluster import KMeans\nrng = np.random.default_rng(1)\nX = np.vstack([rng.normal(c, 0.5, (30, 2)) for c in [(0, 0), (5, 5), (0, 6)]])\nfor k in range(1, 6):\n    print(k, round(KMeans(k, n_init=10, random_state=0).fit(X).inertia_))', out=''),
 dict(k='mistake', h='Forgetting to scale', src=1,
  p="k-means measures plain distance. If one feature is income in dollars and another is age in years, income dominates and age is effectively ignored.\n\nStandardise features first, as for gradient descent. And remember that k-means assumes round, similar-sized blobs; long thin or nested shapes need other methods."),
 dict(k='real', h='Anomaly detection: what doesn’t fit', src=3,
  p="The flip side of finding groups is finding what belongs to none. Fit a model of normal data, such as a Gaussian per feature, then flag new points whose probability is tiny.\n\nIt's used where bad cases are rare and varied: card fraud, failing machines, a sudden flood of strange questions to your app. You don't need examples of every kind of problem, only a good picture of normal."),
]
Q['w25-1'] = [
 dict(q="k-means alternates between…", a=["splitting and merging", "assigning points to nearest centres and moving centres to the mean", "sorting and searching", "training and testing"], ok=1, why="Assign, update, repeat."),
 dict(q="Why run k-means several times?", a=["It's random each time and may settle in a poor arrangement", "To get more clusters", "To use the GPU", "It never converges"], ok=0, why="Keep the run with the lowest total distance."),
 dict(q="Total within-cluster distance as k increases…", a=["always decreases", "always increases", "stays the same", "is random"], ok=0, why="More centres means every point is closer to one; that's why you look for an elbow."),
 dict(q="Income ($) and age (years) unscaled in k-means means…", a=["age dominates", "income dominates distances", "both count equally", "nothing changes"], ok=1, why="Income's numbers are far bigger."),
]
C['w25-2'] = [
 dict(k='idea', h='Choose, explore, un-choose', src=2,
  p="**Backtracking** builds a solution one choice at a time. At each step it makes a choice, recurses to explore everything that follows, then **undoes** the choice and tries the next one.\n\nPicture the choices as a tree: the root is \"nothing chosen\", each level is one decision, and each leaf is a complete candidate. Backtracking is a depth-first walk of that tree."),
 dict(k='example', h='Subsets', src=0,
  p="For each number, there are two choices: leave it out or take it. That's a decision tree with 2ⁿ leaves, one per subset, so the output alone is O(n · 2ⁿ).\n\nThe code appends the current path at every node and tries each later number in turn. `path.pop()` is the un-choose step.",
  code='def subsets(nums):\n    out, path = [], []\n    def go(i):\n        out.append(path[:])\n        for j in range(i, len(nums)):\n            path.append(nums[j])\n            go(j + 1)\n            path.pop()\n    go(0)\n    return out\n\nsubsets([1, 2, 3])', out=''),
 dict(k='example', h='Permutations', src=1,
  p="Now order matters and every number is used once. At each level, pick any number not used yet. n choices, then n − 1, then n − 2: n! leaves.\n\nA `used` list tracks what's taken. Mark before recursing, unmark after.",
  code='def permute(nums):\n    out, path, used = [], [], [False] * len(nums)\n    def go():\n        if len(path) == len(nums):\n            out.append(path[:]); return\n        for i, x in enumerate(nums):\n            if not used[i]:\n                used[i] = True; path.append(x)\n                go()\n                path.pop(); used[i] = False\n    go()\n    return out\n\npermute([1, 2, 3])', out=''),
 dict(k='idea', h='Prune early, fail fast', src=2,
  p="Backtracking gets fast by **not** exploring branches that can't work. Check the constraints as soon as you make a choice, and back up immediately if one is broken.\n\nGeneral solvers add two tricks: choose next the variable with the **fewest** legal options left (a dead end shows up sooner), and after each choice, cross off options it rules out for the remaining variables. Sudoku solvers and timetable schedulers work exactly this way."),
 dict(k='mistake', h='Saving the path, not a copy', src=0,
  p="`out.append(path)` stores a reference to the one list you keep changing. When backtracking finishes, `path` is empty, so every saved entry is empty too.\n\nSave a copy, `path[:]` or `list(path)`, at the moment you record it.",
  code='out, path = [], []\nfor x in [1, 2]:\n    path.append(x)\n    out.append(path)      # bug: same list every time\nwhile path:\n    path.pop()\nout', out='', tip="If every result looks the same, or empty, you saved a reference instead of a copy."),
]
Q['w25-2'] = [
 dict(q="How many subsets does a set of 4 items have?", a=["4", "8", "16", "24"], ok=2, why="2⁴: each item is in or out."),
 dict(q="How many permutations of 4 distinct items?", a=["16", "24", "4", "12"], ok=1, why="4! = 24."),
 dict(q="Every saved subset came out empty. The bug is…", a=["wrong base case", "saving path instead of a copy", "recursing too deep", "sorting"], ok=1, why="All entries point at the same list, which ends empty."),
 dict(q="Choosing the variable with the fewest legal options first helps because…", a=["it's alphabetical", "dead ends are found sooner", "it uses less memory", "it avoids recursion"], ok=1, why="Failing early prunes huge parts of the tree."),
]

# ---------- /teach layer (round 6, content.md) ----------
ROTATE_QUIZ = True
lead('w23-1', 'Billing alert first', "Your app is about to leave your laptop and run on the internet. Step one isn't code, it's a safety net.")
check('w23-1', 'Billing alert first', "What do you set up before your first EC2 instance?", ["A custom domain", "A zero-spend budget alert", "A load balancer"], 1, "An alert catches surprise charges before they grow.")
check('w23-1', 'A server you rent by the hour', "How does your Docker container end up on EC2?", ["Install Docker there and run it", "AWS converts it for you", "It can't run there"], 0, "EC2 is just a Linux machine: install Docker and run the same image.")
check('w23-1', 'Open only what you need', "Who should be able to reach port 22 (SSH)?", ["Anyone", "Only your IP", "Nobody at all"], 1, "SSH is how you control the server, so lock it to your own address.")
check('w23-1', 'One server is one point of failure', "Your only instance runs out of disk. What happens to the app?", ["Another server takes over", "The whole app goes down", "Nothing at all"], 1, "With one server there's nothing to fall back on.")
qfix('w23-1', 0, ['A domain name', 'A zero-spend budget', 'A load balancer', 'Nothing at all'])
qfix('w23-1', 2, ['Builds run faster', 'It restarts after a crash', 'It hides the API key', 'It opens the ports'])
qfix('w23-1', 3, ['highly available', 'a single point of failure', 'a load balancer', 'free forever'])
E['w23-1'] = dict(read=3, q="Explain how you keep a small app on one EC2 instance safe and running.",
 pts=["Set a zero-spend budget alert before launching anything.", "Open only the ports you need: the app's port to everyone, SSH to your IP only.", "Run the container with a restart policy, add a /health endpoint, and know that one server is a single point of failure."])

lead('w23-2', 'Pass information down', "Last time, answers flowed up from the children. Now some flow down from the parents.")
check('w23-2', 'Pass information down', "Path 3 → 1 → 4. Is 4 a good node?", ["Yes", "No", "Only if it's a leaf"], 0, "Nothing on the path above it is bigger than 4.")
check('w23-2', 'Validate a BST with bounds', "Root 5, right child 8, and 8's left child is 4. Is it a valid BST?", ["Yes", "No", "Only if balanced"], 1, "4 sits in 5's right subtree, so it must be bigger than 5.")
check('w23-2', 'Down or up: decide first', "Which flows up from the children?", ["The max so far on the path", "A subtree's height", "The allowed value range"], 1, "Height is built from the children's answers; the others are path facts passed down.")
qfix('w23-2', 0, ['the height', 'the max on the path', 'the node count', 'the subtree sum'])
qfix('w23-2', 2, ['passing it down', 'returning it upward', 'a global list', 'sorting the nodes'])
E['w23-2'] = dict(read=0, q="Explain why checking only each node's parent isn't enough to validate a BST.",
 pts=["A node must fit every ancestor, not just its parent: bigger than the ones it's right of, smaller than the ones it's left of.", "So pass down allowed bounds (low, high) and tighten them at each step.", "A node outside its bounds means the tree isn't a valid BST."])

adopt('w24-1')
lead('w24-1', 'The first screen does the selling', "Your project is built. Now make sure someone actually understands it in 30 seconds.")
check('w24-1', 'The first screen does the selling', "Which goes first in your README?", ["Install steps", "The problem and a demo", "The licence"], 1, "A busy reader decides from the top: say what it solves and show it working.")
check('w24-1', 'Diagrams GitHub draws for you', "How do you get a diagram GitHub renders for you?", ["A mermaid code block", "Upload a Word file", "It isn't possible"], 0, "GitHub turns a mermaid code block into a drawing.")
qfix('w24-1', 0, ['Installation steps', 'The problem and a demo', 'The licence text', 'A list of every file'])
qfix('w24-1', 1, ['Upload a PDF', 'A mermaid code block', 'ASCII art only', "It isn't possible"])
adopt('w24-2')
lead('w24-2', 'Script the 2 minutes', "A two-minute video can do more for your project than a long README.")
check('w24-2', 'Script the 2 minutes', "Why script the demo first?", ["It stops you rambling", "YouTube requires it", "It makes it longer"], 0, "A script keeps two minutes tight and makes sure every key point lands.")
check('w24-2', 'Real users find real problems', "How many testers do you need to find most usability problems?", ["A handful", "At least 100", "Thousands"], 0, "Even a handful of real users surface most of the big problems.")
qfix('w24-2', 0, ['It fills up the time', 'It shows it knows its limits', "YouTube requires one", 'It hides the bugs'])

lead('w24-3', 'Three depth-first orders', "Same tree, three ways to walk it: the order decides what you can do.")
check('w24-3', 'Three depth-first orders', "In-order on a BST with 2, 5, 8 gives…", ["5, 2, 8", "2, 5, 8", "8, 5, 2"], 1, "In-order visits left, node, right, which on a BST is sorted order.")
check('w24-3', 'Right Side View', "Which node of each level do you keep?", ["The first", "The last", "The largest"], 1, "Standing on the right, you see the last node of each level.")
check('w24-3', 'Picking an order at random', "You need each node's children's results before the node itself. Which order?", ["Pre-order", "In-order", "Post-order"], 2, "Post-order handles both children first, then the node.")
E['w24-3'] = dict(read=1, q="Explain how you'd find the 3rd smallest value in a BST without visiting every node.",
 pts=["In-order traversal (left, node, right) visits a BST's values in sorted order.", "Walk in-order with an explicit stack and count the nodes you visit.", "Stop at the 3rd one; the rest of the tree is never touched."])

lead('w25-1', 'No labels, find the groups', "Imagine a pile of customer data with no labels at all. What patterns are hiding in it?")
check('w25-1', 'No labels, find the groups', "Which is an unsupervised task?", ["Group news articles by topic", "Predict house prices", "Flag spam from labelled mail"], 0, "No answers are given; the model finds the groups itself.")
check('w25-1', 'k-means in two moves', "After the update step, where does a centre sit?", ["At the mean of its points", "At its first point", "At the origin"], 0, "Update moves each centre to the average of the points assigned to it.")
check('w25-1', 'Forgetting to scale', "Income in dollars and age in years, unscaled. Which dominates the distances?", ["Age", "Income", "Neither"], 1, "Income's numbers are thousands of times bigger, so it swamps age.")
qfix('w25-1', 0, ['splitting and merging', 'assign, then move centres', 'sorting and searching', 'training and testing'])
qfix('w25-1', 1, ["Random starts can settle badly", 'To get more clusters', 'To use the GPU', 'It never converges'])
qfix('w25-1', 3, ['age dominates', 'income dominates', 'both count equally', 'nothing changes'])
E['w25-1'] = dict(read=2, q="Explain how k-means finds clusters, step by step.",
 pts=["Pick k starting centres.", "Assign each point to its nearest centre, then move each centre to the mean of its points.", "Repeat until nothing changes; run it a few times from different starts and scale features first."])

lead('w25-2', 'Choose, explore, un-choose', "Think of trying every outfit: pick a shirt, try trousers with it, put the shirt back, pick another.")
check('w25-2', 'Subsets', "How many subsets does [1, 2, 3] have?", ["6", "8", "3"], 1, "Two choices per number: 2³ = 8, including the empty set.")
check('w25-2', 'Permutations', "How many permutations does [1, 2, 3, 4] have?", ["16", "24", "12"], 1, "4! = 4 × 3 × 2 × 1 = 24.")
check('w25-2', 'Saving the path, not a copy', "Which line saves a result correctly?", ["out.append(path)", "out.append(path[:])", "out = path"], 1, "path[:] saves a copy; path itself keeps changing and ends up empty.")
try_after('w25-2', 'Subsets', h='Finish the subsets function', src=0,
  p="The choose and explore steps are there. One line is missing: the un-choose. What goes in the blank?",
  code='def subsets(nums):\n    out, path = [], []\n    def go(i):\n        if i == len(nums):\n            out.append(path[:]); return\n        go(i + 1)              # leave nums[i] out\n        path.append(nums[i])   # take it\n        go(i + 1)\n        ____\n    go(0)\n    return out',
  check=ck("What goes in the blank?", ["path.pop()", "path.clear()", "out.pop()"], 0, "Undo the choice you just made, so the caller sees path as it was."))
qfix('w25-2', 2, ['a wrong base case', 'saving path, not a copy', 'recursing too deep', 'sorting the input'])
qfix('w25-2', 3, ["it's alphabetical", 'dead ends show up sooner', 'it uses less memory', 'it avoids recursion'])
E['w25-2'] = dict(read=2, q="Explain the choose, explore, un-choose pattern using Subsets.",
 pts=["At each number you choose: leave it out, or add it to the path.", "Recurse to explore every choice that follows.", "Then undo the choice (pop it) so the next branch starts clean, and save copies of the path at the leaves."])

adopt('w26-1', 'w26-2')
lead('w26-1', 'Submit everything first', "Assessments are piling up before exams.")
qfix('w26-1', 0, ['on hold till submitted', 'more important than uni', 'only for the weekends', 'cancelled for good'])
lead('w26-2', 'Keep the habit alive', "Busy week, small goal.")
adopt('w27-1')
lead('w27-1', 'Revise by testing yourself', "Exams are close, so this is about studying smart.")
check('w27-1', 'Revise by testing yourself', "Which revision session works best?", ["Re-read your notes", "Do a past paper, then check", "Highlight the textbook"], 1, "Testing yourself is retrieval practice, and past papers show you the real format.")
check('w27-1', 'A timetable by exam date', "Which unit gets the earliest revision slots?", ["Your strongest unit", "The earliest, weakest exam", "Whichever is most fun"], 1, "Work back from the dates: soonest and weakest come first.")
qfix('w27-1', 0, ['re-reading your notes', 'doing past papers', 'highlighting key lines', 'making colourful notes'])
