# August 2027: dynamic programming, accounts and audit log, deploy Project 2, STAR, intervals.
C = {}; Q = {}
C['w36-3'] = [
 dict(k='idea', h='Reuse answers to smaller problems', src=0,
  p="Climbing Stairs: you can climb 1 or 2 steps at a time; how many ways are there to reach step n? Your last move was either a 1-step from n − 1 or a 2-step from n − 2, so:\n\nways(n) = ways(n − 1) + ways(n − 2)\n\n**Dynamic programming** applies when two things are true: the best (or total) answer is built from answers to smaller versions (**optimal substructure**), and those smaller versions come up again and again (**overlapping subproblems**)."),
 dict(k='example', h='Plain recursion repeats itself', src=2,
  p="Written directly, the recursion recomputes the same values over and over: ways(30) calls ways(28) twice, ways(27) three times, and so on. The number of calls grows roughly like 1.6ⁿ.\n\nCounting the calls makes the waste concrete.",
  code='calls = 0\ndef ways(n):\n    global calls\n    calls += 1\n    return 1 if n <= 1 else ways(n - 1) + ways(n - 2)\nways(25), calls', out=''),
 dict(k='example', h='Memoise, then go bottom-up', src=1,
  p="**Memoisation** (top-down): keep the recursion, but cache each answer the first time you compute it. `functools.cache` does it in one line. Now each n is computed once: O(n).\n\n**Tabulation** (bottom-up): fill a table from the smallest case upward, so every value you need is already there. Here only the last two values matter, so the table shrinks to two variables: O(n) time, O(1) space.",
  code='from functools import cache\n@cache\ndef ways_memo(n):\n    return 1 if n <= 1 else ways_memo(n - 1) + ways_memo(n - 2)\n\ndef ways_loop(n):\n    a, b = 1, 1\n    for _ in range(n - 1):\n        a, b = b, a + b\n    return b\n\nways_memo(25), ways_loop(25), ways_loop(50)', out=''),
 dict(k='idea', h='Four questions for every DP problem', src=2,
  p="- **State**: what does `dp[i]` mean, in one sentence?\n- **Recurrence**: how is `dp[i]` built from smaller states?\n- **Base cases**: which states have obvious answers?\n- **Order**: in what order must you fill the table so each state's inputs are ready?\n\nIf you can answer all four in writing, the code is a few lines. If you can't, coding won't help yet."),
 dict(k='mistake', h='Greedy is not DP', src=0,
  p="Greedy takes the best-looking step now and never reconsiders. It works only when that local choice is provably safe. DP considers **every** way to build the answer from smaller ones and keeps the best.\n\nCoin change with coins [1, 3, 4] and amount 6 shows the difference: greedy takes 4 + 1 + 1 (3 coins), but 3 + 3 (2 coins) is better. That counterexample is next week's lesson.",
  tip="Draw the recursion tree for a small n and circle the repeated calls; that's the overlap DP removes."),
]
Q['w36-3'] = [
 dict(q="DP applies when a problem has optimal substructure and…", a=["a sorted input", "overlapping subproblems", "a graph", "no recursion"], ok=1, why="Repeated subproblems are what caching saves."),
 dict(q="Memoised Climbing Stairs runs in…", a=["O(2ⁿ)", "O(n)", "O(log n)", "O(n²)"], ok=1, why="Each n is computed once."),
 dict(q="Bottom-up Climbing Stairs needs how much extra space?", a=["O(n)", "O(1)", "O(n²)", "O(log n)"], ok=1, why="Only the last two values are kept."),
]
C['w37-1'] = [
 dict(k='idea', h='Authentication vs authorisation', src=0,
  p="- **Authentication**: who are you? Checking a password and issuing a token\n- **Authorisation**: what may you do? Checking, on every request, that this user belongs to this organisation and has this role\n\nThe most common serious web flaw is broken authorisation: logged-in users reaching data that isn't theirs, often just by changing an id in the URL. Logging in is not permission."),
 dict(k='example', h='Check membership on every endpoint', src=0,
  p="Make the check a dependency, so no endpoint can forget it. The token tells you **who** the user is; the database tells you **what** they may access. Never take the organisation or role from the request body.\n\nReturn 404 rather than 403 for another organisation's records, so outsiders can't even confirm the record exists.",
  code='from fastapi import Depends, HTTPException\n\ndef org_member(org_id: int, user=Depends(current_user)):\n    row = db.execute("SELECT role FROM memberships WHERE user_id = ? AND org_id = ?",\n                     (user.id, org_id)).fetchone()\n    if not row:\n        raise HTTPException(404)\n    return {"user": user, "role": row[0]}\n\n@app.get("/orgs/{org_id}/audit")\ndef audit(org_id: int, m=Depends(org_member)):\n    if m["role"] != "admin":\n        raise HTTPException(403)\n    return list_audit(org_id)'),
 dict(k='idea', h='An audit log is append-only', src=1,
  p="An **audit log** records every event as it happened: who asked what, when, which sections were cited, what the answer was. It answers \"who saw what, and what did we tell them?\" months later.\n\nIts power comes from being **immutable**: rows are only ever added, never edited or deleted by the app. If something goes wrong, you can replay exactly what happened. Give the app's database user INSERT rights on that table but not UPDATE or DELETE."),
 dict(k='example', h='The audit table', src=1,
  p="Store facts, not summaries: the exact question, the exact answer, the section ids and the compilation date of each Act used. Laws change; the record must show which version the answer relied on.\n\nUse server time in UTC, and a database-generated id so the order can't be faked by a client.",
  code='CREATE TABLE audit_log (\n  id INTEGER PRIMARY KEY,\n  at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,   -- UTC, set by the server\n  org_id INTEGER NOT NULL, user_id INTEGER NOT NULL,\n  question TEXT NOT NULL, answer TEXT NOT NULL,\n  sources TEXT NOT NULL   -- JSON: [{"act": "...", "section": "65", "compiled": "2027-07-01"}]\n);\n-- the app connects with a role that may INSERT and SELECT here, nothing else'),
 dict(k='mistake', h='Trusting what the client sends', src=0,
  p="Anything from the browser can be changed by the user: hidden fields, the role in a form, the org id in a request body, even a token's contents if you don't verify its signature.\n\nThe server decides identity from a **verified** token and permissions from its own database, on every request. Store passwords only as slow, salted hashes (bcrypt or argon2), never plain text.",
  tip="Write a test where user A requests user B's organisation and expects 404."),
]
Q['w37-1'] = [
 dict(q="Authorisation answers…", a=["who you are", "what you're allowed to do", "your password", "your token's expiry"], ok=1, why="Authentication is identity; authorisation is permission."),
 dict(q="Where should the user's organisation and role come from?", a=["The request body", "A hidden form field", "The verified token and the server's database", "The URL only"], ok=2, why="Anything the client sends can be altered."),
 dict(q="Why make the audit log append-only?", a=["Speed", "So the record of what happened can't be quietly changed", "To save space", "SQLite needs it"], ok=1, why="Its value is being trustworthy later."),
 dict(q="Why store each Act's compilation date with an answer?", a=["For sorting", "Laws change; it shows which version the answer used", "It's required by SQL", "To shorten answers"], ok=1, why="The audit must show what the answer relied on at the time."),
]
C['w37-2'] = [
 dict(k='example', h='House Robber', src=0,
  p="You can't rob two adjacent houses. Let `best[i]` be the most you can take from the first i houses. For house i, either skip it (keep `best[i − 1]`) or rob it (its value plus `best[i − 2]`):\n\nbest[i] = max(best[i − 1], best[i − 2] + nums[i])\n\nAgain only two previous values are needed: O(n) time, O(1) space.",
  code='def rob(nums):\n    prev, cur = 0, 0\n    for x in nums:\n        prev, cur = cur, max(cur, prev + x)\n    return cur\n\nrob([1, 2, 3, 1]), rob([2, 7, 9, 3, 1])', out=''),
 dict(k='example', h='Coin Change: why greedy fails', src=1,
  p="Fewest coins to make an amount. `dp[a]` is the fewest coins for amount a. For each coin c, you could finish with c, leaving a − c:\n\ndp[a] = 1 + min(dp[a − c]) over coins c ≤ a\n\nWith coins [1, 3, 4] and amount 6, greedy grabs 4 first and needs 3 coins. DP tries every last coin and finds 3 + 3. O(amount × coins).",
  code='def coin_change(coins, amount):\n    INF = float("inf")\n    dp = [0] + [INF] * amount\n    for a in range(1, amount + 1):\n        for c in coins:\n            if c <= a:\n                dp[a] = min(dp[a], dp[a - c] + 1)\n    return dp[amount] if dp[amount] < INF else -1\n\ndef greedy(coins, amount):\n    n = 0\n    for c in sorted(coins, reverse=True):\n        n += amount // c; amount %= c\n    return n\n\ncoin_change([1, 3, 4], 6), greedy([1, 3, 4], 6), coin_change([2], 3)', out=''),
 dict(k='idea', h='Write the recurrence first', src=1,
  p="Before any code, write one line: what `dp[i]` means and how it's computed from smaller states. For Coin Change: \"dp[a] = fewest coins summing to a = 1 + min over coins of dp[a − c]\".\n\nThen check it by hand on a tiny case, filling the table on paper for amounts 0 to 6. If the table is right, the code is just the table-filling loop."),
 dict(k='mistake', h='Forgetting the impossible case', src=1,
  p="Some amounts can't be made, like 3 from coins [2]. Start the table with infinity, not 0 or −1, so `min()` never picks an impossible path, and convert infinity to −1 only at the end.\n\nStarting with 0 makes every amount look free; starting with −1 makes impossible paths win every `min()`."),
]
Q['w37-2'] = [
 dict(q="House Robber's recurrence is…", a=["best[i] = best[i-1] + nums[i]", "best[i] = max(best[i-1], best[i-2] + nums[i])", "best[i] = nums[i]", "best[i] = min(best[i-1], nums[i])"], ok=1, why="Skip house i, or rob it and add the best up to i − 2."),
 dict(q="Coins [1, 3, 4], amount 6: the fewest coins is…", a=["3", "2", "6", "1"], ok=1, why="3 + 3. Greedy's 4 + 1 + 1 uses 3 coins."),
 dict(q="Why start the Coin Change table with infinity?", a=["Speed", "So impossible amounts never win a min()", "Python needs it", "To save memory"], ok=1, why="Infinity marks 'no way yet' safely."),
]
C['w38-1'] = [
 dict(k='idea', h='Same recipe, second app', src=0,
  p="Reuse the Docker and AWS setup from Project 1: same image style, same security group rules, same restart policy, and check the billing alert is still active. Put both apps' setup steps in scripts so a new server is a single command.\n\nWhat changes is configuration: a different port, a different database file, different secrets. Keeping those **outside** the code is what makes reuse easy."),
 dict(k='idea', h='Config in the environment', src=2,
  p="Anything that differs between your laptop and the server (API keys, the JWT signing secret, database paths, allowed origins) belongs in environment variables, read once at startup. The code stays identical everywhere.\n\nFail fast: if a required variable is missing, stop at startup with a clear error, rather than crashing on the first request an hour later.",
  code='import os\nfrom dataclasses import dataclass\n\n@dataclass(frozen=True)\nclass Settings:\n    jwt_secret: str = os.environ["JWT_SECRET"]          # KeyError at startup if missing\n    db_path: str = os.environ.get("DB_PATH", "data/app.db")\n    allowed_origin: str = os.environ.get("ALLOWED_ORIGIN", "http://localhost:3000")\n\nsettings = Settings()'),
 dict(k='idea', h='Measure speed with percentiles', src=1,
  p="An average hides your slowest users. Sort the response times and read **percentiles** instead:\n- **p50** (the median): half of requests are faster than this\n- **p95, p99**: the slowest 5% or 1% are slower than this\n\nThe slow tail matters: a page that makes 10 requests is held up by the slowest one, so most page loads meet your p90 or worse.",
  code='rng = np.random.default_rng(0)\nms = np.concatenate([rng.normal(300, 50, 980), rng.normal(4000, 500, 20)])\nf"mean {ms.mean():.0f} ms"\nf"p50 {np.percentile(ms, 50):.0f} ms, p95 {np.percentile(ms, 95):.0f} ms, p99 {np.percentile(ms, 99):.0f} ms"', out=''),
 dict(k='real', h='Stateless servers scale out', src=0,
  p="Because users carry a signed token and all data lives in the database, any copy of the app can answer any request. The server keeps no memory of users between requests: it's **stateless**.\n\nThat's what lets you run two or ten copies behind a load balancer when traffic grows, and replace one without logging anyone out. The database then becomes the part that's hard to scale, which is a good problem to understand before your interviews.",
  tip="Test the deployed app as two different users in two browsers, and try to read the other's data."),
]
Q['w38-1'] = [
 dict(q="Where should the JWT signing secret live?", a=["In the code", "In an environment variable on the server", "In the README", "In the Docker image"], ok=1, why="Config that differs per environment stays out of the code."),
 dict(q="Mean response time is 369 ms but p99 is 3,838 ms. This tells you…", a=["everything is fast", "a small share of requests is very slow", "the mean is wrong", "nothing"], ok=1, why="The tail hides behind the average."),
 dict(q="Why can stateless servers scale out easily?", a=["They use less CPU", "Any copy can serve any request, since state is in the token and database", "They don't need a database", "They're written in Python"], ok=1, why="No user state is tied to one machine."),
]
C['w38-2'] = [
 dict(k='example', h='Longest Increasing Subsequence', src=0,
  p="Define the state carefully: `dp[i]` = length of the longest increasing subsequence that **ends at index i**. Then each `dp[i]` looks back at every earlier j with a smaller value:\n\ndp[i] = 1 + max(dp[j]) for j < i with nums[j] < nums[i]\n\nThe answer is the largest `dp[i]`, not `dp[-1]`, because the best subsequence may end anywhere. O(n²).",
  code='def lis(nums):\n    dp = [1] * len(nums)\n    for i in range(len(nums)):\n        for j in range(i):\n            if nums[j] < nums[i]:\n                dp[i] = max(dp[i], dp[j] + 1)\n    return max(dp, default=0), dp\n\nlis([10, 9, 2, 5, 3, 7, 101, 18])', out=''),
 dict(k='example', h='Word Break', src=1,
  p="`dp[i]` = can the first i characters be split into dictionary words? `dp[0]` is true (the empty prefix). For each i, look for a split point j where `dp[j]` is true and `s[j:i]` is a word.\n\nPut the words in a set so each check is O(1) on average. O(n²) splits, each with a slice of up to n characters.",
  code='def word_break(s, words):\n    words = set(words)\n    dp = [True] + [False] * len(s)\n    for i in range(1, len(s) + 1):\n        dp[i] = any(dp[j] and s[j:i] in words for j in range(i))\n    return dp[-1]\n\nword_break("leetcode", ["leet", "code"]), word_break("catsandog", ["cats", "dog", "sand", "and", "cat"])', out=''),
 dict(k='idea', h='Two-dimensional states', src=0,
  p="Some problems need two indexes. **Longest common subsequence** of strings a and b: `dp[i][j]` is the answer for the first i letters of a and the first j of b.\n- letters match: `dp[i][j] = dp[i−1][j−1] + 1`\n- otherwise: `max(dp[i−1][j], dp[i][j−1])`\n\nThe same table shape powers diff tools, spell checkers (edit distance) and DNA alignment.",
  code='def lcs(a, b):\n    dp = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]\n    for i in range(1, len(a) + 1):\n        for j in range(1, len(b) + 1):\n            dp[i][j] = dp[i-1][j-1] + 1 if a[i-1] == b[j-1] else max(dp[i-1][j], dp[i][j-1])\n    return dp[-1][-1]\n\nlcs("ABCBDAB", "BDCABA")', out=''),
 dict(k='mistake', h='A vague state', src=0,
  p="\"dp[i] is the answer for i\" isn't a state; it's a wish. The precise phrase \"**ending at** i\" is what makes LIS solvable, because it tells you which earlier states can be extended.\n\nIf your recurrence keeps needing information the state doesn't hold, the state is wrong. Add what's missing to the definition, even if that means a second index.",
  tip="Say the state as a full sentence, including the word 'ending' or 'first', before writing any code."),
]
Q['w38-2'] = [
 dict(q="In LIS, dp[i] means…", a=["the LIS of the whole array", "the longest increasing subsequence ending at i", "the number of elements below i", "nums[i] sorted"], ok=1, why="Ending at i is what lets later elements extend it."),
 dict(q="The LIS answer is…", a=["dp[-1]", "max(dp)", "dp[0]", "len(nums)"], ok=1, why="The best subsequence can end at any index."),
 dict(q="Word Break's dp[0] is…", a=["False", "True", "0", "undefined"], ok=1, why="The empty prefix is trivially split."),
]
C['w39-2'] = [
 dict(k='idea', h='Situation, Task, Action, Result', src=0,
  p="A behavioural answer (\"tell me about a time…\") works best as a short story:\n- **Situation**: where and when, in one or two sentences\n- **Task**: what you were responsible for\n- **Action**: what **you** did, step by step. This is most of the answer\n- **Result**: what changed, with a number if possible, and what you learned\n\nAim for under 2 minutes. Interviewers score the Action and Result; keep the setup short."),
 dict(k='example', h='One story, written out', src=1,
  p="An invented example of the shape; yours must use what really happened.\n\n**S**: In April, my RAG app answered 40% of Vietnamese test questions wrongly, two weeks before testers started.\n**T**: I had to find out why and fix it without breaking English answers.\n**A**: I tagged each failure and found most retrieved English pages that didn't match the question. I tried translating questions before search, kept the 100-question test set fixed, and compared both versions.\n**R**: Vietnamese accuracy rose from 60% to 84% with English unchanged, and I now test every change against the full set."),
 dict(k='idea', h='Four stories cover most questions', src=0,
  p="Prepare real stories for:\n- **teamwork or conflict**: a disagreement at work or in a uni group, and how you resolved it\n- **a hard problem you solved**: usually from a project\n- **a mistake or failure**: what went wrong, what you changed afterwards\n- **pressure or competing deadlines**: work shifts plus assignments\n\nOne story can be bent to fit several questions. Keep notes on each so you can retell it in your own words, not recite it."),
 dict(k='mistake', h='Saying “we” the whole time', src=1,
  p="Interviewers want to know what **you** did. \"We built the system\" hides your part. Say \"I\" for your actions and give credit to others clearly where it's due.\n\nOther common slips: no result at all, a result with no number when one existed, and a \"failure\" story that's secretly a boast. Pick a real mistake and show what you learned.",
  tip="Record yourself telling each story once; most people discover they spend too long on the Situation."),
]
Q['w39-2'] = [
 dict(q="Which part of a STAR answer should take the most time?", a=["Situation", "Task", "Action", "Result"], ok=2, why="It shows what you actually did."),
 dict(q="A good Result includes…", a=["a summary of the Situation", "what changed, with a number if possible", "the team's names", "a question for the interviewer"], ok=1, why="Measured outcomes are what make it credible."),
 dict(q="Why avoid saying \"we\" throughout?", a=["It's rude", "It hides what you personally did", "It's too long", "Interviewers dislike teamwork"], ok=1, why="They're assessing you, not your team."),
]
C['w39-3'] = [
 dict(k='idea', h='Sort by start, then sweep', src=0,
  p="Most interval problems become easy once intervals are sorted by start. Then any interval that overlaps the current one must come right after it.\n\nMerge Intervals: keep a result list. For each interval, if it starts before the last merged one ends, extend that one's end; otherwise start a new one. Sorting costs O(n log n) and the sweep O(n).",
  code='def merge(iv):\n    out = []\n    for s, e in sorted(iv):\n        if out and s <= out[-1][1]:\n            out[-1][1] = max(out[-1][1], e)\n        else:\n            out.append([s, e])\n    return out\n\nmerge([[1, 3], [8, 10], [2, 6], [15, 18]])', out=''),
 dict(k='example', h='Insert Interval in one pass', src=1,
  p="The list is already sorted and non-overlapping. Three phases:\n- copy intervals that end **before** the new one starts\n- merge every interval that overlaps the new one into it\n- copy the rest\n\nNo sort needed: O(n).",
  code='def insert(iv, new):\n    s, e = new\n    left = [x for x in iv if x[1] < s]\n    right = [x for x in iv if x[0] > e]\n    mid = [x for x in iv if not (x[1] < s or x[0] > e)]\n    if mid:\n        s, e = min(s, mid[0][0]), max(e, mid[-1][1])\n    return left + [[s, e]] + right\n\ninsert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8])', out=''),
 dict(k='mistake', h='Touching ends: overlap or not?', src=0,
  p="Do [1, 4] and [4, 5] overlap? It depends on the problem: meetings that end at 4 and start at 4 don't clash, but merged ranges usually join them. Ask, and match the comparison: `<=` merges touching ends, `<` keeps them apart.\n\nAlso sort a copy, or say that you're sorting the input in place. Changing a caller's list without saying so is a real bug in production code.",
  tip="Draw the intervals as bars on a number line before coding; overlaps are obvious on paper."),
 dict(k='real', h='Intervals are everywhere', src=0,
  p="Calendar free-busy checks, booking systems, merging IP address ranges, combining overlapping text highlights, and finding which parts of a long Act a set of search hits covers: all intervals.\n\nIn Project 2, merging overlapping matched passages before showing them avoids printing the same subsection twice."),
]
Q['w39-3'] = [
 dict(q="Merge Intervals first sorts by…", a=["end", "start", "length", "nothing"], ok=1, why="Then overlaps are adjacent."),
 dict(q="merge([[1,4],[4,5]]) with `s <= last_end` gives…", a=["[[1,4],[4,5]]", "[[1,5]]", "[[4,4]]", "an error"], ok=1, why="<= treats touching ends as overlapping."),
 dict(q="Insert Interval into a sorted, non-overlapping list can run in…", a=["O(n log n)", "O(n)", "O(n²)", "O(log n) always"], ok=1, why="One pass: before, overlapping, after."),
]
C['w40-2'] = [
 dict(k='idea', h='Keep the one that ends first', src=0,
  p="Non-overlapping Intervals: remove the fewest intervals so the rest don't overlap. Turn it around: keep the **most** intervals that don't overlap, then subtract.\n\nThe greedy rule: sort by **end** time, and always keep the interval that finishes earliest among those that fit. Finishing early leaves the most room for everything after it."),
 dict(k='example', h='The code', src=0,
  p="Track the end of the last kept interval. Each interval that starts at or after it is kept and moves that end forward; anything that starts earlier would overlap, so it's removed. O(n log n) for the sort, O(n) for the sweep, O(1) extra space.",
  code='def erase_overlap(iv):\n    end, removed = float("-inf"), 0\n    for s, e in sorted(iv, key=lambda x: x[1]):\n        if s >= end:\n            end = e\n        else:\n            removed += 1\n    return removed\n\nerase_overlap([[1, 2], [2, 3], [3, 4], [1, 3]]), erase_overlap([[1, 2], [1, 2], [1, 2]])', out=''),
 dict(k='idea', h='Why greedy is safe here', src=0,
  p="Take any best solution. Swap its first interval for the one that ends earliest overall. That can't cause a new overlap, because the swapped-in interval ends no later. So some best solution starts with the earliest-ending interval, and the same argument repeats on what's left.\n\nThat's the shape of every greedy proof: show the greedy choice can always be swapped into an optimal answer without making it worse."),
 dict(k='mistake', h='Sorting by start instead', src=0,
  p="Sorting by start and keeping the earliest-starting interval fails: one long interval that starts first can block many short ones. For [[1, 10], [2, 3], [4, 5]], keeping [1, 10] means removing two intervals, while removing [1, 10] alone is enough.\n\nWhen a greedy rule comes to mind, look for a small counterexample before trusting it.",
  tip="Activity scheduling, meeting rooms and this problem all use 'earliest end first'."),
]
Q['w40-2'] = [
 dict(q="Non-overlapping Intervals sorts by…", a=["start", "end", "length", "midpoint"], ok=1, why="Earliest end leaves the most room."),
 dict(q="For [[1,10],[2,3],[4,5]], the fewest removals is…", a=["0", "1", "2", "3"], ok=1, why="Remove [1, 10]."),
 dict(q="A greedy proof usually shows that…", a=["greedy is fast", "the greedy choice can be swapped into an optimal solution without making it worse", "DP is slower", "sorting is needed"], ok=1, why="That's the exchange argument."),
]

