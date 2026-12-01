# March 2027: linked lists, neural networks, embeddings, vector DB, RAG, applying ML.
C = {}; Q = {}
NODE = 'class Node:\n    def __init__(self, val, next=None):\n        self.val, self.next = val, next\ndef build(vals):\n    head = None\n    for v in reversed(vals):\n        head = Node(v, head)\n    return head\ndef show(head):\n    out = []\n    while head:\n        out.append(head.val)\n        head = head.next\n    return out\n'
C['w14-2'] = [
 dict(k='idea', h='Nodes that point onward', src=0,
  p="A **linked list** is a chain of nodes. Each node holds a value and a pointer to the next node; the last one points to `None`. The list itself is just a pointer to the first node, the **head**.\n\nThere's no index. To reach item k you follow k pointers, so access and search are O(n). In exchange, adding or removing at a node you already hold is O(1): change one or two pointers and nothing shifts.",
  code=NODE + '\nhead = build([1, 2, 3])\nshow(head)\nhead = Node(0, head)   # insert at the front: O(1)\nshow(head)', out=''),
 dict(k='idea', h='Array or linked list', src=0,
  p="- **Read item k**: array O(1), linked list O(k)\n- **Insert at the front**: array O(n) (everything shifts), linked list O(1)\n- **Insert after a node you hold**: array O(n), linked list O(1)\n- **Memory**: an array is one block, which the CPU cache loves; a list scatters nodes and adds a pointer to each\n\nIn Python you'll rarely build one for real work. You learn them because pointer thinking is the base of trees and graphs, and interviewers test it."),
 dict(k='example', h='Reverse with three pointers', src=1,
  p="Walk the list once, turning each `next` pointer around. Keep three names:\n- `prev`: the reversed part so far (starts as `None`)\n- `cur`: the node you're flipping\n- `nxt`: saved **before** you overwrite `cur.next`, or the rest of the list is lost\n\nAt the end, `prev` is the new head. O(n) time, O(1) space.",
  code='def reverse(head):\n    prev, cur = None, head\n    while cur:\n        nxt = cur.next\n        cur.next = prev\n        prev, cur = cur, nxt\n    return prev\n\nshow(reverse(build([1, 2, 3, 4])))', out=''),
 dict(k='example', h='Merge with a dummy head', src=2,
  p="To merge two sorted lists, repeatedly attach the smaller of the two front nodes to a growing tail.\n\nThe awkward part is the very first node: the result has no head yet. A **dummy** (sentinel) node solves it. Start the tail at a throwaway node, attach everything after it, and return `dummy.next`. No special case for an empty result.",
  code='def merge(a, b):\n    dummy = tail = Node(0)\n    while a and b:\n        if a.val <= b.val:\n            tail.next, a = a, a.next\n        else:\n            tail.next, b = b, b.next\n        tail = tail.next\n    tail.next = a or b\n    return dummy.next\n\nshow(merge(build([1, 2, 4]), build([1, 3, 4])))', out=''),
 dict(k='mistake', h='Losing the rest of the list', src=1,
  p="The most common linked-list bug is overwriting a pointer before saving where it led. Write `cur.next = prev` first and the rest of the list is gone, with no error message.\n\nBefore each pointer change, ask: \"what am I about to lose?\" Save it in a variable first. And always test the empty list (`None`) and the one-node list.",
  tip="Draw three boxes and arrows on paper and update the drawing line by line as you trace the code."),
]
Q['w14-2'] = [
 dict(q="Reaching the 1,000th item of a linked list takes…", a=["O(1)", "O(log n)", "O(n): follow 1,000 pointers", "It's impossible"], ok=2, why="There's no index; you walk from the head."),
 dict(q="In reverse(), why save `nxt = cur.next` first?", a=["For speed", "Because the next line overwrites cur.next, losing the rest of the list", "Python requires it", "To count nodes"], ok=1, why="Once cur.next points backwards, nothing else points to the remaining nodes."),
 dict(q="What does a dummy head node buy you in merge?", a=["Faster comparisons", "No special case for the first node", "Less memory", "Sorting"], ok=1, why="The tail always has a node to attach to; return dummy.next."),
]
C['w15-1'] = [
 dict(k='idea', h='A neuron is logistic regression', src=0,
  p="One **neuron** takes inputs x, computes z = w · x + b, then applies an **activation** g. With the sigmoid as g, a single neuron is exactly last month's logistic regression.\n\nA **layer** is many neurons reading the same inputs, each with its own weights. Stack each neuron's weights as a row of a matrix W, and the whole layer becomes one line: **a = g(W @ x + b)**."),
 dict(k='idea', h='Hidden layers learn their own features', src=2,
  p="Feed one layer's outputs into the next, and you have a **network**. The middle layers are called **hidden**: nobody tells them what to compute.\n\nTraining shapes them into useful features on their own. For house prices, one hidden neuron might end up tracking \"size\", another \"location quality\". A network with one big enough hidden layer can approximate almost any continuous function, which is why this simple recipe goes so far."),
 dict(k='example', h='Forward propagation in NumPy', src=0,
  p="A 2-layer network: 2 inputs, a hidden layer of 3 neurons, 1 output.\n- `W1` has shape (3, 2): 3 neurons, 2 weights each\n- `W2` has shape (1, 3): 1 neuron reading the 3 hidden values\n\nFeed the input through each layer in turn; the last output is the prediction. This is all a trained network does when you use it.",
  code='def sigmoid(z):\n    return 1 / (1 + np.exp(-z))\nW1 = np.array([[1.0, -1.0], [0.5, 0.5], [-1.0, 2.0]]); b1 = np.array([0.0, -0.5, 0.1])\nW2 = np.array([[1.5, -2.0, 1.0]]); b2 = np.array([0.2])\nx = np.array([1.0, 2.0])\na1 = sigmoid(W1 @ x + b1)\na2 = sigmoid(W2 @ a1 + b2)\na1.round(3), a2.round(3)', out=''),
 dict(k='mistake', h='Leaving out the activation', src=1,
  p="Without a non-linear activation, two layers are W2 @ (W1 @ x) = (W2 @ W1) @ x: one matrix. A hundred layers would still collapse into a single linear model, so depth would add nothing.\n\nThe code below checks it: two linear layers give exactly the same output as one combined matrix. The activation between layers is what lets networks bend.",
  code='lin2 = W2 @ (W1 @ x)\none = (W2 @ W1) @ x\nlin2, one, np.allclose(lin2, one)', out=''),
 dict(k='real', h='Batches are matrices too', src=3,
  p="In practice you push many examples through at once. Put them as rows of a matrix X with shape (batch, features) and each layer becomes `X @ W.T + b`, with b broadcast across rows.\n\nThat's why GPUs matter: a forward pass over a batch is a few big matrix multiplications. An LLM answering you is this same forward pass, repeated once for every token it writes.",
  tip="When shapes go wrong, print `.shape` after every layer. The bug is almost always a missing transpose."),
]
Q['w15-1'] = [
 dict(q="A single neuron with a sigmoid activation is the same as…", a=["linear regression", "logistic regression", "k-means", "a decision tree"], ok=1, why="z = w · x + b, then the sigmoid."),
 dict(q="W1 has shape (3, 2). What does that layer take in and put out?", a=["3 inputs, 2 outputs", "2 inputs, 3 outputs", "6 inputs, 1 output", "2 inputs, 2 outputs"], ok=1, why="3 neurons (rows), each with 2 weights (one per input)."),
 dict(q="Two layers with no activation between them are equivalent to…", a=["a deeper network", "one linear layer", "a decision tree", "nothing"], ok=1, why="W2 @ W1 is just another matrix."),
]
C['w15-2'] = [
 dict(k='idea', h='Embeddings put meaning on a map', src=0,
  p="An **embedding model** turns a piece of text into a vector, often 384 to 1,536 numbers. It's trained so that texts with similar meaning land close together, even when they share no words. \"How many hours can I work?\" lands near a page titled \"Work conditions for student visas\".\n\nKeyword search would miss that match. Embeddings find it because they compare meaning, not spelling."),
 dict(k='idea', h='Cosine similarity measures direction', src=2,
  p="**Cosine similarity** is the cosine of the angle between two vectors: 1 means the same direction, 0 means unrelated. The formula is the dot product divided by both lengths.\n\nA useful shortcut: **normalise** every vector to length 1 once, when you store it. After that, cosine similarity is just a dot product, and scoring a question against every page is one matrix multiplication.",
  code='def normalise(M):\n    return M / np.linalg.norm(M, axis=-1, keepdims=True)\na = np.array([3.0, 4.0]); b = np.array([6.0, 8.0]); c = np.array([-4.0, 3.0])\nround(float(normalise(a) @ normalise(b)), 3), round(float(normalise(a) @ normalise(c)), 3)', out=''),
 dict(k='example', h='Search five pages by hand', src=2,
  p="Pretend these 3-number vectors came from an embedding model (real ones are much longer, but the maths is identical). Stack the pages as rows, normalise, multiply by the normalised question, and sort.\n\n`argsort` sorts ascending, so reverse it with `[::-1]` to get the best match first. This is the **retrieval** step of RAG.",
  code='pages = ["visa work hours", "renting a flat", "Centrelink payments", "student visa rules", "bond refunds"]\nP = normalise(np.array([[0.9, 0.1, 0.0], [0.0, 0.9, 0.3], [0.1, 0.0, 0.9], [0.6, 0.3, 0.4], [0.0, 0.8, 0.5]]))\nq = normalise(np.array([0.85, 0.15, 0.05]))   # "how many hours can I work?"\nscores = P @ q\nfor i in np.argsort(scores)[::-1][:3]:\n    print(pages[i], round(float(scores[i]), 3))', out=''),
 dict(k='mistake', h='Mixing embedding models', src=1,
  p="Vectors from different models live on different maps. A question embedded with one model can't be compared with pages embedded by another, even if both have 384 numbers. The scores will look like numbers and mean nothing.\n\nStore the model name next to your vectors. If you switch models, re-embed **everything**."),
 dict(k='real', h='Measure retrieval, not vibes', src=0,
  p="Before tuning anything, build a small test set: questions paired with the page that should answer them. Then measure:\n- **hit rate at k**: how often the right page is in the top k results\n- **precision**: of what you returned, how much was relevant\n- **recall**: of what was relevant, how much you returned\n\nIf retrieval misses the right page, the best LLM in the world can't answer from it. Your 5 test questions are the start of this set.",
  tip="Keep the test questions in a file in the repo, so every change can be checked against them."),
]
Q['w15-2'] = [
 dict(q="Cosine similarity of 1 means the two vectors…", a=["are unrelated", "point in the same direction", "are opposite", "have length 1"], ok=1, why="cos(0°) = 1."),
 dict(q="After normalising every vector to length 1, cosine similarity becomes…", a=["a sum", "a dot product", "a sort", "impossible"], ok=1, why="The lengths in the denominator are both 1."),
 dict(q="You switched embedding models but kept the old page vectors. The result is…", a=["fine", "meaningless scores", "faster search", "an error message"], ok=1, why="Different models put text on different maps."),
 dict(q="5 test questions; the right page is in the top 3 for 4 of them. Hit rate at 3 is…", a=["0.6", "0.8", "3", "1.0"], ok=1, why="4 out of 5."),
]
C['w15-3'] = [
 dict(k='idea', h='Name the pattern before coding', src=2,
  p="Most interview problems are a known pattern in disguise. Say which one out loud before writing code:\n- sorted, or partly sorted, and \"find\": **binary search**\n- a contiguous range with a rule: **sliding window**\n- pairs that add up, in sorted data: **two pointers**\n- \"have I seen this?\": **hash map**\n\nIf nothing fits, start from brute force and look for the bottleneck."),
 dict(k='example', h='Search in Rotated Sorted Array', src=0,
  p="At any mid, at least one half is in order. If `nums[lo] <= nums[mid]`, the left half is sorted; otherwise the right half is.\n\nCheck whether the target falls inside the sorted half's range. If it does, search there; if not, it must be in the other half. Still O(log n).",
  code='def search(nums, t):\n    lo, hi = 0, len(nums) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if nums[mid] == t: return mid\n        if nums[lo] <= nums[mid]:\n            if nums[lo] <= t < nums[mid]: hi = mid - 1\n            else: lo = mid + 1\n        else:\n            if nums[mid] < t <= nums[hi]: lo = mid + 1\n            else: hi = mid - 1\n    return -1\n\nsearch([4, 5, 6, 7, 0, 1, 2], 0), search([4, 5, 6, 7, 0, 1, 2], 3)', out=''),
 dict(k='example', h='Time Based Key-Value Store', src=1,
  p="`set(key, value, t)` stores a value at time t; `get(key, t)` returns the latest value set at or before t. Timestamps arrive in increasing order, so each key's list is already **sorted**.\n\nThat makes `get` a binary search for the last timestamp ≤ t. Python's `bisect_right` returns the insertion point after any equal items, so the answer sits one place to its left.",
  code='from bisect import bisect_right\nfrom collections import defaultdict\nclass TimeMap:\n    def __init__(self):\n        self.times, self.vals = defaultdict(list), defaultdict(list)\n    def set(self, k, v, t):\n        self.times[k].append(t); self.vals[k].append(v)\n    def get(self, k, t):\n        i = bisect_right(self.times[k], t)\n        return self.vals[k][i - 1] if i else ""\n\ntm = TimeMap()\nfor t, v in [(1, "bar"), (4, "bar2")]:\n    tm.set("foo", v, t)\n[tm.get("foo", t) for t in [1, 3, 5, 0]]', out=''),
 dict(k='mistake', h='Reviewing by rereading', src=2,
  p="Reading an old solution feels like progress, but it only builds recognition, not recall. The test is whether you can **produce** it cold.\n\nA review session should be: close the notes, solve it again, time it. If you needed help, schedule it again in 2 to 7 days. Measure progress by problems you can redo alone after a gap, not by problems you've seen."),
]
Q['w15-3'] = [
 dict(q="\"Longest substring with at most k distinct letters\" is most likely…", a=["binary search", "sliding window", "a stack", "a heap"], ok=1, why="A contiguous range with a rule."),
 dict(q="In a rotated array, nums[lo] <= nums[mid] tells you…", a=["the right half is sorted", "the left half is sorted", "the target is at mid", "the array isn't rotated"], ok=1, why="No drop between lo and mid."),
 dict(q="bisect_right([1, 4], 3) returns 1. TimeMap.get(\"foo\", 3) returns…", a=["\"bar\"", "\"bar2\"", "\"\"", "an error"], ok=0, why="Index 1 − 1 = 0, the value set at time 1."),
]
C['w16-1'] = [
 dict(k='idea', h='Pick the output activation by the task', src=0,
  p="The last layer's activation decides what the network can output:\n- **yes/no**: sigmoid, one probability\n- **one of many classes**: softmax, probabilities that add to 1\n- **any real number** (a price, a temperature): no activation, called linear\n- **zero or more** (a count): ReLU\n\nThe loss follows the same choice: log loss for sigmoid, cross-entropy for softmax, squared error for linear."),
 dict(k='idea', h='ReLU for the hidden layers', src=1,
  p="**ReLU** is max(0, z). It's cheap, and for positive inputs its slope is always 1.\n\nThat slope is the point. Training passes gradients backwards through every layer, multiplying slopes as it goes. The sigmoid's slope is at most 0.25, so ten sigmoid layers can shrink a gradient to almost nothing: the **vanishing gradient** problem. ReLU passes gradients through intact, which is why it's the default for hidden layers.",
  code='z = np.array([-2.0, 0.0, 3.0])\nnp.maximum(0, z)\nsig = 1 / (1 + np.exp(-z))\n(sig * (1 - sig)).round(3)   # sigmoid slopes, never above 0.25\n0.25 ** 10', out=''),
 dict(k='idea', h='Backpropagation shares the blame', src=0,
  p="Gradient descent needs the slope of the cost for **every** weight. **Backpropagation** computes them all in one backward sweep.\n\nIt starts at the output error and passes it back one layer at a time. Each layer takes its share of the blame in proportion to the weights that carried its signal forward, using the chain rule. One forward pass plus one backward pass gives every gradient, at about twice the cost of a forward pass."),
 dict(k='example', h='Softmax turns scores into probabilities', src=1,
  p="Softmax exponentiates each score and divides by the total, so outputs are positive and add to 1.\n\nSubtract the largest score first. It doesn't change the answer, but without it `exp(1000)` overflows to infinity and the result becomes `nan`. Libraries do this for you; when you write it by hand, you must.",
  code='def softmax(z):\n    e = np.exp(z - z.max())\n    return e / e.sum()\nsoftmax(np.array([2.0, 1.0, 0.1])).round(3)\nsoftmax(np.array([1000.0, 999.0])).round(3)', out=''),
 dict(k='idea', h='Adam adapts each step size', src=2,
  p="Plain gradient descent uses one learning rate for every weight. **Adam** keeps two running averages per weight:\n- the average gradient (**momentum**), so steps keep heading the same way instead of zig-zagging\n- the average squared gradient, so weights with big, noisy gradients take smaller steps\n\nThe result usually trains much faster with little tuning. Its default learning rate, 0.001, is a sensible place to start."),
 dict(k='mistake', h='Softmax on top of softmax', src=1,
  p="Many libraries' loss functions expect raw scores (**logits**) and apply softmax themselves, for numerical stability. If your model also ends in softmax, it's applied twice. Training still runs, but slowly and badly, with no error message.\n\nRead the loss function's docs: \"expects logits\" means leave the final activation off and set `from_logits=True` or use the matching loss.",
  tip="Use softmax only when you need probabilities to display or threshold, after training."),
]
Q['w16-1'] = [
 dict(q="Choosing one of 10 digit classes. The output activation is…", a=["sigmoid", "softmax", "ReLU", "linear"], ok=1, why="One of many classes, probabilities that add to 1."),
 dict(q="Why do deep networks prefer ReLU over sigmoid in hidden layers?", a=["It's more accurate", "Its slope of 1 stops gradients vanishing through many layers", "It outputs probabilities", "It needs no weights"], ok=1, why="Sigmoid slopes ≤ 0.25 multiply towards zero."),
 dict(q="Why subtract the max score inside softmax?", a=["To change the answer", "To avoid overflow in exp", "To make it faster", "To sort the scores"], ok=1, why="The result is identical, but exp never sees huge numbers."),
 dict(q="Adam's momentum term mainly helps by…", a=["keeping steps heading in a consistent direction", "adding more layers", "removing the bias", "normalising inputs"], ok=0, why="Averaging gradients smooths out zig-zags."),
]
C['w16-2'] = [
 dict(k='idea', h='Chunk by meaning', src=2,
  p="Whole pages are too long to embed well and usually mix several topics, so one vector blurs them all. Split each page into **chunks** that each cover one idea. Headings are natural cut points.\n\nKeep **metadata** with every chunk: the page URL, the heading, and the date you fetched it. The URL is what lets an answer cite its source; the heading gives a chunk context it loses when cut out of its page."),
 dict(k='example', h='Split a page at its headings', src=1,
  p="Beautiful Soup walks the page in order. Start a new chunk at each heading and add following paragraphs to it. Prefix each chunk's text with its page title and heading, so a chunk like \"You must apply within 28 days\" still says what it's about.",
  code='from bs4 import BeautifulSoup\n\ndef chunk_page(html, url):\n    soup = BeautifulSoup(html, "html.parser")\n    title = soup.title.get_text(strip=True) if soup.title else url\n    chunks, head, parts = [], title, []\n    for el in soup.find_all(["h2", "h3", "p", "li"]):\n        if el.name in ("h2", "h3"):\n            if parts:\n                chunks.append({"text": f"{title} > {head}\\n" + " ".join(parts), "url": url, "heading": head})\n            head, parts = el.get_text(strip=True), []\n        else:\n            parts.append(el.get_text(" ", strip=True))\n    if parts:\n        chunks.append({"text": f"{title} > {head}\\n" + " ".join(parts), "url": url, "heading": head})\n    return chunks'),
 dict(k='example', h='Store and query in Chroma', src=0,
  p="A **persistent** client saves to disk, so you don't re-embed every run. Each chunk needs a stable, unique id; building it from the URL and position means re-running the script updates chunks instead of duplicating them.\n\n`query` embeds the question and returns the nearest chunks with their metadata and distances.",
  code='import chromadb\nclient = chromadb.PersistentClient(path="./db")\ncol = client.get_or_create_collection("pages")\n\ncol.upsert(\n    ids=[f"{c[\'url\']}#{i}" for i, c in enumerate(chunks)],\n    documents=[c["text"] for c in chunks],\n    metadatas=[{"url": c["url"], "heading": c["heading"]} for c in chunks],\n)\nres = col.query(query_texts=["How many hours can I work?"], n_results=4)\nres["metadatas"][0], res["distances"][0]'),
 dict(k='idea', h='The index is derived data', src=0,
  p="The official pages are the **source of truth**. Your vector store is **derived data**: a copy reshaped for fast search, which you can always rebuild from the sources.\n\nThink of it that way and some decisions get easy. Keep the raw pages you fetched, and make the build script repeatable. Then when you change the chunking or the embedding model, you delete the index and rebuild it, without fear."),
 dict(k='mistake', h='Chunks that are too small or too big', src=2,
  p="Tiny chunks, like single sentences, lose context: \"This doesn't apply to you\" means nothing alone. Huge chunks dilute the match and waste the model's context window on text that isn't relevant.\n\nStart with one section per chunk, roughly 100 to 400 words, and check by eye: read the top result for each test question. If it's the right section, the size is fine."),
]
Q['w16-2'] = [
 dict(q="Why keep the URL as metadata on every chunk?", a=["For speed", "So the answer can cite its exact source", "Chroma requires it", "To sort chunks"], ok=1, why="Citations are the point of Project 1."),
 dict(q="Why build chunk ids from URL and position?", a=["They look nicer", "Re-running updates chunks instead of duplicating them", "Chroma needs numbers", "They're shorter"], ok=1, why="Stable ids make upsert replace the old version."),
 dict(q="You switch embedding models. Because the vector store is derived data, you…", a=["edit the vectors by hand", "delete it and rebuild from the saved source pages", "keep the old vectors", "lose the sources"], ok=1, why="The sources are the truth; the index can always be rebuilt."),
]
C['w16-3'] = [
 dict(k='idea', h='Fast and slow pointers', src=0,
  p="Start two pointers at the head. Each round, **slow** moves one step and **fast** moves two.\n- No cycle: fast falls off the end (`None`) first.\n- A cycle: once both are inside it, fast gains one step per round, so it must land on slow.\n\nIt uses O(1) extra space, where a set of visited nodes would use O(n). It's called the **runner technique**, and it also finds the middle of a list: when fast reaches the end, slow is halfway.",
  code=NODE + 'def has_cycle(head):\n    slow = fast = head\n    while fast and fast.next:\n        slow, fast = slow.next, fast.next.next\n        if slow is fast:\n            return True\n    return False\n\nh = build([3, 2, 0, -4])\nhas_cycle(h)\nh.next.next.next.next = h.next   # tail points back to node 2\nhas_cycle(h)', out=''),
 dict(k='example', h='Remove Nth Node From End', src=1,
  p="You can't count from the end of a singly linked list, but you can use a **gap**. Move a lead pointer n steps ahead, then move lead and trail together until lead hits the last node. Trail now sits just **before** the node to delete; skip over it.\n\nStart both at a dummy node so removing the head itself isn't a special case. One pass, O(1) space.",
  code='def remove_nth(head, n):\n    dummy = lead = trail = Node(0, head)\n    for _ in range(n):\n        lead = lead.next\n    while lead.next:\n        lead, trail = lead.next, trail.next\n    trail.next = trail.next.next\n    return dummy.next\n\nshow(remove_nth(build([1, 2, 3, 4, 5]), 2))\nshow(remove_nth(build([1]), 1))', out=''),
 dict(k='mistake', h='Checking fast but not fast.next', src=0,
  p="`fast.next.next` crashes if `fast.next` is `None`. The loop condition must check both: `while fast and fast.next`.\n\nTest the cases that break it: an empty list, one node, two nodes, and a cycle that loops back to the head. Most wrong answers on these problems are crashes on short lists, not wrong logic."),
 dict(k='real', h='The same idea outside lists', src=2,
  p="Fast and slow pointers work on anything where each item leads to exactly one next item: a function applied again and again, or an array where each value is an index.\n\nThe same reasoning detects loops elsewhere: a crawler following redirects that cycle back, or a chain of document references that points to itself. When the chain is too long to store every step, two pointers find the loop in constant memory."),
]
Q['w16-3'] = [
 dict(q="Fast and slow pointers detect a cycle using how much extra space?", a=["O(n)", "O(1)", "O(log n)", "O(n²)"], ok=1, why="Just two pointers."),
 dict(q="When fast reaches the end of a list with no cycle, slow is…", a=["at the head", "in the middle", "at the end", "lost"], ok=1, why="Slow has moved half as far."),
 dict(q="To remove the 2nd node from the end of [1,2,3,4,5], trail must stop at…", a=["3", "4", "5", "2"], ok=0, why="Trail sits just before 4, the node to remove."),
]
C['w17-1'] = [
 dict(k='idea', h='Three splits, three jobs', src=2,
  p="- **Training set** (about 60%): fit the weights\n- **Validation set** (about 20%): compare choices like features, degree and λ\n- **Test set** (about 20%): one honest score, at the very end\n\nEvery time you choose something by looking at a set's score, that set stops being an unbiased judge. That's why the test set is used once. With little data, use k-fold cross-validation instead of a single validation set.",
  code='from sklearn.model_selection import train_test_split\nX_tr, X_tmp, y_tr, y_tmp = train_test_split(X, y, test_size=0.4, random_state=0)\nX_val, X_te, y_val, y_te = train_test_split(X_tmp, y_tmp, test_size=0.5, random_state=0)'),
 dict(k='idea', h='Bias or variance', src=1,
  p="Compare training error with validation error, and both with a baseline such as human-level performance:\n- **High bias**: training error is already far above the baseline. The model is too simple to fit even what it's seen. Try more features, a bigger model, or less regularisation.\n- **High variance**: training error is low, but validation error is much higher. The model memorised. Try more data, fewer features, or more regularisation.\n\nBoth can happen at once."),
 dict(k='example', h='Read the four numbers', src=1,
  p="Speech recognition, where humans get 10.6% wrong:\n- Model A: train 10.8%, validation 14.8%. Train is near human, but validation is 4 points worse: **high variance**\n- Model B: train 15.0%, validation 15.5%. Already 4.4 points worse than human on data it trained on: **high bias**\n\nWithout the human baseline, B's 15% training error might look like variance trouble. The baseline tells you what \"good\" means for this task.",
  code='human = 10.6\nfor name, tr, va in [("A", 10.8, 14.8), ("B", 15.0, 15.5)]:\n    print(name, "bias gap", round(tr - human, 1), "| variance gap", round(va - tr, 1))', out=''),
 dict(k='idea', h='Learning curves tell you if data will help', src=0,
  p="Train on 10%, 20%, ..., 100% of the training set and plot both errors against size.\n- High bias: both curves flatten out early, close together and high. **More data won't help**; change the model.\n- High variance: a wide gap that keeps closing as data grows. **More data will help.**\n\nCollecting data is expensive, so a learning curve can save you weeks of gathering examples that won't move the score."),
 dict(k='mistake', h='Guessing instead of looking', src=1,
  p="When a model is wrong, the tempting move is to change something big: a new model, more layers. Do **error analysis** first. Take 50 to 100 validation examples it got wrong, read them, and tag each with a reason.\n\nIf 40% are one kind of mistake and 3% are another, you know which to fix first. Ten minutes of reading often beats a week of tuning.",
  tip="Keep the tagged mistakes in a spreadsheet; the counts become your to-do list."),
]
Q['w17-1'] = [
 dict(q="Training error 1%, validation error 12%. This model has…", a=["high bias", "high variance", "both", "neither"], ok=1, why="It fits seen data far better than unseen data."),
 dict(q="Human error 2%, training 9%, validation 10%. The first thing to try is…", a=["more data", "a bigger model or more features", "more regularisation", "a smaller test set"], ok=1, why="High bias: it can't even fit the training data well."),
 dict(q="On a learning curve, both errors are high and flat with a small gap. More data will…", a=["help a lot", "barely help", "make it worse", "remove bias"], ok=1, why="That's high bias; the model can't use more data."),
 dict(q="Why use the test set only once?", a=["It's small", "Choosing by its score makes it part of training", "It's slow", "Rules"], ok=1, why="Repeated looks make the test score optimistic."),
]
C['w17-2'] = [
 dict(k='idea', h='RAG in four steps', src=1,
  p="**Retrieval-augmented generation**:\n- embed the question\n- retrieve the top chunks from the vector store\n- put those chunks in the prompt, each labelled with its URL\n- the model answers from them and cites them\n\nThe model's job changes from \"remember the answer\" to \"read these sources and summarise\". Models are far more reliable at the second, and you can check them, because every claim points at a source."),
 dict(k='example', h='The prompt is the contract', src=0,
  p="Number each source and include its URL. Then state the rules plainly: use only these sources, cite the number for every claim, and if they don't cover the question, say so. Put the sources first and the question last.",
  code='def build_prompt(question, chunks):\n    sources = "\\n\\n".join(\n        f"[{i + 1}] {c[\'url\']}\\n{c[\'text\']}" for i, c in enumerate(chunks))\n    return (\n        "Answer using ONLY the sources below. Cite sources like [1] after each claim. "\n        "If the sources do not answer the question, reply exactly: I don\'t know based on the official sources.\\n\\n"\n        f"<sources>\\n{sources}\\n</sources>\\n\\nQuestion: {question}")'),
 dict(k='mistake', h='Trusting retrieval blindly', src=1,
  p="If the top chunks are wrong, the model will either say \"I don't know\" (good) or stretch weak sources into a confident answer (bad).\n\nLog which chunks were retrieved for every question, and look at them when an answer is wrong. Most RAG failures are retrieval failures: the right section was never in the prompt. Fix those first, before touching the prompt wording."),
 dict(k='real', h='Refusing is a feature', src=0,
  p="For visas and work rights, a wrong answer can cost someone their visa. \"I don't know, here are the official pages to check\" is a **good** answer when the sources don't cover the question.\n\nTrack two numbers on your test set: how often answers are correct and cited, and how often the system refuses when it should. Those two numbers are what the project section of your resume will quote.",
  tip="Add test questions the sources can't answer, and check the system refuses them."),
]
Q['w17-2'] = [
 dict(q="In RAG, the model's main job becomes…", a=["remembering facts", "reading the given sources and answering from them", "searching the web", "training"], ok=1, why="Retrieval supplies the facts; the model summarises and cites."),
 dict(q="An answer is wrong. What should you check first?", a=["The temperature", "Which chunks were retrieved", "The font", "The model's size"], ok=1, why="Most RAG failures are retrieval failures."),
 dict(q="The sources don't cover the question. The best response is…", a=["a best guess", "\"I don't know\" with links to check", "an error page", "the closest chunk verbatim"], ok=1, why="Refusing safely is the design goal."),
]
C['w17-3'] = [
 dict(k='example', h='Copy List with Random Pointer', src=1,
  p="Each node has `next` and `random`, and `random` can point anywhere. You can't set a copy's `random` until that target's copy exists.\n\nTwo passes with a dict from old node to new node:\n- pass 1: create a copy of every node, `old_to_new[node] = Node(node.val)`\n- pass 2: wire each copy's `next` and `random` by looking up the originals' targets\n\nO(n) time, O(n) space.",
  code='class RNode:\n    def __init__(self, val):\n        self.val, self.next, self.random = val, None, None\ndef copy_random(head):\n    old_to_new = {None: None}\n    n = head\n    while n:\n        old_to_new[n] = RNode(n.val); n = n.next\n    n = head\n    while n:\n        old_to_new[n].next = old_to_new[n.next]\n        old_to_new[n].random = old_to_new[n.random]\n        n = n.next\n    return old_to_new[head]\n\na, b = RNode(7), RNode(13); a.next = b; b.random = a\nc = copy_random(a)\nc is a, c.next.val, c.next.random is c', out=''),
 dict(k='idea', h='An array can be a linked list', src=0,
  p="Find the Duplicate Number: n + 1 numbers, each from 1 to n, one repeated. Read each value as a pointer: from index i, go to index `nums[i]`.\n\nTwo indexes hold the same value, so two arrows point at the same place. That makes a **cycle**, and the duplicate is where the cycle starts. Fast and slow pointers find it with O(1) extra space and without changing the array."),
 dict(k='example', h='Finding where the cycle starts', src=0,
  p="Phase 1: run slow and fast until they meet inside the cycle. Phase 2: move one pointer back to the start, then step both one at a time. They meet exactly at the cycle's entrance.\n\nWhy: the distance from the start to the entrance equals the distance from the meeting point onward to the entrance, measured around the loop. Trust the trace, then work through the proof on paper once.",
  code='def find_dup(nums):\n    slow = fast = nums[0]\n    while True:\n        slow, fast = nums[slow], nums[nums[fast]]\n        if slow == fast:\n            break\n    slow = nums[0]\n    while slow != fast:\n        slow, fast = nums[slow], nums[fast]\n    return slow\n\nfind_dup([1, 3, 4, 2, 2]), find_dup([3, 1, 3, 4, 2])', out=''),
 dict(k='mistake', h='Using an id as a dict key by accident', src=1,
  p="The copy works because nodes are dict keys **by identity**: two different nodes with the same value are still different keys. If you key the dict on `node.val` instead, nodes with equal values overwrite each other and pointers get wired to the wrong copy.\n\nAlways key on the node object itself. Test with repeated values, such as [7, 7, 7], to catch it.",
  tip="After copying, check that no copied node `is` an original; a shared node means you linked back into the old list."),
]
Q['w17-3'] = [
 dict(q="Why does Copy List with Random Pointer need two passes (or a map)?", a=["For speed", "A random target's copy may not exist yet in one pass", "To sort the list", "To count nodes"], ok=1, why="Create all copies first, then wire them."),
 dict(q="In Find the Duplicate Number, the duplicate is…", a=["the meeting point of slow and fast", "where the cycle starts", "the last index", "the largest value"], ok=1, why="Two arrows into one index make the cycle's entrance."),
 dict(q="Keying the old-to-new dict on node.val breaks when…", a=["the list is empty", "two nodes share a value", "the list is long", "random is None"], ok=1, why="Equal values overwrite each other's entry."),
]

