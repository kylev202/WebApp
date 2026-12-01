# Decisions: Placement Roadmap app

- Mode: new build. Size: L (six-screen app). Date: 2026-11-26.
- Team: all nine unslop roles. The creative director plays the building roles solo (role files read in turn).
  The design critic runs as one fresh subagent, so the judge did not build the work.
- Project root for this app: `WebApp/roadmap/` (the repo holds several apps; Loop lives in `loops/`).
  Loop's design system is Loop's brand, not this app's: this is a separate product, so unslop directions apply.
- Platform: a published Claude artifact (one self-contained HTML page) with the `db` and `user` capabilities.
  The source lives in `roadmap/index.html` and is published from that file.
- Source of truth: the doc "AI Placement Roadmap: Week-by-Week Plan" (rev 81, read 2026-11-26).
  Seed data is generated from the doc's XML by script, so task wording is copied, never retyped.
- Memory: `log.mjs recent` and `lessons` returned no history (first unslop project here).

## Phase 2: direction chosen
- Kyle chose **A: Line 28** and accepted all eight plan assumptions (2026-11-26). Contract in direction.md.

## Phase 3: system, Gate 3 (coherence): pass
- Type: Overpass only (400/600/800), specimen-tested against Atkinson Hyperlegible Next and Public Sans.
- Colour: neutral panels, coded line colours (orange break, teal semester), one accent (signal yellow) with written usage rules; contrast.mjs passes every text pairing in both themes; the two fails are by-rule (accent never on light ground, decorative hairlines).
- Layout: six screens, six different layout families, no cards, one radius rule (10 / 16, inner = outer minus padding), 44px+ targets, safe areas.
- Copy refit to budgets; app copy has no dashes; doc wording keeps its own en dashes (doc wins, noted for the lint step).

## Phase 6: critique 1 (31/48, fix), fix loop 1
- F6 tab icons: kept a bespoke set on purpose. The direction's imagery is "the line diagram itself", and every icon now uses the same rail-and-stop vocabulary at one 2 px stroke in a 22 px box: Week = rail with stops, Roadmap = line with an interchange, Skills = the app's four status marks (empty, half, three-quarter, full), Projects = a branch line, Profile = the terminus (goal), Reports = a timetable board with stops. A stock family (Lucide, Tabler) would bring a second visual language next to the line.
- Dark-mode focus ring is signal yellow: it reads as "you are here" for the keyboard, consistent with contract 2.
- F1: semester is now a cased line (two rails) everywhere (roadmap, rails, legend), break stays solid, so the routine code survives grayscale and colour blindness.
- F23 (terminus station for the 2028 goal, a labelled gap bracket) logged as an idea, not built: no feature additions this round.

## Phase 6 result: critic gate passed
- Critique 1: 31/48 (fix) -> critique 2: 36/48 (fix) -> critique 3: 38/48 (fix) -> critique 4: 40/48, ship. Three fix loops, each re-shot.
- Final: no P0/P1/P2; every dimension 3 or 4 (Typography, Colour, Craft, AI-slop absence at 4); distinctiveness 3.
- Open P3s: focus after "Try again" lands on Remove rather than the row; under VoiceOver the Undo toast still hides after 6 s. Idea not built: a 2028 terminus station and a labelled ahead/behind bracket.
- Only Chromium was available: Undo and the failed-save revert need one check on Kyle's iPhone.

## Phase 7: ship and learn
- Final system: Overpass 400/600/800; neutral panels; orange = break line (solid), teal = semester line (cased); signal yellow for action and "you are here"; six layout families.
- Logged with `log.mjs add` (score 40).
- Lessons: simulate failed writes and keyboard focus across re-renders in the first critique; never cut doc text to fit; code routines by shape as well as hue; register listeners with addEventListener (onfocusin is not a handler property); Overpass's U+00B7 has zero advance width.

## Round 2 (2026-11-27): P3 fixes, targets, terminus
- R4-F1 fixed: a toast remembers which control had focus before it took focus; when it hides, focus goes back there (the task row after Try again), else to the fallback.
- R4-F2 fixed: action toasts (Undo, Try again) have no timer. They stay until a tap or click elsewhere, Escape, a screen change or the next toast. A drag (scroll) is not a tap. Plain confirmations still hide after 2.6 s.
- Targets: Kyle approved suggested targets and added them to the doc (rev 83, "What proves it works" for both projects). Seed v2 copies them; the seed now asserts every target string appears in the doc. Only projects/p1, projects/p2 and meta/app changed, so only those were written.
- R4-F3 built: the line runs on as dashed planned track to a terminus bar labelled "2028 placement" with the profile goal in full (wrapped, never cut). The bracket between progress and today carries the pace words along it, centred when it fits, else starting at the diamond.
- Checks: test/run.js 55/55 (new toast, terminus and bracket checks fail on the old page); lint clean; no overflow at 320/390/820, light and dark.
- Still open: the Undo and failed-save check on Kyle's iPhone (WebKit not available here).

