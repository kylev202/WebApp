# Brief, round 3: Placement Roadmap (redesign)
Register: product     Mode: redesign     Size: L     Round 1 brief: brief-r1.md

## Core
- Who and where: Kyle, second-year CS student at Swinburne (Hawthorn), on his iPhone as a home-screen app. Study evenings Mon, Tue, Thu at a desk, Saturday project block, Sunday-night review; quick ticks one-handed on the tram. Dark mode matters.
- Job: open the app and within 5 seconds know which week it is, whether he is behind, and start the next lesson in one tap. Secondary: log hours, tick lessons and checkpoints, write the Sunday report, track skills and the two projects.
- Voice words:
  - **A lesson app's path** (Kyle's words: "like Duolingo"): chunky, raised, tappable; progress you can see on a path.
  - **A blunt tutor**: rules out cheerleading and emoji; says "2 weeks behind" and names the next lesson.
  - **A pilot's logbook**: every entry dated, hours add up, nothing invented.
- Reference: a language-learning app's lesson path for mechanics only. Not copied: its palette, type, mascot or trade dress (critique 0, R0-F2).
- Real content: everything in data/plan.json (44 weeks, 3 month blocks, 122 lessons with written cards and quizzes, 10 checkpoints, 66 skills, 2 projects, 5 guardrails, goals), plus Kyle's progress in localStorage. MISSING: nothing blocking. SAMPLE: test data only.

## Must survive (redesign)
- IA: Roadmap (home), Skills, Projects, Profile (with Reports). URLs #roadmap #skills #projects #profile, and the #week/#reports redirects.
- Every doc string word for word; the storage format (roadmap-progress-v1) and all write paths; the lesson JSON format.
- All states: loading, no storage, empty plan, before start, mid-plan, after Week 44 (month blocks), read-only, failed save with Try again, Undo on Remove, form errors that keep input.
- Keyboard and screen-reader behaviour from round 1 (focus kept across re-renders, sheets trap and return focus, live region).
- test/run.js passes (updated only where markup changes).

## Success criteria
- Every text pair passes AA in both themes (R0-F1).
- Swap test passes: it could not be mistaken for Duolingo's own skin (R0-F2).
- Roadmap first view names the week, the month, the pace, the hours and Start lesson at 390 x 844.
- Projects and Skills each have one focal element; nothing he acts on sits below a wall of text.
- 820 and 1440 have their own arrangement.