# ---------- /teach layer (round 6, content.md) ----------
ROTATE_QUIZ = True
C['w14-1'] = [
 dict(h='One calendar for everything', src=0,
  p="Semester deadlines sneak up when they live in six different unit outlines. So put them all in **one calendar**: every assessment, its weight and due date, with a reminder a week before. Mark the heavy ones (30% or more): they decide your average.",
  check=ck("Which assessment deserves the earliest start?", ["A 5% weekly quiz", "A 40% assignment", "A 10% reflection"], 1, "The heavy ones decide your average, so they get time first.")),
 dict(h='Start big tasks early', src=1,
  p="Splitting an assignment over several sessions beats one late-night push, for the same reason spaced practice beats cramming: you come back to it fresh and catch what you missed."),
]
lead('w14-2', 'Nodes that point onward', "Think of a treasure hunt: each clue tells you where the next one is.")
check('w14-2', 'Nodes that point onward', "A list is 4 → 9 → 2 → None. How many nodes?", ["3", "4", "5"], 0, "Three values, three nodes. None just marks the end.")
check('w14-2', 'Array or linked list', "You add to the front a million times. Which is faster?", ["Python list", "Linked list", "Same speed"], 1, "Inserting at the front of an array shifts everything: O(n) each time. A linked list just points a new node at the old head: O(1).")
check('w14-2', 'Reverse with three pointers', "Reversing 1 → 2 → 3. After the first step, what does node 1 point to?", ["Node 2", "None", "Node 3"], 1, "1 becomes the new tail, so its next turns to prev, which starts as None.")
check('w14-2', 'Losing the rest of the list', "You write `cur.next = prev` before saving `cur.next`. What happens?", ["Python raises an error", "The rest is lost silently", "Nothing changes"], 1, "The only pointer to the rest of the list is overwritten, with no error.")
qfix('w14-2', 0, ['O(1), straight there', 'O(log n), by halving', 'O(n), 1,000 pointers', "It's impossible to do"])
qfix('w14-2', 1, ['It makes it faster', 'The next line overwrites it', 'Python requires it', 'To count the nodes'])
qfix('w14-2', 2, ['Faster comparisons', 'No first-node case', 'Less memory used', 'It sorts the list'])
E['w14-2'] = dict(read=1, q="Explain how you reverse a linked list in one pass without losing nodes.",
 pts=["Keep three names: prev (reversed part), cur (node being flipped), nxt (the rest).", "Save nxt = cur.next first, then point cur.next at prev.", "Move prev and cur one step on; when cur is None, prev is the new head."])

