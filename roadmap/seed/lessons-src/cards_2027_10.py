# October 2027: during interview season.
C = {}; Q = {}
C['m2027-10-1'] = [
 dict(k='idea', h='Ready at short notice', src=0,
  p="Interviews can arrive with a few days' notice. Keep two fixed 40-minute slots a week: one for problems, one for explaining a project out loud. Small, steady practice keeps the skills warm without taking over semester."),
 dict(k='idea', h='Redo, don’t just do', src=0,
  p="Spend at least one problem a week on a **redo**: a problem you needed help with 2 to 7 days ago, solved from a blank editor. Use the others for new problems in your weakest topics.\n\nKeep the one-line notes per problem (pattern, key idea, mistake). Before an interview, reading 20 of those lines refreshes more than solving 2 new problems."),
 dict(k='example', h='A project explanation, recorded', src=0,
  p="Alternate the projects each week. Record a 2-minute explanation on your phone, then watch it once and note one thing to change:\n- did you state the problem in one sentence?\n- did you give a number?\n- did you say what **you** decided, and why?\n\nFive minutes of this a week keeps the pitch sharp long after the projects are finished."),
 dict(k='mistake', h='Stopping once applications are in', src=0,
  p="It's tempting to stop practising while you wait to hear back. Skills fade within weeks, and the first interview invitation often arrives with little notice.\n\nThe two slots are the minimum. If an interview is booked, add a third slot that week for the company's likely question types.",
  tip="Keep a list of your 10 best-understood problems to rehearse the night before any interview."),
]
Q['m2027-10-1'] = [
 dict(q="Why redo old problems instead of only new ones?", a=["They're easier", "Solving from a blank editor after a gap builds recall", "New ones are banned", "To finish faster"], ok=1, why="Recall after a gap is what interviews test."),
 dict(q="What should a recorded project explanation always include?", a=["Every library", "The problem, a number, and your decisions", "Jokes", "Your marks"], ok=1, why="Those are what interviewers listen for."),
]
C['m2027-10-2'] = [
 dict(k='idea', h='Research the company', src=0,
  p="Read their website, products, recent news and the role ad. Then answer three questions in writing:\n- what does the company sell, and to whom?\n- where would AI fit, or where does it already?\n- which of your projects is closest to their work, and why?\n\nThat third answer lets you connect every story you tell to what they need."),
 dict(k='idea', h='Prepare questions that show thought', src=0,
  p="Bring three questions you actually want answered:\n- what would a placement student work on in the first month?\n- how is model quality measured on your team?\n- what does a great placement student do differently?\n\nAvoid questions the website answers. Good questions show judgement and help you decide whether you want the job."),
 dict(k='example', h='The night before', src=0,
  p="- re-read both project READMEs, especially the results tables\n- say each STAR story aloud once\n- skim your problem notes: patterns and mistakes, not full solutions\n- check the time, place or video link, and test your camera and microphone\n- sleep\n\nNo new topics the night before. Rehearse what you already know."),
 dict(k='mistake', h='Treating every interview the same', src=0,
  p="A research lab will probe ML depth; a consultancy will probe communication and client work; a startup will ask what you can build quickly. Re-weight your practice to fit: more maths for the lab, more pitch and STAR for the consultancy, more project walkthrough for the startup.",
  tip="If the ad lists a tool you haven't used, prepare an honest line on how you'd learn it."),
]
Q['m2027-10-2'] = [
 dict(q="Which is the best question to ask an interviewer?", a=["What does your company do?", "What would a placement student work on in the first month?", "How much leave do I get?", "Did I pass?"], ok=1, why="It shows interest and helps you judge the role."),
 dict(q="The night before an interview you should…", a=["learn a new topic", "rehearse what you already know and sleep", "do 10 hard problems", "rewrite your resume"], ok=1, why="Recall and rest beat cramming."),
]
C['m2027-10-3'] = [
 dict(k='idea', h='Thank, then reflect', src=0,
  p="Within 24 hours, send a two or three line thank-you: one specific thing you enjoyed discussing, and that you're keen on the role. It's courteous and keeps you in mind.\n\nThe same day, write down every question you were asked and how you answered, while you still remember."),
 dict(k='idea', h='Fix your weakest answer next', src=0,
  p="From your notes, pick the answer you were least happy with and practise it before the next interview: rewrite the story, re-solve the problem, or look up what you didn't know.\n\nQuestions repeat across companies. Each interview you learn from makes the next one easier, whatever the result."),
 dict(k='idea', h='Rejections and offers', src=0,
  p="A rejection is normal and often says more about fit or timing than ability. If they offer feedback, take it, thank them, and add it to your fix list.\n\nWhen an offer comes, weigh more than the pay: the work you'd actually do, who you'd learn from, and how it fits your 2028 transfer plan. It's normal to ask for a few days to decide, and to ask questions before you accept."),
 dict(k='mistake', h='Notes that are too vague', src=0,
  p="\"The interview went okay\" can't be practised. Write the exact question, what you said, and what a better answer would include. Specific notes turn into specific practice.\n\nKeep all of them in one document; by the end of the season it's your personal list of likely questions.",
  tip="Note the interviewer's name for the thank-you email before you leave the call."),
]
Q['m2027-10-3'] = [
 dict(q="When should you send a thank-you note?", a=["Within 24 hours", "After a week", "Only if you get an offer", "Never"], ok=0, why="Soon, short and specific."),
 dict(q="After a rejection, the most useful step is…", a=["stop applying", "ask for feedback and add it to your fix list", "argue the decision", "change careers"], ok=1, why="Each interview improves the next."),
 dict(q="Weighing an offer, which matters besides pay?", a=["Nothing", "The work, who you'd learn from, and fit with your plans", "Office décor", "Company logo"], ok=1, why="A placement is about learning and direction."),
]

