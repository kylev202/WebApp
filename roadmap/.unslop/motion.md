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
