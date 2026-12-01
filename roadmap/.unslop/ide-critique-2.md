# IDE critique 2 (after fixes). Shots: shots/ide-2/ (390 code bar), shots/ide-3/ (test run), shots/ide-3b/ (Back)
Fixed: pass rows are plain lines with a tick, only failures are boxed with the reason and output; visible "Passed/Failed" removed (kept for screen readers);
tallies only after a run; "Running the tests…" while running; phone code bar = files + ⋯ + Run (Run tests lives in the Tests tab); phone Output gets "Run again"
and drops the duplicate "Output" heading; brief measure capped at 680px on narrow screens; gutter uses ink-muted (4.69:1); dialog heading takes focus on phone.
| # | Dimension | Score | Evidence |
|---|---|---|---|
| D1 | Brief fit | 4 | Workbench at every width; brief → tests → code in one view at 1366 (shots/ide-3/laptop-brief.png). |
| D2 | Hierarchy | 3 | One green Run per view; in Tests the blue Run tests leads. Gold only for an all-passing project. |
| D3 | Type | 3 | Rubik + system mono; 105 columns at 1366 (test); "17 // 5" heading wrap is pre-existing in the lesson player. |
| D4 | Color | 3 | All new pairs ≥ 4.5:1 (contrast.mjs); white on blue/green below AA is Kyle's documented brand choice. |
| D5 | Layout | 3 | Two-column workbench, plain rows, boxes only for failures. |
| D6 | Content | 4 | Each project: goal, 6 requirements = 6 tests, details, example run that matches the real data, doc links, 3 hints, done-when. |
| D7 | Interaction | 4 | Run, input in the output, Stop, tests with reasons and output, timeouts, stale results, Back in lessons; 45/45 checks in test/lab.js. |
| D8 | Access | 3 | Tab lists with arrow keys, sr words for ticks, focus management; editor Tab trap documented (Escape then Tab). |
| D9 | Craft | 3 | Tokens; lint findings justified (pane dividers, scroll sync, global tabular-nums). |
| D10 | Motion | 3 | Spinner while a test runs, slide direction matches Back/Continue. |
| D11 | Responsive | 3 | Phone: 5 tabs, 16px editor, key row; iPhone gets the answers box. |
| D12 | Restraint | 3 | No new hues or decoration. |
Total 39/48, no P0/P1, every dimension ≥ 3. Gate passed after 1 fix loop. Open P2: on phones the on-screen keyboard can cover the key row on some browsers; editor has no find/replace.
