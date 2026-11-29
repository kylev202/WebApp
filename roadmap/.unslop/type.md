# Type, round 3
- Family: **Rubik** 400/500/700/800 (Google Fonts, OFL). Chosen over Lexend (the direction's first pick) because Lexend has no tabular figures (measured: "111111" 134.6 px vs "000000" 162.0 px with tnum on); Rubik measured equal. Figtree also passed but reads plainer; Rubik's softened corners match the raised controls.
- Scale (unchanged steps): meta 13, small 15, body 17, head 22, title 30 (was 32: "Dec 2026 to Dec 2027" wrapped to an orphan at 390), display 56.
- Weights: 400 body, 500 meta and secondary, 700 labels and buttons, 800 headings and figures.
- Buttons: sentence case, 700, no tracking (removes the uppercase-tracked tell, lint rule 2).
- Every number: `font-variant-numeric: tabular-nums`.