lead('w15-1', 'A neuron is logistic regression', "Good news: you already know the building block of a neural network.")
check('w15-1', 'A neuron is logistic regression', "w = [1, 2], x = [3, 1], b = −5, sigmoid activation. What's z before the activation?", ["0", "5", "−5"], 0, "1×3 + 2×1 − 5 = 0, so the neuron outputs σ(0) = 0.5.")
check('w15-1', 'Forward propagation in NumPy', "A hidden layer has 8 neurons and the input has 5 features. What shape is W1?", ["(5, 8)", "(8, 5)", "(8, 8)"], 1, "One row per neuron, one weight per input: (8, 5).")
check('w15-1', 'Leaving out the activation', "Ten layers with no activation are as powerful as…", ["ten layers", "one linear layer", "a decision tree"], 1, "The matrices multiply into one matrix, so the whole stack is a single linear model.")
E['w15-1'] = dict(read=2, q="Explain why a neural network needs a non-linear activation between layers.",
 pts=["Each layer without an activation is just a matrix multiply.", "Several matrix multiplies in a row collapse into one matrix, so depth adds nothing.", "A non-linear activation like ReLU or sigmoid stops that collapse, so layers can learn curved patterns."])

lead('w15-2', 'Embeddings put meaning on a map', "Search for \"rent increase\" and you want the page that says \"raising the rent\", even with no matching words.")
check('w15-2', 'Embeddings put meaning on a map', "Which two texts should land closest together?", ["\"bond refund\" and \"getting my deposit back\"", "\"bond refund\" and \"James Bond\"", "\"refund\" and \"refuel\""], 0, "Embeddings place texts by meaning, not by shared letters.")
check('w15-2', 'Cosine similarity measures direction', "What's the cosine similarity of [1, 0] and [0, 1]?", ["1", "0", "−1"], 1, "They're at 90°, so they point in unrelated directions.")
check('w15-2', 'Mixing embedding models', "You switch embedding models. What must you redo?", ["Only new pages", "Embed every page again", "Nothing at all"], 1, "Vectors from different models aren't comparable, so the whole index has to be rebuilt.")
qfix('w15-2', 0, ['are not related', 'point the same way', 'are exact opposites', 'both have length 1'])
qfix('w15-2', 1, ['a plain sum', 'a dot product', 'a sorted list', 'impossible to get'])
E['w15-2'] = dict(read=0, q="Explain how embedding search finds the right page for a question.",
 pts=["An embedding model turns the question and every page into vectors, with similar meanings close together.", "Cosine similarity scores how closely the question's vector points the same way as each page's.", "The pages with the highest scores are the best matches; check them with a small test set of questions."])

