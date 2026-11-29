# Direction, round 3 (redesign, 2026-11-29)

Fixed by Kyle's request, whatever the direction: the lesson-path mechanics. Roadmap is home; weeks are nodes on a path;
"Start lesson" sits on this week's node; lessons play one card at a time with a quiz and right/wrong feedback; chunky,
raised, tappable controls. What changes: the identity (critique 0, R0-F2) and the palette (R0-F1, AA fails).

## Seeds rolled (roll.mjs --n 3, no history)
- A: HUD sci-fi + Pixel, Nighthawks neon-night (one pale yellow-green light source), mid-tone theme, condensed poster type, master-detail. Kept for Direction C.
- B: Solarpunk + Transit wayfinding, Hockney pool blue as the accent, light theme, industrial grotesque, sticky action bar. Kept: transit wayfinding (Kyle's tram rides, round 1's reference) and the sticky action bar, for Direction B. Solarpunk and the pink/yellow planes discarded: nothing in Kyle's world.
- C: Quiet luxury + Material, Morandi dust, constraint "the main number is the largest thing on the page". Kept the constraint for Direction C. Quiet luxury discarded: wrong energy for a study coach.

## Direction A: Evolve. "Own path"
Keep everything Kyle knows; replace the borrowed skin.
- Palette: light ground, deeper own hues so white labels pass AA: eucalyptus green (break, ~5:1 with white), harbour blue (semester), wattle amber for checkpoints and the goal (dark ink label). One action colour: the green.
- Type: Lexend (designed for reading ease) replaces Nunito; one family, tabular figures.
- Path: a drawn track joins the nodes in order (solid for break, cased for semester, so it survives grayscale); done track is coloured, the rest grey.
- Axes vs today: palette, type, path line. Layout, theme and motion stay.
- Risk: still reads "lesson app"; distinct by colour and track, not by structure.

## Direction B: Middle. "Night tram"
The year is a tram line Kyle rides at night; stops are lessons. Dark-first (evenings dominate), light theme kept.
- Palette: deep ink ground, one signal-amber accent for Start and "you are here" only; break vs semester coded by track style and two muted hues.
- Type: Archivo (industrial grotesque, real tabular figures), wide cut for the week numeral.
- Path: a continuous two-rail tram track; nodes are raised stop discs; the month is a platform sign that sticks under the top bar.
- Wide screens: path left, this week's "departure board" right.
- Axes vs today: theme, palette strategy, type class, path imagery, layout at width.
- Risk: drifts from the bright, friendly feel Kyle chose.

## Direction C: Overhaul. "Level map"
A game level map, honest numbers only (hours, lessons, DSA problems), no fake points.
- Palette: mid-tone slate ground, one pale yellow-green light source for action and progress.
- Type: Barlow Condensed for the huge week number (the largest thing on screen) with Barlow for text.
- Path: square tile nodes on a pixel-step path; months are worlds; checkpoints are boss tiles.
- Axes vs today: theme, type class, node shape, density, motion (tile flip on completion).
- Risk: gamer costume; condensed type at small sizes on a tram.

## Repeat check
`log.mjs check`: no history. None of the three uses the category default palette (which is today's).

## Recommendation
**A, with B's sticky month sign and wide-screen layout borrowed.** Kyle asked for the Duolingo feel; A keeps it,
passes AA, and owns its identity through colour, type and the track. B is the most distinctive but changes the mood he chose.

## Chosen: A, Own path (Kyle, 2026-11-29), with B's sticky month sign. iPhone only: no wide-screen layout.
B and C lost: Kyle chose the evolve option; the bright lesson-app mood stays.

### Contract
- Non-negotiables:
  1. Lesson-path mechanics stay (Roadmap home, week nodes, Start lesson on this week's node, card + quiz player, raised controls).
  2. Palette is the app's own: eucalyptus green (break, and the one action colour), harbour blue (semester, selection), wattle amber (checkpoints, goal). No Duolingo hex values.
  3. Every text pair passes AA in both themes, filled controls included.
  4. One family (Rubik), tabular figures on every number.
  5. The path is a drawn track joining nodes in order: solid = break, cased = semester, done track coloured, the rest grey.
  6. Doc text word for word; every number from the plan or Kyle's progress.
- Will not: copy another app's palette, mascot or uppercase-tracked button labels; gradients, glow, confetti, emoji, fake points or XP; repeat the routine on every month; loop an animation.
