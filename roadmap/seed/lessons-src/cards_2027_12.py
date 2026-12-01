# December 2027: a stretch goal over the break, and preparing for the placement. /teach format (roadmap/.unslop/content.md, round 6).
C = {}; Q = {}; E = {}
ROTATE_QUIZ = True
adopt('m2027-12-1', 'm2027-12-2')
lead('m2027-12-1', 'Pick one stretch goal', "The plan is done. One last choice for the break.")
check('m2027-12-1', 'Pick one stretch goal', "How many stretch goals should you take on over the break?", ["One", "All three", "None"], 0, "One goal you finish beats three you start.")
lead('m2027-12-2', 'Ask, then learn the top two', "Your placement starts soon. Spend the break on what your team actually uses.")
check('m2027-12-2', 'Ask, then learn the top two', "How do you find out what to learn before day one?", ["Ask your placement manager", "Guess from the job ad", "Learn everything"], 0, "They know the team's stack, so ask and focus on the top two.")
qfix('m2027-12-2', 0, ['Guess', 'Ask your manager', 'Learn everything', 'Wait until day one'])