lead('w15-3', 'Name the pattern before coding', "This week is review: a mix of patterns you've already met.")
check('w15-3', 'Name the pattern before coding', "\"For each day, how many days until a warmer one?\" Which pattern?", ["Binary search", "Monotonic stack", "Two pointers"], 1, "Days waiting for a bigger value later: that's the monotonic stack.")
check('w15-3', 'Search in Rotated Sorted Array', "nums = [5, 6, 7, 1, 2], lo = 0, mid = 2. Which half is sorted?", ["Left half", "Right half", "Neither"], 0, "nums[lo] = 5 ≤ nums[mid] = 7, so the left half is in order.")
check('w15-3', 'Reviewing by rereading', "Which review session builds real recall?", ["Reread three solutions", "Solve one cold, then check", "Watch a video walkthrough"], 1, "Producing the answer from memory is the test, and the practice.")
E['w15-3'] = dict(read=2, q="Explain why reviewing by rereading old solutions doesn't work well.",
 pts=["Rereading builds recognition: the solution looks familiar.", "Interviews need recall: producing the solution from a blank page.", "So review by solving cold, then checking, and redo the ones you miss later."])

lead('w16-1', 'Pick the output activation by the task', "Last week you built the network; this week you make it learn.")
check('w16-1', 'Pick the output activation by the task', "A model sorts photos into cat, dog or bird. Which output activation?", ["Sigmoid", "Softmax", "None"], 1, "One of many classes: softmax gives probabilities that add up to 1.")
check('w16-1', 'ReLU for the hidden layers', "What's ReLU(−3)?", ["−3", "0", "3"], 1, "ReLU is max(0, z), so negatives become 0.")
check('w16-1', 'Softmax turns scores into probabilities', "Softmax of two equal scores, [2, 2], is…", ["[0.5, 0.5]", "[1, 1]", "[2, 2]"], 0, "Equal scores get equal shares, and they must add to 1.")
check('w16-1', 'Softmax on top of softmax', "Your loss function applies softmax itself. What should the model's last layer output?", ["Probabilities", "Raw logits", "One-hot labels"], 1, "Give it raw scores, or softmax runs twice and squashes everything.")
qfix('w16-1', 1, ["It's more accurate", 'Slope 1 stops vanishing', 'It outputs probabilities', 'It needs no weights'])
qfix('w16-1', 3, ['keeping a steady direction', 'adding more layers to it', 'removing the bias terms', 'normalising all inputs'])
E['w16-1'] = dict(read=1, q="Explain what backpropagation does, in your own words.",
 pts=["Training needs the slope of the cost for every weight.", "Backprop starts at the output error and passes it backwards, layer by layer, using the chain rule.", "One backward sweep gives every weight its share of the blame, and gradient descent uses those slopes."])

