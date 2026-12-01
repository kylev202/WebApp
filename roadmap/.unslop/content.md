# Content (refit to layout.md budgets, Phase 3)

## Voice rules
1. Short declaratives. One fact per sentence. Numbers as numerals with units ("6.5 of 14 h").
2. Second person, present tense, no exclamation marks, no emoji.
3. Say the state plainly: "2 weeks behind", "On plan", "1 week ahead". Never soften, never cheer.
4. Name the thing: "Week 7", "Project 1", "DSA problems", not "progress" or "journey".
5. Doc text is quoted exactly. App text never paraphrases a task.
6. Banned: journey, unlock, level up, crush, streak fire, empower, seamless, "You've got this", em dashes, "Oops".

## App name
- Chosen: **Placement Roadmap** (the doc's own words). Short form in the top bar: none needed; the screen title carries the place.
- Rejected: invented brand names (would add a name the doc never uses).

## Tabs (one word each, ≤ 8 characters)
Week · Roadmap · Skills · Projects · Profile · Reports

## This week
- Title: the doc's week heading split into number and goal: "Week 7" + "pandas" (goal = the heading's text after the colon).
- Date line (≤ 40 chars, app-formatted, no dashes): "11 to 17 Jan · Summer break · 14 h plan".
- Before start: "Starts Monday 30 Nov". After the numbered weeks: "October: Interviews" with the month block's tasks.
- Task row: the doc text; ticked rows show "Done Tue 12 Jan" and "· Claude" when Claude ticked it.
- Overdue group heading: "Still open from earlier weeks (n)".
- Hours: "Hours this week" · "6.5 of 14 h" · button "Log hours".
- Log sheet: fields "Date", "Hours", "DSA problems solved" (optional), button "Save log". Error: "Hours must be between 0.25 and 16."
- Note: label "Note for this week", helper "Blockers or anything Claude should know. Saved when you stop typing." Saved state: "Saved 9:41 pm".

## Layout budgets
- Task text: doc wording, any length; wraps under the stop, never truncated.
- Week goal: doc heading text, wraps to 2 lines at 22px.
- Tab labels ≤ 8 characters (fit 65px at 13px semibold).
- Buttons one line: "Log hours", "Save log", "Write weekly report", "Write monthly report", "Copy as text", "Add a mark", "Record a result", "Add evidence".

## Roadmap
- Title: "Dec 2026 to Dec 2027".
- Status line: "Week 7 of 44 · 1 week behind" | "On plan" | "1 week ahead".
- Legend words: "Summer break ~14 h", "Semester ~8 h", "Checkpoint", "Today", "Your progress".
- Month sheet: month title from the doc, "Month goal:" line, weeks with tasks, checkpoint with tick.

## Skills
- Group names: Programming · DSA · Maths · Data · Machine learning · AI engineering · Build and deploy · Career
- Status words: Not started · Learning · Can explain it · Proven
- Evidence: "Add evidence", fields "Link (https)" and "Note". Error: "Links must start with https://".
- Summary line per group: "3 of 8 proven".

## Projects
- Section names: "Stages", "Targets", "Legal guardrails".
- Metric labels: "Test accuracy", "Refusal rate", "Users", "Test questions". No target in the doc → "No target in the plan".
- Guardrail rows: the doc's bold label + text, tick per project.
- Log metric: "Record a result", fields "Value", "Date". Button "Save result".

## Profile
- "Long-term goal", "2028 placement", "Plan complete", "DSA problems", "Study streak", "Uni average", "Recent changes".
- Streak unit: "study days in a row". Helper: "Wed, Fri and Sun are work days and don't break it."
- Uni marks: "Add a mark", fields "Unit", "Assessment", "Mark (%)". Empty: "No marks yet. Add one when results come out."

## Reports
- Buttons: "Write weekly report", "Write monthly report", "Copy as text".
- Copied: "Copied". Copy refused: "Couldn't copy. Select the text and copy it by hand."
- Empty: "No reports yet. Write one on Sunday night after you tick off the week."

## System states
- Loading: "Opening your roadmap…" After 10 s: "Can't reach your saved data yet. Ticks will save once it connects."
- Not seeded: "Your plan isn't loaded yet. Ask Claude to seed the roadmap from your doc."
- No db: "This page saves to your Claude account. Open it in the Claude app while signed in."
- Write failed: "Couldn't save that tick. Tap to try again." (row stays as it was)
- Read-only: "You can view this roadmap but not change it."

## Missing facts to request from the user
- Accuracy and refusal-rate targets for both projects (the doc gives none; app shows measured values only).

