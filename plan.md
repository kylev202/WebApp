Status: /teach lesson flow live on main (0956574); December 2026 rewritten. Remaining months still old format.
Model: claude-opus-5-5
## Decisions (only ones later steps depend on)
- Push to main (CLAUDE.md + user choice); also keep claude/teach-command-per-lesson-sxfad5 pushed (stop hook). plan.md is committed so a new session can resume; delete it when all steps are done.
- Format + voice spec: roadmap/.unslop/content.md "Round 6". Copy the pattern of roadmap/seed/lessons-src/cards_2026_12.py (C cards with check=ck(...), k='try' cards, Q quizzes, E explain {read,q,pts}).
- Voice: informal teaching voice (friendly tutor, example first, term in **bold** second). NOT kyle-chat-voice: no slang/shorthand, no emoji, no em dashes. VI: "bạn", tech terms in English, no shorthand.
- Quizzes: answers ~same length, right answer in varied slots. Checks: 3 options; merge.py rotates them.
- Figures attach by card heading (figs*.py): keep headings of cards that have a fig, or update the fig key.
- Every lesson of the month goes in its cards file (stubs too: 1-2 cards). January uses cards1.py/cards2.py/cards3.py.
## Steps (one commit per month, message "Placement Roadmap: /teach format for <Month> lessons")
1. January 2027: rewrite cards1-3.py (files: roadmap/seed/lessons-src/cards1.py, cards2.py, cards3.py, figs1-3.py headings)
2. Then each month in order: 2027-02 ... 2027-12 (cards_<YYYY_MM>.py; create it for 11, 12; add stubs to existing files)
3. Per month build from a scratch dir: python3 -I merge.py <m>; python3 mergefig.py <m>; python3 -I vi_tool.py export <m>; write vi/<m>.txt (keep unchanged keys' translations only if the English is identical); python3 -I vi_tool.py build <m>
4. Per month check: node test/run.js (needs seed/out/seed.json, see test/run.js header); spot-check one lesson in a browser over http (python3 -m http.server in roadmap/)
5. Last: bump CACHE in roadmap/sw.js once more, commit, push main + session branch