lead('w16-2', 'Chunk by meaning', "Now your search needs somewhere to live: a vector database.")
check('w16-2', 'Chunk by meaning', "A page covers renting rules and bond refunds. How should it be stored?", ["One vector for the page", "One chunk per topic", "One chunk per word"], 1, "One vector would blur both topics; a chunk per idea keeps each match sharp.")
check('w16-2', 'Store and query in Chroma', "You re-run the indexer. Why use ids built from URL and position?", ["Re-runs update, not duplicate", "Chroma needs numbers", "They sort the chunks"], 0, "The same chunk gets the same id, so it's replaced instead of added twice.")
check('w16-2', 'The index is derived data', "Your vector store gets corrupted. What do you do?", ["Fix vectors by hand", "Rebuild it from the pages", "Give up on the project"], 1, "It's derived data: you can always regenerate it from the saved sources.")
qfix('w16-2', 0, ['It makes it faster', 'The answer can cite it', 'Chroma requires it', 'It sorts the chunks'])
qfix('w16-2', 1, ['They look nicer', 'Re-runs update, not copy', 'Chroma needs numbers', "They're much shorter"])
qfix('w16-2', 2, ['edit the vectors by hand', 'rebuild from saved pages', 'keep the old vectors', 'lose the source pages'])
E['w16-2'] = dict(read=0, q="Explain why the vector store counts as derived data, and why that matters.",
 pts=["The official pages are the source of truth; the vector store is a reshaped copy for fast search.", "Anything wrong with it, or a new embedding model, means you rebuild it from the saved sources.", "So keep the sources, and make the indexer safe to re-run with stable ids."])

