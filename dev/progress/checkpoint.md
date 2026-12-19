# Project Checkpoint

The **live status snapshot** — where the project actually stands right now. The forward roadmap is
`PLAN.md` (repo root); the durable findings are `dev/progress/*.md`; cross-machine numbers are
`dev/benchmarks/cross-machine-results.md`; git history + merged PRs are the changelog. Keep this
file current as work lands so it never goes stale.

## Current status (2026-12-19)

**AoC 2026 is run and scored** (`aoc2026-results.md`). The nightly job ran unattended 2026-12-01
to 12-12 on the experiment account, with no halt or intervention, and was removed 2026-12-12 (the
LaunchAgent, its 01:50 wake and the Ollama pin with it). 19 of 23 parts accepted, each on its
first post; unsolved: Day 7, 9 and 10 Part 2 and Day 12 Part 1, with 9 wrong posts on them. Part 1
26/36 trials and 28/36 first drafts, against 23/30 first drafts on the 2024–2025 scans. **The
held-out context test confirms** (`part2-context-heldout-plan.md`): first drafts 6/33 cold, 20/33
with the Part 1 context, +42 points (95% Newcombe interval +18 to +60), ahead on 7 of 11
problems, behind on none; the headline stands. The worked examples accepted none of 19 wrong
answers and rejected 31 of 86 right ones, 30 of them through a harness defect that paired an
example with the wrong result, fixed 2026-12-19 (`example-tests-mispaired.md`); it also cost the
cold arm two Day 3 Part 2 answers, so its with-repair 4/33 would otherwise have been 6/33.
102 trials, 14.3 GPU-hours, all on the registered code, model digest and Ollama 0.40.11; tables in
`dev/results/aoc2026/`. Nothing on AoC is open: no more AoC experiments are planned to refine
the thesis (the maintainer's decision, 2026-12-17); the path after is `PLAN.md`, "Beyond AoC".
An answer that is the text `None` is no longer a candidate; answers that failed the worked
examples are still posted when nothing better exists (the maintainer's decision). File confinement for generated code (#110), held for the freeze,
is restored, off by default. Nothing is running.

### The AoC 2026 registration (2026-11-14)

**The AoC 2026 registration** (registered 2026-11-14, `aoc2026-registration.md`): answers submitted
automatically from a dedicated experiment account under a fixed budget, by an unattended nightly
run starting five hours after each release. Its code is built and tested offline (2026-11-13):
the submission step, workspaces per account (`AOC_ACCOUNT`), a network-denying sandbox profile
(off by default; with it on, all 69 ledger solutions verify), the hidden-text audit (the 37
cached pages hold hover text only; text hidden by inline style, attribute, comment or invisible
character is stripped before the prompt and holds the day's submissions; stylesheet rules are not
evaluated) and the nightly driver. Its decisions are made and the account,
`problem-solver-aoc`, is logged in to AoC. The pre-run check with the sandbox on gave 6/6
(2026-11-13), and the end-to-end test on past puzzles passed from the experiment account
(2026-11-13: 2024 d1 and 2025 d9 accepted, the wrong-answer path and the night's cap checked live;
2026-11-14: the test night, launchd starting 2024 d2, both parts accepted). The test night found
that with no answer cached the solver refused parts with no checkable example and dropped the
answers of attempts whose example failed; on the cached 2024–2025 pages that would have hit 3
Part 1s and at least one context-test arm on 20 of 35 Part 2s. The configurations now set
`require_oracle=false`; a run on 2024 d7 under them passed (cold Part 2 with no example to check,
3 of 3). Its frozen items are recorded. It waits on the session cookie's refresh around 2026-11-29. `shared/solver.py` is split into
`shared/solving/` (`PLAN.md`, "Engineering", items 2 and 3; a replay of 140 recorded trials
through the solver is identical before and after). The first replay found a harness race (fixed
2026-11-12): from 2026-11-11 a busy program's timeout could be recorded as a crash, which cost 3
repairs in the speed-repair test's "on" arm their guidance, so its blocks on-b5 and on-b6 were
rerun under the registered harness-failure rule, 2/5 each as before. The registered
speed-directed repair test on 2025 d9 p2 finished 2026-11-12 and was **inconclusive**
(`m5pro-d9p2-speed-repair.md`): `targeted_feedback` off 8/35, on 12/35, one draft, one-sided
Fisher p = 0.21; the gap is in first drafts, which the flag does not touch, and none of 43 repairs
after a timeout or memory-cap stop solved; the flag stays off for AoC 2026; 8.8 GPU-hours as
counted, 1.3 more in the two superseded blocks. Since
2026-11-12, `--include-replay` saves each attempt's prompt and raw response beside its code. The
registered replication of the k1-vs-k3 test on 2025 d9 p2
finished 2026-11-11 and did **not re-establish** sampling on that problem
(`m5pro-d9p2-replication.md`): k1 13/35, k3 16/35, every trial posed Part 2 with the verified
Part 1 program, one-sided Fisher p = 0.31, 8.6 points apart against the registered 10; the draws
were independent (20% per draft predicts 49% at k3, 46% measured), but the draft rate was below
the 27% predicted and repair lifted k1; 16.3 GPU-hours. Its 45 timed-out drafts, re-run at 600 s,
gave no correct answer. That re-run exposed an instrument gap: the sandbox did not cap memory on
macOS, and six such drafts at once froze the machine (2026-11-11). Since 2026-11-11 every path
that runs generated code stops a process past 8 GB of physical footprint; all 69 ledger
solutions verify under the cap, and the pre-run check gave 6/6. Before the cap, a runaway draft
ran alone for at most its 60 s limit (candidates are verified one at a time): enough to slow
the machine and so the recorded wall-clock times, not to change a verdict. Also since 2026-11-11, each full-input run in the solve loop happens in a fresh directory
holding only a copy of its input, not beside the accepted answers, and since 2026-11-12 so does
the oracle's own runner (the ledger gate and the experiment runner's final score); none of the
1,091 programs saved with their code reads another file, and all 69 ledger solutions verify
through both changes. The registered k1-vs-k3 power test on 2025 d9 p2 finished
2026-11-09 and was **inconclusive** (`m5pro-d9p2-power-aoc.md`): k1 5/15, k3 13/20 over trials
that reached Part 2, one-sided Fisher p = 0.065 against the registered 0.05; the draws behaved as
independent (27% per draft predicts 61% at k3, 65% measured); 11.9 GPU-hours. Each thesis arm has
a verdict (`RESULTS.md`): arm 1 measured and replicated under the original prompts and not
re-established under the corrected ones; arm 2 splits by cost type; arm 3's one complementary pair was one-way, so the
ensemble was not run. Ledger 69 verified, 0 wrong (2024 d2 p2 added 2026-11-09 by the sandbox
plumbing check, 12/12 at k1, `1ac712678732`); tests 454 passing, and CI runs them, `mypy` and
`dev/recompute_results.py --check` on every PR. Generated code now runs without `.env` secrets
(`shared/sandbox.py`), and each result file records Ollama, model digests and machine. A
reconciliation pass on 2026-11-08 checked every published claim against the result files and added
dated correction notes where later runs had overturned earlier write-ups; on 2026-11-09 the headline
was restated on matched trials (2/53 → 29/37) with its contamination caveat. Since 2026-11-09 every
verified attempt records the worked examples' verdict beside the oracle's
(`examples_passed`/`examples_total`), so each run from now on also measures how far the results
depend on an exact checker; on 2025 d9 p2 the example passed 59 of the 104 Part 2 attempts the
oracle rejected in the power test and 137 of 249 in the replication, where a selector using it
alone took a wrong draft in 15 of 35 trials. What is next, in priority order, is `PLAN.md`,
"Open": AoC 2026 (the registration
and the cookie's refresh); then the test of
whether the Part 1 context informs or cues recall, designed for AoC 2026 (`part2-context-heldout-plan.md`). Nothing starts without the
maintainer's go. The sections below are the dated record, newest
first.

### Instrument fixed: the model now sees what a solver on the site sees (2026-10-13)

`part2-prompt-omits-part1.md`. Every Part 2 to date was posed with the "Part Two" article alone —
no rules, no input format. On 2024 d19 p2 the outcome was decided by whether a draft guessed the
input format: 16 of 26 correct when it did, 0 of 54 when it did not. **Fixed** with
`problem_context=aoc` (now the default), which reproduces the site's conditions: a Part 2 is
attempted only in a trial that solved Part 1, under Part One's statement and accepted answer,
with that trial's own Part One program, a preview of the input, and Part One's worked example
paired with Part Two's stated result (a guarded heuristic, right in 11 of 13 checked cases). A
wrong integer answer is told "too high" or "too low". Also fixed: the analysis call now uses the
configured temperature (`analysis_temperature`); repair calls that yield nothing are recorded
with their tokens; a failure of the project's own code is `harness_error`, in no denominator; and
a program that prints its own error message is scored `error`, not `wrong`.

**What this means for the record.** Every result before 2026-10-13 is a legacy-context result
and is reproducible with `problem_context=legacy,analysis_temperature=model_default`, which keeps
the old fingerprints. Arm-to-arm comparisons stand as measurements of that pipeline. **The
Part 1/Part 2 cliff, the Part 2 walls, and what sampling rescues are unestablished as capability
findings until re-run.** New runs are not comparable with old ones unless the legacy settings are
passed.

**AoC 2026 is undecided** (maintainer, 2026-10-13): not committed to, not ruled out. Work
continues on 2024–2025. If it is run, it needs a decision first: an unseen year cannot reach
Part 2 without the unwired submitter.

**Run 1 of 3 done 2026-10-13: 2024 d19 p2 went from 6/20 under the old prompt to 19/19 under
the site's conditions** (p = 2.6e-6; every solve a first draft; `part2-prompt-omits-part1.md`).
d19 p2 is no longer a "sometimes" problem, so this machine has no band on record for k1-vs-k3
under the new conditions.

**Run 2 of 3 done 2026-10-13: 2024 d16 p2 went from 0/7 to 3/3; 2025 d9 p2 is still 0 (0/2
reached).** d16 p2 is not a wall. The run also exposed a second instrument defect: the example
test was paired with the wrong input block, so a verified program failed its own example test on
25 of 46 audited problems and that false failure went into every repair prompt. **Fixed
2026-10-14: 3 of 46**, all three statements whose example uses other parameters
(`example-tests-mispaired.md`; `example_tests=page`, the new default). Runs 1 and 2 reproduce
with `example_tests=parser`.

**Run 3 done: the reference on the arm-3 entry cells, 6/12 legacy → 2024 d15 p1 3/3, p2 3/3;
2025 d9 p1 6/6, p2 3/5 (fingerprint `839b40f0bfa8`).** The first run stopped during its last
cell on 2026-10-14 and left only its log; 2025 d9 was rerun 2026-10-31 (p1 3/3, p2 2/3,
`part2-prompt-omits-part1.md`). **2025 d9 p2, 0/22 under the old prompt, is not a wall**, and
it is this machine's candidate "sometimes" band (3 of 9 first drafts). Its failures are mostly
60 s timeouts. **No entry-check cell now separates models**: the reference solves every one at
least 3 times in 5, so the arm-3 cells must be re-chosen before any candidate runs.

**Rescan done 2026-11-01: the reference's 15 failing or "sometimes" Part 2s went from 13/71 on
record to 32/40 reached** (k1, 3 trials, `1ac712678732`; `m5pro-rescan-part2-aoc.md`). Eight are
now solved every time. **Ledger 56 → 66** (68 after muse's d21, 2026-11-06). Still failing for the reference: **2024 d21 p1, 0/3** (a Part 1, so
unaffected by the prompt defect), d24 p1 1/3, d17 p2 1/3, 2025 d10 p2 1/3.

**k1-vs-k3 on that band done 2026-11-01: 9/19 trials at k1, 11/21 at k3**, no measurable lift
(`m5pro-band-k1-vs-k3-aoc.md`). At the draft level the band splits: three cells solved by 8–9 of
9 drafts, four by 0–1 of 9. Only 2025 d9 p2 (3 of 9 drafts) sits where sampling can pay. No
repair was accepted in either run. **Arm-3 entry cells:** 2024 d24 p2 (0/3 at k3), 2025 d10 p2
(0/3), 2024 d14 p2 and d17 p2 (1/3 each), 2024 d21 p1 (0/3 at k1). Commands as registered:

```
B="models=qwen3.8:27b,temperature=0.7,enable_thinking=false,enable_fallback_models=false"
# 1. d19 A/B, new conditions against the legacy 6/20 -- DONE, 19/19
venv/bin/python experiment.py --problems 2024:19.2 --trials 20 \
  --config "name=m5pro-aoc-d19-k1-n20,samples_per_model=1,analysis_temperature=model_default,$B"
# 2. the two walls -- DONE, d16 p2 3/3, d9 p2 0/2
venv/bin/python experiment.py --problems 2024:16.2,2025:9.2 --trials 3 \
  --config "name=m5pro-aoc-walls-k1,samples_per_model=1,analysis_temperature=model_default,$B"
# 3. reference re-baseline on the arm-3 entry cells -- DONE, 10/11 from the log; d9 rerun below
venv/bin/python experiment.py --problems 2024:15,2025:9 --trials 3 \
  --config "name=m5pro-aoc-ref-entry-k3,samples_per_model=3,$B"
# 3b. 2025 d9 rerun (run 3 left no result file) -- DONE, p1 3/3, p2 2/3
venv/bin/python experiment.py --problems 2025:9 --trials 3 \
  --config "name=m5pro-aoc-ref-d9-k3,samples_per_model=3,$B"
```

Fingerprints: `5d259bb8f103` for 1 and 2 (add `example_tests=parser` to reproduce them),
`839b40f0bfa8` for 3 and 3b, `1ac712678732` for the rescan. Next, per `PLAN.md` step 4:
~~(d) rescan~~ (done), ~~(e) k1-vs-k3~~ (done), ~~(f) the arm-3 entry check on the cells above, then the three candidates (`gemma4:31b`,
`ornith-1.5:35b`, `muse-glimmer:30b`)~~ (done 2026-11-08).

**Arm-3 candidates, 2026-11-01:** `gemma4:31b` and `muse-glimmer:30b` had been removed since
2026-10-12 and were pulled again. All three passed the plumbing check, 6/6 each on 2024 d1 with
thinking off, and each has a registered prediction (`arm3-precheck-<model>.md`): the entry
criterion is not met.

**Entry checks paused 2026-11-01 18:47 (maintainer).** `ornith-1.5:35b` finished: it meets the
criterion on 2024 d14 p2 (3/3 against the reference's 1/3), so its prediction failed, but per draft
it is 3/9 against the reference's 3/12 and the margin is thin (`arm3-precheck-ornith-1-5-35b.md`).
`gemma4:31b` was stopped after 3 of 30 cells; its partial file
(`20261102T022846Z_m5pro-arm3-gemma4-31b-k3_7eba430258b5.json`) is not a result and the run
restarts from the beginning. `muse-glimmer:30b` has not run. Resume plan: `PLAN.md`, M5 Pro
step 4, "Resume".

**2024 d14 p2 decider done 2026-11-02: 1/10 for Ornith, 1/10 for the reference** (k1, 10
trials each). The lead does not hold; Ornith does not meet the entry criterion and no ensemble
runs for it.

**`gemma4:31b` entry check done 2026-11-05: criterion not met** (`arm3-precheck-gemma4-31b.md`):
2024 d14 p2 1/3, every other entry cell 0/3, as predicted; 13/27, 21,340 s. Next: the
`muse-glimmer:30b` entry check, the last candidate.

**`muse-glimmer:30b` entry check done 2026-11-06: criterion met on 2024 d14 p2**
(`arm3-precheck-muse-glimmer-30b.md`): 3/3, 9 of 9 first drafts, against the reference's 1/3 and
3 of 12 drafts. It also gave the first verified 2024 d21, both parts (ledger 66 → 68); the
reference has never solved d21 p1. 18/28, 35,389 s. The 2024 d14 p2 decider is registered in the
same doc.

**Muse's 2024 d14 p2 decider done 2026-11-06: 10/10 against the reference's 1/10** (k1, p =
0.0001). The lead holds: the first candidate to reliably solve a cell the reference reliably
misses.

**Portfolio test stage A done 2026-11-08** (`arm3-portfolio-test.md`): muse on 14 Part 2s the
reference solves, 34/42 Part 2 trials and 40/42 Part 1s. Two cells favour the reference, as
predicted (1–3): 2024 d15 p2 and d20 p2, both 1/3 for muse and thin.

**Portfolio deciders done 2026-11-08: neither lead holds.** 2024 d15 p2: the reference 0/10, so
muse's run was dropped; d20 p2: 9/9 against muse's 6/7 over trials that reached Part 2, p = 0.44. No cell favours the
reference, stage C was not run, and arm 3 ends here as one-way: muse beats the reference on
2024 d14 p2 and nothing the other way was found.

**Documentation coherence pass done 2026-11-08:** README and RESULTS carry arm 1's narrowing, arm
3's result, the repair and timeout findings, the recomputed corpus line (88 runs, 68 solutions)
and a practical-recommendations section (`RESULTS.md`). Open: a powered arm-1 test on 2025 d9 p2;
AoC 2026 as the contamination check in December. **Nothing is running.**

**Order from here** (`PLAN.md`, M5 Pro step 4): ~~fix the example pairing~~ (done) → ~~run 3~~ (done) → ~~rescan the
Part 2s recorded as failing or "sometimes"~~ (done) → ~~k1-vs-k3 on whatever band survives~~ (done) → ~~re-choose the
arm-3 entry cells → the three candidates~~ (done 2026-11-08).

### Machine: work has moved to the M5 Pro / 64 GB (2026-10-12)

Third run host, `m5pro-64` in `dev/benchmarks/cross-machine-results.md`: Apple M5 Pro, 64 GB, 18
cores, macOS 27.0.1, **ollama 0.34.4**, **Python 3.11.16**. Calibration, the arm-3 pre-check, the 2024 d16–25 scan, band and k1-vs-k3 runs are done
(below).

**State after bring-up:** oracle **43 correct / 0 wrong**, tests **210 passed**, all 58 run JSONs
present. The machine arrived with the M1's `years/` — pages and answers for 2024 d13–15 and 2025 but
no inputs or examples, so 23 of the 43 ledger entries could not be verified — and with only the 35
M1-era run JSONs. Both were restored from an M2 Max export (`m2max-handoff.md`, note at the top).

**New data: 2024 d16–25 is cached** (fetched 2026-10-12 with the same AoC account; the d1 input it
returns is byte-identical to the cached one). 19 scoreable parts with accepted answers, never run by
any model here. This is the set PLAN.md names for widening the replication.

**Three variables changed at once versus every `m2max-32` row** — Ollama 0.32.14 → 0.34.4, Python
3.14 → 3.11.16, macOS 26 → 27 — on top of the hardware. So the first run is a calibration, not an
experiment: `qwen3.8:27b` samp3 on 2024 d4–7 at `--trials 3` (config `m5pro-calib-qwen38-samp3`,
fingerprint `d0e67ebf4cee`; `enable_fallback_models=false`, because this machine's installed models
differ and a fallback would put a different model into the comparison). The M2 Max reference is two
independent single trials, both 8/8, verifying 20/24 and 21/24 attempts.

**✅ Calibration result: 23/24, and about 2.3× faster** (`m5pro-calibration-qwen38-d4-7.md`; 3h 39m,
74 attempts, 904k tokens, 0 wrong/unverified/overfit, ledger unchanged). Seven of eight problems
solved in all three trials. The miss is d6 p2 in one trial — five wrong answers, no timeout — on the
problem that verified only 3 of 6 draws on the M2 Max. Excluding d6 p2, **90% of attempts verify on
both machines**. Per trial: 4,383 s here against 9,602–11,112 s. The run rules out a gross
regression and not a small one (d6 p2 went 2/9 on initial draws against 3/6; p ≈ 0.29), so a
frontier comparison that turns on a few points should re-run its own baseline on this machine.

**Models resident:** `qwen3.8:27b` (the reference), and `qwen3.6:35b-a3b`, a 35.5B MoE that is
unmeasured. `qwen-coder:latest` is a local alias of the same weights with different sampling
parameters, not a third model. Nothing in the ~40 GB class is pulled.

**❌ Arm-3 pre-check: `qwen3.6:35b-a3b` is redundant with the reference, not complementary**
(`arm3-precheck-qwen36-35b.md`; prediction registered before the run and held on every line).
Candidate **7/12**, reference **6/12** re-run on this machine, and the same solve set: d15 p1 3/3 vs
3/3, d15 p2 1/3 vs 1/3, d9 p1 3/3 vs 2/3, d9 p2 0/3 vs 0/3. The ensemble was **not run**. Arm 3 is
still untested for want of a pair, after **three** failures at the entry condition.

Two things this adds to the record: **2025 d9 p2 is now 0 of 22 problem-trials across three
models**, the first evidence the wall is not one model's blind spot; and **2024 d15 p2 stands at
3 of 22** for the reference. One unregistered observation worth its own measurement: the candidate
matched the reference in **about a third of the wall-clock** (4,590 s vs 13,236 s) with no token
penalty — unlike the previous MoE, which lost 3.35× on tokens.

**Frontier scan, 2024 d16–25: 9/19 (47%), ledger 43 → 52** (`m5pro-scan-2024-d16-25.md`; samp1,
1 trial, 2h 18m, 612k tokens, 0 wrong/unverified/overfit). Problems no model here had seen.
**Part 1 8/10, Part 2 1/9** — the Part 1/Part 2 cliff for the third time, and the steepest. Ten
misses: nine wrong answers (five of them degenerate `0` / `-1`), one crash, no timeouts. The harness
prints 9/20 because it attempts a nonexistent d25 p2 and scores it as a miss.

**🔧 Fixed the same day: parts with no puzzle are no longer attempted** (`final-day-no-part2.md`;
7 tests, suite 217). An event's last day may have one puzzle; the harness now reads that off the
page and drops the part from the set. **It also falsifies an earlier claim:** 2025 d12 p2, recorded
as "the first genuinely unseen problem" and a target for the submission path, is the same thing —
2025's last day, no puzzle, no model ever called. So the `UNVERIFIED` path for unseen problems has
**never been exercised by a real run**; AoC 2026 will be its first test.

**Next, in order (PLAN.md "The M5 Pro / 64 GB"):** ~~calibration~~ → ~~arm-3 pre-check~~ →
~~d16–25 scan~~ → ~~classify the band~~ → ~~k1 vs k3 on it~~ → ~~20 trials per arm on d19 p2~~ → three arm-3
candidates from other makers (plumbing-checked 2026-11-01; Ornith's lead failed its decider, gemma did not meet the criterion, muse met it on 2024 d14 p2 and its decider held, 10/10 against 1/10; the portfolio test then found no cell favouring the reference, so no ensemble ran and arm 3 is one-way, 2026-11-08; PLAN.md step 4). k=5 is deferred: the
independence curve is measured on d19 p2 and predicts it (67%).

**Band classified: 2 "sometimes", 8 walls** (`m5pro-band-2024-d16-25.md`; 3 trials pooled with the
scan for n=4, 4h 18m, 1.31M tokens, 0 wrong/unverified/overfit, ledger 52 → **54**). **d20 p1 3/4,
d19 p2 1/4**; the other eight 0/4. The prediction (2–5 "sometimes") held at its lower bound. The
band is bimodal like 2025's, which makes 2024 d8–15 the favourable exception among three. 0/4 is a
weak "wall": a 12% problem goes 0 for 4 six times in ten. Every solve was a first draw; none of 41
repair attempts converted.

**k1 vs k3 on the band: all four cells as registered** (`m5pro-passk-2024-d16-25.md`; samp3,
3 trials, 2h 49m, 8/12, 0 wrong/unverified/overfit, ledger unchanged at 54). **d19 p2 1/4 → 2/3**,
d20 p1 3/4 → 3/3, wall d16 p2 0/4 → 0/3, control d19 p1 3/3. Agreement, not confirmation: one
informative problem at n=3 (one-sided Fisher p 0.37), and only one of its two solves came from the
extra draw; the other was a repair, the first to convert on this band (1 of 11 here, 0 of 41
before). First drafts on d19 p2 are 2/13 correct across both arms. d16 p2 answered `682` (accepted
`568`) in 13 of 13 first drafts: a shared misreading, not variance. Arm 1's status is unchanged.
Reading the artifact exposed an accounting defect: repair records repeat their draft's tokens and
time, so this run's token total is not reliable.

**Powered follow-up on d19 p2: k1 6/20, k3 10/20** (`m5pro-d19p2-power.md`; 20 trials per arm,
56 min and 2h 45m, 0 wrong/unverified/overfit). Both registered predictions held. Not significant
alone (one-sided Fisher p = 0.17; 0.095 pooled with the earlier draws), so arm 1's status is
unchanged. The mechanism is measured: first drafts are right 20% of the time (16/80), three
independent drafts predict 49%, k3 delivered 50%, all from first drafts. Repair converted 1 of 52;
the usual failure prints `0` and its repair prints `0` again. k3 cost 1.8× per verified solution.
First artifacts with real repair cost: a repair is about a quarter of a draft in tokens.

**Instrument defect fixed: repair records copied their draft's cost** (`repair-accounting-unwired.md`).
The 2026-08-22 token fix corrected the provider only; the solver went on recording every repair
attempt with the draft's tokens, time and quality score — 642 of 642 repair records in 64
artifacts, 38% of all recorded tokens. Fixed in `_execute_and_repair` with a test on the records.
Unaffected: every solve rate, per-problem and per-run wall-clock, the ledger. Affected: all token
totals. Arm 2's "3.35× on tokens" is now "at least 3.09×" (draft-only lower bound); the arm-3
pre-check's "no token penalty" holds on drafts alone (115k vs 128k per solve). Token figures quoted
above for m5pro runs include the copies; draft-only values are in that doc. Runs from here on
record repair cost properly.

### 🏁 ENDGAME COMPLETE: `RESULTS.md` written (2026-08-23)

The consolidated findings report is at the repo root. All four endgame steps are done: **arms 1 and 2
are measured**, and arm 3 is untested for want of a pair. Every figure in it was **recomputed from the run artifacts**, not carried
forward from prose — the discipline the d15 p2 tally error taught.

Corpus it summarises: **57 runs · 1,475 attempts · ~121 GPU-hours · 16.3M tokens · 43 verified
solutions across two AoC years, 0 wrong in the ledger.**

It covers: the three arms (1 confirmed + replicated, 2 splits by cost type, 3 untested for want of a
pair); the two unpredicted findings (generation beats size; the information rule from five falsified predictions);
the eight instrument defects and six in-place corrections; scope and limits; and where the mechanism
should and should not generalise.

**The project has now tested every claim it set out to make.** Remaining work is optional: widen the
replication, find a model pair with measured complementary failures (arm 3), or close the two logged
scoring gaps (`HARNESS_ERROR`, error-shaped answers).

### ✅ ENDGAME STEP 3 DONE — arm 2 measured; arms 1 and 2 complete (2026-08-23)

Economic A/B at matched wall-clock (`dev/progress/economic-arm-moe-vs-generalist.md`; both arms run
fresh post-token-fix, 0 wrong/unverified/overfit).

| config | solved | s/solve | tokens/solve |
|---|---|---|---|
| `qwen3.8:27b` k=3 | **8/8** | 1,389 s | **38,460** |
| `qwen3-coder:30b` k=12 | 7/8 | **891 s (0.64×)** | 128,730 (3.35×) |

**Arm 2 splits by which cost you pay:** cheap draws win on **time** (36% cheaper per solution), lose
on **tokens** (3.35×; *at least 3.09× after the 2026-10-12 correction, see top*), and do not reach the ceiling. *True for local GPU inference, false for
token-metered APIs, bounded by the cheap model's ceiling* — sharper than the original claim.

**Pre-registered prediction held:** volume bought d5 p1 (~25%/draw parsing failure — stochastic) and
did not buy d6 p2 (6/6 identical `TypeError`s — systematic). The pass@k finding and the five-null
rule agreeing on one problem.

**Ordering mattered:** the MoE arm is the repair-heavy one, so its token total — the column the
negative half of the conclusion rests on — would have been understated had this run before step 1's
token fix. Fixing the instrument first produced the *less* flattering and correct answer.

**THESIS SCORECARD — all three arms measured:**
- **Arm 1 (pass@k):** ✅ 42% → 75%, decomposed, replicated out of sample (combined p ≈ 0.005)
- **Arm 2 (economics):** ✅ splits — time yes, tokens no, ceiling-bounded
- **Arm 3 (portfolios):** ⚠️ untested for want of a suitable model pair; two attempts failed at the
  *entry condition* (no differential solves), not at the mechanism

**Next: step 4 — `RESULTS.md`**, the consolidated findings report. The only remaining step.

### ✅ ENDGAME STEP 2 RESOLVED — without running the experiment (2026-08-22)

A pre-check profiled `qwen3-coder:30b` alone on the ensemble targets before paying for the ensemble
(`dev/progress/ensemble-precheck-negative.md`; 1h45m, 3/12).

**Its solve set is a strict subset of `qwen3.8:27b`'s:** solves d15 p1 (which the generalist also
solves), fails d15 p2 and d9 p2 (which the generalist also fails), and **fails d9 p1, which the
generalist solves 3/3.** Nothing to pool → the model-mixing A/B was **not run**. ~9h saved by
spending 1h45m.

**Why the pre-check existed:** the M1 ensemble failed for exactly this reason, discovered *after* the
run. Applying that lesson prospectively is the whole value. Entry criterion now explicit in PLAN:
*measure each member individually on the targets first; only run an ensemble if one solves something
the others reliably miss.*

**Arm 3 status** *(as of 2026-08; three failed attempts as of 2026-10-12, see top)*: two failed attempts (M1 same-tier pair, this cross-generation pair), **no
successful demonstration**, and no refutation either — it is **untested for want of a suitable
model pair**.

**Bonus:** sharpens "generation beats size" from *a gap* (6/8 vs 8/8 on d4–7) to **strict domination**
on hard problems.

**Next:** endgame step 3 — the economic A/B (arm 2), the last remaining experiment before
`RESULTS.md`.

### ✅ ENDGAME STEP 1 DONE: token accounting fixed (+ a second bug it exposed) (2026-08-22)

*Correction 2026-10-12: the token half of this fix did not reach the result JSONs until
`repair-accounting-unwired.md`. The temperature half stands.*

`improve_solution` never updated `last_token_usage`, so every repair attempt reported the *previous*
generation's counts — the symptom being three attempts logging identical `(4283, 876)` while
returning different answers (`dev/progress/token-accounting-fix.md`). Arm 2 of the thesis is an
economic claim measured in tokens, so **step 3 of the endgame was correctly blocked on this**.

**A second bug in the same call:** repair used `generate(prompt)` with **no temperature**, so every
repair generation ran at Ollama's model default rather than the configured value. Consequence for a
committed result: at k3 with repair=2 a failing problem makes up to 9 generations (3 initial + 6
repair), so **the temperature experiment's manipulation reached only ~1/3 of them**. The comparison
stays valid (both arms defaulted in repair) but the treatment was far weaker than intended; the
temperature doc now states the honest version — *raising the temperature of the initial draws only
produced no benefit*.

3 tests. **Historical caveat:** result JSONs written before this carry duplicated repair token
counts; treat earlier token totals as lower bounds on repair cost. Wall-clock unaffected.

**Next:** endgame step 2 — cross-generation model-mixing A/B (thesis arm 3).

### 🧭 REVIEW CHECK-IN: statistics computed, endgame adopted (2026-08-22)

A deliberate pause to audit the project against its own objectives. Found and fixed README/checkpoint
drift (the replication was described in one paragraph and denied in another), and computed the
headline's significance for the first time, from the artifacts:

- **2024 alone (10/24 vs 9/12): one-sided Fisher exact p ≈ 0.061 — marginal.**
- **2025 replication (2/8 vs 6/6): p ≈ 0.009. Combined: p ≈ 0.005.**
- The honest sentence, now in README: *neither year alone is decisive; together they are.*

Thesis scorecard: **arm 1 (sampling) measured + replicated; arm 2 (economics) unmeasured, blocked on
the token-accounting bug; arm 3 (portfolios) untested at the frontier.**

**Next (the endgame, PLAN.md "Sequencing"):** 1) token-accounting fix → 2) cross-generation
model-mixing A/B (arm 3) → 3) economic A/B (arm 2) → 4) **`RESULTS.md`**, the consolidated findings
report and the deliverable for going public.