# ---------- /teach layer (round 6, content.md) ----------
ROTATE_QUIZ = True
adopt('w36-1', 'w36-2', 'w39-1', 'w40-1')
lead('w36-1', 'Map semester 2 on day one', "Same trick as semester 1, and it works even better the second time.")
check('w36-1', 'Map semester 2 on day one', "When should the reminder for an assessment go off?", ["A week before", "On the due date", "After it's marked"], 0, "A week's warning leaves time to start it properly.")
lead('w36-2', 'Confirm it in writing', "One email now can save you a lot of stress later.")
check('w36-2', 'Confirm it in writing', "How long before your start does Swinburne want registration done?", ["At least 6 months", "Two weeks", "Any time"], 0, "Registration needs to be in at least 6 months ahead.")
qfix('w36-2', 0, ['For your resume', 'It proves registration', 'To reply all', 'There is no reason'])

lead('w36-3', 'Reuse answers to smaller problems', "Dynamic programming sounds scary. It's really just not doing the same work twice.")
check('w36-3', 'Reuse answers to smaller problems', "ways(1) = 1 and ways(2) = 2. What's ways(4)?", ["4", "5", "6"], 1, "ways(3) = 2 + 1 = 3, then ways(4) = 3 + 2 = 5.")
check('w36-3', 'Memoise, then go bottom-up', "With memoisation, how many times is ways(10) computed?", ["Once", "Ten times", "It depends"], 0, "The cache stores it the first time; every later call just looks it up.")
check('w36-3', 'Greedy is not DP', "Coins [1, 3, 4], amount 6. Greedy takes 4, 1, 1. What's the best?", ["3, 3", "4, 1, 1", "1 × 6"], 0, "Two coins (3 + 3) beat greedy's three. That's why Coin Change needs DP.")
qfix('w36-3', 0, ['a sorted input', 'overlapping subproblems', 'a graph structure', 'no recursion at all'])
E['w36-3'] = dict(read=1, q="Explain why memoisation turns Climbing Stairs from exponential into O(n).",
 pts=["Plain recursion recomputes the same smaller answers again and again.", "Memoisation saves each answer the first time it's computed.", "So each step from 1 to n is computed once: O(n) time."])

