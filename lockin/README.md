# Lock in

Study manager for uni: units, deadlines, a week planner that books study time around classes and shifts, grades with a GPA goal, Claude's notes and weekly plan, and rewards for finishing the day.

Live: https://kylev202.github.io/WebApp/lockin/ (installable on phone and desktop: Share → Add to Home Screen, or the install icon in Chrome/Edge).

## Getting data in
1. **From Loop**: same site, so Lock in reads Loop's local data in one tap (units, assessments, classes, shifts, relay and Canvas settings).
2. **Canvas**: Settings → Canvas. Uses the Cloudflare relay from `loops/relay` (Canvas blocks browsers calling it directly). Pulls units, assessments with weights and due dates, and marks.
3. **Claude**: a weekly routine follows [`claude/ROUTINE.md`](claude/ROUTINE.md), writes notes to `notes/` and the plan to `data/feed.json`. The app picks them up on load. The prompt to paste is in [`claude/PROMPT.md`](claude/PROMPT.md).
4. **By hand**: every list has an add button.

## How it decides when you study
`js/planner.js`: for each assessment it estimates hours from the weight (×1.15 for an HD target), walks back from the due date up to your "start this far ahead" setting (3 weeks by default; assignments and reports finish a day early as a buffer), finds free gaps between your study hours that don't clash with classes or shifts (30 min travel either side of a shift), scores each window (your best time of day, length, after a shift is worse, right after class is a bit better), and fills the best windows first, one session per assessment per day where possible. "Rebuild plan" redoes only the sessions the planner made.

**Your study rules** (Plan → Your study rules): separate weekend hours, days off, how many days early to finish hand-in work, other busy times (gym, family dinner), and a **Can't study today** button that moves today's sessions to other days (with Undo). Changing a rule rebuilds the plan straight away.

## Rewards
Hold a circle to finish a task: XP, a combo for finishing in a row. Finish today's list for a key; every 7-day streak gives a bonus key. A key opens the chest (rarity odds) or spins the wheel (equal slices). Your own rewards list is in Rewards.

## Privacy
Everything lives in this browser (localStorage). Tokens never leave it except to the relay, and backups strip them. The repo is public: the Claude feed can be sealed with a passphrase (`tools/seal.mjs`, AES-GCM) so marks aren't readable on the site.

## Files
`index.html`, `css/app.css`, `js/` (no build step, ES modules), `sw.js` (offline), `data/feed.json`, `notes/`, `claude/`, `tools/`. Design notes are in `.unslop/`.
