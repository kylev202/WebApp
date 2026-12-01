# IDE build notes
- Data: lessons/2026-12.json "lab" (projects, briefs, tests), written by seed/lessons-src/labs_2026_12.py. Tests are Python checks run in py-worker.js (`test` message): fresh folder per test (your .py files + the test's files), set input lines/args, then `check` with helpers.
- An empty program is never tested ("Write some code first"); a test still running after 6 s is stopped.
- WebKit (Safari, iOS browsers) gets the answers box instead of typing during a run: Pyodide's Safari mode can't pause for input().
- Storage: localStorage roadmap-lab-v2 (per lesson: open project, panel, files, hints, results). v1 files carry over.
- Reference solutions used to check every test (all pass; starters fail) are kept out of the repo on purpose, so the answers aren't one click away.
- Lint: rule 13 hits are neutral pane dividers; the scroll listener syncs the highlight layer; tabular-nums is set on body.
