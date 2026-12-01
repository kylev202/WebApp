# January 2027, part 3 (W7-L3 to W9-L3). /teach format: roadmap/.unslop/content.md, round 6.
# Cards first; the /teach layer (friendlier openers, checks, Your turn cards, Q, E) is added at the end.
C = {}; Q = {}; E = {}
def ck(q, a, ok, why): return dict(q=q, a=a, ok=ok, why=why)
C['w07-3'] = [
 dict(k='idea', h='Hash maps trade memory for speed', src=2,
  p="A Python `dict` or `set` finds a key in **O(1)** on average, where searching a list is O(n). Many medium problems become one pass once you store what you've seen.\n\n`collections.Counter` counts in one line.",
  code='from collections import Counter\nCounter([1, 1, 1, 2, 2, 3])', out='Counter({1: 3, 2: 2, 3: 1})'),
 dict(k='example', h='Top K Frequent: count, then bucket', src=0,
  p="Count each number, then put it in a bucket by its count (bucket index = count). A count can't exceed n, so there are n + 1 buckets. Read them from the top until you have k numbers: **O(n)**, beating the O(n log n) sort.",
  code='def top_k(nums, k):\n    buckets = [[] for _ in range(len(nums) + 1)]\n    for x, c in Counter(nums).items():\n        buckets[c].append(x)\n    out = []\n    for c in range(len(buckets) - 1, 0, -1):\n        out += buckets[c]\n        if len(out) >= k:\n            return out[:k]\n\ntop_k([1, 1, 1, 2, 2, 3], 2)', out='[1, 2]'),
 dict(k='example', h='Product of Array Except Self', src=1,
  p="The answer at i is (product of everything **left** of i) × (product of everything **right** of i). For [1, 2, 3, 4]:\n- left products: [1, 1, 2, 6]\n- right products: [24, 12, 4, 1]\n- multiply them: [**24, 12, 8, 6**]\n\nTwo passes, no division, O(n) time.",
  code='def product_except_self(nums):\n    n = len(nums); out = [1] * n\n    left = 1\n    for i in range(n):\n        out[i] = left; left *= nums[i]\n    right = 1\n    for i in range(n - 1, -1, -1):\n        out[i] *= right; right *= nums[i]\n    return out\n\nproduct_except_self([1, 2, 3, 4])', out='[24, 12, 8, 6]'),
 dict(k='idea', h='Longest Consecutive: start only at starts', src=2,
  p="Put every number in a set. Only start counting at x when **x − 1 is not in the set**: that x begins a run. Then count up while x + 1, x + 2… exist.\n\nFor [100, 4, 200, 1, 3, 2], only 1, 100 and 200 are starts, and the run from 1 has length **4**. Each number is visited a constant number of times: O(n)."),
 dict(k='mistake', h='A list where you needed a set', src=2,
  p="`x in my_list` scans the whole list: O(n). Inside a loop that's O(n²) without you noticing. Turn the list into a set first and the same line is O(1).\n\nAnd when the problem says **O(n)**, sorting (O(n log n)) is the answer it's asking you to beat."),
]
C['w08-1'] = [
 dict(k='idea', h='Centre: mean or median?', src=0,
  p="The **mean** is the sum divided by the count. The **median** is the middle value once sorted, so extreme values barely move it.\n\nFive weekly incomes: 40, 45, 50, 55 and 1,000 (in $ hundreds). The mean is 1,190 ÷ 5 = **238**; the median is **50**. For skewed data like prices and incomes, the median describes a typical value better."),
 dict(k='idea', h='Spread: variance and standard deviation', src=2,
  p="**Variance** is the average squared distance from the mean. **Standard deviation** is its square root, back in the original units.\n\nFor 2, 4, 4, 4, 5, 5, 7, 9: the mean is 5, the squared distances add to 32, so the variance is 32 ÷ 8 = **4** and the standard deviation is **2**.",
  code='import numpy as np\nx = np.array([2, 4, 4, 4, 5, 5, 7, 9])\nx.mean(), x.var(), x.std()', out='(5.0, 4.0, 2.0)'),
 dict(k='idea', h='The normal distribution', src=3,
  p="Many measurements cluster in a symmetric bell shape around the mean. The **68–95–99.7 rule**:\n- about 68% of values lie within 1 standard deviation of the mean\n- about 95% within 2\n- about 99.7% within 3\n\nSo a value 3 standard deviations out is rare enough to check for an error."),
 dict(k='idea', h="Bayes' rule flips a probability", src=1,
  p="P(A | B) reads \"the probability of A **given** B\". Bayes' rule turns one direction into the other:\n\n**P(A | B) = P(B | A) × P(A) ÷ P(B)**\n\nIt turns \"how likely is this evidence if the cause is true\" into \"how likely is the cause, now that I've seen the evidence\". A rare cause (small P(A)) stays fairly unlikely even after strong evidence."),
 dict(k='mistake', h='Swapping the condition', src=1,
  p="P(positive test | sick) is not P(sick | positive test). The first can be 99% while the second is 50%, as you'll work out in the next statistics lesson.\n\nWhenever you read a probability, say the \"given\" part out loud and check which way round it is."),
 dict(k='real', h='Where AI uses this', src=1,
  p="- **Standardising features:** subtract the mean, divide by the standard deviation, so every input is on the same scale\n- **Loss:** a model's error is usually a mean over many examples\n- **Classifiers** output probabilities, and Naive Bayes is Bayes' rule applied directly\n- **Outliers:** values far from the mean are often data errors worth checking"),
]
C['w08-2'] = [
 dict(k='idea', h='A window that slides', src=2,
  p="Keep a range [left, right] over the array. **Grow** it by moving right one step at a time. **Shrink** it from the left when it breaks the rule. Each index enters the window once and leaves once, so the whole walk is **O(n)** instead of checking every sub-range."),
 dict(k='example', h='Longest substring without repeats', src=1,
  p="For \"abcabcbb\": the window grows to \"abc\" (length 3). The next \"a\" repeats, so left jumps past the old \"a\". The window never beats 3, so the answer is **3**.\n\nRemember where each character was last seen, and only jump left forward when that spot is inside the window.",
  code='def longest(s):\n    last, l, best = {}, 0, 0\n    for r, ch in enumerate(s):\n        if ch in last and last[ch] >= l:\n            l = last[ch] + 1\n        last[ch] = r\n        best = max(best, r - l + 1)\n    return best\n\nlongest("abcabcbb")', out='3'),
 dict(k='example', h='Buy and sell: track the lowest so far', src=0,
  p="Walk once, remembering the cheapest price seen so far. Each day, the best you could make by selling today is price − cheapest. Keep the maximum.\n\nFor [7, 1, 5, 3, 6, 4]: buy at 1, sell at 6, profit **5**. One pass, O(1) extra space.",
  code='def max_profit(prices):\n    low, best = float("inf"), 0\n    for p in prices:\n        low = min(low, p)\n        best = max(best, p - low)\n    return best\n\nmax_profit([7, 1, 5, 3, 6, 4])', out='5'),
 dict(k='idea', h='Fixed-size windows', src=2,
  p="When the window has a set size k (\"best sum of 3 days in a row\"), don't re-add all k numbers each step. **Add the one entering, subtract the one leaving.** The sum updates in O(1).",
  code='def best_k_sum(xs, k):\n    s = sum(xs[:k]); best = s\n    for i in range(k, len(xs)):\n        s += xs[i] - xs[i - k]\n        best = max(best, s)\n    return best\n\nbest_k_sum([2, 1, 5, 1, 3, 2], 3)', out='9'),
 dict(k='mistake', h='Moving left backwards', src=1,
  p="In Longest Substring, a character's last position can be **before** the window starts. Jumping left back to it would re-open part of the string you already ruled out. That's why the check is `last[ch] >= l`: left only ever moves forward."),
]
C['w08-3'] = [
 dict(k='example', h='Variance by hand', src=0,
  p="Five weeks of study hours: 10, 12, 14, 8, 6.\n- mean: 50 ÷ 5 = **10**\n- differences from the mean: 0, 2, 4, −2, −4\n- squared: 0, 4, 16, 4, 16, which add to **40**\n- divide by n: 40 ÷ 5 = **8** (population variance)\n- divide by n − 1: 40 ÷ 4 = **10** (sample variance)",
  code='import numpy as np\nh = np.array([10, 12, 14, 8, 6])\nnp.mean(h), np.var(h), np.var(h, ddof=1)', out='(10.0, 8.0, 10.0)'),
 dict(k='idea', h='Why divide by n − 1?', src=2,
  p="When your numbers are a **sample** of something bigger, their own mean sits closer to them than the true mean does, so dividing by n underestimates the spread. Dividing by n − 1 corrects for that.\n\n`np.var` divides by n by default; pass `ddof=1` for the sample version. pandas' `.var()` already uses n − 1, so the two libraries disagree unless you say which you want."),
 dict(k='example', h='The 1% test problem', src=1,
  p="1% of people have a condition. The test is 99% accurate both ways. Picture **10,000 people**:\n- 100 are sick, and 99 of them test positive\n- 9,900 are well, and 1% of them, **99**, test positive anyway\n\nThat's 198 positives, of which 99 are real: a positive result is right only **50%** of the time.",
  code='sick, well = 100, 9_900\ntrue_pos = 0.99 * sick\nfalse_pos = 0.01 * well\ntrue_pos / (true_pos + false_pos)', out='0.5'),
 dict(k='mistake', h='Ignoring the base rate', src=1,
  p="\"99% accurate\" sounds like \"99% chance you have it\". It isn't, because the condition is rare: the few true positives are matched by false positives from the huge healthy group. Always ask how common the thing is **before** the test."),
 dict(k='real', h='Rare events in AI', src=2,
  p="Spam filters, fraud detection and medical AI all hunt for rare positives. A model can be 99% accurate and still flag mostly false alarms. That's why AI teams report **precision** (of the flagged ones, how many were real) next to accuracy."),
]
C['w09-1'] = [
 dict(k='idea', h='A derivative is a slope', src=0,
  p="The derivative of f at x says how fast f changes when x moves a tiny bit. For f(x) = x², the derivative is 2x, so at x = 3 the slope is **6**.\n\nYou can estimate it without any calculus: nudge x by a small h and divide the change by h.",
  code='f = lambda x: x ** 2\nh = 1e-5\n(f(3 + h) - f(3)) / h', out='6.000009999951316'),
 dict(k='idea', h='The gradient points uphill', src=2,
  p="A model has many weights, not one x. The **gradient** collects the slope with respect to each weight into one vector. It points in the direction where the **loss** (how wrong the model is) rises fastest.\n\nTo reduce the loss, step the opposite way."),
 dict(k='example', h='Gradient descent by hand', src=2,
  p="Minimise loss(w) = (w − 4)². Its slope is 2(w − 4). Start at w = 0 with learning rate 0.1:\n- step 1: w = 0 − 0.1 × (−8) = **0.8**\n- step 2: w = 0.8 − 0.1 × (−6.4) = **1.44**\n- each step closes 20% of the gap to 4",
  code='w, lr = 0.0, 0.1\nfor step in range(100):\n    grad = 2 * (w - 4)\n    w = w - lr * grad\nround(w, 4)', out='4.0'),
 dict(k='idea', h='The learning rate matters', src=1,
  p="- **Too small:** every step is tiny and training crawls\n- **Too big:** each step overshoots the bottom, so the loss bounces or grows\n\nIn the example above, a learning rate of 1.1 multiplies the gap by −1.2 each step: w swings past 4 further every time and never settles.",
  tip="If the loss gets bigger each epoch, try a learning rate 10 times smaller before changing anything else."),
 dict(k='mistake', h='Stepping the wrong way', src=3,
  p="The update is `w = w - lr * grad`. Writing `+` climbs **up** the loss and makes the model worse each step. When a training loop gets steadily worse from the very first step, check the sign before anything else."),
 dict(k='real', h='How every neural network learns', src=1,
  p="Training a neural network is gradient descent on millions of weights. **Backpropagation** works out every weight's slope efficiently; **mini-batches** estimate the gradient from a handful of examples at a time; optimisers like Adam adjust the step size per weight. The idea underneath is this lesson's loop."),
]
C['w09-2'] = [
 dict(k='idea', h='Scope before code', src=3,
  p="Decide three things before writing any code:\n- **Who** it's for: international students in Victoria\n- **What** it answers: student visa work rights, renting in Victoria, Fair Work pay\n- **What it refuses:** personal visa advice, which only registered migration agents and lawyers can give\n\nA tight scope makes the project finishable and its answers checkable."),
 dict(k='idea', h='Only official sources', src=0,
  p="Answers must come from government pages so they can be cited and trusted. For each topic, list 3–5 pages:\n- Home Affairs for visas and work rights\n- Consumer Affairs Victoria for renting\n- the Fair Work Ombudsman for pay\n\nForums and Reddit are where you find **questions**, never answers."),
 dict(k='idea', h='Test questions are your measuring stick', src=3,
  p="Collect **30 real questions** in English and Vietnamese, each with the page that answers it. Later you'll run all 30 through the app to get an accuracy number, the kind of result that goes on a resume.\n\nAI teams call a set like this an **evaluation set**, and they build it first, before the model."),
 dict(k='example', h='One row of the sheet', src=1,
  p="Each question gets one row with five columns:\n- **Question (English):** \"Can my landlord put the rent up whenever they like?\"\n- **Question (Vietnamese):** the same question, as a student would write it\n- **Topic:** Renting\n- **Source page:** the Consumer Affairs Victoria page on rent increases\n- **Expected answer:** the page's rule in one sentence, with the link",
  tip="Write the expected answer from the page itself, not from memory. Rules change; the link lets you re-check."),
 dict(k='mistake', h='Questions that are too easy', src=3,
  p="If you write questions by copying the page's own headings, the app will look perfect and prove nothing. Real students ask in their own words, mix topics and leave out details. Collect questions from friends and student groups, and keep the messy wording."),
 dict(k='real', h='Refusing is a feature', src=3,
  p="When someone asks \"Will my visa be cancelled if I work 50 hours?\", the right answer is general information from the official page plus a pointer to a registered migration agent. Knowing what an AI product **must not** answer is part of the design, and employers look for it."),
]
C['w09-3'] = [
 dict(k='idea', h='Spot the pattern first', src=2,
  p="Before coding, ask:\n- Is the input sorted, or can I sort it? Am I comparing **pairs from both ends**? → two pointers\n- Am I looking for the best **contiguous range**? → sliding window\n- Do I need to remember what I've seen? → hash map\n\nWrite your guess and the reason as a comment, then code it."),
 dict(k='example', h='Container With Most Water', src=0,
  p="Water held = width × the **shorter** wall. Start with the widest container. Moving the taller wall inward can only shrink the width without raising the limit, so **always move the shorter wall**.\n\nFor [1, 8, 6, 2, 5, 4, 8, 3, 7], the best pair is 8 and 7, seven apart: 7 × 7 = **49**.",
  code='def max_area(h):\n    l, r, best = 0, len(h) - 1, 0\n    while l < r:\n        best = max(best, (r - l) * min(h[l], h[r]))\n        if h[l] < h[r]: l += 1\n        else: r -= 1\n    return best\n\nmax_area([1, 8, 6, 2, 5, 4, 8, 3, 7])', out='49'),
 dict(k='example', h='Minimum Size Subarray Sum', src=1,
  p="Find the shortest run of numbers adding to at least the target. Grow the window to the right; **while** the sum is big enough, record the length and shrink from the left.\n\nFor target 7 and [2, 3, 1, 2, 4, 3], the answer is **2**: the run [4, 3].",
  code='def min_len(target, nums):\n    l, s, best = 0, 0, float("inf")\n    for r, x in enumerate(nums):\n        s += x\n        while s >= target:\n            best = min(best, r - l + 1)\n            s -= nums[l]; l += 1\n    return 0 if best == float("inf") else best\n\nmin_len(7, [2, 3, 1, 2, 4, 3])', out='2'),
 dict(k='mistake', h='A window over negative numbers', src=2,
  p="Shrinking the window works only because every number is **positive**: removing one always lowers the sum. With negative numbers that's no longer true, and the sliding window can miss the answer. Those problems need prefix sums with a hash map instead."),
 dict(k='real', h='Explain your choice out loud', src=2,
  p="In a technical interview, saying \"it's sorted, so two pointers, O(n)\" before you code is worth as much as the code. Practise it here: one comment with the pattern, one with the Big O, on every problem."),
]

