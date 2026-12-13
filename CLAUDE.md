# Working rules

- Always work directly on the `main` branch. Never create new branches; commit and push to `main`.
- Always commit on behalf of Kyle, never as Claude. Before committing, set `git config user.name "Kyle Vu"` and `git config user.email "164597112+kylev202@users.noreply.github.com"` (author and committer). Never add `Co-Authored-By: Claude`, `Claude-Session:` or any other Claude attribution line to commit messages or pull request descriptions.

# Design skills

- `unslop` is installed in `.claude/skills/unslop` from https://github.com/kylev202/uiux-skills (`core-design/unslop`), commit `c2243d8`.

# Apps
- `loops/` Loop, `roadmap/` Placement Roadmap, `lockin/` Lock in (study manager). List each app in the root `index.html`.
- Lock in was built with unslop from uiux-skills commit `4ce5950` (newer than the installed copy above; process notes in `lockin/.unslop/`).
- Lock in's weekly Claude routine follows `lockin/claude/ROUTINE.md`. Never commit `lockin/.canvas/` or `lockin/data/feed.plain.json`.
- After changing any file Lock in caches, bump `VERSION` in `lockin/sw.js`.
