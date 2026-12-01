# Lesson sources (January 2027 pilot)

Run from anywhere: `python3 -I merge.py` (cards; executes every code block and stores its real output), then `python3 mergefig.py` (attaches the SVG figures).
merge.py rewrites the cards, so always run mergefig.py after it. Format: roadmap/.unslop/content.md.

## Other months (book-informed rewrite, Nov 2026)
`python3 -I merge.py <YYYY-MM>` then `python3 mergefig.py <YYYY-MM>` builds one month from `cards_<YYYY_MM>.py` (cards `C`, optional rewritten quizzes `Q`) and `figs_<YYYY_MM>.py`. Lessons not in `C` are left as they are.
Content draws on CLRS (Introduction to Algorithms), Russell & Norvig (AI: A Modern Approach), Kleppmann (Designing Data-Intensive Applications), Richards & Ford (Fundamentals of Software Architecture) and McDowell (Cracking the Coding Interview), written in our own words, no citations shown.

## Code lab (Dec 2026 build lessons)
`python3 -I labs_2026_12.py` writes `lab: {intro, outro?, projects: [...]}` into lessons/2026-12.json: per project a brief (goal, specs, example run, doc links, hints), starter files and behaviour tests. Build lessons with a lab open as an IDE (py-worker.js runs Python with Pyodide and the tests). merge.py leaves `lab` alone. Test: `node test/lab.js <pyodide npm package dir>`.
