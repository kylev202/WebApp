# January 2027, part 1 (W6-L1, W6-L2). /teach format: roadmap/.unslop/content.md, round 6.
# Card kinds: idea | example | try | mistake | real. check = quick check after the card; Q = quizzes; E = explain it back.
C = {}; Q = {}; E = {}
def ck(q, a, ok, why): return dict(q=q, a=a, ok=ok, why=why)

C['w06-1'] = [
 dict(k='idea', h='Arrays hold one type, fast', src=0,
  p="A Python list can hold anything: a number, a string, another list. That freedom costs speed. A NumPy array is a grid of values of **one type** (its `dtype`), packed into one block of memory, and maths on it runs in compiled code. Whole-array work is often tens of times faster than a loop.\n\nThree attributes tell you what you're holding:\n- `a.shape`: the size along each axis, like `(2, 3)`\n- `a.dtype`: the type of every value, like `int64` or `float64`\n- `a.ndim`: how many axes (1 for a list, 2 for a table)",
  code='import numpy as np\nm = np.array([[1, 2, 3],\n              [4, 5, 6]])\nm.shape, m.dtype, m.ndim', out='',
  check=ck("A table of 100 houses with 4 numbers each, as an array. What's its `shape`?", ["(4, 100)", "(100, 4)", "(400,)"], 1, "Rows first, then columns: 100 houses, 4 numbers each.")),
 dict(k='idea', h='Index and slice in any dimension', src=0,
  p="Slicing works like it does on lists: `a[1:3]` takes items 1 and 2, because the end is left out. With two axes you write `m[row, col]`, and a bare `:` means **all of that axis**.\n\n- `m[1]` is the second row\n- `m[:, 0]` is the first column\n- `m[m > 2]` keeps only the values that pass the test (a **boolean mask**)",
  code='m[1]        # array([4, 5, 6])\nm[:, 0]     # array([1, 4])\nm[m > 2]    # array([3, 4, 5, 6])',
  tip="A slice is a **view** of the same memory: changing it changes the original. Call `.copy()` when you need a separate array.",
  check=ck("For the same `m`, what is `m[:, 2]`?", ["[1, 2, 3]", "[3, 6]", "[4, 5, 6]"], 1, "`:` takes every row, 2 takes the third column: 3 from row one, 6 from row two.")),
 dict(k='idea', h='Vectorise instead of looping', src=1,
  p="Want to raise every price by 10%? No loop needed: `prices * 1.1` does every element at once.\n\n**Broadcasting** lets arrays of different shapes work together. NumPy lines the shapes up from the right; each pair of sizes must be equal, or one of them must be 1. A single number broadcasts to anything.",
  code='prices = np.array([500, 650, 820])\nprices * 1.1\n\nm + np.array([10, 20, 30])  # each row', out='',
  check=ck("Can a `(2, 3)` array and a `(3,)` array be added?", ["No, sizes differ", "Yes, row by row", "Only with a loop"], 1, "Lined up from the right, 3 matches 3, so the (3,) array is added to each row.")),
 dict(k='example', h='A loop against one line', src=0,
  p="Let's see the speed for real. Add two lists of a million numbers: the loop visits each pair in Python, while NumPy does the whole job in compiled code. Time both in Jupyter with `%timeit` (that's step 2 of this lesson) and write the two numbers down.",
  code='a = list(range(1_000_000))\nb = list(range(1_000_000))\n%timeit [x + y for x, y in zip(a, b)]\n\nA, B = np.array(a), np.array(b)\n%timeit A + B'),
 dict(k='try', h='Pick the cheap houses', src=0,
  p="You have an array of prices and want only the ones under 700. Use a boolean mask, like `m[m > 2]` above. What goes in the blank?",
  code='prices = np.array([500, 650, 820, 690])\ncheap = prices[____]\n# cheap should be array([500, 650, 690])',
  check=ck("What goes in the blank?", ["prices < 700", "700 > cheap", "prices[700]"], 0, "The condition makes a True/False mask, and indexing with it keeps the True ones.")),
 dict(k='mistake', h='The * sign is not matrix multiplication', src=1,
  p="On arrays, `*` multiplies **element by element**. The matrix product is `@` (next lesson).\n\nPlain lists behave differently again: `[1, 2] * 2` repeats the list, while `np.array([1, 2]) * 2` doubles each number. When a result looks odd, check whether you're holding a list or an array.",
  code='[1, 2] * 2              # [1, 2, 1, 2]\nnp.array([1, 2]) * 2    # array([2, 4])',
  check=ck("What does `[3, 4] * 2` give on a plain list?", ["[6, 8]", "[3, 4, 3, 4]", "An error"], 1, "On a list, * repeats it. Only an array doubles each number.")),
 dict(k='real', h='Every AI library speaks arrays', src=2,
  p="NumPy's shapes are the shared language of data work:\n- scikit-learn takes a table `X` of shape `(n_samples, n_features)`\n- a batch of colour images is often `(batch, height, width, 3)`\n- pandas columns and PyTorch tensors follow the same indexing ideas\n\nReading a shape and knowing what each axis means is a skill you'll use every week."),
]
Q['w06-1'] = [
 dict(q="Why is NumPy faster than a Python loop for adding two lists of numbers?", a=["It always uses all CPU cores", "It skips some of the numbers", "It runs compiled code on one block", "Lists can't store numbers well"], ok=2, why="Vectorised operations avoid Python's per-item overhead."),
 dict(q="For `m = np.arange(6).reshape(2, 3)`, what is `m[:, 0]`?", a=["[0 3]", "[0 1 2]", "[3 4 5]", "0"], ok=0, why="`:` means every row; 0 is the first column."),
 dict(q="What does `np.array([1, 2, 3]) * 2` give?", a=["[1 2 3 1 2 3]", "An error", "12", "[2 4 6]"], ok=3, why="Arithmetic is element by element (a list would repeat instead)."),
]
E['w06-1'] = dict(read=0, q="Explain to a friend why `prices * 1.1` on a NumPy array beats a for loop.",
 pts=["The array holds one type of value in one block of memory.", "The multiply runs in compiled code on every element at once, with no Python loop.", "That's usually tens of times faster, and it's one short line."])