lead('w16-3', 'Fast and slow pointers', "Two runners on a track: if it loops, the fast one laps the slow one.")
check('w16-3', 'Fast and slow pointers', "A list has no cycle. What happens to the fast pointer?", ["It meets slow", "It reaches None", "It loops forever"], 1, "With no loop, fast simply runs off the end.")
check('w16-3', 'Remove Nth Node From End', "Remove the 2nd from the end of 1 → 2 → 3 → 4 → 5. What's left?", ["1 → 2 → 3 → 5", "1 → 2 → 4 → 5", "2 → 3 → 4 → 5"], 0, "The 2nd from the end is 4, so 3 points straight to 5.")
check('w16-3', 'Checking fast but not fast.next', "Which list crashes `while fast:` with `fast = fast.next.next`?", ["An empty list", "A 1-node list", "A 2-node cycle"], 1, "With one node, fast.next is None, so fast.next.next fails.")
E['w16-3'] = dict(read=2, q="Explain why fast and slow pointers must meet if there's a cycle.",
 pts=["Once both pointers are inside the cycle, fast gains one step on slow every round.", "The gap shrinks by one each round, so it must hit zero.", "If there's no cycle, fast reaches None first instead."])

lead('w17-1', 'Three splits, three jobs', "A model can look great on paper and fail on real data. These tools tell you why.")
check('w17-1', 'Three splits, three jobs', "You compare five values of λ. Which set picks the winner?", ["Training", "Validation", "Test"], 1, "The validation set is for choices; the test set gives one honest score at the end.")
check('w17-1', 'Bias or variance', "Human error 1%, training 8%, validation 9%. What's the problem?", ["High bias", "High variance", "No problem"], 0, "Training error is already far above human level: the model is too simple.")
check('w17-1', 'Learning curves tell you if data will help', "Both curves flatten early, close together and high. Will more data help?", ["Yes, a lot", "No, not much", "Only test data"], 1, "That's high bias: the model can't use more data. Make it more powerful instead.")
qfix('w17-1', 0, ['high bias', 'high variance', 'both of them', 'neither one'])
qfix('w17-1', 1, ['more training data', 'a bigger model', 'more regularisation', 'a smaller test set'])
qfix('w17-1', 3, ["It's too small", 'Picking by it leaks', "It's too slow", 'The rules say so'])
E['w17-1'] = dict(read=1, q="Explain how you tell high bias from high variance using the error numbers.",
 pts=["Compare training error with a baseline, like human-level error: far above it means high bias.", "Compare validation error with training error: a big gap means high variance.", "High bias wants a bigger model or more features; high variance wants more data or regularisation."])

