# Critique 3 (round 4: lesson content and player effects)
Scope: lesson player + January 2027 lesson content. Evidence: .unslop/shots/l1 (first build: every card of W6-L1, picked/checked/mid-animation for right, streak and wrong, finish mid and end), l2 (after fixes), l3 (finish mid-animation), l3r (reduced motion) | lint: clean | tests: 65/65 (new: reduced-motion and keyframe rules parse) | page errors: none
Solo critique; rubric re-read first.

## Findings on the first build (l1) and fixes (l2, l3r)
| ID | Sev | Dim | Evidence | Fix | Status |
|---|---|---|---|---|---|
| R3-F1 | P1 | D6 | Mistake card showed `[1, 2] " 2`: the italics-to-quotes step ran inside code spans | Skip code spans; tighter italic pattern | Fixed (l2 card-5) |
| R3-F2 | P1 | D8 D10 | Reduced motion ignored: answers still shook, stats still rose (l3r first run). Cause: round 3's script stripped every "@" from the CSS, so `@media (prefers-reduced-motion)` and `@keyframes bob` didn't parse (a round 3 regression the round 3 critique missed) | Restored both; regression test added | Fixed (l3r/cs-reduced.png) |
| R3-F3 | P2 | D5 | Stat numbers left-aligned in their cards | Centre | Fixed (l2 end.png) |
| R3-F4 | P3 | D9 | A code line overflowed the card; heading began with a bare "*" | Split the line; "The * sign is not matrix multiplication" | Fixed |

## Scores (lesson player)
| D1 3 | D2 3 | D3 3 | D4 3 | D5 3 | D6 4 | D7 3 | D8 3 | D9 3 | D10 4 | D11 3 | D12 3 | Total 38/48 |
Notes: D6 4: card types give every lesson the same teachable arc, every output is executed, every claim in prose matches its output. D10 4: every animation in motion.md has a purpose, one-shot, reduced motion honoured (verified). D12 3: the three equal stat cards are a known lesson-app pattern, kept because the three stats are peers and Kyle asked for this finish. D4 3 inherits round 3b's accepted white-on-bright fills.
Open: P3: the burst was not captured mid-flight (it starts at 200 ms; checked by code and timing only). P3: Safari check on Kyle's iPhone. Next: deepen February 2027 in the same format once Kyle approves January.
Verdict: ship
Reason: no P0/P1/P2 open after one fix loop re-shot (l2, l3, l3r); every dimension ≥ 3; 38/48.
