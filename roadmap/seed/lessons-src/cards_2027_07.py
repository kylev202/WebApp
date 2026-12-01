# July 2027: graphs, tool calling, agents, heaps, Project 2 testing and logging.
C = {}; Q = {}
C['w32-2'] = [
 dict(k='idea', h='Nodes, edges and two ways to store them', src=0,
  p="A **graph** is a set of nodes joined by edges. Edges can be one-way (**directed**) or two-way, and can carry weights.\n\nTwo ways to store one:\n- **adjacency list**: for each node, a list of neighbours. Space O(V + E). The usual choice\n- **adjacency matrix**: a V × V grid of 0s and 1s. O(1) to test one edge, but O(V²) space\n\nMost real graphs are sparse (few edges per node), so lists win.",
  code='edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)]\nfrom collections import defaultdict\nadj = defaultdict(list)\nfor a, b in edges:\n    adj[a].append(b); adj[b].append(a)\ndict(adj)', out=''),
 dict(k='idea', h='BFS goes wide, DFS goes deep', src=1,
  p="**Breadth-first search** uses a queue and visits nodes in rings: everything 1 edge away, then 2, then 3. So the first time BFS reaches a node is along a **shortest path** (fewest edges).\n\n**Depth-first search** uses a stack (or recursion) and follows one path as far as it can before backing up. It's the natural fit for exploring everything reachable, finding cycles and ordering tasks.\n\nBoth mark nodes as visited and touch each node and edge once: O(V + E).",
  code='from collections import deque\ndef bfs_dist(adj, start):\n    dist, q = {start: 0}, deque([start])\n    while q:\n        u = q.popleft()\n        for v in adj[u]:\n            if v not in dist:\n                dist[v] = dist[u] + 1\n                q.append(v)\n    return dist\n\nbfs_dist(adj, 0)', out=''),
 dict(k='example', h='Number of Islands: a grid is a graph', src=2,
  p="Each land cell is a node, joined to the land cells above, below, left and right. An island is a **connected component**.\n\nScan every cell. When you find unvisited land, count an island and flood out from it, marking every connected land cell as visited so it isn't counted again. Every cell is visited a constant number of times: O(rows × cols).",
  code='def islands(grid):\n    g = [row[:] for row in grid]\n    R, C, count = len(g), len(g[0]), 0\n    def sink(r, c):\n        if 0 <= r < R and 0 <= c < C and g[r][c] == "1":\n            g[r][c] = "0"\n            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):\n                sink(r + dr, c + dc)\n    for r in range(R):\n        for c in range(C):\n            if g[r][c] == "1":\n                count += 1\n                sink(r, c)\n    return count\n\nislands([list("11000"), list("11000"), list("00100"), list("00011")])', out=''),
 dict(k='example', h='Rotting Oranges needs BFS', src=3,
  p="Every rotten orange spreads to its neighbours each minute, all at once. That's BFS starting from **all** rotten oranges together (a multi-source BFS). Each round of the queue is one minute.\n\nDFS would follow one chain of oranges deep and get the timing wrong, because the minute an orange rots is its shortest distance to any rotten one.",
  code='def rot(grid):\n    R, C = len(grid), len(grid[0])\n    q = deque((r, c) for r in range(R) for c in range(C) if grid[r][c] == 2)\n    fresh = sum(row.count(1) for row in grid)\n    minutes = 0\n    while q and fresh:\n        for _ in range(len(q)):\n            r, c = q.popleft()\n            for nr, nc in ((r+1, c), (r-1, c), (r, c+1), (r, c-1)):\n                if 0 <= nr < R and 0 <= nc < C and grid[nr][nc] == 1:\n                    grid[nr][nc] = 2; fresh -= 1; q.append((nr, nc))\n        minutes += 1\n    return minutes if fresh == 0 else -1\n\nrot([[2, 1, 1], [1, 1, 0], [0, 1, 1]])', out=''),
 dict(k='mistake', h='Marking visited too late', src=1,
  p="Mark a node visited when you **add** it to the queue, not when you take it out. Otherwise the same node can be queued many times by different neighbours: answers stay right but the work can blow up.\n\nFor grids, also check the bounds before reading a cell, and decide whether diagonals count. Most \"wrong answer\" results on grid problems are one of these two.",
  tip="Shortest path in an unweighted graph or grid? BFS. Explore everything or detect cycles? DFS."),
]
Q['w32-2'] = [
 dict(q="Which finds the fewest-edges path in an unweighted graph?", a=["DFS", "BFS", "Binary search", "Sorting"], ok=1, why="BFS reaches nodes in order of distance."),
 dict(q="BFS and DFS over a graph with V nodes and E edges cost…", a=["O(V²) always", "O(V + E)", "O(E log V)", "O(V · E)"], ok=1, why="Each node and edge is handled once."),
 dict(q="Why does Rotting Oranges need BFS?", a=["It's shorter to write", "Rot spreads one ring per minute from all sources at once", "DFS can't use grids", "It needs a heap"], ok=1, why="The minute each orange rots is its shortest distance."),
 dict(q="For a sparse graph, the better representation is…", a=["adjacency matrix", "adjacency list", "a sorted array", "a heap"], ok=1, why="O(V + E) space instead of O(V²)."),
]
C['w33-1'] = [
 dict(k='idea', h="The model doesn't run your tools", src=0,
  p="With **tool use**, you describe functions to the model: a name, what it does, and a JSON schema for its inputs. The model can then reply with a request to call one, with arguments.\n\nIt never runs anything itself. **Your code** runs the function and sends the result back. That keeps you in control: you decide what's allowed, what to check, and what happens when something fails."),
 dict(k='idea', h='The cycle in four steps', src=0,
  p="- **1. Send** the user's message plus the tool definitions\n- **2. The model replies** with `stop_reason: \"tool_use\"` and a `tool_use` block: the tool name, an id, and the input\n- **3. Your code runs it** and builds a `tool_result` block with the same id\n- **4. Send** the whole conversation back, including the model's tool request and your result\n\nThe model then either answers in text (`stop_reason: \"end_turn\"`) or asks for another tool."),
 dict(k='example', h='A tool definition and its round trip', src=0,
  p="The description matters as much as the code: it's how the model decides when to call the tool and what to pass. Say what the tool does, when to use it, and what each field means.\n\nThe JSON schema is a contract. With `strict` on, the arguments are guaranteed to match it, so your code can trust their shape.",
  code='tools = [{\n    "name": "get_section",\n    "description": "Fetch the text of one section of an Australian Act. Use it when the user asks what a specific section says.",\n    "input_schema": {\n        "type": "object",\n        "properties": {\n            "act": {"type": "string", "description": "Act title, e.g. Fair Work Act 2009"},\n            "section": {"type": "string", "description": "Section number, e.g. 65"}},\n        "required": ["act", "section"], "additionalProperties": False},\n    "strict": True}]\n\n# reply.content includes: {"type": "tool_use", "id": "toolu_01...", "name": "get_section",\n#                          "input": {"act": "Fair Work Act 2009", "section": "65"}}\n# you send back:          {"type": "tool_result", "tool_use_id": "toolu_01...", "content": "<section text>"}'),
 dict(k='idea', h='An agent senses, decides and acts', src=1,
  p="The classic definition of an **agent**: something that perceives its environment and acts on it to reach a goal. With an LLM:\n- **percepts** are the messages and tool results it receives\n- **actions** are the tool calls it makes\n- the **goal** is in your prompt\n\nThe environment shapes the design. If the agent can't see everything (partially observable) or actions can fail, it must check results and adapt instead of following a fixed plan."),
 dict(k='mistake', h='Dropping the tool request from the history', src=0,
  p="Your follow-up request must include the model's own message containing the `tool_use` block, then your `tool_result`. Send only the result and the API rejects it, because a result with no matching request makes no sense.\n\nAppend the whole assistant message as you received it, not just its text."),
]
Q['w33-1'] = [
 dict(q="Who executes a tool the model asks for?", a=["The model", "Your code", "The API provider", "The browser"], ok=1, why="The model only requests; you run it and send back the result."),
 dict(q="When the model wants a tool, stop_reason is…", a=["end_turn", "tool_use", "max_tokens", "refusal"], ok=1, why="That's the signal to run the tool."),
 dict(q="How does your result get matched to the request?", a=["By the tool name", "By the tool_use id", "By order only", "It doesn't"], ok=1, why="tool_result.tool_use_id must equal the request's id."),
]
C['w33-2'] = [
 dict(k='idea', h='An agent is a loop', src=0,
  p="Strip away the frameworks and an agent is a few lines:\n- send the messages and tools\n- if the reply asks for tools, run each one, append the reply and the results, and go round again\n- if it's a final answer, stop\n\nAdd a **step limit**. Without one, a confused model can call tools forever, and every round costs tokens."),
 dict(k='example', h='The loop, with no framework', src=0,
  p="`TOOLS` maps names to real Python functions. `run_tool` is the only place your code runs anything, so it's where you check permissions and catch errors.\n\nThe loop appends the model's whole message, then one user message holding **all** the tool results, before calling again.",
  code='import anthropic, json\nclient = anthropic.Anthropic()\nTOOLS = {"calculator": calculator, "fetch_page": fetch_page}\n\ndef run_tool(block):\n    try:\n        return {"type": "tool_result", "tool_use_id": block.id, "content": str(TOOLS[block.name](**block.input))}\n    except Exception as e:\n        return {"type": "tool_result", "tool_use_id": block.id, "content": f"Error: {e}", "is_error": True}\n\ndef agent(question, max_steps=5):\n    messages = [{"role": "user", "content": question}]\n    for _ in range(max_steps):\n        reply = client.messages.create(model="claude-opus-5-5", max_tokens=4000,\n                                       tools=tool_defs, messages=messages)\n        messages.append({"role": "assistant", "content": reply.content})\n        if reply.stop_reason != "tool_use":\n            return "".join(b.text for b in reply.content if b.type == "text")\n        messages.append({"role": "user", "content": [run_tool(b) for b in reply.content if b.type == "tool_use"]})\n    return "Stopped after the step limit."'),
 dict(k='idea', h='Errors are results too', src=1,
  p="When a tool fails, don't crash the loop and don't hide it. Send the error back as the tool result with `is_error: true`. The model reads it and can retry with different arguments, try another tool, or tell the user it couldn't finish.\n\nTest this on purpose with a tool that always fails. A good agent reports the failure honestly instead of inventing what the tool would have said."),
 dict(k='idea', h='Simple reflex, goals, or utility', src=1,
  p="Agents come in rising levels of sophistication:\n- **reflex**: if this, then that. A fixed rule per input\n- **model-based**: keeps track of what it can't currently see\n- **goal-based**: considers what its actions will lead to\n- **utility-based**: weighs which outcome is **better**, not just whether a goal is reached\n\nMost useful LLM apps should be the simplest of these that works. A fixed pipeline you control beats a free-roaming agent when the steps are known in advance."),
 dict(k='mistake', h='Giving the agent too much power', src=0,
  p="Every tool is something the model can do on its own, possibly because of text it read in a fetched page. Limit tools to what the task needs, make dangerous ones (sending, deleting, paying) require a human to confirm, and treat tool outputs as **untrusted input**.\n\nLog every step: the tool, the arguments and the result. When an agent does something odd, the log is the only way to see why.",
  tip="Start with a workflow of fixed steps; add a loop only where the model really must choose the next step."),
]
Q['w33-2'] = [
 dict(q="Why does the agent loop need max_steps?", a=["Python requires it", "To stop a confused model calling tools forever", "To save memory", "For streaming"], ok=1, why="Each round costs tokens and time."),
 dict(q="A tool raises an exception. The loop should…", a=["crash", "send the error back as a tool_result with is_error", "skip it silently", "retry forever"], ok=1, why="The model can adapt or report the failure."),
 dict(q="All tool results from one reply should be sent…", a=["in separate messages", "together in one user message", "only the first", "in the system prompt"], ok=1, why="One user message answering all the tool_use blocks."),
 dict(q="The steps of a task are fixed and known in advance. The better design is…", a=["a free agent loop", "a fixed workflow you control", "more tools", "a bigger model"], ok=1, why="Simpler, cheaper and more predictable."),
]
C['w33-3'] = [
 dict(k='idea', h='Prerequisites are a directed graph', src=0,
  p="Course Schedule: course b must be taken before course a. Draw an edge b → a. You can finish everything only if there's an order where every edge points forward, which exists exactly when the graph has **no cycle**.\n\nA graph like that is a **DAG** (directed acyclic graph), and such an order is a **topological sort**. Build systems, spreadsheet recalculation and task schedulers all compute one."),
 dict(k='example', h="Kahn's algorithm: start from what's free", src=0,
  p="Count each node's incoming edges (its **in-degree**). Every node with in-degree 0 can be done now, so queue them. Take one, record it, and remove its outgoing edges: any node whose in-degree drops to 0 joins the queue.\n\nIf you process every node, the recorded list is a valid order. If some are never freed, they're stuck in a cycle.",
  code='from collections import deque, defaultdict\ndef order(n, prereqs):\n    adj, indeg = defaultdict(list), [0] * n\n    for a, b in prereqs:      # b before a\n        adj[b].append(a); indeg[a] += 1\n    q = deque(i for i in range(n) if indeg[i] == 0)\n    out = []\n    while q:\n        u = q.popleft(); out.append(u)\n        for v in adj[u]:\n            indeg[v] -= 1\n            if indeg[v] == 0:\n                q.append(v)\n    return out if len(out) == n else None\n\norder(4, [(1, 0), (2, 0), (3, 1), (3, 2)]), order(2, [(0, 1), (1, 0)])', out=''),
 dict(k='idea', h='DFS finds cycles with three colours', src=1,
  p="DFS can also detect a cycle. Give each node a state:\n- **white**: not visited\n- **grey**: on the current path, still being explored\n- **black**: finished\n\nReaching a **grey** node means you've looped back onto your own path: a cycle. Reaching a black one is fine. As a bonus, listing nodes as they turn black, then reversing the list, gives a topological order."),
 dict(k='mistake', h='Using a plain visited set for directed cycles', src=1,
  p="With one visited set, DFS can't tell \"on my current path\" from \"finished earlier by another branch\". In A → B, A → C, C → B, reaching B a second time looks like a cycle, but it isn't.\n\nThat's why directed graphs need the grey state. In undirected graphs the check is different again: a visited neighbour that isn't the node you came from means a cycle.",
  tip="Draw the graph for the failing example; the false cycle is easy to see on paper."),
]
Q['w33-3'] = [
 dict(q="All courses can be finished exactly when the prerequisite graph…", a=["is connected", "has no cycle", "has no edges", "is a tree"], ok=1, why="A cycle means each course waits on another."),
 dict(q="In Kahn's algorithm, which nodes go in the queue first?", a=["The ones with most edges", "The ones with in-degree 0", "Random ones", "Leaves"], ok=1, why="They have no unmet prerequisites."),
 dict(q="During DFS you reach a grey node. That means…", a=["it's finished", "you've found a cycle", "it's unvisited", "the graph is a tree"], ok=1, why="Grey nodes are on the current path."),
]
C['w34-3'] = [
 dict(k='idea', h='A heap always knows its smallest', src=0,
  p="A **min-heap** is a binary tree where every parent is ≤ its children, so the smallest value is always at the root. It's stored in a plain list: the children of index i are at 2i + 1 and 2i + 2.\n\n- peek at the smallest: O(1)\n- push or pop: O(log n), because a value only moves along one path from top to bottom\n\nIt's not sorted, just ordered enough to know the minimum. That's a **priority queue**.",
  code='import heapq\nh = []\nfor x in [5, 1, 8, 3, 2]:\n    heapq.heappush(h, x)\nh\nheapq.heappop(h), heapq.heappop(h), h', out=''),
 dict(k='idea', h='Building a heap is O(n)', src=0,
  p="Pushing n items one by one costs O(n log n). `heapq.heapify` does better: it fixes the tree from the bottom up, and most nodes are near the bottom where there's little room to move.\n\nAdding up all that short movement gives **O(n)** in total. Use `heapify` when you already have all the items."),
 dict(k='example', h='Top k with a size-k heap', src=1,
  p="K Closest Points to Origin: keep a heap of at most k points. Python only has min-heaps, so to keep the k **closest** you push negative distances: the root is then the farthest of your current k, ready to be thrown out.\n\nEach of n points costs O(log k): **O(n log k)** total, better than sorting everything when k is small.",
  code='def k_closest(points, k):\n    h = []\n    for x, y in points:\n        heapq.heappush(h, (-(x * x + y * y), x, y))\n        if len(h) > k:\n            heapq.heappop(h)\n    return sorted([x, y] for _, x, y in h)\n\nk_closest([[3, 3], [5, -1], [-2, 4], [1, 1]], 2)', out=''),
 dict(k='mistake', h='Expecting the heap list to be sorted', src=0,
  p="Printing a heap shows something like `[1, 2, 8, 5, 3]`, which isn't sorted. Only `h[0]` is guaranteed to be the minimum. To get items in order, pop them one at a time.\n\nAnd for a max-heap, negate the values (or the priority in a tuple) going in and coming out.",
  tip="Push tuples (priority, tiebreak, item) so equal priorities never compare the items themselves."),
]
Q['w34-3'] = [
 dict(q="In a min-heap stored as a list, which element is guaranteed smallest?", a=["The last", "h[0]", "The middle", "None"], ok=1, why="The root is index 0."),
 dict(q="heapq.heapify on n items costs…", a=["O(n log n)", "O(n)", "O(log n)", "O(n²)"], ok=1, why="Bottom-up fixing, where most nodes barely move."),
 dict(q="To keep the k closest points with Python's min-heap, push…", a=["distances", "negative distances", "sorted lists", "only x"], ok=1, why="Then the root is the farthest kept point, ready to evict."),
]
C['w35-1'] = [
 dict(k='idea', h='Top-5 accuracy', src=1,
  p="For search, the question is whether the right section shows up near the top. **Top-5 accuracy**: the share of test questions whose correct section is among the first 5 results.\n\nWrite the 50 questions as a small business owner would phrase them (\"do I have to pay casuals for public holidays?\"), with the section number you found by reading the Act yourself. Never let the system under test write its own answers."),
 dict(k='example', h='Score retrieval in a few lines', src=1,
  p="For each question, run the search, take the top 5 section numbers, and check whether the expected one is there. The rank where it appears is useful too: **mean reciprocal rank** gives 1 for first place, ½ for second, ⅓ for third, and 0 if missing.",
  code='results = {\n    "q1": (["65", "66", "67", "60", "62"], "65"),\n    "q2": (["117", "119", "121", "122", "123"], "119"),\n    "q3": (["90", "91", "88", "87", "86"], "114"),\n    "q4": (["44", "45", "61", "62", "63"], "62")}\nhits = [exp in top for top, exp in results.values()]\nrr = [1 / (top.index(exp) + 1) if exp in top else 0 for top, exp in results.values()]\nf"top-5 accuracy {sum(hits)}/{len(hits)}, MRR {np.mean(rr):.2f}"', out=''),
 dict(k='idea', h='Log every query', src=0,
  p="Use Python's `logging`, not `print`. Each log line should carry the time, a request id, the user's organisation, the query, the sections returned and how long it took. Write it as one JSON object per line, so you can search and count later.\n\nWhen a user says \"it gave me the wrong section yesterday\", the log turns a vague complaint into a reproducible bug.",
  code='import logging, json, time\nlog = logging.getLogger("search")\nlogging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")\n\ndef logged_search(org_id, query):\n    t0 = time.perf_counter()\n    hits = search(query)\n    log.info(json.dumps({"org": org_id, "query": query, "sections": [h["section"] for h in hits[:5]],\n                         "ms": round((time.perf_counter() - t0) * 1000)}))\n    return hits'),
 dict(k='mistake', h='Fixing a bug without a test first', src=1,
  p="When a test question fails, first add it, or a variation, to the test set so it fails visibly. Then fix the code and rerun **everything**.\n\nThat order proves the fix works and catches the common case where fixing one question quietly breaks two others. Over time the test set becomes a record of every bug you've ever fixed.",
  tip="Never log secrets or passwords, and think twice before logging personal details from questions."),
]
Q['w35-1'] = [
 dict(q="Top-5 accuracy measures…", a=["how fast search is", "how often the right section is in the first 5 results", "how many results there are", "the model's size"], ok=1, why="It's a hit rate at k = 5."),
 dict(q="In the example, top-5 accuracy is…", a=["4/4", "3/4", "2/4", "1/4"], ok=1, why="q3's expected section 114 isn't in its top 5."),
 dict(q="A user reports a wrong answer. The first step is…", a=["edit the prompt", "add the case to the test set so it fails visibly", "retrain", "delete logs"], ok=1, why="Then fix, and rerun everything."),
]
C['w35-3'] = [
 dict(k='example', h='Task Scheduler: most frequent first', src=0,
  p="Tasks of the same type need n idle slots between them. The most frequent task sets the shape: if it appears f times, there are f − 1 gaps of size n after its copies, plus the final row.\n\nSlots = (f − 1) × (n + 1) + (number of tasks that also appear f times). If other tasks overflow that frame, no idle time is needed, so the answer is the larger of that formula and the total number of tasks.",
  code='from collections import Counter\ndef least_interval(tasks, n):\n    c = Counter(tasks)\n    f = max(c.values())\n    ties = sum(1 for v in c.values() if v == f)\n    return max(len(tasks), (f - 1) * (n + 1) + ties)\n\nleast_interval(list("AAABBB"), 2), least_interval(list("AAABBB"), 0), least_interval(list("AAAAAABCDEFG"), 2)', out=''),
 dict(k='example', h='Kth Largest with a size-k heap', src=1,
  p="Keep a min-heap of the k largest values seen so far. Each new value is pushed; if the heap grows past k, pop the smallest. At the end, the root is the kth largest. O(n log k) time, O(k) space.",
  code='import heapq\ndef kth_largest(nums, k):\n    h = []\n    for x in nums:\n        heapq.heappush(h, x)\n        if len(h) > k:\n            heapq.heappop(h)\n    return h[0]\n\nkth_largest([3, 2, 1, 5, 6, 4], 2), kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4)', out=''),
 dict(k='idea', h='Quickselect: O(n) on average', src=1,
  p="There's a faster way when you only need one rank. Pick a random **pivot** and split the values into bigger, equal and smaller groups. The kth largest is in exactly one group, so throw the other two away and repeat inside it.\n\nOn average each round keeps about half, so the total work is n + n/2 + n/4 + ... ≈ 2n: **O(n) expected**. A run of unlucky pivots makes it O(n²), which picking pivots at random makes vanishingly rare.",
  code='import random\ndef quickselect(nums, k):\n    p = random.choice(nums)\n    big = [x for x in nums if x > p]\n    eq = [x for x in nums if x == p]\n    if k <= len(big):\n        return quickselect(big, k)\n    if k <= len(big) + len(eq):\n        return p\n    return quickselect([x for x in nums if x < p], k - len(big) - len(eq))\n\nquickselect([3, 2, 1, 5, 6, 4], 2)', out=''),
 dict(k='mistake', h='Sorting when you need one value', src=1,
  p="Sorting gives you every rank, at O(n log n). If the question asks for one rank, that's work you throw away. Say the options out loud in an interview: sort for O(n log n), a heap for O(n log k), quickselect for O(n) on average. Then pick one and explain why.\n\nThat comparison is often worth more to the interviewer than the code itself."),
]
Q['w35-3'] = [
 dict(q="Tasks AAABBB with n = 2 need how many slots?", a=["6", "7", "8", "9"], ok=2, why="(3 − 1) × 3 + 2 = 8: A B _ A B _ A B."),
 dict(q="Kth largest with a min-heap of size k: the answer is…", a=["the heap's last item", "the heap's root", "the sum", "the max"], ok=1, why="The smallest of the k largest is the kth largest."),
 dict(q="Quickselect's expected time is…", a=["O(n log n)", "O(n)", "O(log n)", "O(n²)"], ok=1, why="n + n/2 + n/4 + ... ≈ 2n."),
]