# ---------- /teach layer ----------
def card(lid, h): return next(c for c in C[lid] if c['h'] == h)
def lead(lid, h, text): card(lid, h)['p'] = text + ' ' + card(lid, h)['p']
def check(lid, h, *a): card(lid, h)['check'] = ck(*a)
def try_after(lid, after, **c): C[lid].insert(C[lid].index(card(lid, after)) + 1, dict(k='try', **c))

lead('w07-3', 'Hash maps trade memory for speed', "Think of a phone's contacts: you type a name and the number pops up, no scrolling.")
check('w07-3', 'Hash maps trade memory for speed', "What does `Counter(\"banana\")[\"a\"]` give?", ["1", "3", "6"], 1, "Counter counts each letter: banana has three a's.")
check('w07-3', 'Product of Array Except Self', "For [2, 3, 4], what's the answer at index 1?", ["12", "8", "24"], 1, "Everything except the 3: left product 2 times right product 4 is 8.")
check('w07-3', 'Longest Consecutive: start only at starts', "In {5, 6, 7, 10, 11}, which numbers start a run?", ["5 and 10", "5, 6 and 7", "7 and 11"], 0, "Only 5 and 10 have no number just below them in the set.")
try_after('w07-3', 'Product of Array Except Self', h='Contains a pair of duplicates', src=2,
  p="Warm-up with the same tool: return True if any number repeats, in one pass with a set. What goes in the blank?",
  code='def has_dup(nums):\n    seen = set()\n    for x in nums:\n        if x in seen:\n            return True\n        ____\n    return False',
  check=ck("What goes in the blank?", ["seen.add(x)", "seen = {x}", "return False"], 0, "Remember x after checking it. `seen = {x}` would forget everything seen before."))
