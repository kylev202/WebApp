# Critique 1 · solo pass (Dec 2026)

Rendered at 1440×1000 and 390×844 with Playwright; main tasks walked through: load the demo, hold a task to complete it, undo it, open the chest, spin the wheel, start focus, add a unit, rebuild the plan.

## Fixed in this pass
- Mobile horizontal overflow (shell column `1fr` → `minmax(0,1fr)`, `min-width:0` on grid children).
- Mobile order: Now, Today's list, Timeline, Coming up, Progress, GPA, Claude.
- Toasts blocked holds on the row under them → click-through except the action button.
- Up-next subtitle read "14 min until 2pm–3:30pm" → "14 min to start · 2pm–3:30pm".
- Wheel labels on the left half were upside down → flipped.
- Keys stat on Rewards lagged behind the HUD after spending → rolls with it.
- Reward form cramped on phones → stacks.
- Lint: emoji glyphs replaced by words, headings balanced, uppercase tracked rarity label made sentence case.

## Kept on purpose
- Rule 13 side stripes on task rows and timeline: the stripe is the unit's colour code, the one way units are told apart at a glance (with the code in text beside it, so not colour alone).
- Rule 14 radius count: the system is card 28 / inner 18 / control 14 / pill 999; the rest are the chest, wheel pointer, and calendar event shapes.
- Rule 18 numeric flags are false positives: `.mid`, `.big`, `.days` and gauge values set `tabular-nums` in CSS.

## Open
- No reminders while the app is closed (needs a server); covered by the .ics export with alarms.
- Contrast: all text pairs AA or better in both themes (ink-3 5.0:1 on paper, lime only behind ink).