lead('w17-2', 'RAG in four steps', "This is where your project starts answering questions with sources.")
check('w17-2', 'RAG in four steps', "In RAG, what goes into the prompt besides the question?", ["The whole website", "The top retrieved chunks", "The model's weights"], 1, "Only the best few chunks, each with its URL, so the model can answer and cite.")
check('w17-2', 'The prompt is the contract', "The sources don't cover the question. What should the prompt tell the model to do?", ["Guess politely", "Say it doesn't know", "Search the web"], 1, "An honest \"I don't know\" with links beats a confident made-up answer.")
check('w17-2', 'Trusting retrieval blindly', "An answer is wrong. What's the first thing to look at?", ["The temperature", "The retrieved chunks", "The model name"], 1, "If retrieval brought the wrong chunks, no prompt can fix the answer.")
qfix('w17-2', 0, ['remembering the facts', 'answering from the sources', 'searching the open web', 'training on the pages'])
qfix('w17-2', 1, ['The temperature', 'The retrieved chunks', 'The font size', "The model's size"])
qfix('w17-2', 2, ['a best guess', '"I don\'t know" plus links', 'an error page', 'the nearest chunk, word for word'])
E['w17-2'] = dict(read=0, q="Explain how RAG keeps a model's answers tied to real sources.",
 pts=["Embed the question and retrieve the top chunks from the vector store.", "Put those chunks in the prompt, numbered with their URLs, with rules to use only them and cite every claim.", "If they don't cover the question, the model says so and points to the official pages."])

