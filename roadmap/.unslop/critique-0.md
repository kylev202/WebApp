# Critique 0: baseline before the round 3 redesign (2026-11-29)
Brief: Kyle, second-year CS student, iPhone home-screen app (standalone PWA, progress on the device), evenings at a desk and one-handed on the tram | Job: open, see where he is, start the next lesson or tick it, log hours | Voice (round 2 restyle, undocumented): "a friendly coach, a blunt tutor", bright and chunky, lesson-app path | Reference: a language-learning app's lesson path (Kyle asked for "like Duolingo")
Evidence: .unslop/shots/0/ (every screen at 390, 820 and 1440 light, 390 dark, the week sheet, lesson card and quiz; contact sheets cs-*.png). Rendered with the test harness's seed and Week 7 sample progress (the .unslop/preview pages no longer load the plan: store.js replaced the mock db, so shoot.mjs only captured the error state). | lint: 4 hits, all rule 2 (uppercase tracked labels: .btn, .banner .b-meta, .here-tag, .ls-kicker) | contrast: see D4 | overflow: none at any width
Process note: solo mode (no subagents in this session), so this critique was written by the same model that built round 2. The rubric was re-read from the top first.

Quick tests: 5-second pass (Week 7, 2 weeks behind, 4.5 of 14 h, Start lesson) | Squint pass on Roadmap, fail on Skills and Projects (no focal element) | **Swap fail**: the palette is Duolingo's own hex values (#58cc02, #1cb0f6, #ffc800, #ff4b4b, dark #131f24 / #37464f) with a rounded heavy sans, raised discs and a "THIS WEEK" bubble. Duolingo could ship this unchanged | **Category fail**: "gamified learning app" predicts every visual choice | Grayscale: break vs semester months differ by hue only on the banners | Delete: the ~14 h banner eyebrow repeats on 13 banners; "Not started" repeats on 64 skill rows

## Scores
| Dimension | Score | Evidence |
|---|---|---|
| D1 Brief fit and distinctiveness | 1/4 | Swap and category fail (above). Mechanics fit Kyle's request; the identity is borrowed, not owned. Nothing comes from Kyle's world (Melbourne, CS, the placement) |
| D2 Visual hierarchy | 2/4 | Roadmap: clear (here node, Start). Skills: 66 equal rows, no focal point (skills-light-390). Projects: five paragraphs of spec push Stages, the thing he acts on, to y≈1100 (projects-light-390). Profile: the 22 px long-term goal outranks "Plan complete" |
| D3 Typography | 3/4 | Nunito only, one scale, balance/pretty set. Meta under Start wraps to two 13 px lines (roadmap fold 390). Uppercase tracked labels on buttons, banners, the here tag and the lesson kicker |
| D4 Color and contrast | 1/4 | **White on #58cc02 = 2.09:1, on #1cb0f6 = 2.44:1, on #ffc800 = 1.55:1**: every primary button label, every month banner, the gold checkpoint label. #1899d6 on #ddf4ff (selected segment, active tab) 2.81:1; #58a700 on #d7ffb8 (quiz "Nice!") 2.72:1; #afafaf idle icons 2.19:1. Muted text passes (5.0:1 light, 6.45:1 dark) |
| D5 Layout, spacing and alignment | 2/4 | Roadmap fold: the sticky bar cuts the month banner in half, so the current month is never named in the first view (roadmap-fold-light-390). Profile wraps text-only stats in cards. Path nodes float with no connecting track, so order reads only by labels |
| D6 Content and copy | 3/4 | Doc text whole, plain voice. Redundant: "Not started" on every skill row, "Week 9 / W9-L2" double label on project stages, "~14 h a week" on every banner |
| D7 Interaction and states | 3/4 | All states from round 1 still exist (loading, empty, no storage, failed save with Try again, Undo). The week sheet is long: Start, lessons, overdue, hours, note in one scroll (sheet-week-bottom). Skills and Projects have no way to collapse what is done |
| D8 Accessibility | 1/4 | AA contrast fails on the primary path (Start lesson, Continue, Check). Keyboard path, focus return, 44 px targets and reduced motion are fine |
| D9 Craft details | 3/4 | Tokens throughout, tabular figures, one icon family. Radii: 8, 12, 14, 20, 50%: the raised disc, chip and banner use three radius rules |
| D10 Motion purpose | 3/4 | Press-down on raised controls (feedback). The here tag bobs forever (`animation: bob infinite`): a decorative loop |
| D11 Responsiveness | 2/4 | 820 and 1440 are the phone column centred on white (roadmap-fold-light-1440): no arrangement for a laptop or iPad, the path is a thin strip |
| D12 AI-slop absence | 3/4 | No gradients, glass or fake UI. The tell is second-order: a faithful clone of one famous app's skin |
| Total | 27/48 | |

## Findings (P0 first)
| ID | Sev | Dim | Rule / canon | Evidence | Fix | Owner |
|---|---|---|---|---|---|---|
| R0-F1 | P1 | D4 D8 | R15, A11Y-1.4.3 | White labels on green/blue/gold buttons and banners at 1.55-2.44:1 | New palette where every filled control carries its label at ≥ 4.5:1 (darker fills with white, or light fills with dark ink) | colorist |
| R0-F2 | P1 | D1 | DIS-SPLIT, DIS-CATEGORY | Swap and category tests fail: Duolingo's exact palette and trade dress | Keep the lesson-path mechanics Kyle asked for; own the palette, type and node vocabulary from Kyle's world | art-director |
| R0-F3 | P2 | D2 D5 | HIE-FOCAL, R7 | Projects: spec text before stages; Skills: 66 equal rows | Projects: stages and targets first, the spec behind a disclosure. Skills: per-group progress as the focal element, statuses as glyph + short word only when not "not started" | ux-strategist, layout-designer |
| R0-F4 | P2 | D5 | GES-REGION | Sticky bar hides the current month banner | Put the current month in the sticky bar (or make the banner itself sticky under it) | layout-designer |
| R0-F5 | P2 | D11 | LAY-INTRINSIC | 820/1440 are a centred phone strip | Two-column layout from ~900 px: path left, this week (lessons, hours, Start) right | layout-designer |
| R0-F6 | P2 | D6 | R2 | "Not started" ×64, "~14 h a week" ×13, "Week 9 / W9-L2" | Remove repeats; state the routine once per phase | copywriter |
| R0-F7 | P2 | D9 | R14 | Five radius values across chips, banners, discs | One radius rule | layout-designer |
| R0-F8 | P3 | D10 | MOT-PURPOSE | The here tag bobs forever | Bob once on arrival, then rest | motion-designer |
| R0-F9 | P3 | D3 | R2 | Uppercase tracked labels (lint ×4) | Keep tracked caps only on the primary button, if at all | typographer |

Verdict: fix
Reason: two P1s (AA contrast on the primary path; swap/category failure), D1/D4/D8 at 1, total 27/48. The contrast failure is in the palette itself, and the identity problem is in the direction, so this goes back to Phase 2 (direction) rather than a patch round.
