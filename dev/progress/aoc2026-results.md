# AoC 2026: results

**Status (2026-12-12): complete.** The last trial ran 2026-12-12 and every trial whose part has an
accepted answer is scored. Run under the registration (`aoc2026-registration.md`) and the
held-out context test's registered design (`part2-context-heldout-plan.md`), unchanged: the code
the runs executed was the registered code throughout (every result file records commit `ff1d917`,
whose run code is identical to tag `aoc2026-registered`), Ollama 0.40.11, `qwen3.8:27b` digest
`aaee06c3…`, the M5 Pro / 64 GB. 102 trials, 14.3 GPU-hours. Tables:
`dev/results/aoc2026/` (`dev/export_results.py --per-problem`); the 2024–2025 rows in them are the
registration's end-to-end test on the same account.

## What was found

1. **The Part 1 context informs; it does not only cue recall.** On the 2026 Part 2s, which no
   model could have seen, the first draft solved 20 of 33 trials with the Part 1 context and 6 of
   33 without: 42 points apart (95% Newcombe interval +18 to +60, which treats trials as
   independent). The context arm was ahead on 7 of the 11 Part 2s, behind on none, and tied on 4
   (Day 1 both 3/3; Days 7, 9 and 10 both 0/3). Under the registered readings (30 points or more
   **confirms**) this confirms that the context effect does not need recall, and the headline
   (2 of 53 to 29 of 37 on public puzzles) stands. The interval's lower end, +18, is below the
   30-point line and above the 15-point "undercuts" line. With repair, beside it and not tested:
   21 of 33 against 4 of 33. The cold arm's 4 is lower than it should be: that arm ran with
   `problem_context=legacy`, under which the solver ignored `example_tests=page` and tested drafts
   against the parser's pairs, and on Day 3 Part 2 two trials discarded a correct first draft that
   failed a mispaired example (item 4). Without that it would have counted 6 of 33, its
   first-draft figure.
2. **Part 1: 26 of 36 trials solved, 28 of 36 first drafts; 11 of 12 Part 1s accepted.** With
   Part 2, 19 of the 23 parts that could be reached were accepted (Day 12's Part 2 needs every
   other star), each on its first post; 9 posts were wrong, all on the four unsolved parts. Unsolved: Day 7, 9 and 10
   Part 2 and Day 12 Part 1. These are lower bounds: a part with no accepted answer counts every
   trial on it as not solved.
3. **Unseen problems, against the same model on 2024–2025: no difference this data can show on
   Part 1; Part 2 cold lower, not separable on first drafts.** The comparison runs are the
   cross-year scans (`scan2025-samp1`, `scan-qwen38-samp1`, `m5pro-scan-d16-25-qwen38-samp1`):
   one trial per day, one draft, Part 2 posed without the Part 1 statement, as the 2026 cold arm
   is. Part 1 first drafts 23 of 30 then, 28 of 36 in 2026 (+1 point, −19 to +22). Part 2 given
   Part 1 solved, first drafts, 8 of 24 then, 6 of 33 in 2026's cold arm (−15 points, −38 to +7).
   Differences beside the context: the scans had the accepted answer cached, so their repair and
   selection were checked by the oracle and their final rates (Part 2 10 of 24) are not comparable
   to 2026's (4 of 33), which had no answer during the trial; 2026 drew three drafts per Part 1
   trial, the scans one; the scans cover 2025 d1–12 and 2024 d8–25, not the same day positions;
   the scans ran before the 2026-10-13 prompt and example changes (fingerprints `5b33a3519b5d`,
   `62ee65d6b521`). First drafts are compared because they come before any of those checks.