lead('w37-1', 'Authentication vs authorisation', "Project 2 gets accounts, and accounts mean security questions.")
check('w37-1', 'Authentication vs authorisation', "A logged-in user opens another organisation's data. Which check failed?", ["Authentication", "Authorisation", "Neither"], 1, "They are who they say they are; they just aren't allowed to see that.")
check('w37-1', 'An audit log is append-only', "Someone wants to tidy up an old audit row. What's allowed?", ["Edit it", "Delete it", "Nothing, only add new rows"], 2, "An audit log is only trustworthy if past rows never change.")
check('w37-1', 'Trusting what the client sends', "Where should the user's role come from?", ["A hidden form field", "The server's database", "The request body"], 1, "Anything the browser sends can be changed by the user.")
qfix('w37-1', 0, ['who you are', "what you're allowed", 'your password', "your token's expiry"])
qfix('w37-1', 1, ['The request body', 'A hidden form field', 'Verified token and DB', 'The URL only'])
qfix('w37-1', 2, ['It runs faster', "History can't be changed", 'It saves space', 'SQLite needs it'])
qfix('w37-1', 3, ['For sorting rows', 'It shows the law version', "SQL requires it", 'It shortens answers'])
E['w37-1'] = dict(read=1, q="Explain the difference between authentication and authorisation, with an example from Project 2.",
 pts=["Authentication checks who you are: the password and the token it issues.", "Authorisation checks what you may do: on every request, is this user in this organisation?", "The organisation and role come from the verified token and the database, never from what the client sends."])

