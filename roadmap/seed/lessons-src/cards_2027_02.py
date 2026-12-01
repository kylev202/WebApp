# February 2027: ML course 1, how LLMs work, first API, stacks, binary search.
C = {}; Q = {}
C['w10-1'] = [
 dict(k='idea', h='A model is a function with knobs', src=0,
  p="Linear regression predicts y from x with f(x) = w·x + b. The **parameters** w and b are the knobs; the training set is a list of (x, y) pairs with known answers.\n\nEvery pair of values (w, b) is one possible model, so you can picture all of them as points on a flat map called **weight space**. Training is a search across that map for the point whose line fits the data best."),
 dict(k='idea', h='The cost function scores a fit', src=3,
  p="The **cost** J(w, b) is the mean squared error: for each example, take the gap between prediction and truth, square it, then average (the course halves it too, to tidy the maths).\n\nSquaring stops positive and negative gaps cancelling and punishes big misses most. For linear regression this cost is a smooth **bowl** with exactly one lowest point, so there are no false bottoms to get stuck in.",
  code='x = np.array([1.0, 2.0, 3.0])\ny = np.array([2.5, 4.5, 6.5])\ndef cost(w, b):\n    err = (w * x + b) - y\n    return (err ** 2).mean() / 2\nround(cost(0, 0), 3), round(cost(2, 0.5), 3)', out=''),
 dict(k='idea', h='Gradient descent walks downhill', src=0,
  p="The **gradient** says which way is uphill and how steep it is. Step the other way:\n- w ← w − α · ∂J/∂w\n- b ← b − α · ∂J/∂b\n\nFor mean squared error the slopes are simple averages: ∂J/∂w = mean((f − y)·x) and ∂J/∂b = mean(f − y). The **learning rate** α sets the step size. Update w and b together, using the old values for both."),
 dict(k='example', h='One step by hand, then a thousand', src=0,
  p="Start at w = 0, b = 0 with α = 0.1. Predictions are all 0, so the errors are −2.5, −4.5 and −6.5. The slope for w is the mean of error × x: (−2.5 − 9 − 19.5) / 3 ≈ −10.33, so w moves up by about 1.03. The slope for b is the mean error, −4.5, so b moves up 0.45.\n\nRepeat a thousand times and the line settles on w = 2, b = 0.5, which fits all three points exactly.",
  code='def step(w, b, a):\n    err = (w * x + b) - y\n    return w - a * (err * x).mean(), b - a * err.mean()\nw, b = step(0, 0, 0.1)\nround(w, 3), round(b, 3), round(cost(w, b), 3)\nfor _ in range(1000):\n    w, b = step(w, b, 0.1)\nround(w, 3), round(b, 3)', out=''),
 dict(k='mistake', h='A learning rate that is too big', src=2,
  p="If α is too large, each step jumps clean over the bottom of the bowl and lands higher up the other side. The cost grows every step until the numbers overflow.\n\nWatch the cost for the first few steps. Falling means fine. Rising means divide α by 3 and try again. Falling very slowly means you can afford a bigger α.",
  code='for a in [0.1, 0.5]:\n    w, b, costs = 0, 0, []\n    for _ in range(4):\n        w, b = step(w, b, a)\n        costs.append(round(float(cost(w, b)), 1))\n    print(a, costs)', out=''),
 dict(k='real', h='Why not just solve it directly', src=3,
  p="For a straight line there's an exact formula for the best w and b, so why bother with steps? Because almost every other model has **no formula**. A neural network's cost has no closed-form answer, so gradient descent is the only way through.\n\nBig models don't even use the whole dataset per step. **Stochastic** gradient descent updates after one example or a small batch: much faster per step, but noisy, so it jiggles around the minimum. Every LLM is trained with a refined version of this.",
  tip="When training stalls, plot cost against step number before changing anything else."),
]
Q['w10-1'] = [
 dict(q="In f(x) = w·x + b, what does training change?", a=["x", "y", "w and b", "The cost formula"], ok=2, why="The data is fixed; training searches for the parameters."),
 dict(q="Why can't gradient descent get stuck in a false bottom on linear regression with squared error?", a=["The learning rate prevents it", "The cost is a bowl with one minimum", "It always starts at zero", "It uses all the data"], ok=1, why="Squared error on a linear model is convex: one global minimum, no local ones."),
 dict(q="The cost goes up every step. The most likely fix is…", a=["a bigger learning rate", "a smaller learning rate", "more data", "remove b"], ok=1, why="Each step is overshooting the bottom."),
 dict(q="Stochastic gradient descent updates after…", a=["the whole dataset", "one example or a small batch", "every 1,000 epochs", "the test set"], ok=1, why="Cheaper, noisier steps; that's how large models are trained."),
]
C['w10-2'] = [
 dict(k='idea', h='Last in, first out', src=0,
  p="A **stack** adds and removes at the same end, the top. Three operations, all O(1):\n- **push**: put an item on top\n- **pop**: take the top item off\n- **peek**: look at the top without removing it\n\nPopping an empty stack is called **underflow**, and it's an error. In Python, `list.pop()` on an empty list raises `IndexError`, so check `if stack:` first."),
 dict(k='idea', h='Use the end of the list', src=0,
  p="A Python list is an array, so the **end** is the cheap place to work. `append(x)` and `pop()` touch only the last slot: O(1).\n\nUsing the front instead, with `insert(0, x)` and `pop(0)`, shifts every other item along: O(n) each time. Same behaviour, but a stack of a million items becomes a million times slower per operation.",
  code='stack = []\nfor ch in "abc":\n    stack.append(ch)  # push\nstack[-1]       # peek\nstack.pop()\nstack', out=''),
 dict(k='example', h='Valid Parentheses, traced', src=1,
  p="Push every opening bracket. On a closing bracket, the top of the stack must be its partner; pop it. At the end the stack must be empty.\n\nTrace `([])`: push `(`, push `[`, then `]` matches `[` and pops it, `)` matches `(` and pops it. Empty, so it's valid. For `(]`, the top is `(` when `]` arrives: invalid.",
  code='def is_valid(s):\n    pair = {")": "(", "]": "[", "}": "{"}\n    stack = []\n    for ch in s:\n        if ch in pair:\n            if not stack or stack.pop() != pair[ch]:\n                return False\n        else:\n            stack.append(ch)\n    return not stack\n\ntests = ["([])", "(]", ")(", "(("]\n[is_valid(s) for s in tests]', out=''),
 dict(k='example', h='Min Stack in O(1)', src=2,
  p="Scanning for the minimum would be O(n). Instead, keep a **second stack** where each level stores the minimum of everything at or below it. Push and pop both stacks together.\n\nWhen you pop, the old minimum is waiting underneath, so `get_min` is always just a peek. You spend O(n) extra memory to make every operation O(1).",
  code='class MinStack:\n    def __init__(self):\n        self.s, self.mins = [], []\n    def push(self, x):\n        self.s.append(x)\n        self.mins.append(min(x, self.mins[-1]) if self.mins else x)\n    def pop(self):\n        self.mins.pop()\n        return self.s.pop()\n    def get_min(self):\n        return self.mins[-1]\n\nms = MinStack()\nfor v in [5, 3, 7, 2]:\n    ms.push(v)\nms.get_min()\nms.pop()\nms.get_min()', out=''),
 dict(k='mistake', h='Forgetting the two empty cases', src=1,
  p="Bracket bugs almost always live in two places:\n- A closing bracket arrives when the stack is **empty**, as in `)(`. Without the `not stack` check, `pop()` crashes.\n- Openings are left over at the end, as in `((`. Returning `True` after the loop without checking the stack accepts it.\n\nThe trace above runs both on purpose. Add them to your own tests every time."),
 dict(k='real', h='Stacks you already use', src=0,
  p="- **Function calls**: Python keeps a call stack. Each call pushes a frame; each return pops one. Recursion that never stops overflows it, and Python stops at about 1,000 levels with `RecursionError`.\n- **Undo**: each edit is pushed; undo pops the latest.\n- **Parsing**: checking that an LLM's JSON output is well-formed is bracket matching.\n- **Depth-first search**: you'll use an explicit stack for graphs in July."),
]
Q['w10-2'] = [
 dict(q="Which Python list methods give stack behaviour in O(1)?", a=["insert(0) and pop(0)", "append() and pop()", "sort() and pop()", "add() and remove()"], ok=1, why="Both work at the end of the array, so nothing shifts."),
 dict(q="For \")(\", a bracket checker without the empty-stack check would…", a=["return True", "crash on pop()", "return False correctly", "loop forever"], ok=1, why="The first character is a closer and the stack is empty."),
 dict(q="How does Min Stack return the minimum in O(1)?", a=["It sorts on every push", "It keeps a parallel stack of minimums", "It scans the stack", "It uses a heap"], ok=1, why="Each level stores the minimum so far; get_min is a peek."),
 dict(q="Deep recursion in Python fails with RecursionError because…", a=["the heap is full", "the call stack has too many frames", "lists are too long", "of a syntax error"], ok=1, why="Every call pushes a frame; Python caps the depth at about 1,000."),
]
C['w11-1'] = [
 dict(k='idea', h='Many inputs, one dot product', src=0,
  p="With several features, the prediction multiplies each feature by its own weight and adds them up, plus b: f(x) = w · x + b.\n\nA neat trick removes b: add a **dummy feature** that is always 1. Its weight plays the role of b, so the whole model is one dot product. For all rows at once, `X @ w + b` gives every prediction in a single line.",
  code='X = np.array([[2104, 5], [1416, 3], [852, 2]])   # size (sq ft), bedrooms\nw = np.array([0.1, 4.0])\nb = 80\nX @ w + b', out=''),
 dict(k='idea', h='The whole gradient in one line', src=0,
  p="The loop version updates each weight separately. The vectorised version does them all:\n- errors: `err = X @ w + b - y`\n- slope for every weight: `X.T @ err / m`\n- slope for b: `err.mean()`\n\n`X.T @ err` multiplies each feature column by the errors and sums, which is exactly the per-weight formula from last week, run for all features at once.",
  code='y = np.array([460, 232, 178])\nerr = X @ w + b - y\nX.T @ err / len(y)\nerr.mean()', out=''),
 dict(k='idea', h='Why unscaled features zig-zag', src=1,
  p="House size runs into the thousands; bedrooms run from 1 to 5. A small change in the size weight moves predictions a lot, while the bedroom weight barely matters. The cost bowl becomes a **long, thin valley**.\n\nGradient descent always steps straight downhill, which in a thin valley points mostly across it, not along it. It bounces side to side and crawls. Scaled features make the bowl round, so downhill points at the minimum."),
 dict(k='example', h='Count the steps', src=2,
  p="Same data, same finish line (cost within 1% of the best possible), two runs:\n- raw features need a tiny learning rate, or the size weight blows up\n- **standardised** features (each column minus its mean, divided by its standard deviation) can take a normal one\n\nThe raw run is still crawling after half a million steps. The step counts below are the point of the lesson. Run your own version and write the two numbers down.",
  code='Xh = np.array([[2104, 5], [1416, 3], [1534, 3], [852, 2], [1940, 4]], float)\nyh = np.array([460, 232, 315, 178, 400], float)\ndef steps_to_fit(X, y, a, limit=500_000):\n    A = np.c_[X, np.ones(len(y))]\n    best = np.mean((A @ np.linalg.lstsq(A, y, rcond=None)[0] - y) ** 2) / 2\n    w, b = np.zeros(X.shape[1]), 0.0\n    for i in range(limit):\n        err = X @ w + b - y\n        if (err ** 2).mean() / 2 <= best * 1.01:\n            return i\n        w, b = w - a * X.T @ err / len(y), b - a * err.mean()\n    return f"over {limit:,}"\nXs = (Xh - Xh.mean(0)) / Xh.std(0)\nf"raw: {steps_to_fit(Xh, yh, 3e-7)} steps"\nf"scaled: {steps_to_fit(Xs, yh, 0.3)} steps"', out=''),
 dict(k='mistake', h='Scaling with the test data mixed in', src=3,
  p="Compute the mean and standard deviation on the **training set only**, then apply those same two numbers to validation and test data.\n\nIf you scale using all the data first, facts about the test set leak into training, and your test score looks better than it will be on truly new data. The same rule holds for every preprocessing step that learns something from the data."),
 dict(k='real', h='Penalties need features on one scale', src=3,
  p="With many features, some irrelevant ones will look useful by pure chance, and the model **overfits**. The usual fix (next week) is **regularisation**: add a penalty for large weights.\n\nThat penalty treats every weight the same. If one feature is in metres and another in millimetres, their weights live on different scales and the penalty hits them unfairly. Scaling first is what makes the penalty mean something.",
  tip="In scikit-learn, put the scaler and the model in one Pipeline so the scaler is always fitted on training data only."),
]
Q['w11-1'] = [
 dict(q="Feature A ranges 0–2000, feature B 0–5. Without scaling, gradient descent tends to…", a=["converge faster", "zig-zag and take many more steps", "ignore A", "crash immediately"], ok=1, why="The cost surface is a long thin valley, so steepest descent bounces across it."),
 dict(q="In `X.T @ err / m`, each entry of the result is…", a=["one prediction", "the slope for one weight", "the cost", "one row of X"], ok=1, why="It sums each feature column times the errors: one slope per weight."),
 dict(q="Fit the scaler on…", a=["all data including test", "training data only", "test data only", "each row separately"], ok=1, why="Otherwise test information leaks into training."),
 dict(q="After standardising, each feature has…", a=["values 0 to 1", "mean 0 and standard deviation 1", "no negatives", "the same values"], ok=1, why="Subtract the mean, divide by the standard deviation."),
]
C['w11-2'] = [
 dict(k='idea', h='A language model predicts what comes next', src=3,
  p="A **language model** assigns a probability to every possible next piece of text, given the text so far. The oldest version just counts: in a big corpus, how often does each word follow \"the\"?\n\nA counting model like this, called an **n-gram** model, only looks at the last one or two words. An LLM does the same job, predicting the next token, but with a neural network that reads the whole context.",
  code='from collections import Counter, defaultdict\ntext = "the cat sat on the mat the cat ate the fish".split()\nnext_counts = defaultdict(Counter)\nfor a, b in zip(text, text[1:]):\n    next_counts[a][b] += 1\nc = next_counts["the"]\n{w: round(n / sum(c.values()), 2) for w, n in c.items()}', out=''),
 dict(k='idea', h='Text becomes tokens', src=1,
  p="LLMs don't read letters or whole words. They read **tokens**: common words, word pieces and symbols, each mapped to a number. In English a token is about 4 characters, roughly three quarters of a word. Vietnamese and many other languages need more tokens for the same meaning.\n\nPrices, speed and limits are all counted in tokens. That matters for Project 1, which answers in English and Vietnamese."),
 dict(k='idea', h='The context window is all it sees', src=0,
  p="The model's only input is the **context window**: system prompt, your question, any documents you paste in, and the conversation so far. It has no other memory of you.\n\nThe counting model saw one previous word; an LLM can see hundreds of thousands of tokens. Still, anything outside the window doesn't exist for it. That's why Project 1 retrieves the right source passages and puts them **into** the context."),
 dict(k='example', h='Temperature reshapes the odds', src=0,
  p="The model outputs a score for each token, and **softmax** turns scores into probabilities. Temperature divides the scores first:\n- low temperature sharpens the gaps, so the top token nearly always wins\n- high temperature flattens them, so unlikely tokens get picked more\n\nTemperature 0 means always take the top token. Use it when you need the same answer every time, such as in tests.",
  code='def softmax(z, t):\n    e = np.exp(np.array(z) / t)\n    return (e / e.sum()).round(2)\nscores = [2.0, 1.0, 0.1]\nfor t in [0.5, 1.0, 2.0]:\n    print(t, softmax(scores, t))', out=''),
 dict(k='mistake', h='Fluent is not the same as true', src=2,
  p="Training rewards text that is **likely**, not text that is checked. When the model doesn't know, the likeliest continuation is still a confident-sounding answer, and you get a hallucination.\n\nThe fixes are about the input and the rules, not the temperature: give the model the source text, tell it to answer only from that text, ask it to cite, and allow it to say \"I don't know\". That's the engine behind both of your projects."),
 dict(k='real', h='Perplexity: how surprised the model is', src=3,
  p="How do you compare two language models? Give each a sentence it hasn't seen and measure how much probability it gave to the words that actually came next. **Perplexity** turns that into one number: roughly, how many choices the model was torn between at each step.\n\nLower is better. A model with perplexity 2 on a sentence was, on average, choosing between 2 equally likely words.",
  code='p_next = [0.5, 0.5, 0.25, 1.0]   # probability given to each real next word\nround(np.exp(-np.mean(np.log(p_next))), 2)', out=''),
]
Q['w11-2'] = [
 dict(q="An LLM \"hallucinates\" mainly because…", a=["it's broken", "it predicts likely text, not checked facts", "temperature is 0", "the context window is empty"], ok=1, why="Likely-sounding text is what training rewards."),
 dict(q="You want the same answer every time for a test. Set temperature to…", a=["0", "1", "2", "It doesn't matter"], ok=0, why="Temperature 0 always picks the top token."),
 dict(q="Raising temperature makes the probabilities…", a=["sharper", "flatter", "all zero", "unchanged"], ok=1, why="Dividing scores by a bigger number shrinks the gaps between them."),
 dict(q="Model A has perplexity 12 on a test text, model B has 30. Which predicts that text better?", a=["A", "B", "Neither", "Can't tell"], ok=0, why="Lower perplexity means less surprise at the real next words."),
]
C['w11-3'] = [
 dict(k='idea', h='Reverse Polish Notation', src=1,
  p="In **RPN** the operator comes after its two numbers, so no brackets are ever needed. \"2 1 + 3 *\" means (2 + 1) × 3.\n\nEvaluate it with a stack: a number is pushed; an operator pops two numbers, applies itself, and pushes the result. At the end exactly one number is left, and that's the answer.",
  code='def eval_rpn(tokens):\n    st = []\n    for t in tokens:\n        if t in "+-*/":\n            b, a = st.pop(), st.pop()\n            st.append({"+": a + b, "-": a - b, "*": a * b, "/": int(a / b)}[t])\n        else:\n            st.append(int(t))\n    return st[0]\n\neval_rpn("2 1 + 3 *".split())\neval_rpn("4 13 5 / +".split())', out=''),
 dict(k='idea', h='The monotonic stack', src=0,
  p="Daily Temperatures asks, for each day, how long until a warmer one. Keep a stack of **days still waiting** for their answer. Their temperatures always fall from bottom to top, which is why it's called **monotonic**.\n\nWhen a warmer day arrives, it answers every cooler day on top: pop each one and record the gap. Then push today, which now waits too."),
 dict(k='example', h='Daily Temperatures, traced', src=0,
  p="For [73, 74, 75, 71, 69, 72, 76, 73]: 74 answers 73 at once (1 day). 71 and 69 wait under 75. Then 72 answers 69 (1 day) and 71 (2 days). 76 answers 72 and 75. Nothing is warmer than 76 or the last 73, so they stay 0.\n\nIt looks like a loop inside a loop, but each day is pushed once and popped at most once: at most 2n operations in total, so **O(n)**.",
  code='def daily(temps):\n    ans, st = [0] * len(temps), []\n    for i, t in enumerate(temps):\n        while st and temps[st[-1]] < t:\n            j = st.pop()\n            ans[j] = i - j\n        st.append(i)\n    return ans\n\ndaily([73, 74, 75, 71, 69, 72, 76, 73])', out=''),
 dict(k='mistake', h='Operand order and division', src=1,
  p="For \"4 2 -\", the **first** pop gives 2 and the second gives 4, so the answer is 4 − 2, not 2 − 4. Pop into `b` first, then `a`.\n\nDivision has a second trap. The problem wants truncation toward zero, but Python's `//` rounds down. For −7 / 2, `//` gives −4 while the expected answer is −3. Use `int(a / b)`.",
  code='-7 // 2, int(-7 / 2)', out=''),
 dict(k='real', h='Where these patterns come back', src=2,
  p="- Calculators and compilers turn normal maths like 3 × (2 + 1) into RPN first, then evaluate it with a stack, exactly as above.\n- \"Next greater element\" problems (stock prices, histogram rectangles, sunset views) are all monotonic stacks.\n- The **pushed once, popped once** argument is called aggregate analysis. It's how you prove a nested-looking loop is really O(n), and interviewers expect you to say it."),
]
Q['w11-3'] = [
 dict(q="\"4 2 - 3 *\" in RPN equals…", a=["6", "-2", "10", "2"], ok=0, why="(4 − 2) × 3 = 6."),
 dict(q="Daily Temperatures with a monotonic stack is O(n) because…", a=["the while loop never runs", "each index is pushed once and popped at most once", "it sorts first", "it uses a hash map"], ok=1, why="At most 2n stack operations over the whole run."),
 dict(q="In Python, -7 // 2 is…", a=["-3", "-4", "-3.5", "3"], ok=1, why="// rounds down (toward minus infinity)."),
 dict(q="When an operator pops two numbers, the first pop is…", a=["the left operand", "the right operand", "either", "the result"], ok=1, why="The right operand was pushed last, so it comes off first."),
]
C['w12-1'] = [
 dict(k='idea', h='Sigmoid turns a score into a probability', src=1,
  p="Logistic regression computes a score z = w · x + b, then squashes it with the **sigmoid** σ(z) = 1 / (1 + e^−z) into a number between 0 and 1: the probability of \"yes\".\n\nA score of 0 gives exactly 0.5. Big positive scores approach 1; big negative ones approach 0. The line where z = 0 is the **decision boundary**: one side predicts yes, the other no.",
  code='def sigmoid(z):\n    return 1 / (1 + np.exp(-z))\nsigmoid(np.array([-4, -1, 0, 1, 4])).round(3)', out=''),
 dict(k='idea', h='Log loss punishes confident mistakes', src=0,
  p="For classification the cost is **log loss**: −log(p) when the true answer is yes, −log(1 − p) when it's no.\n\nPredict 0.9 for a real yes and the loss is small. Predict 0.01 for a real yes and it's huge. Being confidently wrong costs far more than being unsure, which pushes the model to be honest about its uncertainty.",
  code='def log_loss(p, y):\n    return -np.log(p) if y == 1 else -np.log(1 - p)\n[round(float(log_loss(p, 1)), 2) for p in [0.9, 0.5, 0.1, 0.01]]', out=''),
 dict(k='idea', h='Overfitting: memorising, not learning', src=2,
  p="A model can be so flexible that it fits the noise in its training data as well as the pattern. Training error drops to nearly zero, but predictions on new data get worse. That's **overfitting**.\n\nYou can only see it on data the model didn't train on. Hold back a **validation set**, or with little data use **k-fold cross-validation**: split into k parts, train on k − 1, test on the last, and rotate so every part takes a turn."),
 dict(k='example', h='Ten points, three models', src=3,
  p="Ten noisy points from a gentle curve. Fit polynomials of degree 1, 3 and 9, then score each on fresh points from the same curve.\n\nDegree 1 is too stiff and misses the curve everywhere: **underfitting**. Degree 9 passes through all ten training points, so its training error is almost zero, yet on new points it's over 3 times worse than degree 3. Lower training error didn't mean a better model.",
  code='rng = np.random.default_rng(0)\nx = np.linspace(0, 1, 10); y = np.sin(2 * x) + rng.normal(0, 0.1, 10)\nxt = np.linspace(0.05, 0.95, 50); yt = np.sin(2 * xt)\nfor d in [1, 3, 9]:\n    c = np.polyfit(x, y, d)\n    tr = np.mean((np.polyval(c, x) - y) ** 2)\n    te = np.mean((np.polyval(c, xt) - yt) ** 2)\n    print(f"degree {d}: train {tr:.4f}, test {te:.4f}")', out=''),
 dict(k='idea', h='Regularisation: pay for big weights', src=0,
  p="Change the goal from \"fit the data\" to **fit the data plus a penalty for complexity**: cost = loss + λ · Σw². Wild curves need huge weights, so they now cost something.\n\nλ sets the trade-off. 0 means no penalty; too big and the model flattens into underfitting. A penalty on Σ|w| instead tends to push some weights to **exactly zero**, which quietly drops useless features.",
  code='def ridge(x, y, d, lam):\n    A = np.vander(x, d + 1)\n    return np.linalg.solve(A.T @ A + lam * np.eye(d + 1), A.T @ y)\nfor lam in [0, 1e-3]:\n    c = ridge(x, y, 9, lam)\n    te = np.mean((np.vander(xt, 10) @ c - yt) ** 2)\n    print(f"lambda {lam}: test {te:.4f}")', out=''),
 dict(k='mistake', h='Tuning on the test set', src=3,
  p="If you try ten values of λ and keep whichever scores best on the test set, the test set has become part of training. Its score is now optimistic.\n\nUse three splits: **train** to fit, **validation** to choose λ, degree and features, and **test** exactly once, at the end, to report the number you'd quote in your README.",
  tip="Write the test score down the first time you compute it, and don't change the model after seeing it."),
]
Q['w12-1'] = [
 dict(q="sigmoid(0) equals…", a=["0", "0.5", "1", "Undefined"], ok=1, why="1 / (1 + e⁰) = 1 / 2."),
 dict(q="Training error 0.1%, validation error 30%. This is…", a=["underfitting", "overfitting", "a good fit", "a data leak"], ok=1, why="It fits the training data far better than new data."),
 dict(q="Predicting p = 0.01 for an example whose true label is 1 gives log loss of about…", a=["0.01", "0.1", "4.6", "0"], ok=2, why="−ln(0.01) ≈ 4.6, a heavy penalty for confident error."),
 dict(q="You picked λ by checking which value scored best on the test set. The problem is…", a=["nothing", "the test score is now optimistic", "λ must be 0", "the model can't train"], ok=1, why="Choosing with the test set makes it part of training; use a validation set."),
]
C['w12-2'] = [
 dict(k='idea', h="A request's path through FastAPI", src=0,
  p="The client sends an HTTP request: a method (GET, POST), a path, headers and maybe a JSON body. Then:\n- **uvicorn**, the server, receives it and hands it to FastAPI\n- **middleware** runs first, around everything else\n- **routing** matches the method and path to your function\n- **dependencies** run, Pydantic **validates** the input\n- your function returns, and FastAPI turns the result into a JSON response with a status code"),
 dict(k='example', h='A minimal app', src=0,
  p="Decorators map a method and path to a function. Type hints do double duty: they validate input and generate the documentation at /docs.\n\nHere `item_id: int` means `/items/abc` is rejected before your code runs, and the `Item` model means a POST body without a `name` is rejected too.",
  code='from fastapi import FastAPI\nfrom pydantic import BaseModel\n\napp = FastAPI()\n\nclass Item(BaseModel):\n    name: str\n    price: float\n\n@app.get("/items/{item_id}")\ndef read_item(item_id: int):\n    return {"id": item_id}\n\n@app.post("/items")\ndef create_item(item: Item):\n    return {"saved": item.name}\n\n# run:  uvicorn main:app --reload'),
 dict(k='idea', h='Middleware and dependencies', src=1,
  p="**Middleware** wraps every request: code before `call_next` runs on the way in, code after it runs on the way out. Use it for logging and timing.\n\nA **dependency** is a function FastAPI calls for you before an endpoint, declared with `Depends`. Use it for things specific endpoints need: the current user, a database session, a settings object. Endpoints stay short, and tests can swap a dependency for a fake.",
  code='import time\nfrom fastapi import Depends, Request\n\n@app.middleware("http")\nasync def timer(request: Request, call_next):\n    start = time.perf_counter()\n    response = await call_next(request)\n    print(request.url.path, round(time.perf_counter() - start, 3))\n    return response\n\ndef get_settings():\n    return {"max_len": 500}\n\n@app.get("/limits")\ndef limits(settings: dict = Depends(get_settings)):\n    return settings'),
 dict(k='idea', h='Status codes tell the client what happened', src=3,
  p="- **200** OK, **201** created\n- **404** not found: no route or no such item\n- **422** your input failed validation. FastAPI sends this automatically, with the field that failed\n- **500** your code crashed\n- **502/503** something you depend on failed or is busy\n\nThe 4xx codes mean \"the client should change the request\". The 5xx codes mean \"the server has a problem; trying again later might work\"."),
 dict(k='mistake', h='A network call is not a function call', src=3,
  p="A local function either returns or raises. A request over a network can also **time out**, and then you don't know whether the server did the work.\n\nRetrying a timed-out request is the normal fix, but if it was \"charge the card\" or \"save this message\", a retry may do it twice. Design writes so that repeating them is safe (**idempotent**), for example with a request ID the server checks. GET should never change anything."),
 dict(k='real', h='Your API is a promise to clients', src=0,
  p="Once a frontend or another service calls your endpoint, its request and response shapes are a **contract**. Servers and clients get upgraded at different times, so old clients will keep sending old requests to your new server.\n\nSafe changes: add new optional fields, add new endpoints. Breaking changes: rename or remove a field, or make an optional field required. The generated /docs page is that contract, written down for you."),
]
Q['w12-2'] = [
 dict(q="Which part rejects a POST whose body is missing a required field?", a=["uvicorn", "Pydantic validation, with a 422", "The browser", "Middleware"], ok=1, why="The request model is checked before your function runs."),
 dict(q="Middleware runs…", a=["only on errors", "before routing and after your function returns", "once at startup", "only for GET"], ok=1, why="It wraps every request, in and out."),
 dict(q="A request to save a message timed out. Why is a blind retry risky?", a=["Retries are slow", "The first request may have succeeded, so it could save twice", "HTTP forbids retries", "The server forgets everything"], ok=1, why="A timeout doesn't tell you whether the work happened; make writes idempotent."),
 dict(q="Which change can break existing clients?", a=["Adding an optional response field", "Adding a new endpoint", "Renaming a field in the response", "Adding a log line"], ok=2, why="Old clients still look for the old name."),
]
C['w12-3'] = [
 dict(k='idea', h='Halve the search space', src=0,
  p="On sorted data, look at the middle. If the target is bigger, everything to the left is ruled out; if smaller, everything to the right. Each check throws away half of what's left.\n\nThat's **O(log n)**: a million items need about 20 checks, a billion about 30.",
  code='def search(nums, t):\n    lo, hi = 0, len(nums) - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        if nums[mid] == t:\n            return mid\n        if nums[mid] < t:\n            lo = mid + 1\n        else:\n            hi = mid - 1\n    return -1\n\nsearch([2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23)', out=''),
 dict(k='idea', h='Prove it with one sentence', src=1,
  p="Binary search is famous for bugs, so state a **loop invariant**: if the target is in the list, it's somewhere in nums[lo..hi].\n- **Start**: lo and hi cover the whole list, so it's true\n- **Each step**: you only discard a half that can't contain the target, so it stays true\n- **End**: if lo passes hi, the range is empty, so the target isn't there\n\nEvery `+ 1` and `- 1` in the code exists to keep that sentence true."),
 dict(k='example', h='Searching for 23, step by step', src=1,
  p="In [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]:\n- lo 0, hi 9, mid 4 holds 16. Too small, so lo = 5\n- lo 5, hi 9, mid 7 holds 56. Too big, so hi = 6\n- lo 5, hi 6, mid 5 holds **23**. Found\n\nThree checks for ten items.",
  code='nums, t, lo, hi = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91], 23, 0, 9\nwhile lo <= hi:\n    mid = (lo + hi) // 2\n    print(lo, hi, mid, nums[mid])\n    if nums[mid] == t: break\n    if nums[mid] < t: lo = mid + 1\n    else: hi = mid - 1', out=''),
 dict(k='example', h='A sorted 2D matrix is one long list', src=2,
  p="If each row starts after the previous row ends, the matrix is a sorted list folded into rows. Position k in that list sits at row `k // cols`, column `k % cols`.\n\nRun normal binary search over 0 to rows × cols − 1 and convert each mid. O(log(m·n)), with no extra memory.",
  code='def search_matrix(m, t):\n    rows, cols = len(m), len(m[0])\n    lo, hi = 0, rows * cols - 1\n    while lo <= hi:\n        mid = (lo + hi) // 2\n        v = m[mid // cols][mid % cols]\n        if v == t: return True\n        if v < t: lo = mid + 1\n        else: hi = mid - 1\n    return False\n\nM = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]\nsearch_matrix(M, 3), search_matrix(M, 13)', out=''),
 dict(k='mistake', h='Where the infinite loops come from', src=1,
  p="With `while lo <= hi`, writing `hi = mid` instead of `hi = mid - 1` can loop forever: when lo == hi == mid, nothing changes.\n\nPick one style and keep all of it:\n- **hi inclusive**: `while lo <= hi`, move to `mid ± 1`\n- **hi exclusive**: start with `hi = len(nums)`, `while lo < hi`, set `hi = mid`\n\nMixing pieces of both is the classic bug.",
  tip="Test with a 1-item list, a 2-item list and a target that's missing; most off-by-one bugs show up there."),
 dict(k='real', h='Halving is how databases find rows', src=0,
  p="Python's `bisect` module gives you binary search on sorted lists for free.\n\nDatabase indexes use the same idea at a bigger scale. A **B-tree** index keeps keys sorted in disk-sized pages, and each level narrows the search to one child page. Three or four levels can index millions of rows, so finding one row takes a handful of page reads instead of scanning the table."),
]
Q['w12-3'] = [
 dict(q="Binary search over 1,000,000 sorted items needs at most about…", a=["1,000 checks", "100 checks", "20 checks", "2 checks"], ok=2, why="log₂(1,000,000) ≈ 20."),
 dict(q="With hi inclusive, the loop condition is…", a=["lo < hi", "lo <= hi", "lo != hi", "hi > 0"], ok=1, why="When lo == hi there is still one item to check."),
 dict(q="The invariant \"if the target exists, it's in nums[lo..hi]\" tells you that when lo > hi…", a=["the target is at lo", "the target isn't in the list", "you should restart", "hi is the answer"], ok=1, why="The range that must contain it is empty."),
 dict(q="In a 3×4 matrix treated as one list, index 7 is at…", a=["row 1, column 3", "row 2, column 1", "row 1, column 2", "row 0, column 7"], ok=0, why="7 // 4 = 1, 7 % 4 = 3."),
]
C['w13-3'] = [
 dict(k='idea', h='One endpoint, two shapes', src=0,
  p="POST /ask takes `{\"question\": \"...\"}` and returns `{\"answer\": \"...\"}`. Define both shapes as Pydantic models.\n\nFastAPI then rejects bad input with a 422 before your code runs, documents both shapes at /docs, and guarantees your response has the field the frontend expects. Limit the question length too: it stops someone sending a novel and running up your bill.",
  code='from fastapi import FastAPI\nfrom pydantic import BaseModel, Field\n\nclass AskIn(BaseModel):\n    question: str = Field(min_length=1, max_length=1000)\n\nclass AskOut(BaseModel):\n    answer: str\n\napp = FastAPI()'),
 dict(k='example', h='Call the model with the official SDK', src=1,
  p="Create **one client** when the app starts, not one per request. It reads `ANTHROPIC_API_KEY` from the environment.\n\nThe response holds a list of content blocks; keep the text ones. Check `stop_reason` too: `\"refusal\"` means the model declined, and `\"max_tokens\"` means the answer was cut off. Both are things your API should report honestly, not hide.",
  code='import anthropic\nclient = anthropic.Anthropic(timeout=30.0, max_retries=2)\n\n@app.post("/ask", response_model=AskOut)\ndef ask(body: AskIn):\n    msg = client.messages.create(\n        model="claude-opus-5-5",\n        max_tokens=2000,\n        messages=[{"role": "user", "content": body.question}],\n    )\n    if msg.stop_reason == "refusal":\n        return AskOut(answer="Sorry, I can\'t help with that.")\n    text = "".join(b.text for b in msg.content if b.type == "text")\n    return AskOut(answer=text)'),
 dict(k='idea', h='Keep secrets out of git', src=2,
  p="Put the key in a `.env` file, load it with python-dotenv, and add `.env` to `.gitignore` **before your first commit**. Commit a `.env.example` with the variable name and no value, so others know what to set.\n\nA key pushed to GitHub, even for a minute, must be treated as stolen: bots scan public repos constantly. Revoke it in the console first, then clean up the repo.",
  code='# .env           (never committed)\nANTHROPIC_API_KEY=sk-ant-...\n\n# .gitignore\n.env\n\n# main.py, at the top\nfrom dotenv import load_dotenv\nload_dotenv()'),
 dict(k='mistake', h='Assuming the call always works', src=1,
  p="The LLM is a remote service, and remote calls fail: the network drops, you hit a rate limit, the service is busy. The SDK already retries some of these with backoff; set `timeout` and `max_retries` so a stuck call can't hang your endpoint.\n\nWhen it still fails, catch the SDK's error classes and return a clear **503** or **502**, not a crash and a stack trace.",
  code='from fastapi import HTTPException\n\ntry:\n    msg = client.messages.create(...)\nexcept anthropic.RateLimitError:\n    raise HTTPException(503, "Busy, try again shortly")\nexcept anthropic.APIConnectionError:\n    raise HTTPException(502, "Could not reach the model")\nexcept anthropic.APIStatusError as e:\n    raise HTTPException(502, f"Model error {e.status_code}")'),
 dict(k='real', h='Wrap the model behind one function', src=0,
  p="Put the SDK call in one function, such as `generate(question) -> str`, and have the endpoint call that. Two payoffs:\n- **Tests** can replace `generate` with a fake that returns a fixed string, so they run instantly, cost nothing and never flake\n- Changing model, prompt or provider later touches one function, not every endpoint\n\nIn April you'll test Project 1 properly, and this seam is what makes that possible."),
]
Q['w13-3'] = [
 dict(q="Where should the API key live?", a=["In main.py", "In a .env file that git ignores", "In the README", "In the request body"], ok=1, why="Out of the code and out of git."),
 dict(q="You accidentally pushed a key to GitHub. First step?", a=["Delete the commit", "Revoke the key in the provider's console", "Make the repo private", "Wait and see"], ok=1, why="Assume it's already been copied; revoking is the only real fix."),
 dict(q="The model call raises a connection error. Your endpoint should return…", a=["200 with an empty answer", "a 5xx such as 502 with a clear message", "422", "the stack trace"], ok=1, why="It's a server-side dependency failure, not the client's fault."),
 dict(q="Why create the SDK client once at startup?", a=["It's required by FastAPI", "It reuses connections and settings instead of rebuilding them every request", "Clients expire after one use", "It hides the key"], ok=1, why="One client per app is cheaper and keeps timeout and retry settings in one place."),
]
C['w13-4'] = [
 dict(k='idea', h='Search the answer, not the array', src=2,
  p="Binary search works on anything with a **yes/no line**: a run of \"no\" followed by a run of \"yes\". You don't need a sorted list, just a question whose answer flips once.\n\nKoko Eating Bananas: \"can she finish in h hours at speed k?\" is no for small k and yes from some k onwards. Binary search k from 1 to the biggest pile and find the first yes."),
 dict(k='example', h='Koko Eating Bananas', src=0,
  p="Piles [3, 6, 7, 11], h = 8. At speed k, a pile p takes ⌈p / k⌉ hours. Check the middle speed: if it finishes in time, the answer is this speed or slower (`hi = mid`); if not, it must be faster (`lo = mid + 1`).\n\nEach check is O(n), and there are log(max pile) checks: **O(n log m)**. Trying every speed in turn would be O(n·m).",
  code='def min_speed(piles, h):\n    lo, hi = 1, max(piles)\n    while lo < hi:\n        mid = (lo + hi) // 2\n        hours = sum((p + mid - 1) // mid for p in piles)\n        if hours <= h:\n            hi = mid\n        else:\n            lo = mid + 1\n    return lo\n\nmin_speed([3, 6, 7, 11], 8)\nmin_speed([30, 11, 23, 4, 20], 5)', out=''),
 dict(k='idea', h='A rotated array has one sorted half', src=1,
  p="[4, 5, 6, 7, 0, 1, 2] is a sorted list turned around. Compare the middle with the **right end**:\n- nums[mid] > nums[hi]: the drop is somewhere to the right, so the minimum is right of mid (`lo = mid + 1`)\n- otherwise mid to hi is sorted, so the minimum is at mid or to its left (`hi = mid`)\n\nThe range keeps the minimum inside it the whole time, and it ends when lo == hi."),
 dict(k='example', h='Find Minimum in Rotated Sorted Array', src=1,
  p="Trace [4, 5, 6, 7, 0, 1, 2]: mid 3 holds 7, bigger than 2, so lo = 4. Then mid 5 holds 1, not bigger than 2, so hi = 5. Then mid 4 holds 0, not bigger than 1, so hi = 4. Now lo == hi == 4, which holds **0**.",
  code='def find_min(nums):\n    lo, hi = 0, len(nums) - 1\n    while lo < hi:\n        mid = (lo + hi) // 2\n        if nums[mid] > nums[hi]:\n            lo = mid + 1\n        else:\n            hi = mid\n    return nums[lo]\n\nfind_min([4, 5, 6, 7, 0, 1, 2]), find_min([11, 13, 15, 17])', out=''),
 dict(k='mistake', h='Boundary searches use lo < hi', src=2,
  p="Both problems search for a **boundary**, not an exact value, so the answer might be mid itself. That's why they use `hi = mid` (keep mid) and `while lo < hi` (stop when one candidate is left). With `lo <= hi` and `hi = mid`, the loop never ends.\n\nOne more trap: hours must round **up**. `(p + k - 1) // k` is ceiling division with whole numbers; plain `p // k` makes every speed look faster than it is.",
  tip="Before coding, write the yes/no question in one line, and say which side of the line you're returning."),
]
Q['w13-4'] = [
 dict(q="Why can Koko Eating Bananas use binary search?", a=["The piles are sorted", "If speed k works, every faster speed works too", "h is small", "It can't"], ok=1, why="The yes/no answer flips once as k grows."),
 dict(q="In [4,5,6,7,0,1,2], nums[mid] = 7 > nums[hi] = 2. The minimum is…", a=["to the left of mid", "at mid", "to the right of mid", "at index 0"], ok=2, why="The drop must be in the right half."),
 dict(q="A boundary search sets hi = mid. The loop condition should be…", a=["lo <= hi", "lo < hi", "lo != 0", "hi > mid"], ok=1, why="With <= and hi = mid, lo == hi == mid repeats forever."),
 dict(q="Hours to eat a pile of 7 at speed 3 is…", a=["2", "3", "2.33", "1"], ok=1, why="Ceiling of 7 / 3 is 3; she can't start another pile in the same hour."),
]

