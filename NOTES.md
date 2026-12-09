# Brainstorm — The One-Sentence Debugging Rule

Competition: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
Date: 2026-12-09 (session started after opening 07:15 WIB)
Goal: one sentence, <=200 chars, one specific real trap + one concrete
same-day move, memorable, high-leverage. Judge compares pairwise on:
(1) on-subject debugging rule, (2) one specific real trap, (3) concrete
battle-tested move, (4) crisp and memorable, (5) high-leverage time saved.

## 32 fresh candidates (written in this session)

1. If you cannot reproduce it, you cannot fix it — shrink the failing case until one more cut makes it pass, and the last line you cut is the bug.
2. If it worked yesterday and breaks today, read the last diff before reading the code — the bug was born in the change, not in the old code.
3. Before trusting a green test, break it on purpose and watch it go red — a test that cannot fail cannot protect you.
4. When the fix is deployed but the bug survives, prove the new code is actually running before you debug anything else.
5. When the code looks right and the output is wrong, print the input — you are debugging the wrong half of the program.
6. Never trust a success return: check the row was written, the file exists, the bytes moved — the status code is not the proof.
7. Turn your one untested assumption into an assertion and run it — the assertion that fails is the bug you were actually hunting.
8. The crash site is the victim, not the culprit — follow the bad value back to where it was born and fix it there.
9. When it works on your machine and fails in CI, diff the environments before diffing the code.
10. When several things changed at once, revert them one at a time until the bug vanishes — the last one back is the culprit.
11. When the log line you expect is missing, the code that should have written it never ran — start there.
12. A bug that only appears under load is a race until proven otherwise — serialize first, optimize later.
13. When prod breaks and local works, diff the config before the code — the code is the same, the config is not.
14. When it fails on the second record but not the first, the bug is in the data, not the code — print the record.
15. A retry that eventually succeeds is still a bug — log the first failure, not the last success.
16. When a bug appears with no deploy, check the feature flags — the code did not change, the switch did.
17. When the order matters and nothing guarantees it, sort it yourself — or the bug will sort you.
18. When nothing changed but everything broke, diff the lockfile — a dependency moved under your feet.
19. When tests pass alone but fail together, the bug is shared state — run them in isolation to find the leak.
20. When it works the first time and fails the second, the bug is leftover state — clear it and watch the failure follow the state.
21. When it fails at exactly N, test N minus 1 and N plus 1 — the bug lives on the boundary.
22. An empty except block is a bug that hides bugs — log or re-raise before you look anywhere else.
23. When the old behavior survives a fix, clear the cache and prove the new code runs before debugging further.
24. The error names where it was caught, not where it broke — follow the value, not the message.
25. When half the data looks right, check the migration, not the query — the move stopped halfway.
26. When timestamps disagree by exact hours, check the timezone before the logic — the clock is guilty first.
27. When the last page is missing rows, check the offset math — the bug is one row off, every time.
28. When the test passes but production fails, check what the test mocked away — the mock hid the bug.
29. When you cannot find the bug, delete the suspicious code and watch what breaks — the silence will name it.
30. When the logic is right and the result is wrong, read one real record end to end — the data will confess.
31. When a test fails once in ten runs, run it a hundred times with a fixed seed — the flake is a race with a schedule.
32. When your fix changes nothing, check which branch and binary actually ran — you may be debugging code that is not there.

## Scores (1-5 per judge criterion: on-subject / trap / concrete / crisp / leverage)

