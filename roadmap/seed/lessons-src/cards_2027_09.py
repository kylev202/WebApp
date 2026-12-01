# September 2027: interview practice and mock interviews.
C = {}; Q = {}
C['w41-2'] = [
 dict(k='idea', h='Think out loud, in order', src=1,
  p="In a coding interview the process is scored, not just the final code. Silence gives the interviewer nothing to score. Narrate the routine:\n- restate the problem and ask about input size, duplicates, empty input\n- work a small example by hand\n- say the brute force and its Big O\n- name the bottleneck and the idea that removes it\n- get agreement, then code\n- trace your example through the code and state the final complexity"),
 dict(k='idea', h='Know the best conceivable runtime', src=0,
  p="Early on, say the **best conceivable runtime**: the limit no solution can beat. If you must read every item, it's O(n). If the output itself has n² pairs, it's O(n²).\n\nIt tells you when to stop optimising and where the gap is. Brute force O(n²), best conceivable O(n): the job is to remove the inner loop, usually with a hash map, sorting, or two pointers."),
 dict(k='example', h='A narrated solution', src=0,
  p="\"Product of Array Except Self, without division.\"\n\n\"Brute force multiplies everything else for each index: O(n²). Best conceivable is O(n), since I must read every value. The repeated work is multiplying the same prefixes again. So I'll store the product of everything to the left of each index, then sweep from the right with a running product. Two passes, O(n) time, O(1) extra besides the output.\"",
  code='def product_except_self(nums):\n    out, left = [1] * len(nums), 1\n    for i, x in enumerate(nums):\n        out[i] = left\n        left *= x\n    right = 1\n    for i in range(len(nums) - 1, -1, -1):\n        out[i] *= right\n        right *= nums[i]\n    return out\n\nproduct_except_self([1, 2, 3, 4])', out=''),
 dict(k='mistake', h='Coding before agreeing on the plan', src=1,
  p="Jumping into code with a half-formed idea is the most common way to run out of time. If the idea is wrong, you discover it 15 minutes in, with nothing to show.\n\nSpend the first 5 to 10 minutes on examples and the plan. Then say \"I'll code this now; stop me if you see a problem.\" A clear plan with a small bug scores better than a fast start that goes nowhere.",
  tip="Practise with a timer and a voice recorder; listening back shows where you went quiet."),
]
Q['w41-2'] = [
 dict(q="What should you say before writing any code?", a=["Nothing", "The brute force, its cost, and the improved plan", "Your GPA", "The final code"], ok=1, why="The interviewer scores your reasoning."),
 dict(q="The best conceivable runtime for a problem where every input value must be read is at least…", a=["O(1)", "O(log n)", "O(n)", "O(n²)"], ok=2, why="Reading n values takes n steps."),
 dict(q="product_except_self([1, 2, 3, 4]) is…", a=["[24, 12, 8, 6]", "[1, 2, 6, 24]", "[24, 24, 24, 24]", "[10, 9, 8, 7]"], ok=0, why="Each entry is the product of all the others."),
]
C['w43-1'] = [
 dict(k='idea', h='The 2-minute project pitch', src=0,
  p="Structure it like a story the interviewer can repeat to their manager:\n- **the problem**: who struggles, and why it matters\n- **what you built**: one sentence on the architecture\n- **how well it works**: your measured numbers\n- **your part**: the decisions you made and why\n- **what's next**: the limitation you'd fix first\n\nTwo minutes is about 250 spoken words. Write it, time it, then speak from bullet points so it doesn't sound recited."),
 dict(k='idea', h='Expect the deep dive', src=0,
  p="After the pitch comes \"tell me more\". Prepare the technical decisions and their trade-offs:\n- why chunk by heading, and what you tried first\n- why this embedding model and this vector store\n- how you measure accuracy and refusals, and their weak spots\n- what breaks when the official pages change, and how you'd notice\n- what it costs per question\n\nAnswer \"I don't know, but here's how I'd find out\" rather than guessing. Honest limits sound senior."),
 dict(k='example', h='The two big questions', src=1,
  p="\"**How does RAG work?**\" Embed the question, retrieve the most similar chunks, put them in the prompt with rules to answer only from them and cite, and the model writes a cited answer or says it doesn't know.\n\n\"**How does it stay within the law?**\" It uses only official public sources, links every claim to its page, refuses questions about someone's personal case, and says it isn't legal or migration advice. Then name one risk you still worry about."),
 dict(k='idea', h='Design questions: requirements first', src=0,
  p="If asked \"how would you scale it to 100,000 users?\", don't jump to tools. Ask about the requirements first: how many questions per second, how fresh answers must be, what failure is acceptable. Then sketch the API, the data, and the components, find the bottleneck, and talk trade-offs.\n\nFor Project 1, the likely bottlenecks are model calls (cost and rate limits) and re-indexing when sources change. Caching common questions is one honest answer."),
 dict(k='mistake', h='Not reviewing the recording', src=1,
  p="A mock only helps if you study it afterwards. Watch the recording within a day and write exactly three things to fix, each specific enough to practise: \"I said 'um' before every answer\" or \"I didn't give accuracy numbers in the pitch\", not \"be more confident\".\n\nThose three become next week's practice list.",
  tip="Ask the mock interviewer one question at the end: what would make you hesitate to hire me?"),
]
Q['w43-1'] = [
 dict(q="Which belongs in a 2-minute project pitch?", a=["Every library used", "The problem, what you built, measured results and your part", "Your life story", "The full code"], ok=1, why="A story the interviewer can retell."),
 dict(q="Asked something you don't know about your own system, the best answer is…", a=["a confident guess", "\"I don't know, but here's how I'd find out\"", "changing the subject", "silence"], ok=1, why="Honesty plus a method is credible."),
 dict(q="Asked to scale a system, your first step is…", a=["name a database", "ask about the requirements and load", "draw microservices", "add caching"], ok=1, why="The design depends on what it must handle."),
]
C['w44-1'] = [
 dict(k='idea', h='Fix the three weakest things', src=0,
  p="Take the three fixes from the first mock and practise each one on its own, three times, before the second mock. A weak pitch gets rewritten and timed; a silent stretch during coding gets a narration drill; a rambling story gets cut to STAR.\n\nTargeted repetition beats doing another full mock straight away, the same way drilling one weak problem type beats random practice."),
 dict(k='idea', h='Taking hints well', src=0,
  p="Interviewers give hints on purpose; using one well is a skill they score. When one comes:\n- stop and take it seriously, even mid-idea\n- say what it changes: \"so if it's sorted, I can use two pointers here\"\n- adapt the plan out loud\n\nIgnoring a hint, or arguing with it, is a worse signal than needing one."),
 dict(k='idea', h='Handle the curveball calmly', src=0,
  p="Some questions are meant to be hard. When stuck:\n- go back to a small example and solve it by hand\n- solve a simpler version first (sorted input, no duplicates), then generalise\n- list data structures and ask what each would make cheap\n- say what you're trying, so the interviewer can steer\n\nA visible, organised struggle often scores better than a lucky quick answer."),
 dict(k='mistake', h='Only changing the mock partner', src=0,
  p="A different interviewer helps, but compare the two recordings side by side: same three fixes, better or not? If a fix didn't stick, practise it again before real interviews start.\n\nWrite the comparison down in two lines. It's evidence of improvement you can use in a \"how do you take feedback?\" answer.",
  tip="Keep the recordings; watch the first one again before your first real interview."),
]
Q['w44-1'] = [
 dict(q="The interviewer hints that the input is sorted. You should…", a=["ignore it", "say what it changes and adapt your plan out loud", "argue", "start over silently"], ok=1, why="Using hints well is part of the score."),
 dict(q="Stuck on a hard problem, a good first move is…", a=["stay quiet until inspired", "work a small example by hand", "ask for the answer", "write code anyway"], ok=1, why="Examples reveal the pattern."),
 dict(q="Why practise each fix separately before the second mock?", a=["It's quicker", "Targeted repetition fixes weaknesses faster than full mocks", "Mocks are expensive", "It isn't useful"], ok=1, why="Drill the weak spot, then test it in a full mock."),
]