# ---------- /teach layer (round 6, content.md): openers, checks, Your turn cards, fixed quizzes, explain it back ----------
ROTATE_QUIZ = True
lead('w10-1', 'A model is a function with knobs', "Picture a radio with two dials: turn them until the music is clear.")
check('w10-1', 'A model is a function with knobs', "f(x) = 2x + 1. What does the model predict for x = 3?", ["6", "7", "5"], 1, "2 × 3 + 1 = 7.")
check('w10-1', 'The cost function scores a fit', "Errors are 1, −1 and 2. What's the mean squared error (without halving)?", ["2", "0.67", "6"], 0, "Square them: 1, 1, 4. Their mean is 6 / 3 = 2.")
check('w10-1', 'Gradient descent walks downhill', "∂J/∂w is positive. Which way does w move?", ["Up", "Down", "It stays"], 1, "w ← w − α · (positive), so w goes down.")
check('w10-1', 'A learning rate that is too big', "Cost for the first steps: 10, 14, 25, 61. What do you change?", ["Make α smaller", "Make α bigger", "Add more data"], 0, "Rising cost means the steps overshoot the bottom, so shrink α.")
try_after('w10-1', 'One step by hand, then a thousand', h='Write the update for b', src=0,
  p="The w update is done for you. Fill in the line that updates b, using the same pattern.",
  code='err = (w * x + b) - y\nw_new = w - a * (err * x).mean()\nb_new = ____',
  check=ck("What goes in the blank?", ["b - a * err.mean()", "b + a * err.mean()", "b - a * (err * x).mean()"], 0, "The slope for b is just the mean error, and you step against it."))
