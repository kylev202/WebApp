# Routine prompt

Paste this as the prompt of a weekly scheduled task (Claude Code on the web, repo `kylev202/WebApp`, Sunday evening):

```
Open lockin/claude/ROUTINE.md in this repo and run it end to end for the coming week.
Read last week's log in lockin/claude/log/ first. Commit and push to main when done,
then reply with the week brief in 3 lines and anything I need to do myself.
```

Environment the routine needs:
- Network: the Canvas host (for example `swinburne.instructure.com`) allowed.
- Credential: a Canvas access token for that host (Canvas → Account → Settings → New access token), saved as a network secret (the proxy adds it to every Canvas request, so `CANVAS_TOKEN` in the environment can be any placeholder), plus `CANVAS_DOMAIN` as a variable.
- Optional: `LOCKIN_PASSPHRASE` if the feed is sealed (store it as a secret, not a plain variable).
