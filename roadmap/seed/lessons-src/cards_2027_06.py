# June 2027: tree round and mixed review.
C = {}; Q = {}
TREE = 'class T:\n    def __init__(self, val, left=None, right=None):\n        self.val, self.left, self.right = val, left, right\n'
C['w30-2'] = [
 dict(k='idea', h='The search tree rule', src=0,
  p="In a **binary search tree**, every value in a node's left subtree is smaller than the node, and every value in its right subtree is bigger. Not just the children: the **whole** subtree.\n\nThat rule makes search, insert and finding the minimum all O(h), where h is the height. You walk down one path, going left or right at each node by comparing values."),
 dict(k='example', h='Validate a BST with bounds', src=0,
  p="Checking only parent and child misses trees like 5 → left 4 → right 6: 6 is fine next to 4 but sits in 5's left subtree, where everything must be under 5.\n\nPass an allowed (low, high) range down. Going left, the node's value becomes the new high; going right, the new low. One visit per node: O(n).",
  code=TREE + 'def valid(n, low=float("-inf"), high=float("inf")):\n    if not n:\n        return True\n    if not low < n.val < high:\n        return False\n    return valid(n.left, low, n.val) and valid(n.right, n.val, high)\n\nvalid(T(5, T(3, T(2), T(4)), T(7))), valid(T(5, T(4, None, T(6)), T(7)))', out=''),
 dict(k='example', h='LCA in a BST: follow the values', src=1,
  p="The **lowest common ancestor** of p and q is the deepest node with both below it. In a BST you don't need to search both sides:\n- both values smaller than the node: go left\n- both bigger: go right\n- otherwise they split here (or one of them **is** this node), so this is the answer\n\nOne path down: O(h), no recursion needed.",
  code='def lca(n, p, q):\n    while n:\n        if p < n.val and q < n.val:\n            n = n.left\n        elif p > n.val and q > n.val:\n            n = n.right\n        else:\n            return n.val\n\nbst = T(6, T(2, T(0), T(4, T(3), T(5))), T(8, T(7), T(9)))\nlca(bst, 2, 8), lca(bst, 3, 5), lca(bst, 2, 4)', out=''),
 dict(k='idea', h='Deleting is the tricky operation', src=0,
  p="Deleting a node from a BST has three cases:\n- **no children**: just remove it\n- **one child**: let the child take its place\n- **two children**: replace its value with its **successor**, the smallest value in its right subtree, then delete that successor, which has at most one child\n\nThe successor works because it's bigger than everything on the left and smaller than everything else on the right. Interviewers like this one because it tests whether you really know the rule."),
 dict(k='mistake', h='Six problems, one pattern each', src=2,
  p="Doing six tree problems in a week only helps if you notice what each one taught. After each, write one line: \"passes bounds down\", \"returns height up\", \"in-order gives sorted\", \"level by level with a queue\".\n\nBy the end you should have four or five lines that cover nearly every tree problem you'll meet. That list is worth more than the six solutions.",
  tip="Redo the slowest of the six in 3 days, from a blank editor."),
]
Q['w30-2'] = [
 dict(q="Why does checking only parent and child fail to validate a BST?", a=["It's too slow", "A node must respect every ancestor, not just its parent", "It needs a queue", "It doesn't fail"], ok=1, why="The rule applies to whole subtrees."),
 dict(q="In the BST above, lca(3, 5) is…", a=["6", "2", "4", "3"], ok=2, why="3 and 5 split at 4."),
 dict(q="Deleting a node with two children replaces it with…", a=["its parent", "its successor, the smallest value in its right subtree", "the root", "its left child always"], ok=1, why="The successor keeps the BST rule intact."),
]
C['w31-3'] = [
 dict(k='idea', h='Mixing topics is harder, and that’s the point', src=1,
  p="Practising one topic at a time feels smooth because you already know which tool to use. In an interview nobody tells you the topic. **Interleaving**, mixing problem types in one session, trains the step that matters most: recognising the pattern.\n\nIt feels slower and you'll score worse in the session. Studies of learning keep finding that you remember more afterwards."),
 dict(k='idea', h='A routine for every problem', src=0,
  p="Use the same steps every time, especially when you're stuck:\n- restate the problem, and ask about input size and edge cases\n- make a small example by hand, including an awkward one\n- say the brute force and its Big O\n- find the bottleneck: what work is repeated or unnecessary?\n- pick a pattern or data structure that removes it\n- code it, then trace your example through the code\n- state the final time and space\n\nWhen you blank, go back one step."),
 dict(k='example', h='From brute force to O(n), out loud', src=0,
  p="\"Find the length of the longest substring without repeating characters.\"\n\nBrute force checks every substring: O(n³). The repeated work is rescanning characters already checked. A **sliding window** keeps the current substring; when a repeat arrives, jump the left edge past its last position. Each character enters and leaves once: O(n).",
  code='def longest_unique(s):\n    last, left, best = {}, 0, 0\n    for right, ch in enumerate(s):\n        if ch in last and last[ch] >= left:\n            left = last[ch] + 1\n        last[ch] = right\n        best = max(best, right - left + 1)\n    return best\n\nlongest_unique("abcabcbb"), longest_unique("pwwkew"), longest_unique("")', out=''),
 dict(k='mistake', h='Measuring by problems seen', src=0,
  p="Counting problems you've looked at overstates what you can do. The honest measure is problems you can solve **alone, after a gap**.\n\nKeep a short log per problem: pattern, brute force, the key idea, time and space, and the mistake you made. Redo anything you needed help with after 2 to 7 days, and the hard ones again after a few weeks.",
  tip="Time yourself at 30 minutes, the length of a real interview question."),
]
Q['w31-3'] = [
 dict(q="Why mix problem types in one session?", a=["It's faster", "It trains spotting the pattern, which interviews require", "It's easier", "To finish more problems"], ok=1, why="Interviews don't tell you the topic."),
 dict(q="Longest substring without repeats with a sliding window runs in…", a=["O(n³)", "O(n²)", "O(n)", "O(log n)"], ok=2, why="Each character enters and leaves the window once."),
 dict(q="The honest measure of progress is…", a=["problems read", "problems solved alone after a gap", "hours spent", "videos watched"], ok=1, why="Recall after a gap is what an interview tests."),
]