Q['w07-3'] = [
 dict(q="Why does Longest Consecutive only start counting when x - 1 is missing?", a=["To use less memory", "So each run counts once", "Because sets are sorted", "To skip negative numbers"], ok=1, why="Starting mid-run would recount the same numbers, and that keeps it O(n)."),
 dict(q="Product of Array Except Self without division uses…", a=["a heap of products", "sorting the numbers", "binary search", "prefix and suffix products"], ok=3, why="Left products times right products."),
 dict(q="Bucket sort for Top K works because a count can be at most…", a=["n", "k", "log n", "10"], ok=0, why="No number appears more than n times, so n + 1 buckets are enough."),
]
E['w07-3'] = dict(read=2, q="Explain why turning a list into a set can change an O(n²) solution into O(n).",
 pts=["`x in a_list` scans the list, so doing it inside a loop is O(n) times n.", "`x in a_set` jumps straight to the right slot: O(1) on average.", "So the same loop with a set does n cheap checks: O(n), at the cost of extra memory."])

lead('w08-1', 'Centre: mean or median?', "Someone says the average house in a suburb costs $2 million. Is that a typical house? Maybe not.")
check('w08-1', 'Centre: mean or median?', "Salaries: 50, 52, 55, 58 and 400 (in $k). Which better shows a typical salary?", ["Mean (123)", "Median (55)", "Largest (400)"], 1, "One huge salary drags the mean up; the median stays with the typical values.")
check('w08-1', 'Spread: variance and standard deviation', "Every value in a dataset is 7. What's the standard deviation?", ["7", "0", "1"], 1, "Nothing is away from the mean, so the spread is 0.")
check('w08-1', 'The normal distribution', "Heights: mean 170 cm, standard deviation 10 cm. About what share is between 150 and 190?", ["68%", "95%", "99.7%"], 1, "150 to 190 is 2 standard deviations each side, so about 95%.")
check('w08-1', "Bayes' rule flips a probability", "P(rain | clouds) means…", ["chance of clouds if it rains", "chance of rain if it's cloudy", "chance of both together"], 1, "Read the bar as \"given\": rain, given that it's cloudy.")
Q['w08-1'] = [
 dict(q="House prices include a few huge mansions. Which better describes a typical price?", a=["Mean", "Variance", "Maximum", "Median"], ok=3, why="The median isn't pulled up by extreme values."),
 dict(q="In a normal distribution, about how much data lies within 2 standard deviations of the mean?", a=["50%", "68%", "95%", "100%"], ok=2, why="The 68–95–99.7 rule."),
 dict(q="Standard deviation is…", a=["the square root of variance", "the mean value squared", "the middle sorted value", "half of the full range"], ok=0, why="It brings variance back to the original units."),
]
E['w08-1'] = dict(read=0, q="Explain to a friend when the median is a better summary than the mean, with an example.",
 pts=["The mean adds everything up, so one extreme value can pull it a long way.", "The median is the middle value, so extremes barely move it.", "For skewed data like house prices or incomes, the median is closer to a typical value."])