lead('w37-2', 'House Robber', "Two classic DP problems, and why greedy gets the second one wrong.")
check('w37-2', 'House Robber', "Houses [2, 7, 9, 3, 1]. What's the most you can take?", ["12", "11", "10"], 0, "Rob 2, 9 and 1: 2 + 9 + 1 = 12.")
check('w37-2', 'Forgetting the impossible case', "Coins [2], amount 3. What should Coin Change return?", ["1", "−1", "0"], 1, "3 can't be made from 2s, so the answer is −1.")
qfix('w37-2', 0, ['best[i] = best[i-1] + nums[i]', 'max(best[i-1], best[i-2] + nums[i])', 'best[i] = nums[i] for every i', 'min(best[i-1], nums[i]) each time'])
qfix('w37-2', 2, ['It runs faster', "Impossible amounts can't win", 'Python needs it', 'It saves memory'])
E['w37-2'] = dict(read=1, q="Explain the Coin Change recurrence and why greedy fails.",
 pts=["dp[a] is the fewest coins for amount a: 1 + the smallest dp[a − c] over every coin c.", "Start with infinity so impossible amounts never win, and dp[0] = 0.", "Greedy grabs the biggest coin first, which can need more coins, like 4 + 1 + 1 instead of 3 + 3."])

lead('w38-1', 'Same recipe, second app', "Good news: you've deployed once already, so this is mostly repeat.")
check('w38-1', 'Config in the environment', "Where does the JWT signing secret go?", ["In the code", "An environment variable", "The Docker image"], 1, "Secrets and settings that differ by machine live in the environment.")
check('w38-1', 'Measure speed with percentiles', "Mean 200 ms, p99 4,000 ms. What does that tell you?", ["Everything is fast", "A few requests are very slow", "The mean is wrong"], 1, "The average hides a slow tail that real users still hit.")
check('w38-1', 'Stateless servers scale out', "Why can you run three copies of a stateless app?", ["Any copy serves any request", "They share memory", "Each user has a server"], 0, "State lives in the token and the database, not in the server.")
qfix('w38-1', 0, ['In the code', 'An env variable', 'In the README', 'In the image'])
qfix('w38-1', 1, ['everything is fast', 'a few are very slow', 'the mean is wrong', 'nothing at all'])
qfix('w38-1', 2, ['They use less CPU', 'Any copy serves anyone', "They skip the database", "They're written in Python"])
E['w38-1'] = dict(read=2, q="Explain why you look at p95 and p99 instead of the average response time.",
 pts=["The average mixes everyone together, so a few very slow requests barely move it.", "p95 and p99 show how slow the slowest 5% and 1% of requests are.", "Those are real users having a bad time, so they're what you fix."])

