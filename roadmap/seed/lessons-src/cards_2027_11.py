# November 2027: exams, accepting the offer, visa and fees. /teach format (roadmap/.unslop/content.md, round 6).
C = {}; Q = {}; E = {}
ROTATE_QUIZ = True
adopt('m2027-11-1', 'm2027-11-2', 'm2027-11-3')
lead('m2027-11-1', 'Exams come first', "Even with an offer in hand, this month starts with exams.")
check('m2027-11-1', 'Exams come first', "An interview invitation arrives during exams. What do you do?", ["Reply and schedule it", "Ignore it until December", "Drop an exam for it"], 0, "Interviews and offer emails can't wait; everything else can.")
qfix('m2027-11-1', 0, ['Everything', 'Interviews and offers', 'Only DSA', 'Nothing at all'])
lead('m2027-11-2', 'Accept in writing, on time', "An offer only counts once it's accepted properly.")
check('m2027-11-2', 'Accept in writing, on time', "What comes right after accepting?", ["Ask about the transfer form", "Wait for day one", "Nothing else"], 0, "The transfer to the professional degree has its own form and deadline.")
qfix('m2027-11-2', 0, ['wait for the start date', 'ask about the transfer form', 'decline others rudely', 'nothing at all'])
lead('m2027-11-3', 'Ask the experts, get it in writing', "An extra year changes more than your timetable.")
check('m2027-11-3', 'Ask the experts, get it in writing', "What can an extra year affect?", ["Your CoE, visa and fees", "Only your timetable", "Nothing official"], 0, "Each of those may need updating, so check with the advisers.")
qfix('m2027-11-3', 0, ['A friend', 'Swinburne advisers, Home Affairs', 'An online forum', 'Your employer'])
