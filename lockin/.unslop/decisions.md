# Decisions

- Mode: new build. Size: L (full app). Team: run solo (the roles read in turn). Kyle was away overnight, so the director chose the direction instead of showing three; reasons below.
- unslop used from kylev202/uiux-skills commit 4ce5950 (fresh clone). The repo's installed copy (c2243d8) predates the component library and was left untouched.
- Stack: vanilla ES modules + one CSS file, no build step, same as Loop. Hosted at /WebApp/lockin/ because this session could not create a new repository.

## Direction chosen: B "Paper arcade" (see direction.md)
Why: the brief's job is "make finishing study feel like a hit in a game, every day" while the rest of the app stays calm enough to plan a semester in. A light, tactile paper ground keeps planning readable for hours; the game feel lives in three signature moments only (hold to complete, the wheel, the chest), which is the Not Boring rule.

## Library components used (effects/, MIT, ours)
- juice.html: Sfx (WebAudio variants, opt-in), hold-to-complete windup/cancel/payoff with rays, haptics wrapper. Restyled to tokens. Risk L.
- tab-bars.html #1 sliding pill (mobile bottom capsule), re-implemented with the shared spring. Risk L.
- numbers.html idea: odometer roll for XP and the GPA number. Risk L.
- No WebGL, no cursor effects, no aurora.

## Project principles (principle, law, rules)
- One next action. Hick's law. Today shows one "Do this now" card; everything else is one tap away.
- Feel where it counts. Peak-end rule. The task check, the wheel and the chest get juice; navigation and forms stay fast and plain.
- Never block the task. Doherty threshold. Hold-to-complete is 650ms and has a plain tap + undo path for keyboard and reduced motion.