lead('w38-2', 'Longest Increasing Subsequence', "Two more DP problems, where the trick is saying exactly what dp[i] means.")
check('w38-2', 'Longest Increasing Subsequence', "nums = [3, 1, 4, 2, 5]. What's the LIS length?", ["3", "4", "5"], 0, "For example 1, 4, 5 or 3, 4, 5: length 3.")
check('w38-2', 'Word Break', "Can \"applepen\" be split using [\"apple\", \"pen\"]?", ["Yes", "No", "Only half"], 0, "apple + pen.")
check('w38-2', 'Two-dimensional states', "LCS of \"abc\" and \"ac\" has length…", ["1", "2", "3"], 1, "\"ac\" appears in both, in order.")
qfix('w38-2', 0, ['the LIS of the whole array', 'the LIS that ends at i', 'the count of items below i', 'nums[i] after sorting'])
E['w38-2'] = dict(read=0, q="Explain why \"ending at i\" makes Longest Increasing Subsequence solvable.",
 pts=["dp[i] is the longest increasing subsequence that ends exactly at index i.", "So dp[i] = 1 + the best dp[j] for any earlier j with a smaller value.", "The answer is the largest dp[i]; a vague state like \"the answer for i\" wouldn't tell you which j to use."])

lead('w39-1', 'Show the hard parts', "Project 2's README should show off what was hard.")
check('w39-1', 'Show the hard parts', "What should the first screen tell a recruiter?", ["Every dependency", "What it does, and how well", "Your commit history"], 1, "What it does, who it's for and the results, then details lower down.")
qfix('w39-1', 0, ['Every dependency', 'What it does and how well', 'Your commit history', 'The licence'])