C['w06-2'] = [
 dict(k='idea', h='A matrix is a move', src=0,
  p="Forget grids of numbers for a second. A 2×2 matrix is a **move** of the whole plane. Its **columns** say where the two basis arrows land: the first column is where (1, 0) goes, the second is where (0, 1) goes.\n\nMultiplying the matrix by a vector moves that vector. The matrix below rotates everything 90° anticlockwise.",
  code='R = np.array([[0, -1],\n              [1,  0]])\nR @ np.array([1, 0])', out='',
  check=ck("Using the same `R`, where does (0, 1) land?", ["(1, 0)", "(-1, 0)", "(0, -1)"], 1, "It's R's second column: (0, 1) rotated 90° anticlockwise points left.")),
 dict(k='idea', h='Multiplying = one move after another', src=1,
  p="`A @ B` means **apply B first, then A**. Each entry of the result is a row of A dotted with a column of B, so the inner sizes must match:\n- (m×**n**) @ (**n**×p) gives (m×p)\n- (3×2) @ (2×4) gives (3×4)\n\nOrder matters: rotating then shearing isn't shearing then rotating, so `A @ B` usually differs from `B @ A`. It is associative, though: `(A @ B) @ C` equals `A @ (B @ C)`.",
  check=ck("A is 5×3 and B is 3×2. What shape is `A @ B`?", ["3×3", "5×2", "2×5"], 1, "The inner 3s match and drop out; the outer sizes stay: 5×2.")),
 dict(k='example', h='Two 2×2 matrices by hand', src=1,
  p="Take A = [[1, 2], [3, 4]] and B = [[5, 6], [7, 8]]. The top-left of `A @ B` is row 1 of A with column 1 of B: 1×5 + 2×7 = **19**. Doing all four gives [[19, 22], [43, 50]].\n\nNow try `B @ A`: the top-left is 5×1 + 6×3 = **23**. Different already, which proves order matters.",
  code='A = np.array([[1, 2], [3, 4]])\nB = np.array([[5, 6], [7, 8]])\nA @ B\nB @ A', out=''),
 dict(k='try', h='One entry on your own', src=1,
  p="Same A and B. Work out the bottom-left entry of `A @ B` yourself: row 2 of A with column 1 of B. Do it on paper before you look at the options.",
  code='A = [[1, 2],\n     [3, 4]]\nB = [[5, 6],\n     [7, 8]]\n# bottom-left of A @ B = 3×5 + 4×____ = ?',
  check=ck("What is the bottom-left entry of `A @ B`?", ["43", "39", "50"], 0, "Row 2 of A is (3, 4), column 1 of B is (5, 7): 3×5 + 4×7 = 15 + 28 = 43.")),
 dict(k='idea', h='Determinant and inverse', src=3,
  p="The **determinant** says how much the matrix scales area. For [[a, b], [c, d]] it's a×d − b×c. For A above: 1×4 − 2×3 = −2, so areas double and the plane flips over (that's the minus sign).\n\nIf the determinant is **0**, the matrix squashes the plane onto a line or a point. Information is lost, so no inverse can undo it.",
  code='np.linalg.det(A)\nnp.linalg.inv(A)', out='',
  tip="The tiny error in −2.0000000000000004 is normal floating-point rounding. Compare with `np.isclose`, not `==`.",
  check=ck("What's the determinant of [[2, 4], [1, 2]]?", ["8", "0", "4"], 1, "2×2 − 4×1 = 0, so it squashes the plane onto a line and has no inverse.")),
 dict(k='mistake', h="Shapes that don't line up", src=3,
  p="`(3×2) @ (3×2)` fails: the inner sizes are 2 and 3. NumPy raises a `ValueError` naming the mismatch.\n\nBefore multiplying, write the shapes side by side and check the middle pair. Often the fix is a **transpose**: `X.T` turns a (3×2) into a (2×3).",
  check=ck("X is 3×2. Which of these works?", ["X @ X", "X.T @ X", "X @ X.T.T"], 1, "X.T is 2×3, so (2×3) @ (3×2) lines up and gives 2×2.")),
 dict(k='real', h='Neural networks are mostly matrix products', src=1,
  p="One layer of a neural network computes `W @ x + b`: a matrix of learned weights times the input, plus a bias. A model with millions of weights is, underneath, a long chain of these products.\n\nAttention in a language model starts with `Q @ K.T`, a matrix of how much each word should look at every other word. That's why GPUs, which multiply matrices fast, run AI."),
]
Q['w06-2'] = [
 dict(q="A is 3×2 and B is 2×4. What shape is `A @ B`?", a=["2×2", "4×3", "3×4", "Not allowed"], ok=2, why="The inner sizes (2) match; the result takes the outer sizes."),
 dict(q="In general, does `A @ B` equal `B @ A`?", a=["Yes, always", "No, not usually"], ok=1, why="The order of the moves changes the result."),
 dict(q="A determinant of 0 means the matrix…", a=["flattens space, no inverse", "is the identity matrix", "doubles every vector", "is the same as its flip"], ok=0, why="Area goes to zero, so you can't undo it."),
]
E['w06-2'] = dict(read=0, q="Explain why `A @ B` and `B @ A` can give different answers.",
 pts=["A matrix is a move of the plane, and `A @ B` means do B first, then A.", "Doing two moves in a different order can end somewhere else, like rotate-then-shear versus shear-then-rotate.", "So matrix multiplication isn't commutative, even though it is associative."])
