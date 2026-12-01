# Lesson sources (January 2027 pilot)

Run from anywhere: `python3 -I merge.py` (cards; executes every code block and stores its real output), then `python3 mergefig.py` (attaches the SVG figures).
merge.py rewrites the cards, so always run mergefig.py after it. Format: roadmap/.unslop/content.md.

## Other months (book-informed rewrite, Nov 2026)
`python3 -I merge.py <YYYY-MM>` then `python3 mergefig.py <YYYY-MM>` builds one month from `cards_<YYYY_MM>.py` (cards `C`, optional rewritten quizzes `Q`) and `figs_<YYYY_MM>.py`. Lessons not in `C` are left as they are.
Content draws on CLRS (Introduction to Algorithms), Russell & Norvig (AI: A Modern Approach), Kleppmann (Designing Data-Intensive Applications), Richards & Ford (Fundamentals of Software Architecture) and McDowell (Cracking the Coding Interview), written in our own words, no citations shown.

## Code lab (Dec 2026 build lessons)
`python3 -I labs_2026_12.py` writes `lab: {intro, outro?, projects: [...]}` into lessons/2026-12.json: per project a brief (goal, specs, example run, doc links, hints), starter files and behaviour tests. Build lessons with a lab open as an IDE (py-worker.js runs Python with Pyodide and the tests). merge.py leaves `lab` alone. Test: `node test/lab.js <pyodide npm package dir>`.

## Vietnamese (EN | VI toggle)
Lesson slides, quizzes and build-lesson briefs have Vietnamese text in `vi/<YYYY-MM>.txt` ("key: text", newlines as `\n`). `python3 -I vi_tool.py export <month>` lists the English strings to translate; `python3 -I vi_tool.py build` writes `lessons/vi/<month>.json` and checks that inline code, bold and list markup survived. Code, outputs, figures, IDE tests and the app's buttons stay in English. A missing key falls back to English.

## /teach format (round 6, December 2026 first)
`cards_<YYYY_MM>.py` holds every lesson of the month: cards (with optional `check` and `k='try'` cards), `Q` quizzes and `E` explain-it-back prompts (`{q, pts, read}`). Format and voice: roadmap/.unslop/content.md, round 6. Build order: `python3 -I merge.py <month>`, `python3 mergefig.py <month>`, then `python3 -I vi_tool.py export <month>` / `build <month>` for Vietnamese (check options are rotated by merge.py, so export after merging). Run merge.py from a scratch folder: it executes the card code (April needs scikit-learn). Months after January add a /teach layer at the end of their cards file with merge.py's helpers (lead, check, try_after, qfix, adopt, ROTATE_QUIZ); see content.md round 6.