# ---------- /teach layer (round 6, content.md) ----------
ROTATE_QUIZ = True
adopt('w28-1', 'w29-1', 'w29-2', 'w30-1', 'w31-1', 'w31-2')
lead('w28-1', 'Exams only', "This week has one job.")
check('w28-1', 'Exams only', "Exam tomorrow at 9. What's the better plan tonight?", ["Study until 4 am", "Short review, then sleep", "Start a new topic"], 1, "Sleep is when memories settle in, so losing it costs more than the extra hours give.")
qfix('w28-1', 0, ['an all-nighter', 'a short review and sleep', 'starting a new topic', 'a LeetCode session'])
lead('w29-1', 'Rest is part of the plan', "Exams are done. Before anything else: rest.")
qfix('w29-1', 0, ["It's being lazy", 'It prevents burnout', 'Uni requires it', 'There is no reason'])
lead('w29-2', "The one date you can't miss", "A great resume doesn't help if you miss the registration date.")
check('w29-2', "The one date you can't miss", "What do you ask the placement team for?", ["The deadline and every step after", "A guaranteed placement", "Your exam results"], 0, "The registration deadline is the date everything else hangs on, so get it in writing.")
lead('w30-1', 'Two ways to recommend', "Netflix, Spotify and YouTube all answer one question: what will you like next?")
check('w30-1', 'Two ways to recommend', "\"People who liked what you liked also watched…\" Which kind is that?", ["Content-based", "Collaborative filtering", "Random picks"], 1, "It uses other users' ratings, not the item's description.")
check('w30-1', 'Collaborative filtering learns vectors', "User vector [1, 2], movie vector [3, 1]. What's the predicted rating?", ["5", "4", "6"], 0, "The dot product: 1×3 + 2×1 = 5.")
check('w30-1', 'The cold-start problem', "A movie came out today with no ratings. What can still recommend it?", ["Collaborative filtering", "Content features like genre", "Nothing at all"], 1, "Without ratings, the movie's own features are all you have.")
qfix('w30-1', 0, ['item descriptions only', 'what similar users rated', 'the price of each item', 'the release date'])
qfix('w30-1', 1, ['overfitting', 'the cold-start problem', 'feature scaling', 'softmax'])
E['w30-1'] = dict(read=2, q="Explain collaborative filtering and its cold-start problem.",
 pts=["Each user and each item gets a small vector; a rating is predicted by their dot product.", "Training adjusts the vectors so predictions match the ratings people actually gave.", "A brand-new item has no ratings, so its vector can't be learned yet: content features fill that gap."])