# ---------- /teach layer (round 6, content.md) ----------
ROTATE_QUIZ = True
adopt('w32-1', 'w34-1', 'w34-2', 'w35-2')
lead('w32-1', 'Tensors are NumPy arrays that can use a GPU', "You've written gradient descent by hand. PyTorch does the slope maths for you.")
check('w32-1', 'Tensors are NumPy arrays that can use a GPU', "What can a tensor do that a NumPy array can't?", ["Hold numbers", "Track gradients", "Have a shape"], 1, "A tensor remembers how it was computed, so PyTorch can work out gradients.")
check('w32-1', 'A model is an nn.Module', "Where do you say how data flows through the layers?", ["In __init__", "In forward()", "In the optimiser"], 1, "__init__ creates the layers; forward() says how input passes through them.")
check('w32-1', 'The training loop', "You forget `opt.zero_grad()`. What happens?", ["Gradients pile up each batch", "Training stops at once", "Nothing changes"], 0, "PyTorch adds new gradients to old ones, so steps get wrong and too big.")
qfix('w32-1', 0, ['Updates the weights', 'Computes the gradients', 'Resets the model', 'Loads the data'])
qfix('w32-1', 1, ['To save memory only', 'Gradients add up by default', 'To reset the learning rate', "It's just optional style"])
E['w32-1'] = dict(read=0, q="Explain the five lines of a PyTorch training step.",
 pts=["Predict with the model, then compute the loss against the true answers.", "Clear old gradients with zero_grad(), then loss.backward() computes new ones for every parameter.", "opt.step() moves each weight a little against its gradient."])