# ---------- /teach layer (round 6, content.md) ----------
ROTATE_QUIZ = True
adopt('w41-1', 'w42-1', 'w42-2', 'w43-2', 'w44-2')
lead('w41-1', 'Mirror the ad, honestly', "Applications open. One resume for every ad won't cut it.")
check('w41-1', 'Mirror the ad, honestly', "Three ads all say \"vector databases\". You used Chroma. What do you write?", ["\"Chroma (vector database)\"", "Nothing about it", "\"Expert in all vector DBs\""], 0, "Use their words where they're true for you, and no further.")
check('w41-1', 'One master, many tailored copies', "Where do edits for a specific job go?", ["A copy of the master", "The master itself", "Nowhere, send it as is"], 0, "The master keeps everything; each copy is trimmed and reordered for one role.")
qfix('w41-1', 0, ["write 'chatbot' only", "use the ad's exact term", 'leave it out', 'put it under hobbies'])

lead('w41-2', 'Think out loud, in order', "Interviews score how you think, so your thinking has to be heard.")
check('w41-2', 'Think out loud, in order', "What's the first thing to say when you get a problem?", ["The final code", "Restate it, ask questions", "Nothing, think quietly"], 1, "Restating and asking about inputs shows care and catches misunderstandings early.")
check('w41-2', 'Know the best conceivable runtime', "You must look at every pair of n items. What's the best conceivable runtime?", ["O(n)", "O(n²)", "O(log n)"], 1, "There are about n² pairs to output, so nothing can beat O(n²).")
check('w41-2', 'Coding before agreeing on the plan', "When should you start writing code?", ["Straight away", "After agreeing the plan", "Only at the end"], 1, "A few minutes on the plan saves the 15 minutes lost to a wrong idea.")
qfix('w41-2', 0, ['Nothing at all', 'Brute force, cost, better plan', 'Your GPA', 'The final code'])
E['w41-2'] = dict(read=1, q="Explain what you say out loud in a coding interview before writing any code.",
 pts=["Restate the problem and ask about inputs, sizes and edge cases.", "Give the brute force and its cost, then the best conceivable runtime.", "Describe the better plan, agree on it with the interviewer, then code."])

