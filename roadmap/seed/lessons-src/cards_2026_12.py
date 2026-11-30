# December 2026: DSA lessons. Card kinds: idea | example | mistake | real. Q = rewritten quizzes.
C = {}; Q = {}
C['w02-4'] = [
 dict(k='idea', h='Big O: how work grows', src=1,
  p="Big O describes how running time (or memory) **grows** as the input size n grows. It ignores constants and smaller terms because, for large n, the biggest term wins:\n- O(2n) is O(n)\n- O(n² + n) is O(n²)\n\nStrictly, Big O is an **upper bound**: the work grows no faster than this. When people say a loop \"is O(n)\" they usually mean it grows exactly in step with n, which textbooks write as Θ(n)."),
 dict(k='example', h='Growth beats a faster computer', src=2,
  p="A classic comparison: computer A runs 10 billion instructions a second and uses a sort that needs about 2n² steps. Computer B is 1,000 times slower but uses a sort that needs about 50·n·log₂n steps.\n\nSort 10 million numbers. A takes over 5 hours. B finishes in about 20 minutes. A better algorithm beat 1,000 times more hardware, and the gap widens as n grows.",
  code='import math\nn = 10_000_000\nslow_algo_fast_pc = 2 * n**2 / 1e10\nfast_algo_slow_pc = 50 * n * math.log2(n) / 1e7\nf"computer A: {slow_algo_fast_pc / 3600:.1f} hours"\nf"computer B: {fast_algo_slow_pc / 60:.1f} minutes"', out=''),
 dict(k='idea', h='Count loops: add or multiply', src=0,
  p="Read the shape of the code:\n- One loop over n items: **O(n)**\n- Two loops **one after the other**: add them, O(n + m)\n- A loop **inside** a loop: multiply them, O(n × m), or O(n²) on the same list\n- Halving what's left each step: **O(log n)**\n\nSpace works the same way. A new list of n items is O(n) extra space; a few variables are O(1).",
  code='for x in a: ...          # O(n)\nfor y in b: ...          # + O(m), not times\n\nfor x in a:\n    for y in a: ...      # O(n²)'),
 dict(k='idea', h='Why append is O(1) on average', src=2,
  p="A Python list is a **dynamic array**: a block with spare room. When it fills up, Python allocates a bigger block and copies everything across, which costs O(n) that one time.\n\nBecause the block grows by a constant factor, those copies are rare. Over n appends the total copying stays under 2n, so each append costs **O(1) amortized**: averaged over the whole sequence, not guaranteed for every single call.",
  code='cap, size, copies = 1, 0, 0\nfor _ in range(1000):\n    if size == cap:\n        copies += size  # move everything to a block twice as big\n        cap *= 2\n    size += 1\nf"{copies} items copied over 1000 appends"', out=''),
 dict(k='example', h='Move Zeroes with a write index', src=3,
  p="Keep a **write index** w. Read every item; when it isn't zero, write it at w and move w on. Then fill the rest with zeros.\n\nWhy it's correct: before each step, everything left of w is exactly the non-zero items seen so far, in their original order. That sentence is a **loop invariant**. Check it holds at the start, stays true each step, and at the end it proves the answer. O(n) time, O(1) extra space.",
  code='def move_zeroes(nums):\n    w = 0\n    for x in nums:\n        if x != 0:\n            nums[w] = x\n            w += 1\n    for i in range(w, len(nums)):\n        nums[i] = 0\n    return nums\n\nmove_zeroes([0, 1, 0, 3, 12])', out=''),
 dict(k='mistake', h='Loops hidden inside one line', src=0,
  p="Some single lines run a loop for you, so a \"one loop\" solution can really be O(n²):\n- `x in my_list` scans the list: O(n). The same test on a set is O(1).\n- `my_list.pop(0)` and `insert(0, x)` shift every item: O(n). `pop()` from the end is O(1).\n- Slicing `a[1:]` copies: O(n) time and space.\n\nWhen you write the Big O comment, look inside each line, not just at the loops.",
  tip="Before optimising, ask what the best possible runtime is. If you must read every item, you can't beat O(n)."),
]
Q['w02-4'] = [
 dict(q="A loop over n items, followed by a separate loop over the same n items, is…", a=["O(n²)", "O(2n), which is O(n)", "O(log n)", "O(n³)"], ok=1, why="Steps one after another add: n + n = 2n, and Big O drops the 2."),
 dict(q="If an O(n²) algorithm takes 1 s for n = 1,000, roughly how long for n = 2,000?", a=["1 s", "2 s", "4 s", "8 s"], ok=2, why="Doubling n squares to 4 times the work."),
 dict(q="Appending to a Python list is O(1) amortized because…", a=["it never copies", "it copies rarely, as the block grows by a factor each time", "lists are linked lists", "Python sorts it"], ok=1, why="Total copying over n appends stays under 2n, so the average per append is constant."),
 dict(q="Inside a single for loop over a list, you call `x in other_list` each time. The total is…", a=["O(n)", "O(1)", "O(n × m)", "O(log n)"], ok=2, why="`in` on a list is its own O(m) scan, run n times."),
]
C['w03-3'] = [
 dict(k='idea', h='A hash table turns a key into a slot', src=1,
  p="A **hash function** turns a key into a number, and the table uses that number to pick one of m slots (often `hash(key) % m`). Finding a key means computing its slot and looking there, with no scanning.\n\nThere are far more possible keys than slots, so two keys will sometimes land in the same slot. That's a **collision**, and every hash table needs a plan for it.",
  code='m = 8\n[k % m for k in [10, 18, 26, 7]]', out=''),
 dict(k='idea', h='Collisions and the load factor', src=1,
  p="One fix is **chaining**: each slot holds a short list of the keys that landed there. A lookup hashes to a slot, then checks that slot's list.\n\nThe **load factor** α = n / m is the average list length. An average lookup costs O(1 + α). Real tables resize, roughly doubling m, whenever α gets too high, so α stays small and lookups stay **O(1) on average**. If every key hit one slot, a lookup would be O(n): that's the worst case."),
 dict(k='idea', h='How full is too full', src=2,
  p="Python's `dict` uses **open addressing** instead: on a collision it probes other slots in the same array until it finds a free one. With load factor α, an unsuccessful search needs about 1 / (1 − α) probes.\n\nAt half full that's 2 probes. At 90% full it's 10. That's why `dict` grows long before it's full, at about two-thirds.",
  code='[round(1 / (1 - a), 1) for a in [0.5, 0.66, 0.9, 0.99]]', out=''),
 dict(k='example', h='Two Sum in one pass', src=0,
  p="Checking every pair is O(n²). Instead, walk the list once and keep a dict from **value to index** for everything you've seen. For each x, the partner you need is `target - x`; if it's already in the dict, you're done.\n\nEach lookup is O(1) on average, so the whole thing is **O(n) time, O(n) space**. You trade memory for speed.",
  code='def two_sum(nums, target):\n    seen = {}\n    for i, x in enumerate(nums):\n        if target - x in seen:\n            return [seen[target - x], i]\n        seen[x] = i\n\ntwo_sum([2, 7, 11, 15], 9)\ntwo_sum([3, 2, 4], 6)', out=''),
 dict(k='example', h='Group Anagrams: pick the key', src=2,
  p="Anagrams share the same letters, so give each word a **key** that is the same for all of them and use a dict of lists.\n\n- Sorted letters: `tuple(sorted(w))` costs O(k log k) per word of length k\n- Letter counts: a 26-number tuple costs O(k) per word\n\nBoth work. The count key is faster for long words; the sorted key is simpler to write.",
  code='from collections import defaultdict\ndef group(words):\n    g = defaultdict(list)\n    for w in words:\n        g[tuple(sorted(w))].append(w)\n    return list(g.values())\n\ngroup(["eat", "tea", "tan", "ate", "nat", "bat"])', out=''),
 dict(k='mistake', h='Keys must not change', src=1,
  p="A key's slot is worked out from its hash when you insert it. If the key could change later, its hash would change too, and the table would look in the wrong slot.\n\nThat's why Python only accepts **hashable** keys: strings, numbers and tuples of them. A list can't be a key; turn it into a tuple first.",
  code='try:\n    d = {[1, 2]: "x"}\nexcept TypeError as e:\n    print(e)\nd = {(1, 2): "x"}\nd[(1, 2)]', out=''),
]
Q['w03-3'] = [
 dict(q="Two Sum with a dict runs in…", a=["O(n²) time", "O(n) time, O(n) space", "O(log n) time", "O(n) time, O(1) space"], ok=1, why="One pass with O(1) average lookups, and the dict can hold up to n items."),
 dict(q="With chaining, the load factor α = n / m is…", a=["the number of slots", "the average number of keys per slot", "the hash of the key", "always 1"], ok=1, why="n keys spread over m slots: on average α keys per slot."),
 dict(q="Why does a hash table resize before it's full?", a=["To save memory", "Because lookups get slower as the load factor rises", "To sort the keys", "Python requires it"], ok=1, why="Open addressing needs about 1 / (1 − α) probes, which explodes near full."),
 dict(q="Which can be a dict key in Python?", a=["[1, 2]", "{1, 2}", "(1, 2)", "{'a': 1}"], ok=2, why="Tuples of hashable values are hashable; lists, sets and dicts can change, so they aren't."),
]
C['w04-2'] = [
 dict(k='idea', h='Brute force first, then trim', src=2,
  p="A reliable way into any problem:\n- Say the **brute-force** answer out loud, even if it's slow\n- Give its time and space cost\n- Look for **B**ottlenecks, **U**nnecessary work and **D**uplicated work\n\nThat last step is called **BUD**. The brute force isn't wasted: it gives you something correct to compare against, and in an interview it shows you can always produce a working answer."),
 dict(k='idea', h='Know the best you could hope for', src=2,
  p="Ask what the **best conceivable runtime** is. Both problems this week must look at every number at least once, so nothing can beat O(n).\n\nOnce your solution is O(n), stop squeezing time. The only thing left to improve is **space**: can you drop the extra dict or list and use O(1)?"),
 dict(k='example', h='Majority Element: three answers', src=0,
  p="The majority element appears more than n/2 times.\n- **Sort** and take the middle item: O(n log n), since the majority must cover the middle\n- **Count** with a dict: O(n) time, O(n) space\n- **Boyer–Moore voting**: keep a candidate and a count. A match adds 1, anything else subtracts 1, and at 0 the next item becomes the candidate. The majority can't be cancelled out. O(n) time, **O(1) space**.",
  code='def majority(nums):\n    cand, count = None, 0\n    for x in nums:\n        if count == 0:\n            cand = x\n        count += 1 if x == cand else -1\n    return cand\n\nmajority([2, 2, 1, 1, 1, 2, 2])', out=''),
 dict(k='example', h='Missing Number: sum or XOR', src=1,
  p="The numbers 0..n add up to n(n+1)/2. Subtract the real sum and the gap is the missing number.\n\nA second trick uses **XOR** (`^`): x ^ x = 0 and x ^ 0 = x. XOR every index and every value together; each number that's present cancels itself, leaving the missing one. Both are O(n) time, O(1) space. XOR never builds a big total, which matters in languages where integers can overflow.",
  code='def missing_sum(nums):\n    n = len(nums)\n    return n * (n + 1) // 2 - sum(nums)\n\ndef missing_xor(nums):\n    r = len(nums)\n    for i, x in enumerate(nums):\n        r ^= i ^ x\n    return r\n\nmissing_sum([3, 0, 1]), missing_xor([3, 0, 1])', out=''),
 dict(k='mistake', h='Test the edges, not just the example', src=1,
  p="The given example almost never breaks your code. The edges do. Before you submit, run the smallest and strangest inputs:\n- one item\n- the answer at the very start or very end (missing 0, missing n)\n- all items the same\n\nWrite them as `assert` lines so they run every time you change the code.",
  code='assert missing_sum([1]) == 0      # missing at the start\nassert missing_sum([0]) == 1      # missing at the end\nassert majority([5]) == 5\nassert majority([1, 1, 1]) == 1\n"all edge cases pass"', out=''),
]
Q['w04-2'] = [
 dict(q="Sum of 0..n is…", a=["n²", "n(n+1)/2", "2n", "n(n-1)"], ok=1, why="Pair the ends: 0 + n, 1 + (n−1), and so on."),
 dict(q="Boyer–Moore voting uses how much extra space?", a=["O(n)", "O(1)", "O(log n)", "O(n²)"], ok=1, why="Just a candidate and a counter."),
 dict(q="Your Missing Number solution is O(n) time. What's left to improve?", a=["Time, to O(log n)", "Space, if it uses an extra set or list", "Nothing can change", "Sort first"], ok=1, why="You must read every number, so O(n) is the best conceivable runtime. Only space can improve."),
 dict(q="What is 6 ^ 6 ^ 3 in Python?", a=["15", "0", "3", "6"], ok=2, why="6 ^ 6 is 0, and 0 ^ 3 is 3."),
]