lead('w32-2', 'Nodes, edges and two ways to store them', "Friends on a social network, stops on a train map, links between web pages: all graphs.")
check('w32-2', 'Nodes, edges and two ways to store them', "A graph has 1,000 nodes but only 2,000 edges. Which storage fits?", ["Adjacency list", "Adjacency matrix", "Either one"], 0, "A matrix would hold a million cells, almost all empty. A list stores only real edges.")
check('w32-2', 'BFS goes wide, DFS goes deep', "You need the fewest moves from A to B in an unweighted graph. Which search?", ["DFS", "BFS", "Either works"], 1, "BFS reaches nodes in rings, so the first time it finds B is along a shortest path.")
check('w32-2', 'Marking visited too late', "When should a node be marked visited in BFS?", ["When it's added to the queue", "When it's taken out", "After the whole search"], 0, "Marking on add stops other neighbours queuing it again.")
qfix('w32-2', 2, ["It's shorter to write", 'Rot spreads in rings', "DFS can't do grids", 'It needs a heap'])
E['w32-2'] = dict(read=1, q="Explain how Number of Islands turns a grid into a graph problem.",
 pts=["Each land cell is a node, joined to the land cells above, below, left and right.", "An island is a connected component.", "Scan every cell; each time you find unvisited land, count one island and flood-fill it (BFS or DFS) so it isn't counted again."])