## Round 3 (2026-11-29): redesign of the whole app
- Mode: redesign. Size: L. Request: "optimise the design, ui and ux of the entire roadmap app" via frontend-web-design (runs unslop, installed at commit c2243d8).
- Context: after round 2 the app became a standalone PWA (no Claude, progress on the device) and was restyled as a lesson-app path; Week was folded into Roadmap and Reports into Profile. The round 1 brief and direction no longer describe it (kept as brief-r1.md, direction-r1.md).
- Team: solo. This session may not spawn subagents unless Kyle asks, so the creative director plays every role from its role file, critic included; the rubric is re-read before each critique and the shots are judged as if someone else made them.
- Memory: log.mjs recent and lessons are empty in this environment (the round 1 log entry was not kept).
- Critique 0 (baseline): 27/48, fix. P1: AA contrast fails on every filled control; swap/category fail (Duolingo's palette). Sent back to Phase 2.
- Phase 2: three directions written (A evolve "Own path", B "Night tram", C "Level map"); recommendation A with B's sticky month sign and wide layout. Size L: Kyle chooses.
- Kyle chose **A: Own path**, iPhone only (no wide layout). Contract in direction.md.
- Phase 3 (Gate 3 pass): Rubik replaces the direction's Lexend, which has no tabular figures (measured). Palette in color.md, every pair computed. Radius rule 14 / 20 / full.
- Build: tokens and palette, Rubik weights, sentence-case buttons, no shines, sticky compact month banner, phase line once per routine change, drawn track (solid = break, cased = semester), centred current stop, Skills progress first, Projects spec behind "About this project", Profile led by plan progress, icon recoloured (Kyle's star face kept), manifest and theme colours, cache v1.1.0.
- Critique 1: 37/48, fix (P2: wide brackets in Rubik, here stop off-centre). Fix loop 1 -> critique 2: 39/48, ship. Open P3: doc brackets in Rubik, broken preview script, Safari check.
- Process note: round 1's critique files were renamed critique-r1-*.md so round 3 numbers from 0.
- Logged with log.mjs add (score 39).
- Round 3b: Kyle asked to keep the lesson-app (Duolingo) colours. Restored the fills, neutrals, icon and manifest colours; kept deeper same-hue shades for coloured text (color.md). Everything else from round 3 stays (Rubik, track, sticky month, screen changes). Consequence, recorded not hidden: contract item 2 and critique 0's R0-F1/R0-F2 are reopened by choice. White labels on bright fills are below AA, and the swap test fails on colour again (D1 and D4/D8 would score 2 on the rubric). Cache v1.1.1.
- Round 3c: Kyle doesn't like the dark theme. The app is light only (color-scheme: light; one theme-color). The dark values stay in the light-dark() tokens but are never used. Cache v1.1.2.

## Round 4 (2026-11-29): deeper lessons and lesson-app effects
- Kyle: "improve the text format and detail and depth of lesson... replicate the douligo animation and effect". Choices: pilot on January 2027; more teaching cards + richer text format; answer feedback motion, progress + streak, lesson-complete screen (no sounds, no new question types).
- Content: 12 January lessons rewritten as 4-6 typed cards (idea, worked example, common mistake, real AI use), 200-370 words each (was ~58). Every displayed output was produced by executing the code. Quizzes and sources unchanged.
- Player: rich text renderer (escaped first), card-type labels, output and tip blocks; persistent top bar so the progress bar animates; streak counter; feedback motion; finish screen with stat cards, count-up and a one-shot burst. Contract change by Kyle's request: "no confetti" relaxed to one short burst on lesson completion.
- Found and fixed a round 3 regression: all "@" had been stripped from the CSS (reduced-motion rule and bob keyframes dead). Test added.
- Critique 3: two P1s and a P2 fixed in one loop; 38/48, ship.

## Round 5 (2026-11-29): diagrams in lessons
- Kyle asked for diagrams and images that illustrate the lessons and set their pace; internet images or generated ones allowed (personal use). Chosen: hand-built SVG diagrams from each card's own numbers, in the app's colours and font, offline, with a staged reveal. Generated images were not used because they get numbers, labels and arrows wrong; no internet images were needed.
- 21 figures across January's 12 lessons (1-3 each). Sources in seed/lessons-src/. Critique 4: 38/48, ship.

## IDE redesign (Dec 2026, size M, solo roles)
Mode: redesign of the code lab. Direction 2 "Workbench" chosen over "evolve" (lesson still outranks code) and "dark terminal" (breaks Kyle's light-only brand).
Files: ide-critique-0/1/2.md, ide-brief.md, ide-direction.md (contract), ide-build-notes.md. Score 28 → 36 → 39/48.
Lessons: score the tests pane at a failing state, not only the happy path; phone code bars hold one action, not two.