qfix('w10-1', 3, ['the full dataset each time', 'one example or a small batch', 'every 1,000 epochs or so', 'only the test set at the end'])
E['w10-1'] = dict(read=2, q="Explain what gradient descent is doing when it trains linear regression.",
 pts=["The cost measures how far the line's predictions are from the true answers.", "The gradient says which way each knob (w and b) makes the cost go up.", "Step each knob a little the other way, by the learning rate, and repeat until the cost stops falling."])

lead('w10-2', 'Last in, first out', "Think of a stack of plates: you put one on top and take one off the top.")
check('w10-2', 'Last in, first out', "Push 1, push 2, push 3, then pop. What comes off?", ["1", "3", "2"], 1, "Last in, first out: 3 went on last, so it comes off first.")
check('w10-2', 'Use the end of the list', "Which pair makes a fast stack with a Python list?", ["append() and pop()", "insert(0) and pop(0)", "append() and pop(0)"], 0, "Both work at the end of the list: O(1). The front is O(n).")
check('w10-2', 'Valid Parentheses, traced', "Is `([)]` valid?", ["Yes", "No", "Only half"], 1, "When ) arrives, the top of the stack is [, not (, so it fails.")
check('w10-2', 'Forgetting the two empty cases', "Which input crashes a solution that forgets the `not stack` check?", ["(()", ")(", "()"], 1, "The first character closes a bracket while the stack is empty, so pop() fails.")
qfix('w10-2', 2, ['It sorts on every push', 'A parallel stack of minimums', 'It scans the whole stack', 'It keeps a heap inside'])
qfix('w10-2', 3, ['the heap memory is full', 'the call stack is too deep', 'the lists are too long', 'there is a syntax error'])
E['w10-2'] = dict(read=0, q="Explain how a stack checks that brackets are balanced.",
 pts=["Push every opening bracket.", "On a closing bracket, the top of the stack must be its partner: pop it, or the string is invalid.", "At the end the stack must be empty; anything left was never closed."])