lead('w33-1', "The model doesn't run your tools", "Ask an AI app for the weather and it seems to look it up. Here's what actually happens.")
check('w33-1', "The model doesn't run your tools", "Who actually runs the weather function?", ["The model", "Your code", "The user"], 1, "The model only asks for the call; your code runs it and sends back the result.")
check('w33-1', 'The cycle in four steps', "The reply has `stop_reason: \"tool_use\"`. What do you do next?", ["Show it to the user", "Run the tool, send the result", "Start a new chat"], 1, "Run the requested tool and send a tool_result back so the model can carry on.")
check('w33-1', 'Dropping the tool request from the history', "Your follow-up must contain…", ["Only the tool result", "The tool_use reply, then the result", "Only the first question"], 1, "The result has to answer a tool_use block that's in the history.")
E['w33-1'] = dict(read=0, q="Explain the tool-use cycle between your code and the model.",
 pts=["You send the message plus tool definitions: name, description and an input schema.", "The model replies with a tool_use request; your code runs the real function.", "You send back its reply and a tool_result with the same id, and the model uses it to answer."])

lead('w33-2', 'An agent is a loop', "Frameworks make agents sound complicated. Underneath, it's a while loop.")
check('w33-2', 'An agent is a loop', "When does the agent loop stop?", ["After one tool call", "When no tools are requested", "Never on its own"], 1, "No tool request means the model has its final answer, or max_steps is reached.")
check('w33-2', 'Errors are results too', "A tool raises an exception. What goes back to the model?", ["Nothing", "A tool_result with is_error", "A new system prompt"], 1, "The model reads the error and can try again differently.")
check('w33-2', 'Giving the agent too much power', "Which tool most needs a human to confirm it?", ["Search the docs", "Send an email", "Read a file"], 1, "Sending can't be undone and acts in the world, so confirm it first.")
qfix('w33-2', 0, ['Python requires it', 'To stop endless tool calls', 'To save memory', 'For streaming'])
qfix('w33-2', 1, ['crash the program', 'return it with is_error', 'skip it silently', 'retry it forever'])
qfix('w33-2', 2, ['in separate messages', 'together, in one message', 'only the first one', 'in the system prompt'])
qfix('w33-2', 3, ['a free agent loop', 'a fixed workflow', 'more tools', 'a bigger model'])
E['w33-2'] = dict(read=0, q="Explain how you'd keep a hand-built agent safe.",
 pts=["Give it only the tools the task needs, and run every tool through one function where you check permissions.", "Send errors back as results instead of crashing, and cap the loop with max_steps.", "Make dangerous actions, like sending or deleting, ask a human first."])

