# January 2027, part 2 (W6-L3, W7-L1, W7-L2). /teach format: roadmap/.unslop/content.md, round 6.
C = {}; Q = {}; E = {}
def ck(q, a, ok, why): return dict(q=q, a=a, ok=ok, why=why)

C['w06-3'] = [
 dict(k='idea', h='Stop checking every pair', src=0,
  p="Say you need two numbers in a list that add up to 9. Checking every pair of n items takes about n²/2 comparisons: **O(n²)**. But if the array is **sorted**, you can do much better.\n\nPut one pointer at each end. Sum too small? Move the left pointer right, to a bigger number. Too big? Move the right pointer left. Each move rules out a whole row of pairs, so one pass is enough: **O(n)**.",
  check=ck("Sorted list, pointers on 4 and 20, target 30. The sum is 24. What do you move?", ["Right pointer left", "Left pointer right", "Both pointers in"], 1, "24 is too small, and moving left to a bigger number is the only way to raise the sum.")),
 dict(k='example', h='Two Sum II, step by step', src=1,
  p="Let's walk it: numbers = [2, 7, 11, 15], target = 9.\n- left = 2, right = 15: sum 17, too big, so right moves left\n- left = 2, right = 11: sum 13, still too big\n- left = 2, right = 7: sum **9**, found\n\nThe problem counts positions from 1, so the answer is [1, 2].",
  code='def two_sum(numbers, target):\n    l, r = 0, len(numbers) - 1\n    while l < r:\n        s = numbers[l] + numbers[r]\n        if s == target:\n            return [l + 1, r + 1]\n        if s < target:\n            l += 1\n        else:\n            r -= 1\n\ntwo_sum([2, 7, 11, 15], 9)', out=''),
 dict(k='idea', h='Palindromes: walk inward', src=0,
  p="Same two pointers, different job. To check a palindrome, compare the outer characters and step both pointers inward. Skip anything that isn't a letter or digit, and compare in lower case. If every pair matches before the pointers meet, it's a palindrome.",
  code='def is_pal(s):\n    l, r = 0, len(s) - 1\n    while l < r:\n        if not s[l].isalnum(): l += 1; continue\n        if not s[r].isalnum(): r -= 1; continue\n        if s[l].lower() != s[r].lower(): return False\n        l += 1; r -= 1\n    return True\n\nis_pal("A man, a plan, a canal: Panama")', out='',
  check=ck("What does `is_pal(\"Race car!\")` return?", ["True", "False", "An error"], 0, "Ignoring the space and the !, and comparing in lower case, it reads racecar both ways.")),
 dict(k='try', h='Reverse a list in place', src=0,
  p="Two pointers from the ends can also reverse a list without making a new one: swap the ends, step inward, repeat. What goes in the blank?",
  code='def reverse(a):\n    l, r = 0, len(a) - 1\n    while l < r:\n        ____\n        l += 1; r -= 1\n    return a\n\nreverse([1, 2, 3, 4])   # should give [4, 3, 2, 1]',
  check=ck("What goes in the blank?", ["a[l], a[r] = a[r], a[l]", "a[l] = a[r]", "a.reverse()"], 0, "Swap the two ends in one line. `a[l] = a[r]` alone loses the left value.")),
 dict(k='idea', h='3Sum: sort, fix one, two-pointer the rest', src=2,
  p="3Sum asks for every triple that adds up to 0. Sort first. Then for each index i, run two pointers on the part **after** i, looking for a pair that sums to −nums[i].\n\nTo avoid duplicate triples, skip a value of i that equals the one before it, and after a match move both pointers past equal neighbours. That's O(n) per i, so **O(n²)** overall, down from O(n³) for checking every triple.",
  check=ck("In 3Sum, nums[i] is −4. What pair sum do the two pointers look for?", ["−4", "4", "0"], 1, "The three must add to 0, so the other two need to add up to 4.")),
 dict(k='mistake', h='Pointers on unsorted data', src=0,
  p="Two pointers from both ends only work because the array is sorted: moving left always makes the sum bigger. On unsorted data that promise is gone, and you'll miss answers.\n\n- Sort first (O(n log n)) when the problem lets you\n- Or use a hash map instead, like the original Two Sum\n- Loop with `while l < r`, not `<=`, so a number is never paired with itself"),
 dict(k='real', h='Where the pattern shows up', src=0,
  p="Merging two sorted lists (the heart of merge sort), removing duplicates from sorted data, and comparing two ranked result lists all walk two pointers. In interviews it's one of the first patterns tested, because it shows you can swap a nested loop for a single pass."),
]
Q['w06-3'] = [
 dict(q="Two pointers on a sorted array: the sum is too small. You move…", a=["the right pointer left", "both of the pointers", "the left pointer right", "neither, start again"], ok=2, why="Moving left to the right picks a bigger number, so the sum goes up."),
 dict(q="What must you do before two pointers on 3Sum?", a=["Sort it", "Reverse it", "Make a set", "Nothing"], ok=0, why="Two pointers rely on sorted order."),
 dict(q="Time complexity of the 3Sum approach above?", a=["O(n)", "O(n log n)", "O(n²)", "O(n³)"], ok=2, why="An O(n) pointer sweep for each of n starting points."),
]
E['w06-3'] = dict(read=0, q="Explain why two pointers find Two Sum in one pass, but only on a sorted array.",
 pts=["Start with one pointer at each end and look at their sum.", "Too small: move left to a bigger number. Too big: move right to a smaller one. Each move rules out a whole set of pairs.", "That logic only holds because the array is sorted; on unsorted data you'd skip real answers."])