lead('w08-2', 'A window that slides', "Picture a frame you slide along a row of numbers, stretching and shrinking it as you go.")
check('w08-2', 'Longest substring without repeats', "What does `longest(\"pwwkew\")` return?", ["2", "3", "4"], 1, "The best window is \"wke\": three letters with no repeats.")
check('w08-2', 'Buy and sell: track the lowest so far', "Prices [9, 4, 6, 2, 3]. What's the best profit?", ["2", "1", "0"], 0, "Buy at 4, sell at 6. Buying at 2 only gets you 3 − 2 = 1.")
try_after('w08-2', 'Fixed-size windows', h='Best average over 2 days', src=2,
  p="Same trick on a window of k = 2: add the day coming in, subtract the day going out. What goes in the blank?",
  code='def best_pair(xs):\n    s = xs[0] + xs[1]; best = s\n    for i in range(2, len(xs)):\n        s += ____\n        best = max(best, s)\n    return best / 2',
  check=ck("What goes in the blank?", ["xs[i]", "xs[i] - xs[i - 2]", "xs[i] - xs[i - 1]"], 1, "The new day enters at i, and the day leaving is k = 2 places back: i − 2."))
check('w08-2', 'Moving left backwards', "Window is s[3..6], and the repeated letter was last seen at index 1. Where does left go?", ["Index 2", "Stays at 3", "Back to 0"], 1, "Index 1 is outside the window, so it doesn't matter: left stays at 3.")
Q['w08-2'] = [
 dict(q="Why is a sliding window O(n)?", a=["It sorts the array first", "Each index enters and leaves once", "It uses a binary search", "It only reads half the array"], ok=1, why="Both ends only move forward."),
 dict(q="In Longest Substring, a character repeats inside the window. You…", a=["restart at the next index", "skip that character", "move left past its last spot", "stop the search there"], ok=2, why="That keeps the window valid without losing progress."),
 dict(q="Best Time to Buy and Sell needs how much extra space?", a=["O(n)", "O(log n)", "O(n²)", "O(1)"], ok=3, why="Just the lowest price and the best profit."),
]
E['w08-2'] = dict(read=2, q="Explain why a sliding window visits each index at most twice.",
 pts=["The right end moves forward one step at a time, adding each index once.", "The left end also only moves forward, removing each index at most once.", "So the total work is about 2n steps: O(n), instead of checking every sub-range."])