lead('w33-3', 'Prerequisites are a directed graph', "Uni prerequisites are a graph: some units unlock others.")
check('w33-3', 'Prerequisites are a directed graph', "A needs B, B needs C, C needs A. Can you finish?", ["Yes", "No", "Only A and B"], 1, "That's a cycle: no unit can go first.")
check('w33-3', "Kahn's algorithm: start from what's free", "Which units can you start right away?", ["In-degree 0", "Most edges out", "Last in the list"], 0, "In-degree 0 means no prerequisites are left.")
check('w33-3', 'DFS finds cycles with three colours', "DFS reaches a grey node. What does that mean?", ["A cycle", "A finished node", "A dead end"], 0, "Grey means it's on the current path, so you've looped back.")
E['w33-3'] = dict(read=0, q="Explain how Kahn's algorithm decides whether every course can be finished.",
 pts=["Count each course's incoming edges (its prerequisites left).", "Queue the courses with none; take one, and lower the count of everything it unlocks, queuing any that reach 0.", "If every course gets taken, an order exists; if some never reach 0, there's a cycle."])

lead('w34-1', 'Read the terms before the data', "Project 2 starts with law: before you download a single Act, check you're allowed to.")
check('w34-1', 'Read the terms before the data', "What do you check before downloading legislation?", ["The terms of use", "The font", "Nothing"], 0, "Terms say what you may download, how often, and how to attribute it.")
check('w34-1', 'A first request', "Why save the raw response to a file?", ["To study it offline", "The API needs it", "To hide it"], 0, "You can explore it as often as you like without hitting the API again.")
lead('w34-2', 'Sections are the unit of meaning', "A legal answer needs to say exactly where it came from.")
check('w34-2', 'Check your parser', "Your parser finds 780 sections; the contents page lists 800. What does that tell you?", ["The split missed some", "The Act is wrong", "It's close enough"], 0, "A mismatch means your pattern missed or merged sections.")
qfix('w34-2', 0, ['For sorting only', 'It shows the law version', 'The API requires it', 'There is no reason'])