4. **Correct programs failed the example tests, almost always because the harness paired an
   example with the wrong answer; no wrong answer passed.** Of the 105 scored attempts with an
   example to check, 0 of 19 the accepted answer rejected passed every example, and 31 of 86 it
   accepted failed one. 30 of the 31 are on three parts where the harness paired an example with
   the wrong result, in two ways. On Day 3 Part 1 and Day 9 Part 1 the page pairing
   (`statement_examples`, `shared/problem_context.py`) attached a result to the wrong example (26):
   those pages state a result in the sentence that introduces its map ("This map contains 30
   squares:"), and the pairing gave each result to the block above it; on Day 3 Part 1 it
   expected 30 squares on a map that has 2, and maps of the same size were taken for later states
   of the first. On Day 3 Part 2 the cold arm used the parser's pairs (4): under
   `problem_context=legacy` the solver read the page pairs only under the site context, whatever
   `example_tests` said. Both fixed 2026-12-19 (`example-tests-mispaired.md`). The other one, on
   Day 6 Part 1, is a correct pair that a correct program failed. On Day 3 and Day 9
   Part 1 every trial ended with no answer: on Day 3 all 9 drafts produced the accepted answer
   and all failed the example, and the solve loop takes no answer from a draft that fails it. The
   submission step pools every recorded answer across trials and posted the accepted one both
   times. So this run does not show unseen examples rejecting right answers; it shows a pairing
   defect, fixed 2026-12-19. On 2025 d9 p2, correctly paired, the example passed most of the
   answers the oracle rejected (`m5pro-d9p2-replication.md`).
5. **The run itself.** Twelve unattended nights, 2026-12-01 to 12-12, each completed: cookie
   check, one fetch, the hidden-text audit (no day held), sandboxed trials with the network denied,
   ranked posting under the budget, AoC's replies parsed (numbers, a coordinate pair, a string),
   a summary. No halt, no intervention, no part solved by hand.

## Per problem

Trials solved (first draft, final). Part 2's arms are cold and with context.

| Day | Part 1 (3 trials) | Part 2 cold | Part 2 with context | Accepted |
|---|---|---|---|---|
| 1 | 3, 3 | 3, 3 | 3, 3 | both |
| 2 | 3, 3 | 1, 1 | 3, 3 | both |
| 3 | 3, 0 | 2, 0 | 3, 3 | both |
| 4 | 3, 3 | 0, 0 | 3, 3 | both |
| 5 | 2, 3 | 0, 0 | 3, 3 | both |
| 6 | 3, 3 | 0, 0 | 2, 2 | both |
| 7 | 1, 2 | 0, 0 | 0, 0 | Part 1 |
| 8 | 3, 3 | 0, 0 | 2, 3 | both |
| 9 | 3, 0 | 0, 0 | 0, 0 | Part 1 |
| 10 | 1, 3 | 0, 0 | 0, 0 | Part 1 |
| 11 | 3, 3 | 0, 0 | 1, 1 | both |
| 12 | 0, 0 | — | — | neither |
| **all** | **28, 26 of 36** | **6, 4 of 33** | **20, 21 of 33** | **19 of 23** |

A first draft that solved can end a trial unsolved (Days 3 and 9 Part 1, Day 3 Part 2 cold): the
trial's answer is taken after the examples and consensus, and there no correct draft passed a
mispaired example (item 4).

## The misses

- **Day 7 Part 2.** The question asks for the coordinates of an X, and no location in the input
  is named `X`. All three context trials looked up a location named `X` and stopped with
  the same error; the cold trials returned `0` and `0,0`, both posted and wrong. Checked after
  the run, offline: no instruction gives X's position, and one places another location relative
  to X. Solved as one system of equations, the instructions place 628 of the 917 named locations
  (no contradictions), X among them, exactly. The programs resolved each name from its own
  definition, forwards, so a name with none, X, raised the error. Whether that position is the
  accepted answer is not known: nothing was posted. Plotted, the placed locations do not draw an
  X.
- **Day 9 Part 2.** `0` wrong, `3556916509` too low (which ruled out the other numbers), then the
  text `None` wrong: three wrong, the part's budget.
- **Day 10 Part 2.** The only candidates, `0` and `1`, both wrong; every context draft ran past
  the time limit.
- **Day 12 Part 1.** `19472200` too low, which ruled out `-1`, `0` and `18`; then `None`, wrong.

Two weaknesses in the submission step, neither of which cost an answer that could have been
right. An answer that was the text `None` (a program printing Python's `None`) was a candidate,
and was posted twice, each time when "too low" had already ruled out every other candidate; it is
no longer one (fixed after the run, in `submission/policy.py`). And answers that failed the
worked examples are posted when nothing better exists, which spent budget on `0`, `0,0` and `1`
but also got Day 3 Part 1 accepted, where every correct draft failed a mispaired example; they are
still posted, by the maintainer's decision.

## Not in this write-up

Whether a second model would have solved what this one missed. The maintainer closed that
question with the AoC experiments (2026-12-17): it is not planned.