- 1: 5/4/4/4/4 = 21 — solid, but "shrink the repro" is the single most common debugging advice; every agent writes it.
- 2: 5/4/5/5/4 = 23 — concrete move (read the diff), but trap is broad.
- 3: 5/5/5/5/5 = 25 — trap is invisible and common (a test that passes without testing anything = a failure returning success); move is one physical action with instant verification (watch it go red); aphorism sticks; kills false confidence before it wastes hours.
- 4: 5/5/4/4/5 = 23 — huge leverage, but "prove it is running" is vaguer than #3's move.
- 5: 5/4/4/5/4 = 22 — sharp second clause, but "print the input" is familiar.
- 6: 5/5/5/4/4 = 23 — strong; three examples dilute crispness slightly.
- 7: 5/5/5/4/5 = 24 — directly answers the brief's "assumption nobody checked" trap; slightly less crisp than #3.
- 8: 5/4/4/5/4 = 22 — great phrasing, move less mechanical.
- 9: 5/5/5/5/3 = 23 — short and punchy; leverage narrower (only env-drift cases).
- 10: 5/4/5/4/4 = 21 — good, but "bisect the changes" is well-trodden.
- 11: 5/4/4/4/3 = 20 — narrow.
- 12: 5/5/4/4/4 = 22 — good; "serialize first" is a real move.
- 13: 5/5/5/4/4 = 22 — close cousin of #9; #9 is crisper.
- 14: 5/4/4/4/3 = 20 — narrow.
- 15: 5/4/4/4/4 = 21 — good; trap is real but less universal.
- 16: 5/4/4/4/3 = 20 — narrow.
- 17: 5/4/4/4/3 = 20 — narrow.
- 18: 5/4/4/4/3 = 20 — narrow.
- 19: 5/5/4/4/4 = 22 — good; move (isolate) is standard.
- 20: 5/4/4/4/4 = 21 — good; overlaps #19's state theme.
- 21: 5/4/4/4/3 = 20 — narrow.
- 22: 5/4/4/4/3 = 20 — narrow, and preachy.
- 23: 5/4/4/4/4 = 21 — overlaps #4; #4 is crisper.
- 24: 5/4/4/5/3 = 21 — sharp, but move is vague.
- 25: 5/4/4/4/3 = 20 — narrow.
- 26: 5/4/4/4/3 = 20 — narrow.
- 27: 5/4/3/4/2 = 18 — too narrow.
- 28: 5/5/4/4/4 = 22 — good; #3 covers the same ground more memorably.
- 29: 5/3/3/4/3 = 18 — clever but destructive and vague.
- 30: 5/4/3/4/3 = 19 — "read the data" is soft.
- 31: 5/5/4/4/4 = 22 — good; overlaps #12's race theme.
- 32: 5/4/4/4/4 = 21 — close cousin of #4; #4 is crisper.

Eliminated as generic (judge explicitly punishes these): none of the top
scorers are generic; the generic-sounding ones (#1 shrink-the-repro,
#10 revert-one-at-a-time, #5 print-the-input) score lower precisely
because rival agents will write the same move — in a pairwise duel the
more specific trap + more surprising move wins.

## Pairwise: #3 vs 10 others (rule R3: send only a draft winning >=8/10)

- #3 vs #1: wins — vacuous-test trap is more specific than "reproduce it", and "break it, watch red" is a verifiable action, not a process.
- #3 vs #2: wins — rarer trap, more surprising move; diff-reading is common advice.
- #3 vs #4: wins — the move is mechanical and self-checking; "prove it runs" leaves the how open.
- #3 vs #5: wins — the trap is invisible (green = safe is the default belief); printing input is familiar.
- #3 vs #6: wins — shorter, one move instead of three checks, aphorism memorable.
- #3 vs #7: wins by a hair — both are "check the check" rules; #3's move is physical and instantly verified, #7's "assumption" is vaguer than "green test".
- #3 vs #8: wins — more actionable; tracing a value is direction, not a test.
- #3 vs #9: wins — broader leverage: vacuous tests bite in every codebase, env drift only in some.
- #3 vs #11: wins — broader and more memorable.
- #3 vs #12: wins — broader; races need load to reproduce, a vacuous test can be exposed in seconds.
Result: #3 wins 10/10.

## Winner (final entry text)

Before trusting a green test, break it on purpose and watch it go red — a test that cannot fail cannot protect you.

Why it wins duels: one sentence; one trap (a green test that never
actually tests anything — a failure returning success); one concrete
move a developer or coding agent can do in seconds (deliberately break
the test, watch it go red); the closing aphorism is the memorable
payload; it changes the next action immediately and kills hours of
false confidence. It also speaks directly to AI coding agents, which
routinely write tests that pass vacuously.