lead('w34-3', 'A heap always knows its smallest', "A hospital triage queue: whoever's most urgent goes next, not whoever came first.")
check('w34-3', 'A heap always knows its smallest', "In a heap list, where are the children of index 2?", ["3 and 4", "5 and 6", "4 and 5"], 1, "2·2 + 1 = 5 and 2·2 + 2 = 6.")
check('w34-3', 'Top k with a size-k heap', "Keeping the 10 largest of a million numbers in a size-10 heap costs about…", ["O(n log 10)", "O(n²)", "O(n log n)"], 0, "Each push or pop works on a heap of size 10, n times.")
check('w34-3', 'Expecting the heap list to be sorted', "What's guaranteed about `h` after heapify?", ["It's fully sorted", "h[0] is the smallest", "h[-1] is the largest"], 1, "Only the root is guaranteed; pop to get items in order.")
qfix('w34-3', 2, ['the distances', 'negative distances', 'sorted lists', 'only the x values'])
E['w34-3'] = dict(read=0, q="Explain how a size-k heap finds the k largest values in one pass.",
 pts=["Keep a min-heap of at most k values: the root is the smallest of the ones you're keeping.", "Push each new value; if the heap grows past k, pop the root.", "At the end the heap holds the k largest, in O(n log k) time."])

