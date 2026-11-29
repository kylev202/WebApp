# Motion, round 3 (every animation and its purpose)
| What | Duration / easing | Purpose |
|---|---|---|
| Raised controls (buttons, banners, chips, stop discs) press down 2-6 px on :active | 100 ms, --ease | Feedback: the tap registered |
| Tick dot fills and its check scales in | 160 ms | Feedback: the lesson is done |
| Sheet slides up 24 px and the scrim fades | 220 ms | Spatial: the sheet comes from the bottom edge |
| "This week" tag bobs 4 px twice on arrival, then rests | 2 x 500 ms | Attention: where you are, once; no loop |
| Hours meter width | 300 ms | State change: the new total |
| Toast fades and rises 8 px | 200 ms | State change |
| Chevron rotates on expand | 160 ms | State: open or closed |
Not animated: the drawn track (redrawn instantly on layout), screen changes, lesson steps. `prefers-reduced-motion: reduce` removes every transition and animation.

## Round 4: lesson player (Kyle asked for lesson-app style effects)
| What | Duration / easing | Purpose |
|---|---|---|
| New step slides in 28 px from the right and fades in | 260 ms | Spatial: you moved forward one step |
| Picked answer presses to 96% and back | 180 ms | Feedback: your pick registered |
| Result panel rises from the bottom edge | 220 ms | State change: the answer has been checked |
| Right answer swells to 104% and back | 320 ms | Feedback: correct |
| Wrong answer shakes sideways (7, 7, 4, 4 px) | 340 ms | Feedback: wrong, without colour alone |
| Progress bar width eases to the new step; it turns gold at 2+ right in a row | 450 ms / 300 ms | State: how far through, and that you're on a streak |
| "n in a row" label fades in and swells once when it grows | 200 ms / 400 ms | Attention: the streak went up |
| Finish: trophy lands (scale 0.4 to 1.12 to 1), 12 dots fly out once, stat cards rise in turn, numbers count up | 500 / 700 / 400 ms, 700 ms count | Reward and summary: the lesson is done and here is how it went |
All are one-shot, transform and opacity only (plus the bar's width and colour). Under reduced motion, every animation and transition is off and the numbers show their final values at once.
Fixed in this round: since round 3 the stylesheet had lost every "@" (a weight-remapping script used "@" as a placeholder), so the reduced-motion rule and the bob keyframes were not parsing. Both restored; test/run.js now checks they parse.
| Lesson figure parts (s1-s4) fade in at 0.15 / 0.75 / 1.35 / 1.95 s, 350 ms each | Pacing: the diagram builds in the order the card explains it |