C['w07-1'] = [
 dict(k='idea', h='A DataFrame is a table', src=1,
  p="Open a spreadsheet of Melbourne house sales in your head: rows of sales, columns like Suburb and Price. In pandas that's a **DataFrame**. Each column is a **Series**: one type of value, with the row labels (the **index**) down the side. `pd.read_csv` turns a CSV file into a DataFrame.",
  code='import pandas as pd\ndf = pd.read_csv("melb_housing.csv")\ntype(df["Price"])', out='pandas.core.series.Series',
  check=ck("What is `df[\"Suburb\"]`?", ["A DataFrame", "A Series", "A list"], 1, "One column on its own is a Series.")),
 dict(k='idea', h='Take a first look', src=0,
  p="Before asking any question, spend a minute on four calls:\n- `df.shape`: how many rows and columns\n- `df.head()`: the first five rows, to see real values\n- `df.info()`: each column's type and how many values are **not missing**\n- `df.describe()`: count, mean, spread and quartiles of the number columns",
  tip="If a number column shows up as `object` in `info()`, some rows hold text (like \"$1,200\"). Fix it before doing maths.",
  check=ck("You want to know which columns have missing values. Which call?", ["df.head()", "df.info()", "df.shape"], 1, "info() shows the non-missing count for each column, so gaps stand out.")),
 dict(k='idea', h='Pick rows and columns', src=1,
  p="- `df[\"Price\"]` is one column (a Series)\n- `df[[\"Suburb\", \"Price\"]]` is a smaller DataFrame (note the double brackets)\n- `df.loc[rows, cols]` selects by **label**; `df.iloc[rows, cols]` by **position**\n- a condition selects rows: `df[df[\"Price\"] < 600_000]`",
  code='three_bed = df[(df["Rooms"] == 3) & (df["Price"] < 800_000)]\nthree_bed.loc[:, ["Suburb", "Price"]].head()',
  check=ck("Which gives the first 3 rows by position?", ["df.loc[0:3]", "df.iloc[0:3]", "df[3]"], 1, "iloc works by position and leaves out the end, like a list slice.")),
 dict(k='idea', h='Group and summarise', src=2,
  p="`groupby` **splits** the table by a column, **applies** a summary to each group, and **combines** the results. It's pandas' version of SQL's `GROUP BY`.",
  code='df.groupby("Suburb")["Price"].median()\ndf.groupby("Rooms").agg(count=("Price", "size"),\n                       median=("Price", "median"))'),
 dict(k='example', h='Answer one question in four lines', src=0,
  p="Question: which five suburbs have the cheapest median 3-bedroom house? Read the chain top to bottom: filter, group, summarise, sort.",
  code='(df[df["Rooms"] == 3]\n   .groupby("Suburb")["Price"]\n   .median()\n   .sort_values()\n   .head(5))'),
 dict(k='try', h='Average price by room count', src=2,
  p="Now you: the mean price for each number of rooms. Same shape as the chain above. What goes in the blank?",
  code='df.groupby(____)["Price"].mean()',
  check=ck("What goes in the blank?", ["\"Rooms\"", "\"Price\"", "df[\"Rooms\"] == 3"], 0, "You split by the column you want one row per: Rooms. Then you summarise Price.")),
 dict(k='mistake', h='and, or and missing brackets', src=1,
  p="Python's `and` and `or` don't work on whole columns. Use `&` (and), `|` (or) and `~` (not), and wrap **each condition in brackets**, because `&` binds tighter than `<`.\n\n- Wrong: `df[df[\"Rooms\"] == 3 and df[\"Price\"] < 8e5]`\n- Right: `df[(df[\"Rooms\"] == 3) & (df[\"Price\"] < 8e5)]`",
  check=ck("Houses in Carlton OR Fitzroy. Which works?", ["df[df.S == \"Carlton\" or df.S == \"Fitzroy\"]", "df[(df.S == \"Carlton\") | (df.S == \"Fitzroy\")]", "df[df.S == \"Carlton\" | df.S == \"Fitzroy\"]"], 1, "Use | for or, and put brackets around each condition.")),
]
Q['w07-1'] = [
 dict(q="Which call gives column types and missing-value counts?", a=["df.head()", "df.shape", "df.columns", "df.info()"], ok=3, why="info() lists each column's dtype and non-null count."),
 dict(q="`df[df[\"Price\"] < 600_000]` returns…", a=["the rows under 600,000", "a True/False column", "just the Price column", "an error, every time"], ok=0, why="A True/False condition inside [] filters rows."),
 dict(q="Median price per suburb is…", a=["df.median(\"Suburb\")", "df.groupby(\"Suburb\")[\"Price\"].median()", "df[\"Suburb\"].median()", "df.sort_values(\"Price\")"], ok=1, why="Group by suburb, then summarise the Price column."),
]
E['w07-1'] = dict(read=1, q="Explain what `df.groupby(\"Suburb\")[\"Price\"].median()` does, step by step.",
 pts=["It splits the table into one group per suburb.", "For each group it takes the Price column and finds the median.", "It combines the results into one Series: suburb to median price."])