lead('w35-1', 'Top-5 accuracy', "Your legal search returns sections. How do you know they're the right ones?")
check('w35-1', 'Top-5 accuracy', "10 test questions; the right section is in the top 5 for 7 of them. Top-5 accuracy?", ["70%", "50%", "7"], 0, "7 out of 10 = 70%.")
check('w35-1', 'Log every query', "Which belongs in each log line?", ["The query and timing", "The user's password", "Nothing, use print"], 0, "Time, request id, query, results and duration, never secrets.")
check('w35-1', 'Fixing a bug without a test first', "A user reports a wrong answer. What's the first step?", ["Add it to the test set", "Change the prompt", "Delete the logs"], 0, "A failing test first proves the bug, then proves your fix.")
qfix('w35-1', 0, ['how fast search runs', 'right section in top 5', 'how many results there are', "the model's size"])
qfix('w35-1', 2, ['edit the prompt', 'add it to the test set', 'retrain the model', 'delete the logs'])
E['w35-1'] = dict(read=1, q="Explain why you add a failing test before fixing a reported bug.",
 pts=["The test shows the bug really happens, in a way you can rerun.", "After the fix, the same test passing proves the fix works.", "Rerunning the whole set shows you didn't break anything else."])

lead('w35-2', 'Back to semester mode', "The break is ending.")
check('w35-2', 'Back to semester mode', "Semester 2 starts. What's the work limit again?", ["48 hours per fortnight", "Unlimited", "20 hours a week"], 0, "During study periods the student visa limit is 48 hours per fortnight.")
qfix('w35-2', 0, ['Nothing at all', 'Less study, 48-hour limit back', 'Unlimited work hours', 'The plan stops'])

lead('w35-3', 'Task Scheduler: most frequent first', "Two classic heap problems, and a faster trick for one of them.")
check('w35-3', 'Task Scheduler: most frequent first', "Tasks A, A, A, B with n = 2. What's the shortest schedule?", ["4", "7", "6"], 1, "A _ _ A _ _ A, with B in a gap: (3 − 1) × 3 + 1 = 7.")
check('w35-3', 'Quickselect: O(n) on average', "Quickselect is fast on average. What makes it slow in the worst case?", ["Bad pivots every time", "Too much memory", "Sorted output"], 0, "If every pivot is the smallest or largest, each split removes only one item.")
check('w35-3', 'Sorting when you need one value', "You need only the median of a million numbers. What's wasteful?", ["Sorting all of them", "Quickselect", "A heap of half"], 0, "Sorting finds every rank when you need just one.")
E['w35-3'] = dict(read=1, q="Explain three ways to find the kth largest value, and their costs.",
 pts=["Sort everything and index it: O(n log n).", "Keep a min-heap of size k as you scan: O(n log k).", "Quickselect with a random pivot: O(n) on average, O(n²) in the worst case."])