lead('w42-1', 'Three short paragraphs', "A cover letter is three short paragraphs, not an essay.")
check('w42-1', 'Three short paragraphs', "What goes in the first paragraph?", ["Your life story", "Why this company and role", "Your marks"], 1, "Show you chose them on purpose: why this company and role, specifically.")
check('w42-1', 'Track every application', "Why track applications in a sheet?", ["No missed deadlines", "Recruiters ask for it", "It looks busy"], 0, "Deadlines, dates and status in one place stop missed deadlines and repeats.")
qfix('w42-1', 0, ['your life story', 'why this company and role', 'your marks', 'your hobbies'])
lead('w42-2', 'One new medium, out loud', "Practice like it's the real thing.")
qfix('w42-2', 0, ['to go slower', 'to build the live habit', 'LeetCode records it', 'no reason at all'])

lead('w43-1', 'The 2-minute project pitch', "Your first mock interview. Start with the story of your project.")
check('w43-1', 'The 2-minute project pitch', "Which belongs in your pitch?", ["Every library used", "A measured result", "Your life story"], 1, "Numbers make the pitch believable: accuracy, testers, response time.")
check('w43-1', 'Expect the deep dive', "\"Why chunk by heading?\" What makes a strong answer?", ["\"It's standard\"", "What you tried first and why", "\"The tutorial said so\""], 1, "Trade-offs and what you tested show real decisions.")
check('w43-1', 'Design questions: requirements first', "\"Scale it to 100,000 users.\" What's your first move?", ["Name a database", "Ask about the load", "Draw microservices"], 1, "Requirements first: questions per second, freshness, budget.")
qfix('w43-1', 0, ['Every library used', 'Problem, build, results, you', 'Your life story', 'The full code'])
qfix('w43-1', 1, ['a confident guess', "\"I don't know; here's how\"", 'changing the subject', 'staying silent'])
qfix('w43-1', 2, ['name a database', 'ask about the load', 'draw microservices', 'add a cache'])
E['w43-1'] = dict(read=1, q="Explain the four parts of a 2-minute project pitch.",
 pts=["The problem: who struggles, and why it matters.", "What you built: one sentence on the architecture.", "Measured results, and exactly which parts you did yourself."])
lead('w43-2', 'One new medium, out loud', "Between mocks, keep your coding sharp.")
qfix('w43-2', 0, ['nothing at all', 'the pattern and its Big O', 'the final answer', 'your name'])

lead('w44-1', 'Fix the three weakest things', "Mock two is about fixing what mock one showed you.")
check('w44-1', 'Fix the three weakest things', "Your pitch ran 4 minutes in mock one. What do you practise?", ["Rewrite it and time it", "Another full mock", "Nothing, it's fine"], 0, "Targeted practice on one weakness fixes it fastest.")
check('w44-1', 'Taking hints well', "The interviewer says \"what if the input were sorted?\" What do you do?", ["Ignore it", "Say what it changes", "Argue the point"], 1, "Show you heard it, say what it changes, and adapt out loud.")
check('w44-1', 'Handle the curveball calmly', "You're stuck. What's a good next step?", ["Solve a small example by hand", "Go quiet and wait", "Give up the question"], 0, "A small example, or a simpler version, usually shows the way forward.")
qfix('w44-1', 0, ['ignore it', 'adapt your plan out loud', 'argue with them', 'start again silently'])
qfix('w44-1', 2, ["It's quicker", 'Targeted repeats work', 'Mocks are expensive', "It isn't useful"])
E['w44-1'] = dict(read=0, q="Explain how you'd use an interviewer's hint well.",
 pts=["Stop and take it seriously, even mid-idea.", "Say out loud what it changes about your plan.", "Adapt the solution, and thank them; using hints well is part of what's scored."])
lead('w44-2', 'Stay sharp', "Last week of the numbered plan.")