lead('w11-1', 'Many inputs, one dot product', "A house price depends on more than size: bedrooms, distance to the city, age.")
check('w11-1', 'Many inputs, one dot product', "w = [2, 3], x = [1, 4], b = 1. What's f(x)?", ["15", "14", "9"], 0, "2×1 + 3×4 + 1 = 15.")
check('w11-1', 'The whole gradient in one line', "X has 100 rows and 3 features. What shape is `X.T @ err / m`?", ["(100,)", "(3,)", "(100, 3)"], 1, "One slope per weight: 3 numbers.")
check('w11-1', 'Why unscaled features zig-zag', "Size ranges 50 to 500 m², bedrooms 1 to 5. Which weight's slope dominates?", ["Bedrooms", "Size", "Both equal"], 1, "The slope scales with the feature's values, so the big-number feature dominates.")
check('w11-1', 'Scaling with the test data mixed in', "Where do the mean and standard deviation for scaling come from?", ["Training set only", "All the data", "Test set only"], 0, "Fit the scaler on training data, then apply the same numbers to the rest.")
qfix('w11-1', 0, ['converge a lot faster', 'zig-zag and take more steps', 'ignore feature A entirely', 'crash straight away'])
qfix('w11-1', 1, ['one prediction', 'one weight\'s slope', 'the total cost', 'one row of X'])
qfix('w11-1', 3, ['values from 0 to 1', 'mean 0 and spread 1', 'no negative values', 'exactly the same values'])
E['w11-1'] = dict(read=1, q="Explain why you standardise features before gradient descent.",
 pts=["Features on very different scales make the cost a long, narrow valley.", "Gradient descent zig-zags across it and needs a tiny learning rate.", "Scaling every feature to mean 0, spread 1 makes the valley round, so it heads straight for the bottom."])