C['w07-2'] = [
 dict(k='idea', h='Start with one question', src=3,
  p="Open a dataset with no question and you'll make twenty charts that say nothing. So write the question at the top of the notebook first. A good one names **what**, **where** and **how you'll measure it**.\n- Vague: What's going on with Melbourne housing?\n- Answerable: Which Melbourne suburbs under $800k have the most 3-bedroom houses?\n\nEvery cleaning step and every chart should serve that one question.",
  check=ck("Which question can a notebook actually answer?", ["Is Melbourne housing good?", "Median price by month, 2016-17?", "What do buyers want?"], 1, "It says what to measure (median price), where and when, so the data can answer it.")),
 dict(k='idea', h='Clean before you count', src=2,
  p="- **Missing values:** `df.isna().sum()` counts them per column. Drop or fill them on purpose, and write one line saying why.\n- **Types:** dates with `pd.to_datetime`, numbers with `pd.to_numeric(errors=\"coerce\")`\n- **Duplicates:** `df.duplicated().sum()`, then `df.drop_duplicates()`",
  code='df.isna().sum()\ndf = df.dropna(subset=["Price"])          # no price, no use\ndf["Date"] = pd.to_datetime(df["Date"], dayfirst=True)',
  check=ck("The Price column holds text like \"$1,200\". What happens if you take its mean first?", ["You get the right mean", "It fails or is wrong", "pandas fixes it"], 1, "Text isn't numbers. Convert the column first, or the maths breaks.")),
 dict(k='example', h='From question to answer', src=2,
  p="Filter to what the question asks, then count. The result is a short Series you can chart straight away.",
  code='answer = (df[(df["Price"] < 800_000) & (df["Rooms"] == 3)]\n          .groupby("Suburb")\n          .size()\n          .sort_values(ascending=False)\n          .head(10))'),
 dict(k='idea', h='Pick the chart for the job', src=1,
  p="- **Bar:** compare categories (houses per suburb)\n- **Line:** change over time (median price by month)\n- **Histogram:** how values are spread (all prices)\n\nEvery chart gets a title and labelled axes, with units.",
  code='import matplotlib.pyplot as plt\nfig, ax = plt.subplots()\nax.barh(answer.index, answer.values)\nax.set_title("3-bedroom houses under $800k, top 10 suburbs")\nax.set_xlabel("Number of houses")\nplt.show()',
  check=ck("You want to show how land sizes are spread across all houses. Which chart?", ["Bar", "Line", "Histogram"], 2, "A histogram counts how many values fall into each range: that's a spread.")),
 dict(k='mistake', h='Charts that mislead', src=0,
  p="- Bars that don't start at **zero** make small differences look huge\n- Unsorted bars hide the ranking: sort them\n- A pie chart with twelve slices can't be read: use bars\n- No units on an axis: is that dollars or thousands of dollars?"),
 dict(k='real', h='Finish like a professional', src=3,
  p="End with **three sentences of findings** that someone who doesn't code could read, each backed by a chart. Then push the notebook to GitHub with a short README: the question, the dataset link and how to run it.\n\nDon't commit a large CSV: link to the dataset instead. This notebook is your first piece of proof for employers."),
]
Q['w07-2'] = [
 dict(q="Best chart for monthly median price over two years?", a=["Pie", "Line", "Histogram", "Scatter"], ok=1, why="Line charts show change over time."),
 dict(q="`df.isna().sum()` tells you…", a=["the total of each column", "the data type of each column", "missing values per column", "how many rows repeat"], ok=2, why="isna() marks missing cells; sum() counts them per column."),
 dict(q="A histogram shows…", a=["categories side by side", "a trend over time", "parts of a whole", "how one number spreads"], ok=3, why="It counts values falling into ranges (bins)."),
]
E['w07-2'] = dict(read=0, q="Explain why you write the question before you clean or chart anything.",
 pts=["The question tells you what to measure, so you know which rows and columns matter.", "It decides how to clean: what to drop, fill or convert.", "It picks the chart, and it gives your findings something clear to answer."])