lead('w17-3', 'Copy List with Random Pointer', "Two of the trickiest linked-list problems, both solved by ideas you already have.")
check('w17-3', 'Copy List with Random Pointer', "In pass one, what goes into the dict?", ["Old node → its copy", "Value → index", "Copy → random"], 0, "Pass one makes every copy and maps each old node to it; pass two wires next and random.")
check('w17-3', 'An array can be a linked list', "nums = [1, 3, 4, 2, 2]. From index 0, where do you go next?", ["Index 1", "Index 3", "Index 2"], 0, "Read the value as a pointer: nums[0] = 1, so go to index 1.")
check('w17-3', 'Finding where the cycle starts', "In phase 2, how fast do the two pointers move?", ["One step each", "Two steps each", "One and two steps"], 0, "Both move one step at a time, and they meet at the cycle's entrance.")
qfix('w17-3', 0, ['It makes it faster', 'A copy may not exist yet', 'It sorts the list', 'It counts the nodes'])
qfix('w17-3', 2, ['the list is empty', 'two nodes share a value', 'the list is very long', 'random is set to None'])
E['w17-3'] = dict(read=2, q="Explain how Find the Duplicate Number turns into a linked-list cycle.",
 pts=["Treat each value as a pointer: from index i, go to index nums[i].", "Two indexes hold the same value, so two arrows point at one index: that makes a cycle.", "Fast and slow pointers find the cycle, and phase 2 finds its entrance, which is the duplicate."])

C['w18-1'] = [
 dict(h='Uni first this week', src=0,
  p="This week is about uni, not the roadmap. Your marks feed your 70% target and placement selection, so list what's due in the next two weeks and spend your study evenings on it. Finish early? Then do the DSA lesson."),
]
C['w18-2'] = [
 dict(h='Your hardest two, again', src=1,
  p="Pick the two problems that cost you the most so far. Solve them from a blank editor with no notes. Coming back after weeks is what makes a pattern stick: that's **spaced practice** doing its job.",
  check=ck("Which problems belong in this redo?", ["The two you found hardest", "Two brand-new ones", "Your two fastest solves"], 0, "Weak spots, revisited after a gap, are what spaced practice is for.")),
]
qfix('w18-2', 0, ['New ones are too hard', 'Spaced repeats stick', 'LeetCode requires it', "It's much quicker"])