lead('w08-3', 'Variance by hand', "Let's do one by hand, so the formula has numbers in it.")
check('w08-3', 'Why divide by n − 1?', "You call `df[\"x\"].var()` in pandas. What does it divide by?", ["n", "n − 1", "n + 1"], 1, "pandas uses the sample version, n − 1, by default. NumPy uses n unless you pass ddof=1.")
check('w08-3', 'The 1% test problem', "Same test, but now 10% of people are sick. Is a positive result more or less likely to be right?", ["More likely", "Less likely", "The same"], 0, "More sick people means more true positives against the same false-positive rate.")
Q['w08-3'] = [
 dict(q="In the 1% / 99% test example, a positive result is real about…", a=["99% of the time", "90% of the time", "50% of the time", "1% of the time"], ok=2, why="False positives from the large healthy group equal the true positives."),
 dict(q="`np.var(x, ddof=1)` divides by…", a=["n - 1", "n", "n + 1", "2n"], ok=0, why="ddof=1 gives the sample variance."),
]
E['w08-3'] = dict(read=1, q="Explain why a 99% accurate test for a rare condition can still be wrong half the time when it says positive.",
 pts=["The condition is rare, so almost everyone tested is healthy.", "1% of a huge healthy group is about as many false positives as there are true positives.", "So you need the base rate (how common it is) before trusting a positive result."])