lead('w11-2', 'A language model predicts what comes next', "Your phone's keyboard suggesting the next word is a tiny language model.")
check('w11-2', 'A language model predicts what comes next', "\"The cat sat on the …\". What does a language model output?", ["One fixed word", "Odds for every token", "A search result"], 1, "It gives a probability to every possible next token, then one is picked.")
check('w11-2', 'Text becomes tokens', "Roughly how many tokens is a 400-character English paragraph?", ["About 100", "About 400", "About 10"], 0, "About 4 characters per token in English: 400 / 4 = 100.")
check('w11-2', 'The context window is all it sees', "You told the model your name in yesterday's chat. Does today's new chat know it?", ["Yes, it remembers", "No, it isn't in the window", "Only if it's short"], 1, "The model only sees what's in its context window right now.")
check('w11-2', 'Temperature reshapes the odds', "You want the same answer every time for a test. Which temperature?", ["0", "1", "2"], 0, "Low temperature makes the top token win almost every time.")
qfix('w11-2', 0, ["the model is broken", "it predicts likely text", "the temperature is 0", "its window is empty"])
E['w11-2'] = dict(read=0, q="Explain why an LLM can sound confident and still be wrong.",
 pts=["It's trained to predict likely next tokens, not to check facts.", "When it doesn't know, a confident-sounding answer is still the likeliest text.", "So you ground it in real sources and check its claims."])