## Round 3 additions (budgets at 390 px)
- Phase line on the path: "<phase> ∙ about <n> h a week" (≤ 40 chars; "Summer break ∙ about 14 h a week"). Once per phase change.
- Month banner: "<Month YYYY>" + theme (theme may wrap to 2 lines), count "<done>/<total>" over "lessons".
- Here stop: tag "This week" / "This month" / "Starts <day>"; button "Start lesson"; line "<code> ∙ <lesson title>" (≤ 280 px, wraps after).
- Top bar: "<Week n | Month> ∙ <pace>" and "<hours>/<target> h" (aria: "Log hours. x of y h this week").
- Skills: "<n> of <total> proven"; "<a> can explain ∙ <b> learning ∙ <c> not started". Rows show a status word only once started.
- Projects: disclosure "About this project".
- Profile: "<pct>% of the plan done", "<d> of <n> lessons done"; "Target <n> by <day>, the end of <month>"; "Study days in a row with hours logged. Study days are Mon, Tue, Thu and Sat; Wed, Fri and Sun are work days and don't break it."; section "Goals".
- Week sheet: "<n> still open from earlier weeks".
- Buttons: sentence case ("Start lesson", "Continue", "Check", "Log hours").

## Round 4: lesson content format (lessons/<month>.json)
- Card: `{k, h, p, code?, out?, tip?, src}`. `k` = idea | example | mistake | real (labels: none / "Worked example" / "Common mistake" / "In real AI work"); cards without `k` render as idea.
- `p`: blank line = new paragraph; lines starting "- " = a list; `**bold**` for the key term (once or twice per card); `` `code` `` for anything you'd type. No italics.
- `out`: the real output of `code`, produced by running it (never hand-written). Display lines in `code` are `print(...)` so the output matches.
- `tip`: one sentence, a practical warning or habit.
- Budget: 4-6 cards, 40-110 words of `p` per card, one idea per card. Pattern: idea(s) -> worked example -> common mistake -> real AI use.
- Done so far: January 2027 (12 lessons, 200-370 words each, 20 executed outputs).
- Round 5: optional `fig: {svg, alt, cap}` on a card. `svg` = a simple inline diagram (viewBox width 340) drawn with the app's colour tokens, built by seed/lessons-src/figs*.py. Parts with class s1-s4 appear in turn. `alt` = what the picture shows, for screen readers; `cap` = one sentence on what to notice. Use a figure only where it carries the card's idea faster than text; 1-3 per lesson. Every number in a figure comes from the card's own example.

## Round 6: the /teach lesson flow (Dec 2026 first)
Each lesson follows the /teach skill's moves (Rosenshine's lesson flow, retrieval and spaced practice, worked example then faded example, explain it back).
- Player order: **warm-up** (up to 3 questions from earlier lessons: review questions that are due, then one each from the lesson 1, 4 and 12 back) -> each card, then its **quick check** -> **explain it back** -> quiz -> end. Missed checks and quiz questions are asked again before the end.
- Review list (localStorage `rm-review-v1`): a question missed the first time is due 1 day later; each right answer in a warm-up pushes it to 3, 7, then 21 days, then it drops off. Wrong again: back to 1 day.
- Card `check: {q, a, ok, why}`: one question that uses the card's idea in a new case, not a definition to recite. 3 options, about the same length. merge.py rotates the options by a stable amount so the right one moves around.
- Card kind `try` ("Your turn"): a partly finished example with a `____` blank, right after a worked example; its check asks what fills the blank. Quiz and IDE are the "on your own" step.
- Lesson `explain: {q, pts}`: a prompt to explain the idea to a friend; you write first (20+ characters), then see 2-4 key points and rate yourself (Got it all / Got some / Missed it). Lesson `read`: the index of the one source to read first (end screen). The end screen also says to ask Claude with the lesson code, and to run the lesson again under 80%.
- Quiz answers: about the same length; the right one in different slots across a lesson.
- Lesson voice (informal teaching voice, not the app's UI voice): a friendly tutor talking to you. Second person, contractions, short paragraphs. Start from a concrete case (a shift, a mark, a file), then name the idea in **bold**: plain words first, the term second. Questions to the reader are fine when the next line or the check answers them. No slang, joke spellings, emoji, hype words or em dashes. Code, outputs and answers stay exact.
- Vietnamese: the same voice with "bạn" (and "mình" where natural), tech terms in English, no chat shorthand. Options that are pure code or numbers aren't translated (they fall back to English).
- Stubs (admin and practice lessons) keep 1-2 cards; checks and explain only where there's an idea to use.
- Every month is in this format (Dec 2026 to Dec 2027). Dec and Jan W6-L1 to W7-L2 were rewritten card by card; the other months keep their cards and add a /teach layer at the end of their cards file, using merge.py's helpers: `lead` (a friendly opening line), `check`, `try_after` (a Your turn card), `qfix` (new quiz answers, same right slot), `adopt` (bring in a lesson that had no source) and `ROTATE_QUIZ = True` (stable rotation of quiz answer slots).