lead('w39-2', 'Situation, Task, Action, Result', "\"Tell me about a time when…\" is coming. Have your stories ready.")
check('w39-2', 'Situation, Task, Action, Result', "Which part should take the most time in your answer?", ["Situation", "Action", "Task"], 1, "What you did is what they're assessing, so it gets the most detail.")
check('w39-2', 'Four stories cover most questions', "Where do your best \"hard problem\" stories usually come from?", ["Your projects", "Movies", "Other people"], 0, "Real problems you solved in your own projects.")
check('w39-2', 'Saying “we” the whole time', "Which line tells them what you did?", ["We built the API", "I wrote the retrieval tests", "The team shipped it"], 1, "Say \"I\" for your own actions.")
qfix('w39-2', 1, ['a summary of the Situation', 'what changed, with a number', "your team members' names", 'a question for the interviewer'])
E['w39-2'] = dict(read=0, q="Explain the STAR method, using one of your own stories.",
 pts=["Situation and Task: a sentence or two on where you were and what you were responsible for.", "Action: what you personally did, step by step, using \"I\".", "Result: what changed, with a number if possible, and what you learned."])

lead('w39-3', 'Sort by start, then sweep', "Calendars, bookings, time ranges: interval problems are everywhere.")
check('w39-3', 'Sort by start, then sweep', "Merge [[1, 3], [2, 6], [8, 10]]. What do you get?", ["[[1, 6], [8, 10]]", "[[1, 10]]", "[[1, 3], [2, 10]]"], 0, "[1, 3] and [2, 6] overlap into [1, 6]; [8, 10] stays.")
check('w39-3', 'Touching ends: overlap or not?', "A meeting ends at 4 and the next starts at 4. Do they clash?", ["Yes", "No", "Depends on the room"], 1, "One ends as the other starts, so they don't clash; but check what the problem means.")
E['w39-3'] = dict(read=0, q="Explain how sorting makes Merge Intervals easy.",
 pts=["Sort intervals by their start.", "Then any interval that overlaps the current one comes right after it.", "Sweep once: extend the current interval while the next one starts before it ends, otherwise start a new one."])

