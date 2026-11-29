# Critique 1 (round 3, after the "Own path" build)
Brief: brief.md round 3 | Direction: A "Own path" + B's sticky month sign, iPhone only | Contract: direction.md
Evidence: .unslop/shots/b1/ (all screens at 390/820/1440 light and 390 dark; week sheet; lesson card and quiz; cs-*.png sheets; v-*.png = real-viewport scroll positions at Week 15 with sample progress; cs-scroll-gray.png grayscale) | lint: clean (the 4 rule-2 hits from critique 0 are gone) | contrast: every token pair in color.md computed with contrast.mjs, lowest text pair 4.9:1 (green text on the ground), idle node icon 4.4:1 (UI) | tests: test/run.js 64/64 | overflow: none
Solo critique: the rubric was re-read from the top before scoring; shots judged region by region.

Quick tests: 5-second pass (Week 7, 2 weeks behind, 4.5/14 h, January, Start lesson) | Squint pass on all four screens (focal: here node, "1 of 66 proven", Stages, "13%") | Swap pass: own palette, Rubik, a drawn track with cased semester rails, logbook copy; no Duolingo hex, no uppercase-tracked labels, no shines | Category pass: a lesson app's mechanics with an identity that does not come from the category | Grayscale pass: routine survives as solid vs cased track and the phase line marker | Delete pass: routine stated once per phase; "Not started" gone from 64 rows (still read by screen readers)

## Critique 0 findings, checked
| ID | Landed? | Evidence |
|---|---|---|
| R0-F1 AA contrast | Yes | White on #2f7d4a 5.06:1, on #2463a6 6.16:1; gold carries #3a2a00 at 7.6:1; selection 7.4:1 / 7.8:1; quiz feedback 6.7:1 / 6.1:1 |
| R0-F2 swap/category | Yes | cs-fold.png, cs-path.png |
| R0-F3 Projects/Skills focal | Yes | Projects: "About this project" collapsed, Stages at y≈320; Skills: "1 of 66 proven" with a stacked meter |
| R0-F4 month hidden | Yes | v-y1500.png, v-here.png: the month banner sticks under the bar |
| R0-F5 wide layout | Withdrawn | Kyle: iPhone only. Centred column is a written decision (layout.md) |
| R0-F6 repeats | Yes | phase line once per phase; stage rows show the lesson code only |
| R0-F7 radii | Yes | 14 / 20 / full; banner count box removed |
| R0-F8 bob loop | Yes | two bobs, then rest |
| R0-F9 tracked caps | Yes | lint clean |

## Scores
| Dimension | Score | Evidence |
|---|---|---|
| D1 Brief fit and distinctiveness | 3/4 | Owned colour, type and track; mechanics Kyle asked for. Structure is still the category's lesson path, by request |
| D2 Visual hierarchy | 3/4 | One focal element per screen. The here stop stacks five things (tag, disc, label, button, two-line meta) and sits off-centre on the zigzag (cs-fold, roadmap) |
| D3 Typography | 3/4 | Rubik only, tabular figures (measured), sentence-case buttons. Rubik's parentheses have wide sidebearings: "( 6 )", "( Sun 31 Jan )", "( Mon, Tue, Thu, Sat )" (cs-over, cs-fold profile) |
| D4 Color and contrast | 3/4 | All pairs pass in both themes; green is the only filled action. Blue serves both semester coding and selection (documented, but two jobs) |
| D5 Layout, spacing and alignment | 3/4 | Ledger grouped by space, sticky month, track joins stops. Here-stop meta wraps to two 13 px lines |
| D6 Content and copy | 3/4 | Repeats removed, "lessons" used throughout the UI. content.md not yet updated with the new strings (phase line, "About this project", skills summary) |
| D7 Interaction and states | 3/4 | Every state still covered (64 tests incl. failed save, Undo, form errors); no regressions |
| D8 Accessibility | 3/4 | AA met; focus visible below the sticky bar (v-focus.png); statuses still read to screen readers; reduced motion honoured. Track is decorative and aria-hidden |
| D9 Craft details | 3/4 | Tokens, one radius rule, one icon family, lint clean. Line rails still use literal #fff via --on-line (a token, fine) |
| D10 Motion purpose | 3/4 | Press-down feedback, sheet slide, two-bob arrival. motion.md still describes round 1 |
| D11 Responsiveness | 3/4 | No overflow 390-1440; 820/1440 centred by decision |
| D12 AI-slop absence | 4/4 | lint clean; no gradients, glow, shines, badges or loops; every figure from data |
| Total | 37/48 | |

## Findings
| ID | Sev | Dim | Rule / canon | Evidence | Fix | Owner |
|---|---|---|---|---|---|---|
| R1-F1 | P2 | D3 D6 | R16, TYP-CHOICE | Rubik's wide parentheses in app copy | Rewrite app strings without brackets: overdue count as a plain number; "Target 22 by Sun 31 Jan, the end of January"; streak note as a sentence. Doc text keeps its own brackets | copywriter |
| R1-F2 | P2 | D2 D5 | HIE-FOCAL, R7 | Here stop off-centre, meta wraps | Centre the current stop on the path (no zigzag offset for it) and let its meta run to 280 px so the lesson line fits on one line at 390 | layout-designer |
| R1-F3 | P3 | D10 | MOT-PURPOSE | motion.md is round 1's | Rewrite motion.md for round 3 | motion-designer |
| R1-F4 | P3 | D6 | Gate 3 | content.md lacks the new strings | Add them with length budgets | copywriter |

Verdict: fix
Reason: stop criteria hold on score (37/48, every dimension ≥ 3, D1 3, no P0/P1), but no fix loop has run yet; the rubric requires one, so the open P2s get fixed and re-shot first.
