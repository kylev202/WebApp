# IDE directions (evolve → overhaul)
1. **Evolve: lesson + side IDE.** Keep the slide player left, add project tabs and a tests drawer to the right IDE. Least change; the lesson still outranks the code. Fails the job (D1).
2. **Workbench (recommended).** Build lessons open as an exercise runner: a top strip with the three project tabs and their test ticks; left pane switches Brief / Tests / Notes; right is file tabs + editor over a console. Phone: the same panes as five tabs with Run fixed at the bottom. Brand kept (green = run/primary, blue = selection, gold = all tests passing); density goes up (mono 14px, 40px controls).
3. **Overhaul: dark terminal.** A full-screen dark IDE, monospaced UI, command palette. Distinctive but breaks the app's light-only brand (Kyle's choice) and the familiar lesson feel.

Differ on: layout family (slides+tool / split runner / terminal), theme (light / light / dark), density, type (Rubik / Rubik+mono / mono UI), navigation (stepper / tabs / palette).
**Chosen: 2.** It is the only one where the code is the focal element and the brand survives.

## Contract
- One primary action per view: Run (green). Run tests is secondary (blue outline) except inside the Tests pane. Gold only when a project's tests all pass.
- The editor never moves while you work: no layout shift on run, test or input.
- Tests map 1:1 to the brief's "What it must do" list, same wording.
- Phone font in fields ≥ 16px (no iOS zoom); hit areas ≥ 44px.
- Will not: dark theme, new hues, nested cards, emoji, decorative badges, a file tree for 2-file projects.