lead('w40-1', 'A 30-second intro', "Careers fairs reward people who've practised one short intro.")
check('w40-1', 'A 30-second intro', "How should your intro end?", ["Hand over your resume", "Ask how they recruit", "Ask about salary"], 1, "A question keeps the conversation going and tells you how to apply.")
check('w40-1', 'Follow up the same day', "When do you connect on LinkedIn?", ["The same day", "A month later", "Never"], 0, "A quick, specific note while they still remember you.")
qfix('w40-1', 0, ['Hand over a resume, leave', 'Ask how they recruit, connect', 'Ask about the salary', 'Say nothing at all'])

lead('w40-2', 'Keep the one that ends first', "One interval problem, solved by a greedy choice you can prove.")
check('w40-2', 'Keep the one that ends first', "Which interval do you keep first from [[1, 4], [2, 3], [3, 5]]?", ["[1, 4]", "[2, 3]", "[3, 5]"], 1, "[2, 3] ends earliest, leaving the most room for the rest.")
check('w40-2', 'Sorting by start instead', "Why does sorting by start fail?", ["A long early one blocks many", "Sorting is too slow", "Starts can be equal"], 0, "One long interval that starts first can push out several short ones.")
qfix('w40-2', 2, ['greedy is fast', 'swapping it in costs nothing', 'DP is slower', 'sorting is needed'])
E['w40-2'] = dict(read=0, q="Explain why keeping the interval that ends first is a safe greedy choice.",
 pts=["Sort by end time and keep any interval that starts at or after the last kept end.", "Swapping the first interval of any best answer for the earliest-ending one can't create an overlap.", "So the greedy choice is always part of some best answer, and repeating it gives the most intervals kept."])