lead('w09-1', 'A derivative is a slope', "You're driving and the speedo says 60: that's how fast your position changes right now.")
check('w09-1', 'A derivative is a slope', "f(x) = x². What's the slope at x = 5?", ["5", "10", "25"], 1, "The derivative is 2x, so at 5 it's 10.")
check('w09-1', 'The gradient points uphill', "The gradient for weight w is −3. Which way should w move?", ["Up", "Down", "Stay put"], 0, "Step against the gradient: −(−3) is positive, so w goes up.")
try_after('w09-1', 'Gradient descent by hand', h='Write the update yourself', src=2,
  p="Minimise loss(w) = (w − 10)², whose slope is 2(w − 10). Fill in the update line.",
  code='w, lr = 0.0, 0.1\nfor step in range(100):\n    grad = 2 * (w - 10)\n    w = ____\n# w should end near 10',
  check=ck("What goes in the blank?", ["w + lr * grad", "w - lr * grad", "lr * grad"], 1, "Step against the slope: subtract the learning rate times the gradient."))
check('w09-1', 'The learning rate matters', "Your loss goes 2.1, 1.4, 3.8, 9.6, 30.2. What do you try first?", ["Bigger learning rate", "Smaller learning rate", "More epochs"], 1, "Growing loss means the steps overshoot, so make them smaller.")
Q['w09-1'] = [
 dict(q="Gradient descent updates a weight by…", a=["adding the gradient to it", "setting it to zero", "subtracting lr × gradient", "multiplying it by the loss"], ok=2, why="The gradient points uphill; we go the other way."),
 dict(q="The loss jumps around and grows each step. Most likely cause?", a=["Learning rate too large", "Learning rate too small", "Too much training data", "Too few input features"], ok=0, why="Big steps overshoot the minimum."),
 dict(q="The derivative of x² at x = 3 is…", a=["3", "9", "2", "6"], ok=3, why="d/dx x² = 2x."),
]
E['w09-1'] = dict(read=2, q="Explain gradient descent to a friend using the idea of walking down a hill in fog.",
 pts=["You can't see the bottom, but you can feel which way the ground slopes under your feet: that's the gradient.", "Take a step downhill, the opposite way to the gradient; the learning rate is the step size.", "Repeat until the ground is flat, which is where the loss is lowest."])

