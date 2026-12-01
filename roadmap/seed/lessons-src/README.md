# Lesson sources (January 2027 pilot)

Run from anywhere: `python3 -I merge.py` (cards; executes every code block and stores its real output), then `python3 mergefig.py` (attaches the SVG figures).
merge.py rewrites the cards, so always run mergefig.py after it. Format: roadmap/.unslop/content.md.

## Other months (book-informed rewrite, Nov 2026)
`python3 -I merge.py <YYYY-MM>` then `python3 mergefig.py <YYYY-MM>` builds one month from `cards_<YYYY_MM>.py` (cards `C`, optional rewritten quizzes `Q`) and `figs_<YYYY_MM>.py`. Lessons not in `C` are left as they are.
Content draws on CLRS (Introduction to Algorithms), Russell & Norvig (AI: A Modern Approach), Kleppmann (Designing Data-Intensive Applications), Richards & Ford (Fundamentals of Software Architecture) and McDowell (Cracking the Coding Interview), written in our own words, no citations shown.

## Code lab (Dec 2026 build lessons)
A lesson can carry `lab: {files: {name: starter text}, open, args?}` in lessons/<month>.json. On a desktop screen it opens a Python editor beside the lesson (py-worker.js runs it with Pyodide). merge.py leaves `lab` alone. Test: `node test/lab.js <pyodide npm package dir>`.