lead('w11-3', 'Reverse Polish Notation', "Old calculators made you type the numbers first and the operator after.")
check('w11-3', 'Reverse Polish Notation', "What is \"3 4 + 2 *\"?", ["11", "14", "10"], 1, "3 + 4 = 7, then 7 × 2 = 14.")
check('w11-3', 'The monotonic stack', "Temperatures [70, 75]. What's the answer for day 0?", ["1", "0", "75"], 0, "Day 1 is warmer, one day later.")
check('w11-3', 'Operand order and division', "For \"9 3 /\", which pop gives 3?", ["The first pop", "The second pop", "Neither"], 0, "3 was pushed last, so it pops first: it's b, and the answer is 9 / 3.")
try_after('w11-3', 'Daily Temperatures, traced', h='Next greater element', src=2,
  p="Same monotonic stack, simpler job: for each number, find the next bigger number to its right (or −1). Fill in the loop condition.",
  code='def next_greater(nums):\n    out, stack = [-1] * len(nums), []\n    for i, x in enumerate(nums):\n        while stack and ____:\n            out[stack.pop()] = x\n        stack.append(i)\n    return out',
  check=ck("What goes in the blank?", ["nums[stack[-1]] < x", "nums[stack[-1]] > x", "stack[-1] < i"], 0, "Pop every waiting index whose number is smaller than x: x is their next greater."))