lead('w09-2', 'Scope before code', "This lesson is about planning your first real project, not code.")
check('w09-2', 'Scope before code', "Someone asks the app whether they personally qualify for a new visa. What should it do?", ["Say yes or no", "Explain the general rule and refer them", "Ignore the question"], 1, "Personal visa advice is for registered migration agents; the app gives general rules with sources.")
check('w09-2', 'Only official sources', "Where can a test question come from?", ["Only government pages", "Reddit and forums too", "Only your memory"], 1, "Forums are great for real questions. Answers still come only from official pages.")
check('w09-2', 'Test questions are your measuring stick', "Why build the 30 test questions before the app?", ["Recruiters ask for them", "They define what working means", "The LLM needs them to train"], 1, "Without them you can't measure, or prove, that the app gets answers right.")
Q['w09-2'] = [
 dict(q="Why write test questions before building?", a=["Python needs them to install", "Recruiters always ask", "To train the LLM itself", "They define what working means"], ok=3, why="Without them you can't measure accuracy or prove the system works."),
 dict(q="Someone asks, 'Will my visa be cancelled if I work 50 hours?' The app should…", a=["give the rule, refuse advice", "answer yes or no straight", "make its best guess", "ignore the question"], ok=0, why="General rules with sources are fine; individual legal advice is not."),
]
E['w09-2'] = dict(read=0, q="Explain why the evaluation set comes before the app.",
 pts=["The 30 questions with source pages define what a right answer looks like.", "Running them later gives an accuracy number you can show, not just a demo.", "Real, messy questions stop the app from looking better than it is."])

lead('w09-3', 'Spot the pattern first', "Most of solving these is naming the pattern before you type.")
check('w09-3', 'Spot the pattern first', "\"Longest stretch of days where spending stays under $50\". Which pattern?", ["Two pointers from ends", "Sliding window", "Sorting first"], 1, "A best contiguous range with a rule to keep: that's a sliding window.")
check('w09-3', 'Container With Most Water', "Walls 3 and 9 at the ends. Which pointer moves?", ["The 9 side", "The 3 side", "Both sides"], 1, "The short wall limits the water. Only replacing it can make the area bigger.")
check('w09-3', 'A window over negative numbers', "Why can't a sliding window handle [5, −3, 4] for \"sum ≥ target\"?", ["Removing a number can raise the sum", "Negative numbers can't be added", "The list is too short"], 0, "Dropping −3 makes the sum go up, so shrinking no longer always lowers it.")
Q['w09-3'] = [
 dict(q="In Container With Most Water, which pointer do you move?", a=["The taller wall", "The shorter wall", "Both walls", "Always the left"], ok=1, why="Only a taller replacement for the short wall can increase the area."),
 dict(q="'Smallest contiguous subarray with sum ≥ target' suggests…", a=["a binary search", "a stack of sums", "a sliding window", "sorting the array"], ok=2, why="A contiguous range with a grow/shrink condition is a sliding window."),
]
E['w09-3'] = dict(read=2, q="Explain how you decide between two pointers and a sliding window for a new problem.",
 pts=["Sorted input, or pairs compared from both ends: two pointers.", "Best contiguous range that grows and shrinks under a rule: sliding window.", "Say the pattern and its Big O out loud before you code."])