lead('w30-2', 'The search tree rule', "Six tree problems this week, all built on one rule.")
check('w30-2', 'The search tree rule', "Which value can go in the right subtree of a node holding 10?", ["7", "10", "15"], 2, "Everything in the right subtree must be bigger than 10.")
check('w30-2', 'LCA in a BST: follow the values', "BST root 8, p = 3, q = 12. What's their lowest common ancestor?", ["8", "3", "12"], 0, "3 is smaller and 12 is bigger, so they split at the root: 8.")
check('w30-2', 'Deleting is the tricky operation', "You delete a leaf node. What else changes?", ["Nothing else", "Its parent is removed", "The root changes"], 0, "A node with no children is simply removed.")
qfix('w30-2', 0, ["It's far too slow", 'Every ancestor matters', 'It needs a queue', "It doesn't fail"])
qfix('w30-2', 2, ['its parent', 'its in-order successor', 'the root', 'always its left child'])
E['w30-2'] = dict(read=1, q="Explain how you find the lowest common ancestor of two values in a BST.",
 pts=["Start at the root and compare both values with the node.", "Both smaller: go left. Both bigger: go right.", "The first node where they split (or that equals one of them) is the lowest common ancestor."])

lead('w31-1', 'Lead with your best evidence', "Time to turn Project 1 into the top of your resume.")
check('w31-1', 'Lead with your best evidence', "What goes in the Project 1 bullets?", ["What it does, results, stack", "Every bug you fixed", "Why you love AI"], 0, "What it does, the measured results and the tools: that's the evidence recruiters scan for.")
check('w31-1', 'Skills you can prove', "You followed one Kubernetes tutorial. Does it go on the skills line?", ["Yes, list it", "No, not yet", "Only in bold"], 1, "List what you've used in a project; anything else invites questions you can't answer.")
qfix('w31-1', 0, ["Everything you've heard of", "Tools used in your projects", 'Only the languages', 'None, let projects speak'])
lead('w31-2', 'A second pair of eyes', "You can't see your own resume's gaps.")
qfix('w31-2', 0, ['nothing at all', 'the role it targets', 'your marks', 'your visa type'])

lead('w31-3', 'Mixing topics is harder, and that’s the point', "Real interviews don't tell you the topic first.")
check('w31-3', 'Mixing topics is harder, and that’s the point', "Which practice session is closer to an interview?", ["Five two-pointer problems", "Five mixed problems", "Rereading notes"], 1, "Mixed problems make you pick the pattern yourself, which is what an interview asks.")
check('w31-3', 'A routine for every problem', "You're stuck. What's the first step of the routine?", ["Start coding anyway", "Restate it and ask questions", "Look up the answer"], 1, "Restate the problem and check input size and edge cases before anything else.")
check('w31-3', 'Measuring by problems seen', "Which counts as real progress?", ["Problems you've read", "Problems solved alone later", "Hours you've spent"], 1, "Solving it alone after a gap shows the pattern stuck.")
qfix('w31-3', 0, ["It's faster that way", 'It trains spotting patterns', "It's easier for you", 'You finish more problems'])
qfix('w31-3', 2, ['problems read', 'solved alone, later', 'hours spent', 'videos watched'])
E['w31-3'] = dict(read=1, q="Explain why mixed practice beats doing one topic at a time.",
 pts=["One topic at a time feels smooth because you already know which tool to use.", "Mixed problems make you identify the pattern first, which is the hard part in an interview.", "It feels harder, and that difficulty is what builds the skill."])