qfix('w11-3', 1, ['the while loop never runs', 'each index is pushed and popped once', 'it sorts the array first', 'it uses a hash map'])
E['w11-3'] = dict(read=0, q="Explain why the monotonic stack solves Daily Temperatures in O(n).",
 pts=["The stack holds days still waiting for a warmer day.", "Each new day pops every colder waiting day and answers it.", "Every index is pushed once and popped at most once, so the total work is O(n)."])

lead('w12-1', 'Sigmoid turns a score into a probability', "Is this email spam: yes or no? That's classification.")
check('w12-1', 'Sigmoid turns a score into a probability', "What is σ(0)?", ["0", "0.5", "1"], 1, "1 / (1 + e⁰) = 1 / 2.")
check('w12-1', 'Log loss punishes confident mistakes', "True answer is yes. Which prediction costs the most?", ["0.9", "0.5", "0.01"], 2, "−log(0.01) is huge: a confident wrong answer is punished hardest.")
check('w12-1', 'Overfitting: memorising, not learning', "Training error 1%, validation error 30%. What's happening?", ["Overfitting", "Underfitting", "All good"], 0, "It fits the training data but fails on new data.")
check('w12-1', 'Regularisation: pay for big weights', "You raise λ a lot. What happens to the weights?", ["They grow", "They shrink", "No change"], 1, "Big weights now cost more, so training keeps them smaller.")
qfix('w12-1', 3, ['nothing at all', 'the test score is optimistic', 'λ now has to be 0', "the model can't train now"])
E['w12-1'] = dict(read=2, q="Explain overfitting and one way to stop it.",
 pts=["The model fits the noise in its training data, not just the pattern.", "Training error is tiny, but error on new data is high.", "Regularisation adds a penalty for big weights, which keeps the curve simpler; choose λ on a validation set, not the test set."])

