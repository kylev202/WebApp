# Critique 4 (round 5: lesson diagrams)
Evidence: .unslop/shots/f1 (21 figures, first render), f2 and f3 (after fixes), l4 (real lesson, figure mid-reveal at 0.6 s) | tests 65/65 | lint clean | page errors none
| ID | Sev | Finding (f1) | Fix | Status |
|---|---|---|---|---|
| R4-F1 | P2 | Fig 1: "hi" box collided with its label | moved objects, taller figure | Fixed (f2) |
| R4-F2 | P2 | Thick arrows had invisible heads (fig 3) | head size scales with stroke | Fixed |
| R4-F3 | P2 | Labels crossing lines: buy/sell, x², gradient descent, overshoot title | moved labels | Fixed (f3) |
| R4-F4 | P2 | Overshoot jumps too small to read as "growing" | taller scale for that figure | Fixed |
| R4-F5 | P2 | Pattern chooser questions overflowed their boxes | shorter questions, wider chips | Fixed |
| R4-F6 | P3 | Mean/median cluster merged into one blob; cramped headers on figs 2 and 9 | stacked dots; headers removed | Fixed |
| R4-F7 | P3 | A code comment ran off the vectorise card | shortened | Fixed |
Open P3: the profit arrow in the buy/sell chart crosses the price line (legible). Figures are SVG drawn from data, not generated images: image models get numbers and labels wrong, and these lessons depend on exact values.
Scores (lesson player): D1 3, D2 3, D3 3, D4 3, D5 3, D6 4, D7 3, D8 3 (each figure has a role=img description and a caption), D9 3, D10 4, D11 3, D12 3. Total 38/48.
Verdict: ship
Reason: no P0-P2 open after one fix loop, re-shot twice; every dimension ≥ 3.