# ---------- /teach layer (round 6, content.md) ----------
ROTATE_QUIZ = True
lead('m2027-10-1', 'Ready at short notice', "Applications are in. Now stay ready, because invitations come fast.")
check('m2027-10-1', 'Ready at short notice', "How much weekly practice keeps you interview-ready?", ["Two fixed 40-minute slots", "A full day once a month", "Nothing until invited"], 0, "Small, regular practice keeps skills fresh without burning you out.")
check('m2027-10-1', 'Redo, don’t just do', "Which problem makes the best redo?", ["One you needed help with last week", "One you solved fast", "A brand-new hard one"], 0, "Solving it alone after a short gap is what proves it stuck.")
check('m2027-10-1', 'A project explanation, recorded', "Why record your explanation?", ["To post it online", "To catch what to fix", "Recruiters ask for it"], 1, "Watching it once shows the one thing to change next time.")
qfix('m2027-10-1', 0, ["They're easier", 'Solving after a gap sticks', 'New ones are banned', 'To finish faster'])
qfix('m2027-10-1', 1, ['Every library', 'Problem, number, decisions', 'Some jokes', 'Your marks'])
E['m2027-10-1'] = dict(read=0, q="Explain why redoing problems after a gap matters while you wait for interviews.",
 pts=["Skills fade within weeks if you stop.", "Solving a problem again from a blank editor, days later, shows whether the pattern really stuck.", "Two small fixed slots a week keep you ready for an invitation at short notice."])

lead('m2027-10-2', 'Research the company', "An invitation arrived. Here's how to walk in prepared.")
check('m2027-10-2', 'Research the company', "Which is the most useful thing to find out before the interview?", ["Where AI fits in their work", "The CEO's birthday", "Their office address"], 0, "It lets you connect your projects to what they actually do.")
check('m2027-10-2', 'Prepare questions that show thought', "Which question shows the most thought?", ["What does your company do?", "How is model quality measured here?", "Did I pass?"], 1, "It shows you understand the work and care how it's done.")
check('m2027-10-2', 'Treating every interview the same', "A research lab invites you. What do you practise most?", ["ML depth", "Client small talk", "Speed-building apps"], 0, "A lab will probe how well you understand the models.")
qfix('m2027-10-2', 0, ['What does your company do?', 'What would I work on first?', 'How much leave do I get?', 'Did I pass the interview?'])
qfix('m2027-10-2', 1, ['learn a new topic', 'rehearse, then sleep', 'do 10 hard problems', 'rewrite your resume'])
E['m2027-10-2'] = dict(read=0, q="Explain how you'd prepare for a specific company's interview.",
 pts=["Research what they sell, to whom, and where AI fits or could fit.", "Prepare three questions you really want answered.", "Re-weight your practice to the kind of company: ML depth, communication, or building fast."])

lead('m2027-10-3', 'Thank, then reflect', "The interview's over. What you do next still counts.")
check('m2027-10-3', 'Thank, then reflect', "When should the thank-you go out?", ["Within 24 hours", "After a week", "Only with an offer"], 0, "Quick and specific keeps you in mind.")
check('m2027-10-3', 'Rejections and offers', "You're rejected and offered feedback. What do you do?", ["Decline it", "Take it, thank them", "Argue the decision"], 1, "Feedback goes straight onto your fix list.")
check('m2027-10-3', 'Notes that are too vague', "Which note can you actually practise?", ["\"It went okay\"", "The exact question and a better answer", "\"Be more confident\""], 1, "Specific notes turn into specific practice.")
qfix('m2027-10-3', 1, ['stop applying', 'ask for feedback, fix it', 'argue the decision', 'change careers'])
qfix('m2027-10-3', 2, ['Nothing else', 'The work and the people', 'Office décor', 'Company logo'])
E['m2027-10-3'] = dict(read=0, q="Explain what you do in the 24 hours after an interview.",
 pts=["Send a short thank-you mentioning one specific thing you discussed.", "Write down the exact questions, your answers and what a better answer would include.", "Pick your weakest answer and practise it before the next interview."])