### ❌ TARGETED FEEDBACK: no gain — but five falsified predictions now form a rule (2026-08-21)

Wrong-answer repair guidance ("your code produced X, that is INCORRECT; a clean-running wrong answer
usually means a misread requirement, not a typo") on both target problems
(`dev/progress/targeted-feedback-negative.md`; 9h, 0 wrong/unverified/overfit). **6/12 → 5/12**, one
control slipped (d9 p1 3/3 → 2/3, n=3 so within noise). **The guidance definitely fired — present in
49 of 70 attempt records** — so unlike its predecessor this is a real null, not an inert flag.

**Why it plausibly failed: no new information.** The model already knew the answer was rejected. The
guidance named a *category* of error without identifying *which* requirement was misread, and the one
thing that would resolve it — the expected answer — cannot be supplied without destroying the
measurement (it would make the overfit gate the only barrier to a hardcoded solution).

**THE RULE (five falsified hypotheses in, the pattern is the finding):**
> **Interventions that add no new information do not help, however well-targeted the wording.**
> Temperature added variance without information. This added exhortation without information. The
> two things that *have* worked add real information: sampling contributes genuinely independent
> draws; repair contributes an actual traceback.

**Roadmap filter — before running anything, ask what the model learns that it did not already know:**
- *Prompt variants* — **demoted** (same class as this null).
- *Cross-generation model mixing* — **promoted**; a second model's differing answer is new
  information, and it is arm 3 of the README thesis, untested.
- *Feeding back a failing case the model has not seen* — **promoted**, best fit for the filter: both
  targets pass the worked example and fail the real input, so the distinguishing case is exactly what
  the model never sees. Building one without leaking the answer is the design problem.

### ❌ TEMPERATURE IS NOT THE LEVER — a clean negative (2026-08-20)

temp 1.0 vs the existing 0.7 baseline, k3, 3 trials, on both resistant benchmarks
(`dev/progress/temperature-diversity-negative.md`; 9h, 0 wrong/unverified/overfit).
**6/12 → 5/12.** Neither target moved and one working problem got slightly worse (d15 p1 3/3 → 2/3).

> **Corrected 2026-08-20:** this said "neither *wall* moved (d15 p2 now 0/11…)". **2024 d15 p2 is not
> a wall** — it has solved 2 of 16 times (~12%); the tally had summed only the arms where it failed.
> Missing a ~12% problem in 3 trials is unremarkable (p ≈ 0.68), so d15 p2's 0/3 here is weak
> evidence. The 6/12 → 5/12 headline stands; only **2025 d9 p2 (0/10)** speaks to a genuine wall.
> `dev/progress/CORRECTION-d15p2-is-not-a-wall.md`

**This falsifies a hypothesis this project derived from its own data** — that the resistant failures
are *correlated draws* and temperature would decorrelate them. The diagnosis may stand; the
instrument does not. **Parameter-level** diversity (temperature/top-p) perturbs tokens *within* an
approach; these failures need **strategy-level** diversity — prompting for a different algorithm, or
a different model. Both untested, and better motivated now the cheap option is ruled out.

**Fourth falsified hypothesis in this line of work** (after "insight walls won't fall", "voting buys
execution reliability not ideas", and "failure mode predicts sometimes-solvability"). The pattern:
mechanistic stories about *why* these models fail keep failing to predict what helps; only direct
measurement has. An argument for keeping A/Bs expensive-but-first, not for theorising harder.

**Baseline reuse worth noting:** temperature is in the config fingerprint, so the 0.7 arm already
existed and only the 1.0 arm had to run — halving the cost. Same trick as the k1 pooling.

### ⭐⭐ THE CENTRAL CLAIM REPLICATES OUT OF SAMPLE (2026-08-19)

k3 on the 2025 band (`dev/progress/passk-replication-2025.md`; 5h, 0 wrong/unverified/overfit).
**All four cells behaved as predicted, with the prediction registered before the run:**

| problem | pass@1 | **pass@3** | role |
|---|---|---|---|
| **d9 p1** | 25% | **100%** | sometimes → rescued |
| d9 p2 | 0/4 | **0/3** | wall → held (**0/7** overall) |
| d11 p1 | 100% | **100%** | control → held |
| **d11 p2** | 33% | **100%** | sometimes → rescued |

**Stronger than a repeat of 2024, because 2025 was the unfavourable venue** — its bimodal frontier
was flagged in advance as working against sampling, and the effect replicated anyway. The three-way
structure (rescue / wall / control) is what makes it a mechanism rather than a rate artifact.

**Limits unchanged:** two "sometimes" problems × 3 trials — a replication attempt that succeeded, not
a confirmation at scale; and both arms include the repair loop (see the pass@k correction).

**The standing boundary has one confirmed member:** 2025 d9 p2 (0/10), immune to more draws.
**Diversity, not volume, is the open lever.** *(Originally claimed two, adding 2024 d15 p2 — which
has in fact solved 2 of 16 times. See `CORRECTION-d15p2-is-not-a-wall.md`.)*

### 2025 band classified: mostly walls, only 2 "sometimes" (2026-08-19)

`--trials 3` on the 2025 misses (`dev/progress/band-2025-classification.md`; 5h, ledger 41 → **43**).
**Only d9 p1 and d11 p2 are "sometimes" (1/3 each).** 2025's frontier is far more **bimodal** than
2024's — 4 reliable / 2 sometimes / 4 walls, versus 2024's 5-of-8 sometimes — which makes it a
**harder venue** for the sampling claim, and hints the 2024 band was unusually favourable to it.

**The pre-registered prediction failed on both halves:** crash-class d11 p2 *is* a "sometimes";
three of four wrong-answer problems are hard walls (0/4). **How a problem failed once does not
predict whether it is sometimes-solvable** — that must be measured. Third failed taxonomy in this
line of work; the durable lesson is that only repeated sampling classifies "sometimes".

**Next:** k1-vs-k3 on d9 p1 + d11 p2 — the first out-of-sample test of the *central* claim. Thin
band: a positive result is encouraging, a null result is under-powered rather than decisive.

### 🌍 THE FINDINGS GENERALISE: AoC 2025 out-of-sample, 16/23 (70%), ledger 41 (2026-08-18)

First evaluation on problems the project had never seen (`dev/progress/generality-2025-scan.md`;
samp1, 1 trial, 4h, 544k tokens, 0 wrong/unverified/overfit). **16 new verified solutions → ledger
25 → 41 correct, 0 wrong.**

All three structural claims held out of sample:
1. **A real frontier exists** — 70%, not 100% or 0%. 2025 is a working instrument. This was the
   outcome most at risk.
2. **The Part 1/Part 2 cliff recurs** — 83% vs 55%; **six of seven scoreable misses are Part 2s**,
   the 2024 shape on unrelated puzzles.
3. **Day 9 fell in both years, both parts** — unrelated puzzles, but both failed by computing
   *wrong answers* rather than crashing. Fiddly-bookkeeping failures look like a recurring class.

**Failure split (7 scoreable misses):** 4 wrong-answer (d2 p2, d4 p2, d9 p1/p2), 3 crash (d10 p2,
d11 p2, d12 p1) — close to 2024's shape. Since 2024's pass@k result showed sampling converts *wrong*
far more readily than *systematic* failure, that yields a **pre-registered prediction**: sampling
should pay on the wrong-answer group and not the crash group.

**Caveat, stated in the doc:** 70% > 2024's 56% is almost certainly **set composition** — 2025 d1–12
includes easy early days, 2024 d8–15 does not. Structure transfers; the rate is not comparable.

*Correction 2026-10-12: the paragraph below is wrong. 2025 d12 has no Part Two; the harness
scored a nonexistent problem and no model was called (`final-day-no-part2.md`).*

**The first genuinely unseen problem:** 2025 d12 p2 has no cached answer (the account never solved
it). The harness attempted it, scored nothing, and kept it out of the totals — the Milestone F
scenario in miniature, and the first real target the deferred submission path has ever had. Nothing
was submitted.

> **Corrected 2026-10-12:** wrong. 2025 d12 p2 is not an unsolved problem — day 12 is 2025's last
> day and its Part Two has no puzzle. No model was called on it. `final-day-no-part2.md`

**Next:** classify a 2025 frontier band (`--trials 3` on the misses), then a k1-vs-k3 A/B there —
which would be the first out-of-sample test of the project's *central* claim, not just its
structural ones.

### ⭐ THE CENTRAL THESIS IS MEASURED: pass@1 42% → pass@3 75% (2026-08-17)

The experiment the project has been building toward since the M1
(`dev/progress/passk-ab-d13-d15.md`). `qwen3.8:27b` on its *own* frontier band (2024 d13/d15,
selected beforehand by independent 3-trial classification), k1 vs k3, 3 trials each, theory curve
registered in writing before the k3 arm ran:

| problem | pass@1 (24 pooled draws) | pass@3 | predicted | delta |
|---|---|---|---|---|
| d13 p1 | 83% | 100% | 100% | — |
| **d13 p2** | **17%** | **100%** | 42% | **+58** |
| d15 p1 | 33% | 100% | 70% | +30 |
| **d15 p2** | **33%** | **0%** | 70% | **−70** |
| **overall** | **42%** | **75%** | 71% | +4 |

**The thesis holds** — and the two extremes matter more than the average:
- **d13 p2**: 1-of-6 single draws → **3-of-3** at k3. The mechanism in pure form. Also a problem we
  twice called an "insight wall": **sampling reaches insight problems, not only fiddly ones.**
- **d15 p2**: 33% per draw, 70% predicted, **0/3 measured** (p≈0.03 if draws were independent).
  **Sampling multiplies draws, not diversity** — the model repeats the same too-slow approach. This
  was described as the most execution-bound problem in the band — **incorrect**: that inference came
  from long *wall-clock*, which is generation plus repair. No attempt on it has ever hit an execution
  timeout (`CORRECTION-d15p2-is-not-a-wall.md`).

**The next lever is therefore diversity, not more samples**: temperature, prompt variants, model
mixing. That is a strategy question, not a compute question.

**Precision correction (same day):** both arms ran with the default `max_repair_iterations=2`, so
these are *k samples + repair*, not pure pass@k — k1 was "1 sample + up to 2 feedback repairs", k3
was "3 samples + up to 2 repair rounds each" (up to 9 generations). The comparison stays valid
(repair identical in both arms) and the gain is if anything conservative, since the 42% baseline
already contains repair's contribution. **Resolved** (`topology-parallel3.md`): `parallel3` — 3 blind
draws, repair=0 — scored **7/12 (58%)**, giving the decomposition **42% (1+repair) → 58% (3 blind) →
75% (3+repair)**. Sampling and repair each contribute and the combination exceeds either. The planned
`sequential3` arm was **not run**: its config (`samp1, repair=2`) is byte-identical to k1 — the
fingerprint made the duplicate obvious before it cost anything.

Limits: n=3 trials/problem; **k5 deliberately not run** (maintainer scope call) so
there is no dose-response curve or saturation point; one model, one temperature, four problems; and
`p` itself rests on 6 draws each (pooling moved two estimates materially).

### FRONTIER FOUND on d8–15: `qwen3.8:27b` 9/16, ledger 22 (2026-08-17)

With d4–7 solved out, the scan moved to **2024 d8–15** and found a real frontier: **9/16 (56%)**
(`dev/progress/m2max-qwen38-frontier-scan-d8-15.md`; samp1, 1 trial, 3h, 373k tokens). **Seven new
verified solutions in one run — the largest jump in project history — ledger 14 → 21, then 22** after
d13 p1's overfit rejection was overturned. Oracle: **22 correct, 0 wrong**.

**The failure band, and it splits by kind** — which gives the pass@k A/B a real prediction to test:
- *Implementation-fiddly:* **d9 p1** (the scan's only `no_candidate` — 900 s, nothing extractable),
  **d9 p2**, **d15 p2** (2,282 s, longest of the scan).
- *Insight-required:* **d11 p2** (memoised counting), **d13 p2** (algebra over brute force).
- *Under-specified:* **d14 p2** ("find the Christmas tree") — excluded from the A/B on principle; the
  oracle can score it but the problem never defines the target.

Prediction: sampling should buy the fiddly problems and not the insight ones — voting improving
*execution reliability* rather than manufacturing *ideas*. If d11 p2 or d13 p2 falls to sampling
instead, that is the more surprising and more valuable result.

**Two instrument defects found and fixed** (both were scoring harness behaviour as model failure):
1. **`KeyError: ProblemCategory.GRAPH` crashed whole problems before the model was called**
   (`strategy-keyerror-d8.md`). `SOLUTION_STRATEGIES[category]` was unguarded while GRAPH,
   STATE_MACHINE and OPTIMIZATION have keywords but no strategies; substring scoring meant d8's
   "anti**node**" matched `node`. Live since 2025-12-06 → **the M1's "d8–12 leg: 2/10" is really 2 of
   8 attempted**, corrected in place. d8 is the only affected day in d1–15; once fixed, **both parts
   of d8 solved on the first draw.**
2. **The overfit gate rejected a correct, general solution** (`overfit-gate-false-positive.md`):
   d13 p1 produced the right full-input answer and was refused for containing an example literal —
   which sat in a *docstring*. The check ran on raw source and never asked *where*. Comments and
   docstrings are now stripped before the identical checks run; both real cheat fixtures still trip
   it. Exposure is model-specific: `qwen3.8:27b` writes its reasoning into comments, so the habit
   that helps it solve hard problems is what tripped a gate reading prose as code.

**Next:** `--trials 3` at samp1 on the five-problem band to separate *sometimes* from *never* (only
*sometimes* can show a pass@k effect), then the controlled samp1 vs samp3 vs samp5 A/B — the thesis
test the project has been building toward.

### THE d4–7 SET IS SOLVED OUT: `qwen3.8:27b` 8/8, ledger 14 (2026-08-16)

**`qwen3.8:27b` (17 GB, released 2026-08-14) scored a perfect 8/8 on 2024 d4–7**
(`dev/progress/m2max-qwen38-27b-d4-7.md`; 2h 40m, 24 attempts, 287k tokens, ollama 0.32.14). It
cracked **d6 p2 — the last problem nothing had ever solved** → ledger **14 correct / 0 wrong**.
**The comparison set no longer has a frontier in it and is retired as a capability instrument.**

**The generation ladder, complete — every rung smaller than the last:**

| model | size | class | solved | per-attempt | wall |
|---|---|---|---|---|---|
| `qwen2.5-coder:32b` dense, 2024 | 19 GB | specialist | 4/8 | 22% | 7,918 s |
| `qwen3-coder:30b` MoE, newer | 18 GB | specialist | 6/8 | 45% | **2,346 s** |
| `qwen3.8:27b` dense, 2026 | **17 GB** | **generalist** | **8/8** | **83%** | 9,602 s |

Size runs *backwards* to capability; the winner is smallest and is not a coder, so the effect is
general model quality rather than code specialization. Cost caveat: Qwen3.8 is the slowest — the MoE
is still the best capability-per-second.

**Strongest pass@k evidence yet (Q2, partially answered).** Attempt ordering gives **pass@1 = 6/8,
pass@3 = 8/8**, and the two problems sampling bought were **d5 p2 and d6 p2 — the two hardest on the
set**; every easy problem solved 3/3. The MoE showed the same shape (d4 p2 1/3, d5 p2 1/4). Two
models, two architectures, the predicted pattern. Still not the controlled A/B (one trial, pass@1
inferred from first draws).

**Two prior claims corrected** (originals left in place with the correction, per house style):
- *"d5 p2 / d6 p2 are efficiency-bound"* — two different walls, conflated. d5 p2 fell to a **better
  algorithm** (topological sort); d6 p2 fell to a **plain brute force running inside the timeout**
  on faster hardware. Right about one, wrong about the other.
- *"Day 5's input is a model-independent parsing trap"* — overstated; it is **generation-dependent**.
  Both 2024-era models tripped on it, Qwen3.8 parsed both parts cleanly. The "orchestration lever"
  framing is correspondingly weaker.

**Also observed:** with `enable_thinking=false`, Qwen3.8 **relocates its reasoning into code
comments** — the d6 p2 solution contains a dead `simulate_guard` (ending in `pass`) where the model
debugged itself in comments, then a corrected `simulate_guard_correct` below. A free self-correction
pass inside one generation, which `_extract_code` handles fine. Worth an A/B.

**Next:** the frontier has to move — scan `2024:8-20` (or 2025) to find a band where the strongest
model is *uncertain*, which is simultaneously the next capability question and the prerequisite for
the real pass@k A/B (`--trials 5`, samp1 vs samp3 vs samp5).

### `qwen3-coder:30b` 6/8, d5 p2 cracked, ledger 13 (2026-08-16) — superseded above

**`qwen3-coder:30b` (18 GB MoE) samp3 on 2024 d4–7 → 6/8 (75%)** — the project's best, beating the
M1's 5/8 and the dense 32B's 4/8 *on the same machine, runtime and config, the same day*
(`dev/progress/m2max-qwen3coder30b-d4-7.md`; 39 min, 29 attempts, 261k tokens). It cracked **d5 p2,
which no model or config had ever solved** → **first new ledger entry since the M1: `2024 d5 p2 =
5502`, `verify_solutions` now 13 correct / 0 wrong**, via a genuine Kahn's-algorithm topological
sort (overfit gate clean). It also took d4 p2 and d7 p2, both of which the dense 32B missed.

Four findings, all recorded in the doc:
1. **Generation beats size** — the smaller, newer, 3.4× cheaper MoE beat the bigger older dense
   model by two problems under a controlled comparison. "Model capability" means *generation*.
2. **The "efficiency-bound ceiling" is retired.** d5 p2 fell to a *better algorithm*, not a faster
   machine — earlier models never proposed the topological sort. d6 p2 is the only one left, and it
   failed here via 6/6 immediate `TypeError`s, not timeouts.
3. **Failure style differs and matters:** dense 32B = 27 wrong / 5 error (confidently wrong); MoE =
   4 wrong / 11 error (crashes). For a proposer–verifier loop crashes are the cheaper failure —
   detectable, with an actionable traceback for repair.
4. **A cross-model parsing trap:** day 5's two-section input broke *both* models (32B on `'93|48'`
   7/7 on d5 p2; MoE on `'75,47,61,53,29'` 3/4 on d5 p1 — the one problem it missed that everything
   else solves, despite solving d5 p2 minutes later). Model-independent and attackable by
   prompt/harness — **a real orchestration lever, the first one this hardware push has surfaced.**

**Unplanned Q2 evidence:** the MoE solved d4 p2 on 1/3 draws and d5 p2 on 1/4, while easy problems
went 3/3 — the exact shape the pass@k thesis predicts. samp1 would likely have scored 4/8, not 6/8.
Suggestive only (one trial, inferred counterfactual); the controlled samp1-vs-samp3 A/B at
`--trials 5` is still owed, but the frontier band now exists.

### Ollama upgraded to 0.32.14; runtime verified clean (2026-08-16)

Upgraded from 0.32.11 (which refuses to pull `qwen3.8:27b`) and **verified behaviour-neutral: 6/6
on a 3-trial control** with `qwen2.5-coder:32b` on d1 (`dev/progress/ollama-0.32.14-runtime-check.md`).
`qwen3.8:27b` (17 GB) is now resident. **All existing results ran on 0.32.11 and are unaffected.**

Two things came out of it, both recorded:
- **`--trials 1` is not evidence — including for smoke tests.** The first post-upgrade check was a
  one-shot smoke and returned **0/2** on problems that *7B models* solve, immediately after a
  plausible cause. It looked like a clear runtime regression; `--trials 3` on the identical config
  returned **6/6**. The project's founding finding (4 of 6 problems flip across byte-identical
  configs) applied to experiments but had been quietly exempted for smoke tests, and the exempted
  instrument manufactured a false regression. **`AGENTS.md` now requires `--trials 3` for pre-run
  checks.**
- **Token accounting is stale across repair attempts** (new bug, unfixed): three attempts reported
  identical `(4283, 876)` tokens while returning different answers (`0`, `0`, `87471881`), so
  `last_token_usage` is reused rather than refreshed per generation. It matters because arm 2 of the
  central thesis is an *economic* claim measured in tokens — repair-heavy pass@k costs are currently
  understated. Wall-clock is unaffected.

**Next:** `qwen3.8:27b` smoke (`--trials 3`, and specifically whether it honours
`enable_thinking=false` — it is a reasoning-capable generalist, and `deepseek-r1:14b` was dropped
for ignoring that flag), then its full d4–7 run as the next rung of the generation ladder. Then the
Q2 pass@k A/B on the band `qwen3-coder:30b` exposed.

### The 32B result that this superseded (2026-08-16)

**`qwen2.5-coder:32b` samp3 on 2024 d4–7 → 4/8 (50%), below the M1's 5/8**
(`dev/progress/m2max-qwen25coder32b-d4-7.md`; 2h 12m, 41 attempts, 317k tokens, ledger untouched at
12/12). It solved every Part 1 and no Part 2, cracking neither d5 p2 nor d6 p2 — so the handoff's Q1
is answered **no** for this model. Its solved set is the M1 leaders' set minus **d4 p2**, where it
produced 9 wrong answers with no convergence on a problem the 6.6 GB `qwen3.5:9b` solves.
Attempt-level split: **9 solved / 27 wrong / 5 error** — generation and extraction were healthy, the
code was simply wrong. Two record corrections came out of it: (a) "d5 p2 / d6 p2 are
efficiency-bound" holds only for the 16 GB models — this one never parsed d5 p2's input at all
(`invalid literal for int(): '93|48'`, 7/7 attempts), so its binding failure there is parsing, not
speed; (b) **size within a generation is not the capability lever** — the 1/8 → 5/8 lift came from
newer models, and scaling the 2024 generation up does not reproduce it.

**Next:** `qwen3-coder:30b` (resident, untested) completes the planned Q1. The sharper experiment is
**generation vs size** — `qwen3.8:27b` (released 2026-08-14, 18 GB, *smaller* than the 32B but two
generations newer) — **blocked on an Ollama upgrade**: 0.32.11 refuses the pull. Upgrading changes a
recorded machine variable, so it is deferred until the current-runtime runs finish; maintainer's
call. **Q2 (pass@k) needs a wider frontier scan first:** on d4–7 the 32B is bimodal (4 solved every
draw, 4 never), so there is no "sometimes" band for voting to act on. A follow-up worth doing:
generated code that catches its own exception and prints `An error occurred: …` then `0` is scored
**wrong** rather than **error**, understating crashes at the attempt level.

### Machine: work has moved to the M2 Max / 32 GB (2026-08-15)
Bring-up is done and the M1 is retired as a run host (no further experiments planned there). State
on the new machine: **oracle 12 correct / 0 wrong**, **tests 186 passed** (the 24 previously-skipped
tests are data-dependent and now run), `years/` 2024 d1–15 + 2025 copied from the M1, and all five
tier-32 models resident — including `qwen3-coder:30b`, whose Ollama tag the handoff doc was unsure
of and which resolves fine. Started from a **cold learning DB** (M1 copy preserved as
`learning/solver.m1-warm-20260815.db`). Three environment defects were fixed to get here, two of
which were latent on the M1 too — see `dev/benchmarks/m2max-handoff.md` §3 and the PR. **Next: Q1**
(`qwen2.5-coder:32b` samp3 on 2024 d4–7 — does it beat the M1's 5/8 and crack d5 p2 / d6 p2?).

A pre-run holistic audit (2026-08-15) tightened honesty and currency before the first M2 Max data
point: **removed the fabricated `init_db` seed rows** (an invented 0.5 success rate for a model
never run — fake data in the measurement store; cold start is `_get_top_models`' fallback, and a
fresh DB is now genuinely empty), corrected `README.md`'s claim that cached problems "run fully
offline" (false on a fresh clone; `years/` is gitignored) and its bare-`pip` setup steps, marked
the stronger-model lever **UNBLOCKED** in `PLAN.md`/`README.md`, filled the real `m2max-32` specs
into `dev/benchmarks/cross-machine-results.md` (M2 Max, 12-core, macOS 26.6.1, ollama 0.32.11),
added an honest-status note to `learning/README.md` (strategy-learning tables have never been
populated by a real run), and made **docs currency a standing rule** with a doc map in `AGENTS.md`.
The stale curated fallback `OllamaProvider.AVAILABLE_MODELS` (early-2025 7B pool) was then rebuilt
from the measured record — gemma4:12b, qwen3.5:9b, qwen2.5-coder:7b, then the unmeasured 32 GB tier
last until Q1 ranks it — and the `SOLVER_MODELS` pin was emptied in `.env.example` so the curated
default actually applies (a pinned 7B had been silently overriding it on every machine set up from
the example).

The **32B smoke test passed** (2026-08-16): `qwen2.5-coder:32b` samp1 on 2024 d1 → **2/2 verified**
(p1 170.6s, p2 191.3s, 362s wall). The M1's hardware blocker is gone — the 32B loads and generates
without swapping, extraction handles its output, and both answers matched the oracle. At ~180s per
problem-part, Q1 (8 parts × 3 samples + repair) projects to **2–4 h**. Two defects the smoke test
exposed, both fixed before Q1: **`autopep8==2.0.4` was broken on Python 3.14** (imports `lib2to3`,
removed from the stdlib in 3.13 — every `fix_code()` raised and the formatter silently degraded to
unformatted code, an M1↔M2 difference beyond model and hardware; bumped to >=2.3.2), and **the test
suite was writing into the live measurement store** (`solve.py` resolves its workspace to the repo
root, so the entrypoint test's writes landed in `learning/solver.db` — the M1's DB carried a
fabricated `dummy-model` at 79/79, a perfect record for a model that never ran, in the very table
`_get_top_models` ranks on; harmless to live runs via the installed-models filter, but contamination
of a research artifact). An autouse conftest guard now redirects any `LearningDatabase` aimed at the
real directory to a temp dir, and the dummy rows are scrubbed.

### Where the project was (M1 era, before 2026-08-15)
- **PR #1 (merged):** added a correctness oracle (`shared/verification.py`, `shared/ground_truth.py`,
  `shared/overfit_detection.py`), the experiment harness (`shared/experiment/`, `experiment.py`),
  and independent verification. Fixed the harness bugs that had made every prior measurement
  untrustworthy — most importantly, generation now goes through Ollama's HTTP API instead of the
  interactive `ollama run` CLI (whose terminal redraws were corrupting generated code), and prompts
  are no longer silently truncated to ~2048 tokens.
- **Milestone A (PR #2, merged):** repeat-trials in the harness (`--trials N`), reporting a pipeline
  as a distribution rather than a point estimate.
- **Milestone B (PR #3, merged) — the instrument is now sound:** closed the last oracle-bypass (the
  collaborative path's stub-validator gate now routes through `_verify_candidate` like every other
  path); made the config honest (six inert fields removed from the fingerprint, three wired to real
  behaviour — `max_primary_models`, `enable_fallback_models`, `execution_timeout`); unified the two
  learning databases onto `learning/solver.db`; and fixed `success_rate` to record from the
  *verified* outcome instead of at generation time. Model performance is now defined by one helper,
  `_record_model_performance`, against the oracle verdict.
- **Milestone C1 (PR #4, merged) — deletion + isolation:** removed ~1,400 lines of dead/misplaced
  code (solver selector/saver clusters + module entrypoint, `providers.py`, `hardware.py`,
  `learning/strategies.py`, `testing.py`, `LMStudioProvider`, the simulated submit stub); relocated
  `PerformanceMetrics` to `execution.py`; extracted `StrategyRecommender` from the misnamed
  `SubmissionManager`; isolated the real, unwired AoC submitter into a top-level `submission/`
  package.
- **Milestone C2 (PR #5, merged) — utils de-grab-bag:** retired the 898-line `shared/utils.py` into
  `paths.py` (leaf) + `aoc.py` (AoC I/O) + `ledger.py` (oracle-gated record/save) +
  `logging_setup.py`, breaking the `utils → verification → ground_truth → utils` import cycle.
- **Milestone D1+D2 (PR #6, merged) — generation robustness + token accounting:** rewrote
  `_extract_code` around `ast.parse` (fence-agnostic, prefers a `solve()`-defining region, handles
  reasoning `thinking` text); threaded real Ollama token counts into `AttemptRecord`. The A/B
  corrected the project's central claim (see below).
- **PR #7 (merged) — failure diagnostics:** persist `verdict.feedback` into `AttemptRecord.error`
  so the wrong-vs-error split is categorisable from any run without `--include-replay`.
- **Milestone E — self-consistency (this PR):** `samples_per_model` draws N candidates per model;
  at temperature>0 they diverge, giving several shots at the oracle. First orchestration win with
  evidence (see below). Folded in a prompt-hardening tweak (effect unmeasured). C3 (decompose
  `solve_problem`) remains a follow-up.

### Verified reality, M1 era (not claims — measured)
- Recorded solutions: **12 verified correct** (2024 d1 p1/p2, d2 p1, d3 p1, d4 p1, d4 p2, d5 p1,
  d6 p1, d7 p1, d7 p2, d10 p1, d11 p1). See `solutions/README.md`. The earlier "6/10" figure was
  never true; three recorded solutions were wrong and are quarantined in `solutions/rejected/`.
- **gemma4:12b and qwen3.5:9b are co-leaders at 5/8 — RESOLVED as a tie**
  (`dev/progress/gemma4-samp3-confirmation.md`, `model-bakeoff-gemma4-vs-9b.md`). The deciding test
  (gemma4 samp3 vs the 9b's 5/8) came back **5/8**: gemma4 matched but did not beat the 9b, and did
  not crack d5 p2 / d6 p2. gemma4's edge is *per-draw efficiency* (it hit 5/8 at samples=1), not a
  higher ceiling. Two sub-findings: (a) a single-sample Part-2 solve can be luck — gemma4 samp1 got
  d7 p2, samp3 lost it but gained d6 p1, same 5/8; (b) the two leaders *appeared* to miss *different*
  Part 2s (gemma4→d4 p2, 9b→d7 p2), suggesting a 6/8 union — **but the ensemble test refuted it**
  (`ensemble-samp3-d4-7.md`): `gemma4:12b|qwen3.5:9b` samp3 got **5/8, not 6/8**, at ~2.2× wall,
  because neither model reproduced d7 p2 (that "crack" was a lucky draw, not a robust competency).
  (`deepseek-r1:14b` was tested and dropped — reasoning-native, ignores `think=false`, incompatible
  with our pipeline; no Q6 qwen3.5 tag exists.)
- **qwen3.5:9b (thinking off) — previous baseline, confirmed decisively**
  (`dev/progress/9b-confirmation-d4-7.md`): on 2024 d4–7 at samples=3 it solved **5/8 vs the 7B's
  1/8**, and cracked **d7 p2 — a genuine Part 2** the 7B never reached. It fits at 5.8 GB / 100% GPU,
  so the capability ceiling was pushed **without new hardware.** Two long-standing questions answered:
  the 7B *is* too weak past the easy problems, and we *can* do better on 16 GB. Remaining ceiling:
  d4–6 Part 2s stay `no_candidate` even for the 9b. Cost: ~4.5× slower. Reasoning models over-reason
  without the `enable_thinking=false` toggle (PR #18).
- **First multi-run baseline** (`dev/progress/baseline-2024-d1-3.md`): qwen2.5-coder:7b, 2024 d1–3,
  5 trials — **12/30 solved (40%); 4 of 6 problems solvable, 0 of 6 reliable.** Four of six flip
  across identical runs; single-run numbers are noise.
- **CORRECTED (Milestone D1 A/B, `dev/progress/milestone-d-extraction.md`):** the baseline's
  "every failure is `no_candidate`, models are correct when they produce anything" was a
  **problem-level rollup artifact**. With robust extraction surfacing candidates and token/outcome
  accounting made honest, the same 2024 d1–3 config produced **51 attempts: 13 solved / 21 wrong /
  16 error / 1 no_candidate**. Models produce candidates freely; the real bottleneck is **code
  correctness** — 41% wrong, 31% runtime errors — not extraction. Problem-level solved barely moved
  (12→13/30) because extraction converts no-candidate into mostly wrong/error, occasionally solved.
- **Self-consistency WIN (Milestone E A/B, `dev/progress/milestone-e-self-consistency.md`):** clean
  isolation, samp1 vs samp3 (only `samples_per_model` differs), 2024 d1–3, 3 trials. **39% → 61%
  solve rate; 0 → 3 of 6 problems reliable (solved every trial).** The three flipping problems all
  went 2/3 → 3/3. Cost: 2.4× wall clock, ~2× tokens. Zero regression.
- **CAPABILITY CEILING measured (scale eval `scale-2024-d4-7.md` + benchmark `benchmark-2024-d1-12.md`):**
  the samp3 config on the never-scored days solved **1 of 8 (d4–7)** and **2 of 10 (d8–12)** — d6 p1,
  d10 p1, d11 p1 added to the ledger (`verify_solutions` 7/7). Across d1–12: almost every win is a
  Part 1 (only d1 p2 among Part 2s); failures are wrong reasoning or un-runnable code, not variance.
  This **answers the project's oldest question with evidence: qwen2.5-coder:7b is genuinely too weak
  past the easy problems.** Self-consistency fixes *variance* on reachable problems; it cannot add
  capability. Zero wrong/overfit recorded across all of d1–12 — the oracle held. Broader coverage
  needs a stronger model (hardware-blocked here), not more orchestration.

### Next, as planned in the M1 era (per PLAN.md then)

Milestones A–E are done and the codebase is consolidated (C1–C3). The platform is complete; on
**M1 16 GB** the leading models are `gemma4:12b` and `qwen3.5:9b` (both 5/8 on the hard d4–7 vs the
7B's 1/8; 12 verified solutions). All 2024/2025 are solved, so there is no live submission target.
The cheap M1 solve-rate levers are now spent: extraction robust, self-consistency handles variance,
thinking-off fixed the reasoning model, a 5× timeout recovered nothing (`9b-timeout-investigation.md`),
and the **diverse-ensemble lever was tested and did not pay off** — `gemma4:12b|qwen3.5:9b` samp3 got
**5/8, not the predicted 6/8**, at ~2.2× wall (`ensemble-samp3-d4-7.md`); the apparent complementary
Part 2 (9b's d7 p2) was a lucky draw that didn't reproduce, so there was no robust competency to pool.
d5 p2 / d6 p2 remain a genuine capability/efficiency limit on 16 GB. **All M1 16 GB results are
consolidated in `dev/benchmarks/cross-machine-results.md`.** Where that leaves the priorities:

1. **A stronger model — now UNBLOCKED: maintainer has an M2 Max / 32 GB.** That fits the tier that
   swamps 16 GB (`qwen2.5-coder:32b`, `Qwen3-Coder-30B-A3B`). Run those at samples=3 on d4–7 and add
   the rows to `dev/benchmarks/cross-machine-results.md` under a new `m2max-32` machine id. Two
   decisive questions, not one: (a) does a bigger model crack **d5 p2 / d6 p2**, which no 16 GB model
   has? and (b) the project's **central open thesis** (see `RESULTS.md`, "The thesis, and what happened to each arm"):
   does sampling + voting still add correctness at a *strong* model's own frontier — i.e. **pass@k >
   pass@1** on problems it solves only sometimes? That means running the strong model at samples=1 vs
   samples=N on problems at *its* edge, not just counting total solves. (A remote/cloud `OLLAMA_HOST`
   is the alternative.)
2. **M1 orchestration levers — exhausted for now.** gemma4-vs-9b leader = **5/8 tie**; the
   diverse-ensemble follow-up = **5/8, no gain** (`ensemble-samp3-d4-7.md`). The remaining honest
   M1 idea is *more samples on a specific marginal problem* (raise pass@k on d7 p2, which both models
   solve only occasionally) — low-confidence, but the one untried cheap lever. Otherwise the frontier
   moves to bigger models (priority 1).
3. **Algorithm-efficiency prompting — low-confidence, cheap to try** on M1 for the timeout-bound Part 2s.
4. **Submission phase (F) — deferred.** No unsolved target; revisit for AoC 2026 or a fresh account.

Reasonable stopping point: the platform has demonstrated its result on this hardware — a measured
model win, 12 oracle-verified solutions, everything reproducible.
Cleanup status: dead `config/*.yaml` and the builtin-shadowing error classes were removed (PR #26).
The four same-named "duplicate" types (`ProblemCategory`, `ExamplePurpose`, `TestCase`,
`PerformanceMetrics`) were investigated and found **genuinely distinct** — different members/fields
and value types across layers, and `execution.PerformanceMetrics` is deliberately separate from
`performance.PerformanceMetrics` (collapsing would reintroduce a bug C1 fixed). Not a mechanical
dedup; left as-is (a cosmetic rename to drop the name collision is the only safe option, low value).

