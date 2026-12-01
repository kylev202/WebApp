# IDE brief (redesign of the code lab, Dec 2026)
- **Scene:** Kyle, on a 13–14" laptop (1366×768 to 1440×900) at the desk on a study morning, sometimes on the phone on the tram, writing Week 1's three programs with no AI.
- **Job:** pick a program, read exactly what it must do, write it, run it, and get a clear yes/no from tests per requirement. Go back to the lesson notes any time.
- **Voice words:** a workbench (tools in fixed places, nothing moves while you work); a blunt tutor (says what's wrong and where, no praise padding); a logbook (ticks you can see per program).
- **Named reference:** the lesson-app brand already in this app (green/blue/gold, Rubik, chunky 3D buttons) applied to an exercise runner like Exercism's in-browser editor: instructions left, code right, tests as a checklist.
- **Content inventory:** per project: title, goal sentence, requirements (each one = one test), example run transcript, "you'll need" doc links, 2–3 progressive hints, done-when line; starter files; tests with names, pass/fail, failure reason, program output. Lesson notes (existing cards + quiz). Mark lesson done.
- **States:** Python loading, ready, running, waiting for input, finished, finished with error, stopped, load failed; tests not run, running (per test), pass, fail, timed out; empty console; saved / saving / storage full; all tests passing.
- **Success criteria:** at 1366×768 the brief, the code and the console are visible at once with the editor ≥ 80 columns; each W1 program has ≥ 4 tests; phone 390 can edit, run, answer input() and run tests; any lesson can go back a step.
- **Must survive:** brand tokens, lesson player for normal lessons, keyboard shortcuts, saved code (v1 files migrate), sounds.
- **Assumptions:** "4 projects" was a typo for 3 (Kyle confirmed). Tests check behaviour, not exact wording (Kyle's choice); the brief fixes only what a test needs (the to-do commands, the [x] marker).