lead('w12-2', "A request's path through FastAPI", "Every time an app loads data, it's sending a request and waiting for a response.")
check('w12-2', "A request's path through FastAPI", "Which program actually receives the HTTP request first?", ["Your function", "uvicorn", "Pydantic"], 1, "uvicorn is the server; it hands the request to FastAPI.")
check('w12-2', 'A minimal app', "`/items/abc` hits a route with `item_id: int`. What happens?", ["It returns 200", "It returns 422", "Python crashes"], 1, "\"abc\" isn't an int, so validation fails with a 422.")
check('w12-2', 'Status codes tell the client what happened', "A user asks for an item that doesn't exist. Which status?", ["404", "422", "201"], 0, "404 means not found.")
qfix('w12-2', 0, ['uvicorn, the server', 'Pydantic, with a 422', 'the browser itself', 'the middleware layer'])
qfix('w12-2', 1, ['only when errors happen', 'before and after each route', 'once when the app starts', 'only for GET requests'])
qfix('w12-2', 2, ['retries are always slow', 'it may save the message twice', 'HTTP forbids any retry', 'the server forgets it all'])
E['w12-2'] = dict(read=0, q="Explain what happens between a client sending POST /ask and getting a response from FastAPI.",
 pts=["uvicorn receives the request and passes it to FastAPI; middleware runs on the way in.", "FastAPI matches the route and Pydantic validates the body, sending a 422 if it's wrong.", "Your function runs, its return value becomes JSON, and middleware runs again on the way out."])

lead('w12-3', 'Halve the search space', "Guessing a number from 1 to 100 with \"higher or lower\"? Start at 50.")
check('w12-3', 'Halve the search space', "About how many checks to search a sorted list of 1,000,000?", ["About 20", "About 1,000", "About 500,000"], 0, "Halving a million about 20 times gets you to 1: log₂ of a million is about 20.")
check('w12-3', 'A sorted 2D matrix is one long list', "A matrix has 4 columns. Where is position 9?", ["Row 2, column 1", "Row 1, column 2", "Row 9, column 4"], 0, "9 // 4 = 2 and 9 % 4 = 1.")
check('w12-3', 'Where the infinite loops come from', "Using `while lo <= hi`, the target is smaller than nums[mid]. What do you set?", ["hi = mid - 1", "hi = mid", "lo = mid"], 0, "mid is already ruled out, so drop it: hi = mid − 1.")
qfix('w12-3', 2, ['the target is at lo', "the target isn't there", 'you should start again', 'hi holds the answer'])
E['w12-3'] = dict(read=0, q="Explain how a loop invariant helps you write binary search without bugs.",
 pts=["The invariant: if the target exists, it's inside nums[lo..hi].", "Every update must keep that true, which tells you whether to use mid, mid − 1 or mid + 1.", "When lo passes hi the range is empty, so by the invariant the target isn't there."])

C['w13-1'] = [
 dict(h='48 hours per fortnight in study periods', src=0,
  p="Here's the rule that matters most this semester. Student visa holders can work up to **48 hours per fortnight** while their course is in session, and unlimited hours during official breaks. Check the Home Affairs page for the current wording, because rules can change.",
  check=ck("Your course is in session. Which roster is over the limit?", ["24 + 24 hours", "30 + 20 hours", "20 + 20 hours"], 1, "Each fortnight is counted as a whole: 30 + 20 = 50, which is over 48.")),
 dict(h='Check every fortnight, in writing', src=1,
  p="Add up each fortnight of your roster from 3 March. If one is over, ask your manager to change it now, and keep their reply. Your workplace rights are the same as any other worker's."),
]
qfix('w13-1', 0, ['20 hours a week', '48 per fortnight', 'no limit at all', '40 hours a week'])
qfix('w13-1', 1, ['Work it and hope', 'Ask now, keep the reply', 'Quit the job', 'Wait until April'])
C['w13-2'] = [
 dict(h='Fixed times beat willpower', src=0,
  p="Semester gets busy fast, and \"I'll study when I feel like it\" stops happening. What survives is study at the **same times every week**: three 2–3 hour evenings, blocked in your calendar and protected from shifts."),
]
qfix('w13-2', 0, ['When you feel like it', 'Fixed weekly blocks', 'One long weekend', 'Only before exams'])

lead('w13-3', 'One endpoint, two shapes', "This is your first real AI endpoint: a question goes in, an answer comes out.")
check('w13-3', 'One endpoint, two shapes', "A client sends `{\"q\": \"hi\"}` instead of `question`. What does FastAPI return?", ["200", "422", "500"], 1, "The body doesn't match the Pydantic model, so validation rejects it.")
check('w13-3', 'Keep secrets out of git', "When do you add `.env` to `.gitignore`?", ["Before the first commit", "After pushing", "Only if public"], 0, "Once a key is committed it lives in the history, so ignore the file first.")
check('w13-3', 'Assuming the call always works', "The model call times out. What should your endpoint send back?", ["A 5xx error with a message", "200 with no answer", "A 422"], 0, "The problem is upstream, so a 502 or 503 with a clear message is honest.")
qfix('w13-3', 0, ['Inside main.py', 'In an ignored .env', 'In the README file', 'In the request body'])
qfix('w13-3', 1, ['Delete the commit', 'Revoke the key', 'Make it private', 'Wait and see'])
qfix('w13-3', 2, ['200, empty answer', 'a clear 502 error', 'a 422 error', 'the stack trace'])
qfix('w13-3', 3, ["FastAPI requires it", "It reuses connections", "Clients expire after use", "It hides the key"])
E['w13-3'] = dict(read=0, q="Explain how you keep your API key safe in this project.",
 pts=["The key lives in a `.env` file, loaded with python-dotenv.", "`.env` is in `.gitignore` before the first commit; a `.env.example` shows the variable name only.", "If a key ever gets pushed, revoke it in the provider's console straight away."])

lead('w13-4', 'Search the answer, not the array', "Sometimes the thing you binary search isn't a list at all, it's the answer itself.")
check('w13-4', 'Search the answer, not the array', "Which question has a yes/no line you can binary search?", ["Can I finish at speed k?", "Is k a prime number?", "Is k even?"], 0, "If speed k works, every faster speed works too: no below, yes above.")
check('w13-4', 'Koko Eating Bananas', "A pile of 10 at speed 4 takes how many hours?", ["2", "3", "2.5"], 1, "Round up: ⌈10 / 4⌉ = 3.")
check('w13-4', 'A rotated array has one sorted half', "In [6, 7, 1, 2, 3], mid holds 1 and the right end is 3. Where's the minimum?", ["Right of mid", "At mid or left", "At index 0"], 1, "nums[mid] ≤ nums[hi], so the right half is sorted and the minimum is at mid or to its left.")
qfix('w13-4', 0, ['The piles are sorted', 'Faster speeds also work', 'Because h is small', "It actually can't"])
E['w13-4'] = dict(read=2, q="Explain how you can binary search for Koko's speed when nothing is sorted.",
 pts=["Ask a yes/no question: can she finish all piles in h hours at speed k?", "If speed k works, every faster speed works, so the answers flip once from no to yes.", "Binary search the speeds for the first yes, using hi = mid and lo < hi."])
