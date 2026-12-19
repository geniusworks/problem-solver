# Problem Solver — Roadmap

What is open now, then the path beyond AoC. The sections after those are the record of how the
roadmap got here.

## Open (as of 2026-12-19)

Each thesis arm has a verdict (`RESULTS.md`): sampling measured and replicated under the original
harness, not re-established under the corrected one (on 2025 d9 p2, its one mid-rate problem, a
powered test was inconclusive and its registered replication gave p = 0.31,
`m5pro-d9p2-replication.md`); economics splits by whether time or tokens
is the binding cost; portfolios: the one complementary pair was one-way, so the ensemble was not
run. Nothing on AoC is open. What follows is "Beyond AoC", step 1 first; nothing starts without
the maintainer's go.

Done 2026-12-19:
- **Worked-example pairing fixed** (`example-tests-mispaired.md`). Two gaps behind 30 of the 31
  times a correct 2026 program failed its example: results stated in the sentence introducing
  their example went to the block above (Day 3 and Day 9 Part 1), and under
  `problem_context=legacy` the solver ignored `example_tests=page` and used the parser's pairs
  (Day 3 Part 2, the context test's cold arm, whose with-repair 4/33 would otherwise have been
  6/33). On the 2026 pages all 18 accepted programs with a paired example now reproduce it; the
  2024–2025 pairs are unchanged. An instrument change for any later run
  (`dev/benchmarks/cross-machine-results.md`); no GPU time.

Done 2026-12-17:
- **No more AoC experiments to refine the thesis** (maintainer's decision). On these puzzles and
  this model the arms have their verdicts; the portfolio test on the AoC 2026 puzzles is dropped.
  What follows is "Beyond AoC".
- **Day 7 Part 2's X, checked offline:** no instruction gives its position, but solving all the
  instructions as one system places it exactly; the programs resolved names forwards only. Not
  posted, so whether it is the accepted answer is unknown (`aoc2026-results.md`).

Done 2026-12-12:
- **AoC 2026, run and scored** (`aoc2026-results.md`; registration `aoc2026-registration.md`).
  Twelve unattended nights, 2026-12-01 to 12-12, no halt or intervention; 19 of 23 parts
  accepted, each on its first post; Part 1 26/36 trials, 28/36 first drafts, against 23/30 first
  drafts on the 2024–2025 scans. 102 trials, 14.3 GPU-hours.
- **Does the Part 1 context inform, or cue recall? It informs** (`part2-context-heldout-plan.md`).
  On the 2026 Part 2s, first drafts 6/33 cold and 20/33 with the context, +42 points (95%
  Newcombe interval +18 to +60), ahead on 7 of 11 problems and behind on none: the registered
  reading is *confirms*. The headline stands.
- **Worked examples on unseen problems:** of the scored attempts, they accepted none of 19 wrong
  answers and rejected 31 of 86 right ones, 30 of them because the harness paired an example with
  the wrong result (fixed 2026-12-19); 26 were on two Part 1s whose answers the submission step's
  pooling still got accepted.
- **Answers that failed the worked examples are still posted** when nothing better exists
  (maintainer's decision). On the 2026 run that spent wrong posts on `0`, `0,0` and `1`, within
  the cap of 3 per part, and got Day 3 Part 1 accepted, where every correct draft failed the
  example. On that day the example was mispaired, so the decision rests on one case of a harness
  defect, not on examples that reject right answers.
- **File confinement for generated code restored** (#110, reverted by #115 for the freeze).
  `execution.confine_files` extends the no-network sandbox profile: no reading under the home
  directory, the repository or the temp directory beyond the run's own files, and no writes
  outside its directory. Off by default, and the profile is byte-identical while off; turning it
  on is an instrument change (a row in `dev/benchmarks/cross-machine-results.md` and the
  `--trials 3` pre-run check).

Done 2026-11-12:
- **Speed-directed repair on 2025 d9 p2: inconclusive** (`m5pro-d9p2-speed-repair.md`).
  `targeted_feedback` off 8/35, on 12/35, one draft; one-sided Fisher p = 0.21, 11 points apart.
  The gap is in first drafts, which the flag does not touch; none of 43 repairs after a timeout or
  memory-cap stop solved. The flag stays off for AoC 2026. A harness race found later the same
  day (timeouts recorded as crashes) cost 3 "on" repairs their guidance, so blocks on-b5 and
  on-b6 were rerun under the registered harness-failure rule: 2/5 each, as before, and the reading
  stands. 8.8 GPU-hours as counted, 1.3 more in the superseded blocks.
- `--include-replay` now saves each attempt's prompt and raw response beside its code; until
  2026-11-12 it saved only the code.

Done 2026-11-11:
- **The registered replication on 2025 d9 p2: not re-established** (`m5pro-d9p2-replication.md`).
  k1 13/35, k3 16/35, every trial posed Part 2 with the verified Part 1 program; one-sided Fisher
  p = 0.31, 8.6 points apart against the registered 10. The draws were independent (20% per draft
  predicts 49% at k3; 46% measured); the prediction assumed 27%. 16.3 GPU-hours.

Done 2026-11-09:
- **The powered arm-1 test on 2025 d9 p2: inconclusive** (`m5pro-d9p2-power-aoc.md`). k1 5/15,
  k3 13/20 over trials that reached Part 2, one-sided Fisher p = 0.065 against the registered
  0.05; the draws behaved as independent (27% per draft predicts 61% at k3; 65% measured).
  11.9 GPU-hours.
- Every verified attempt records the worked examples' verdict beside the oracle's
  (`examples_passed`/`examples_total`; "Beyond AoC", step 1). The power test is its first data.

## Beyond AoC — the larger objective

The project's aim is general problem-solving through orchestration (`README.md`, "What it is"); AoC
is the testbed. Every result so far rests on an exact checker, the accepted answer, which most real
domains lack. Generalising is therefore sequenced as measurements, each gating the next, not as a
framework built ahead of evidence: of the components a general system might make pluggable, some
have measured value here and some do not (mixing models lost to choosing one; repair produced 17
of the reference model's 326 solves).

1. **How much does the method depend on an exact checker?** Record, per attempt, the verdict of the
   worked examples alongside the oracle's. **Wired 2026-11-09:** every verified attempt records
   `examples_passed`/`examples_total` (0 of 0 when the problem has no usable example; `None` in
   runs before then, which cannot be re-scored because candidate code is not stored). **First
   data 2026-11-09** (`m5pro-d9p2-power-aoc.md`, 2025 d9, one example per part): on Part 1 the
   example agreed with the oracle on all 90 attempts; on Part 2 it passed 59 of the 104 the oracle
   rejected (37 then timed out, 22 answered wrong) and rejected 1 of 22 correct ones. **Second
   data 2026-11-11** (`m5pro-d9p2-replication.md`, Part 2 only): the example passed 137 of the
   249 attempts the oracle rejected (94 then timed out, 43 answered wrong) and rejected none of 34
   correct ones. **Selection with the example as the only check**, on that run's 35 three-draft
   trials: taking the first draft that passes the example and answers solves 12, takes a wrong
   draft in 15 and finds nothing in 8; the oracle, choosing among the same drafts, solves 14. On
   this problem one worked example lets through more wrong drafts than right ones. **On unseen
   problems 2026-12-12** (`aoc2026-results.md`, every scored AoC 2026 attempt): the examples
   accepted none of 19 wrong answers and rejected 31 of 86 right ones, 30 of the 31 through a
   pairing defect in the harness (fixed 2026-12-19), not the examples themselves. What remains: the same
   with more than one example where the page has them. This stands in for the partial checkers
   of other domains (unit tests, static analysis). Small, no new GPU work beyond that set.
2. **Where is AoC hard-wired?** Audit the seams (verification is keyed on year/day/part,
   `shared/verification.py`; fetch, parsing and prompts are AoC-shaped) and define a minimal
   problem-and-checker interface, shaped by what step 1 shows a checker must provide.
3. **Does it transfer?** Choose a second domain with a cheap checker and published problems dated
   after the models' cutoff, and repeat the arm-1 sampling test there under the same rules
   (registered prediction, `--trials` ≥ 3).

Offering that interface to other agents, over the A2A (Agent2Agent) protocol, waits on step 2
and on an agent that needs it. It would be an Agent Card with one skill, solving a problem with
its checker, that returns the answer with the checker's verdict. It is a wrapper, not a
measurement: it changes no solve rate. And because it runs model-written code for problems sent
from outside, it needs file confinement on (`execution.confine_files`) and callers authenticated.

## Tested: speed-directed repair under the corrected harness

On the hardest cells the commonest failure is now a timeout on the full input, often after the
worked example passed (27 of 51 failed attempts on 2024 d24 p2 and 2025 d10 p2). The solver
already carries repair guidance for exactly that case (`_efficiency_guidance` in
`shared/solver.py`, behind `targeted_feedback`), but it was only measured under the original
harness with mispaired example tests (`targeted-feedback-negative.md`), so it is untested where it
would matter. **If** the recorded example verdicts confirm the passed-example-then-timeout pattern on
those cells, A/B `targeted_feedback` on them under the corrected harness. Registered design first.
The pattern is now recorded on a third hard cell: on 2025 d9 p2, 37 of 48 timeouts had passed the
worked example (`m5pro-d9p2-power-aoc.md`), and 94 of 138 in its replication
(`m5pro-d9p2-replication.md`); the two cells named above have no verdicts yet. Re-executed at
600 s under an 8 GB memory cap, none of that replication's 45 timed-out drafts finished
correctly: 26 hit the cap (most within 10 s), 17 were still running, 2 answered wrong. On 2025 d9
p2, then, a longer limit would not have helped within 600 s; efficiency guidance is what would
have to fix them. **The trigger is met on 2025 d9 p2** (2026-11-11), and the A/B is registered
(`m5pro-d9p2-speed-repair.md`). **Run 2026-11-12: inconclusive** (8/35 off, 12/35 on, p = 0.21;
the gap is in first drafts, which the flag does not touch). Most slow drafts now stop at the 8 GB
memory cap before the 60 s limit, and the guidance is keyed to the timeout, so it reached 7 repair
prompts; none solved, and no repair after a time or memory stop solved in either arm (0 of 43).
Not pursued before AoC 2026. Making the guidance fire on a memory-cap stop is a code change that
would need its own registered test.

## Conditional: a second reference model

The orchestration findings rest almost entirely on `qwen3.8:27b`. **If** the powered arm-1 test
on 2025 d9 p2 showed a lift, repeat its design on one more model of a different family before the
result is generalised, sized the same way. **Not triggered:** the powered test was inconclusive
(p = 0.065, `m5pro-d9p2-power-aoc.md`) and its registered replication did not re-establish the
lift (p = 0.31, `m5pro-d9p2-replication.md`). It stays parked; reviving it is GPU time the
maintainer decides on.

## Engineering that lowers the cost of the next experiment

Each keeps prompts and fingerprints identical on a fixed regression set, or is recorded as an
instrument change. Items 2 and 3 are brought forward to before the AoC 2026 freeze (2026-11-12,
maintainer's decision), so the submitter is wired into the split code and AoC 2026 runs on code
the checks below have vouched for; the split must be done by about 2026-11-20, and a step whose
replay differs unexplained is reverted and waits. The rest wait until after the event.

1. **Remove the dead strategy-learning path from the solve loop.** The strategies a prompt uses
   come from keyword matching on the puzzle text and stay. The learned "effectiveness" scores do
   not: nothing writes them, so they are always the 0.5 default, and the model provider ignores them. `learning/optimizer.py`'s
   strategy weights and the `strategy_effectiveness` argument go; checked by comparing generated
   prompts before and after.
2. **Test the whole orchestration with fake models and checkers.** *Done 2026-11-12:*
   `tests/integration/test_solver_outcome_paths.py` drives `solve_problem` through success, wrong
   answer, repair rounds, timeout and memory cap with and without guidance, crash, no code,
   harness error, silent run, unverified, several drafts, consensus and fallback, with no Ollama,
   puzzle files, learning database or oracle. Alongside it, `tests/unit/test_fingerprint_freeze.py`
   checks every recorded configuration since October 2026 still hashes to its recorded
   fingerprint, and `dev/replay_solver.py` replays recorded runs through the real solver with
   the recorded programs standing in for the model, so a change can be checked against
   real trials without a GPU.
3. **Split `shared/solver.py` (1,433 lines) by responsibility.** *Done 2026-11-12:* generation,
   candidate verification, repair and fallback, consensus and execution feedback live in
   `shared/solving/`, and `solver.py` (536 lines) coordinates the stages. Behaviour unchanged:
   item 2's suite and the fingerprint test pass, and a replay of the speed-repair and
   replication runs (140 trials) gives every trial the same outcome, attempts, problem and
   repair feedback as the replay of the code before the split.
4. **One capped runner in `shared/sandbox.py`.** `communicate_capped` (asyncio: the solve loop and
   `dev/rerun_timeouts.py`) and `run_capped` (subprocess: the oracle's own runner and the example
   runs) repeat the same watch loop. They have already drifted: only the asyncio one gives a
   timed-out process five seconds to exit and honours a free-memory floor. One loop, with the
   other a thin wrapper, keeps the time and memory caps identical on every path that runs
   generated code. Checked by the sandbox tests on both paths and the ledger's 69 verifying.
5. **A run anyone can do from a fresh clone.** Nothing runs end to end without an AoC session,
   cached puzzles and a local model. A small puzzle written for the project (AoC text and inputs
   cannot be redistributed), with its input, accepted answer and scripted model replies (as the
   `ScriptedModel` of `tests/integration/test_solver_outcome_paths.py`, but with the real executor
   and oracle, which that test also scripts), run through `experiment.py`, would show the harness,
   oracle, overfit gate and result file working with no credentials or GPU. Checked by CI running
   it. The overfit gate's integration tests (`tests/integration/test_overfit_gate.py`) move onto
   the same puzzle: they need an accepted answer and skip without one, so CI, which has no cached
   puzzles, covers 51% of `shared/overfit_detection.py` against 98% with them, and a change that
   broke the oracle's integrity gate could pass CI.
6. **An index from each published claim to its evidence.** `dev/recompute_results.py` already
   holds every figure README, RESULTS and the social card publish; each claim there gains the
   write-up, run names and fingerprints it rests on, and `--index` prints them as one table, so a
   reader can go from a headline to its protocol, data and the command that recomputes it.
   Checked by `--check`, which already fails when a figure drifts.
7. **At the next toolchain update,** drop the `isinstance(element, Tag)` guard in
   `shared/page_audit.py`'s `audit_page`: newer BeautifulSoup type hints make it always true, and
   mypy then reports the `continue` as unreachable. The pinned toolchain passes.

The problem-and-checker boundary is "Beyond AoC", step 2, shaped by the second domain rather than
built ahead of it. Not planned: a second LLM provider (nothing measured needs one yet), and
splitting `SolverConfig` into sections (it would change every fingerprint for no measured gain).

---

# The record

## Context

PR #1 turned the solver from an unmeasurable pipeline into one with a correctness oracle, an
experiment harness, and independent verification. Two full-codebase audits (structural + pipeline)
now show where it stands.

**The empirical reframe (updated after the Milestone D1 A/B).** The original reframe read this
project's early numbers as *"when the model produces a candidate it is ~9:1 correct; the dominant
failure is no candidate at all."* The D1 A/B (`dev/progress/milestone-d-extraction.md`) showed that
was a **problem-level rollup artifact**: a problem whose every candidate is wrong or errors returns
None from the solver and is recorded as `no_candidate`, erasing the wrong/error attempts underneath.
With robust extraction surfacing candidates and honest attempt-level accounting, the same 2024 d1–3
config produces **51 attempts: 13 solved / 21 wrong / 16 error / 1 no_candidate**. So the real
bottleneck is **code correctness — 41% wrong, 31% runtime errors — not extraction or "no candidate".**
Model capability and run-to-run variance are still in play, but the lever moved: from *getting a
candidate at all* to *getting a candidate that runs and is right*. Milestones D/E are re-pointed
accordingly (reduce runtime errors; then self-consistency/consensus for the wrong answers).

**What the audits found still wrong** (file:line):
- **Live correctness hole:** `shared/solver.py:491-503` still runs the stub `validate_solution`
  (`shared/llm/local.py:412-417`, `return True`) on the collaborative path and returns a candidate
  that bypasses `_verify_candidate` and the oracle. Gated off by default, but a landmine.
- **`success_rate` measures generation, not solving:** recorded `success=True` at
  `shared/solver.py:352` *before* verification. The model-ranking signal is hollow; the "running
  rate" migration made a meaningless quantity precise.
- **~1,400 lines unreachable:** `shared/llm/providers.py`, `shared/validator.py`, `shared/testing.py`,
  `shared/llm/hardware.py`, `learning/strategies.py` — kept alive only by tests that assert on them
  (`tests/integration/test_llm.py:10` instantiates an ABC and cannot pass).
- **Three subsystems that look done but do nothing:** strategy learning (constant `0.5`,
  `learning/optimizer.py:112`), collaborative improvement (no-op behind a `KeyError`,
  `shared/llm/collaborative.py:87,97-101`), submission (simulated stub `shared/submission.py:212` +
  real-but-orphaned `shared/validator.py:129`).
- **Two live databases:** `learning/solver.db` (25 rows) vs `./solver.db` (0 rows) —
  `StrategyOptimizer` writes to the wrong one (`learning/optimizer.py:55`).
- **9 inert `SolverConfig` fields** still enter `fingerprint()` (`provider`, `max_primary_models`,
  `samples_per_model`, `prompt_variant`, `enable_fallback_models`, `consensus_on`,
  `execution_timeout`, `submit_solutions`, `reference_model`) — reintroducing the hollow-A/B trap
  `tests/unit/test_model_resolution.py` was written to prevent. `consensus_on` is the dangerous one:
  its default `"answer"` advertises behaviour that doesn't exist (consensus still groups source text,
  `shared/solver.py:962-966`).
- **Docs describe the pre-oracle system:** `README.md`, `dev/docs/architecture.md`, both diagrams,
  `dev/progress/checkpoint.md` — zero mention of `experiment/`, `verification.py`, `ground_truth.py`,
  `overfit_detection.py`; `checkpoint.md:57,84` actively contradicts `solutions/README.md:35`.

**Decisions (2026-08-07):** platform-first (measurement before capability; submission code kept but
unwired); delete unreachable + no-op code now, re-add orchestration only with harness evidence;
trustworthy measurement is the first deliverable.

---

## Target structure (the design gut-check)

The repo has a solid new core wearing a large dead substrate. Target layout after consolidation:

```
shared/experiment/     Platform (config, results, runner) — the product. Best modules; keep.
shared/verification.py oracle + overfit gate; keep.
shared/ground_truth.py  keep.
shared/overfit_detection.py  keep.
shared/solver/         Decomposed pipeline (was one 1290-line method): fetch → parse → analyze
                       → generate → extract → execute → verify → repair → record. A package,
                       each stage independently testable. Dead classes (ModelRole, AttemptResult,
                       ModelSelector) and dead savers (_save_solution/_save_attempt) deleted.
shared/llm/            ONE provider: local Ollama HTTP (local.py) + prompts.py. Delete providers.py,
                       hardware.py, LMStudioProvider. One error hierarchy (shared/errors.py).
shared/aoc/            (new) fetch/cache/session — extracted from utils grab-bag.
shared/ledger.py       (new) record_solution/save_solution_file — correctness policy out of "utils".
learning/              ONE database, honest schema. Delete strategies.py + dead optimizer paths.
submission/            (kept, UNWIRED) the real AoC submitter from validator.py, isolated and
                       tested, clearly marked "not in the solve loop yet". Simulated stub deleted.
```

One canonical taxonomy for problem types (three exist today: `strategies.ProblemCategory`,
`problem_analysis.ProblemCategory`, `solver._get_problem_type` free strings). One `TestCase`, one
`PerformanceMetrics`, one `ExamplePurpose`.

---

## Milestone A — Trustworthy measurement (FIRST) — ✅ LANDED (PR #2)

Nothing is evaluable at n=1 against the observed variance. Smallest change, unblocks everything.

- Add `--trials N` to `experiment.py`; `run_experiment` runs each problem N times
  (`shared/experiment/runner.py:196`). Wire `AttemptRecord.sample_index` (`results.py:56`, already
  exists) and set a per-trial seed/index. *(2026-11-10: that put the trial number in every
  attempt, so the three drafts of a k3 trial were indistinguishable; the field is now
  `draft_index`, the draft within the solve.)*
- Aggregate in `ExperimentResult`: solve rate as *k/N per problem* and a stability count (how often
  each problem flips). Add a `solved_at_least_once` / `solved_every_time` split — the way to
  report a variable pipeline.
- Produce a real baseline: `qwen2.5-coder:7b`, 2024 days 1–3, **5 trials**, committed to
  `dev/experiments/` with a short written summary in `dev/progress/`.

**Verify:** `experiment.py --problems 2024:1-3 --trials 5` emits per-problem k/5 and a variance
column; the summary states solve rate with a range, not a point.

## Milestone B — Make the instrument sound (small, high-trust) — ✅ LANDED

A platform with hollow config fields and a live oracle bypass can't be trusted for the experiments
to come.

> **Done.** (1) The collaborative path's stub-validator gate now routes through `_verify_candidate`.
> (2) Six inert fields removed from the fingerprint; three (`max_primary_models`,
> `enable_fallback_models`, `execution_timeout`) wired to real behaviour; `consensus_on` gone until
> Milestone E. (3) One database only — `StrategyOptimizer` reads `learning/solver.db`; the dead root
> `./solver.db` is deleted. (4) `success_rate` records from the verified verdict via a single helper,
> `_record_model_performance`, not at generation time. All verify criteria met (tests, `pylint -E`,
> `verify_solutions` 4/4).

1. **Close the correctness hole:** delete the stub-validator gate at `shared/solver.py:491-499`;
   route the collaborative path's acceptance through `_verify_candidate` like every other path (or
   delete the collaborative branch entirely — see Milestone C).
2. **Config honesty:** for each of the 9 inert fields, either (a) wire it to real behaviour now if
   trivial (`max_primary_models`, `execution_timeout`, `enable_fallback_models`), or (b) remove it
   from the dataclass until its feature exists. Nothing may enter `fingerprint()` without affecting
   behaviour. Delete `consensus_on` until answer-based consensus is real (Milestone E).
3. **Unify the databases:** one path only (`learning/solver.db`); fix `learning/optimizer.py:55`;
   delete root `./solver.db`.
4. **Fix `success_rate`:** record model performance from the *verified* outcome, not at generation
   time (`shared/solver.py:352`). Until model-ranking is re-earned, `_get_top_models` may simply
   return installed models in order — honest beats precise-but-hollow.

**Verify:** a test asserts two configs that differ only in an unwired field raise or share a
fingerprint; `learning/solver.db` is the only DB written; a solved/failed pair produces the right
`successes/attempts`.

## Milestone C — Structural consolidation (the integrity work)

Per "delete now, re-add with evidence." A pre-flight reachability audit (three tracing passes over
the current code) corrected the roadmap in several places — the line numbers below predate the A/B
refactors, and some "dead" claims were wrong. **C is split into a shipped deletion/isolation PR and
two follow-up PRs** for the live-code restructuring, so the risky changes get their own review.

### C1 — Deletion + isolation — ✅ SHIPPED (PR: milestone-c-consolidation)

- **Deleted solver dead code:** `ModelRole`/`AttemptResult`/`ModelSelector`,
  `_save_solution`/`_save_attempt`/`_count_attempts`/`_get_attempts_dir`, module-level
  `solve_problem()` (+ its `shared/__init__.py` export), and the imports they left dead.
- **Deleted unreachable modules:** `shared/llm/providers.py` (remote/`ProviderFactory` scaffolding;
  `shared/llm/__init__.py` re-export updated — it was load-bearing), `shared/llm/hardware.py`,
  `learning/strategies.py`, `shared/testing.py`, and `LMStudioProvider` (a NotImplementedError stub).
  Their prop-up tests (`test_llm.py`, `test_provider_gating.py`) went with them.
- **Relocated `PerformanceMetrics`** (the 3-field one) into `execution.py`, its real owner, and fixed
  the wrong annotation on `ExecutionResult.performance`.
- **Extracted `StrategyRecommender`** from the misnamed `SubmissionManager` (its only live method);
  **deleted the simulated `submit_solution` stub**.
- **Isolated the real, unwired submitter** into a top-level `submission/` package
  (`manager.py` + `validator.py`), kept for Milestone F, clearly marked not-in-the-solve-loop.
  Preserves the "keep submission code, defer wiring" decision.

**Corrections found during the audit (recorded so the roadmap stays honest):**
`shared/llm/collaborative.py` is **not** dead — `solver.py` uses it (gated), so it stays. `test_llm.py`
does **not** instantiate an ABC ("cannot pass" was false); it just tested dead code. `SubmissionError`
lives in `shared/errors.py`, not `validator.py`. The "~1,400 lines unreachable" figure held for
deletion but excludes the preserved submitter and collaborative path.

### C2 — De-grab-bag `shared/utils.py` — ✅ SHIPPED (PR: milestone-c2-utils-split)

The 898-line, 7-responsibility grab-bag — which also sat at the bottom of a
`utils → verification → ground_truth → utils` import cycle — is retired, split into four
single-purpose modules: `shared/paths.py` (leaf path primitives), `shared/aoc.py` (AoC session/HTTP/
fetch/cache), `shared/ledger.py` (oracle-gated record/save), and `shared/logging_setup.py`. Moving
the leaf primitives (`get_problem_dir` et al.) out to `paths.py` removed the back-edge and dissolved
the cycle; the ledger now imports verification/ground_truth at the top cleanly. Four confirmed-dead
functions (`get_github_username`, `get_repository_state`, `download_input`, `read_input`) were
deleted along the way. Single `aoc.py` module rather than an `aoc/` package — the same
"don't add package ceremony this size doesn't need" call as C3. Suite green (165), pylint -E clean,
verify_solutions 4/4.

### C3 — Decompose `solve_problem` — ✅ DONE (PR: milestone-c3-decompose)

Broke the ~480-line method into named stage methods on `BaseSolver` — `_prepare_problem` (setup),
`_generate_candidates` (self-consistency generation), `_execute_and_repair` (oracle + verify +
repair + fallback) — each returning a small bundle (`_Prep`, `_Candidates`) the orchestrator unpacks.
`solve_problem` is now a ~160-line orchestrator: setup → generate → consensus/collaborative (still
inline) → execute/repair. **Extracted methods, not a `shared/solver/` package** — the file didn't
justify the package + context-object ceremony. Behaviour-preserving (bundle+unpack), verified by the
186-test net; pylint -E clean; verify_solutions 5/5. The inline consensus/collaborative block is the
one remaining chunk that could be extracted next.

### Deferred to a later cleanup (not blocking)

- ~~**Config sprawl:** delete `config/cache.yaml` and the now-dead `models.yaml`/`hardware.yaml`;
  prune dead `.env.example` vars.~~ ✅ Done (PR #26): `config/` holds only `resources.yaml`.
- ~~**Collapse remaining duplicate types** (taxonomy, `TestCase`, `ExamplePurpose`); remove the
  builtin-shadowing `TimeoutError`/`RuntimeError` in `shared/errors.py`.~~ ✅ Done (PR #26): the
  shadowing errors are gone; the remaining types turned out to be distinct and were kept
  (`dev/progress/checkpoint.md`).

**Verify (C1, met):** full suite green (165; −23 were the deleted dead-module tests); `pylint -E`
clean; `dev/verify_solutions.py` 4/4.

## Milestone D — Generation robustness (the measured bottleneck)

Attack the no-candidate rate. Every change A/B'd through Milestone A's `--trials`.

### D1 — Robust extraction — ✅ DONE (PR: milestone-d-generation-robustness)

`_extract_code` accepted only ` ```python ` fences with a line-heuristic fallback that broke on
module-level `class`/`for`/`import`. Rewrote it around `ast.parse`: gather every fenced block (any
fence — ` ```python `, ` ```py `, bare ` ``` `, `~~~` — or none), plus the whole response as an
unfenced candidate; validate each region by parsing it; prefer the one that defines `solve()`.
Handles reasoning models' `thinking` prose+code. Returns None only when nothing parses. 12 tests.

### D2 — Token/cost accounting — ✅ DONE (same PR)

`AttemptRecord.input_tokens/output_tokens` were structurally zero everywhere. `OllamaProvider` now
sums both model calls (analysis + impl) into `last_token_usage`; `BaseSolver` threads it through
`_record_attempt` on the primary/repair/fallback/no-candidate paths.

### D3 — Poison examples — DOWNGRADED (finding, not the planned fix)

The plan called for dropping mis-paired example files (`2024 d5 p1 ex2` = `143` on an updates-only
fragment; `d6 p1 ex6` = `41` on the solution diagram). **But `years/` is gitignored** (cache
artifacts, not committable) **and the acceptance-veto harm is already guarded**: `_verify_candidate`
only lets examples veto when there is *no* ground truth (`solver.py:744-748`); when the accepted
answer is cached, only `full_answer == known_answer` decides. So a poison example cannot reject a
correct candidate on any problem we can actually score. The residual harm is repair-*feedback*
misdirection (`_build_execution_feedback` still cites the bad example). Left as a targeted follow-up
— suppress example-mismatch feedback when ground truth exists — to be justified by the D1 A/B first.

### D4 — A/B the double-generation — follow-up

`generate_solution` makes two model calls (analysis + impl); the analysis prose is bolted into the
impl prompt and can balloon it toward the `num_ctx`-worse zone. Wire a prompt variant and measure
single-call vs two-call through `--trials`.

**Verify:** a `--trials 5` run of the 2024 d1-3 baseline config on this branch, compared to the
recorded 12/30 baseline (all failures `no_candidate`), shows the no-candidate rate drop with no
regression into `wrong`; result JSONs now carry non-zero token counts.

## Milestone E — Orchestration as measured experiments (re-add with evidence)

Only now, and only what measures a positive delta through the harness.

- **Self-consistency sampling — ✅ DONE (PR: milestone-e-self-consistency).** `samples_per_model`
  draws N candidates per model instead of one; at temperature > 0 the draws differ, giving several
  shots at the oracle in one run — the direct attack on the measured run-to-run variance (4 of 6
  problems flipped). Keyed the candidate pool by candidate id (with a candidate→model map for
  recording); `samples_per_model=1` is an exact identity. Folded in a prompt-hardening tweak for the
  "correct logic, wrong wrapper" 30% of errors (pin the entrypoint name to exactly `solve`, forbid
  example-usage blocks). A/B'd samp1 vs samp3 (both temperature 0.7, hardened) on 2024 d1-3.
- **Real answer-based consensus — ✅ DONE (PR: milestone-e-answer-consensus).** `_select_candidate`
  groups validated candidates by their *executed* answer and prefers the plurality (quorum
  `min_consensus_models`) when there is no oracle; with an oracle, quality still breaks the tie.
  Justified by an offline analysis of the samp3 data: plurality vote would have picked the correct
  answer for **10 of 11** solved problem-trials (`dev/progress/milestone-e-answer-consensus.md`). Its
  live A/B belongs with F, where unseen problems make the plurality answer the only signal.
- Anything else (roles, collaborative review, strategy learning) is re-added *only* if a harness
  A/B justifies it.

**Verify:** each variant is a `--trials` A/B with a reported delta and a committed result set.

## Milestone F — Solver phase (deferred, per "platform now, solver later")

- Wire `submission/` for genuinely unseen problems. *Done for AoC 2026 (2026-11-13):* a separate
  step after the trials, from the experiment account, under the registration's budget
  (`dev/progress/aoc2026-registration.md`).
- Scale evaluation: full 2024, plus an earlier public year, as a benchmark. **First data point in
  (`dev/progress/scale-2024-d4-7.md`):** samp3 on 2024 d4–7 solved only 1/8 (new: d6 p1). The 7B is
  capability-limited past the easy problems — 59% of attempts can't emit runnable code, 39% are
  confidently wrong. Broader coverage is gated on a **stronger model**, which is hardware-blocked on
  16 GB (32b swaps; mid-size models ~5 min/generation → 8 h+ sweeps). The platform's job here is
  done: it turned "the 7B is too weak" from assumption into a measured frontier.

---

## Maintainer's notes, August to November 2026

**Milestones A–F status:** A–E done, codebase consolidated (C1–C3); F's submitter is built for
AoC 2026 as a separate step (2026-11-13), the first unseen problems it can submit against. The two questions that gated everything for months are
now **answered**, which re-points the roadmap entirely.

### The M5 Pro / 64 GB (2026-10-12) — what a third machine is for

A faster machine with twice the memory does not reopen the orchestration mechanism; `RESULTS.md`
says as much. It unblocks the tests that were left unrun for want of a model pair, of compute, or of
problems. In order:

1. **Calibrate.** `qwen3.8:27b` samp3 on 2024 d4–7 at `--trials 3`, against the M2 Max's 8/8.
   Ollama, Python and macOS all changed with the hardware, so no new-model number is read until the
   reference model reproduces. ✅ **DONE 2026-10-12: 23/24, ~2.3× faster**
   (`m5pro-calibration-qwen38-d4-7.md`). The one miss is d6 p2, the set's hardest problem.
2. **Arm 3 entry check.** Profile `qwen3.6:35b-a3b` *alone* on the standing targets (2024 d15,
   2025 d9) at k3, 3 trials — the entry criterion from `ensemble-precheck-negative.md`. Run the
   ensemble only if it solves something `qwen3.8:27b` reliably misses. The previous MoE was
   strictly dominated, so a third failure at the entry condition is a live outcome.
   ❌ **DONE 2026-10-12: entry criterion not met, ensemble not run**
   (`arm3-precheck-qwen36-35b.md`). 7/12 against the reference's 6/12 on the same machine, with
   the **same solve set** — redundant, where the previous candidate was dominated. Not planned, and
   worth a measurement of its own: it did so in about a third of the wall-clock with no token
   penalty, which would change arm 2's "loses on tokens" half if it holds on a designed comparison.
3. **Statistical power.** n=3 per problem is the thinnest part of the record. Run the k=5 arm that
   was deferred (dose-response and a saturation point), and widen the replication onto
   **2024 d16–25, now cached**: scan at samp1, classify the band at `--trials 3`, then k1 vs k3.
   These are orchestration comparisons, so contamination does not weaken them.
   **Scan ✅ DONE 2026-10-12: 9/19 (47%)**, Part 1 8/10, Part 2 1/9, ledger 52
   (`m5pro-scan-2024-d16-25.md`). Ten misses to classify; the count of "sometimes" problems among
   them decides whether this band can host the replication.
   **Band ✅ DONE 2026-10-12: 2 "sometimes" (d20 p1 3/4, d19 p2 1/4), 8 at 0/4**
   (`m5pro-band-2024-d16-25.md`). It can host a k1-vs-k3 test, thinly: one informative problem.
   d19 p2 costs about two minutes a draw, so the cheap way to buy power is more trials on it.
   **k1 vs k3 ✅ DONE 2026-10-12: all four cells as registered** (`m5pro-passk-2024-d16-25.md`):
   d19 p2 1/4 → 2/3, d20 p1 3/3, d16 p2 0/3, d19 p1 3/3. Too thin to move the claim (Fisher p
   0.37; one of the two d19 p2 solves was a repair). **Next here:** 20+ single-draft trials on
   d19 p2 to pin its draft rate (2/13 so far), before k=5 on a band with one informative problem.
   **20 trials per arm ✅ DONE 2026-10-12: k1 6/20, k3 10/20** (`m5pro-d19p2-power.md`), p = 0.17
   alone. Draft rate 20%; k3 landed on the independence curve (49% predicted, 50% measured).
   **k=5 is deferred, not dropped:** on this band the curve already predicts it (67%), so a run
   would test the curve at one more point on one problem. If it is run, the band with the most
   "sometimes" problems is 2024 d8–15.
4. **Three more arm-3 candidates, from other makers.** *(Rewritten 2026-10-12. This step was "a
   model above the reference", ~40 GB class.)* A survey of the Ollama library that day found no
   current-generation model between ~25 GB and 64 GB at 4-bit: `laguna-s-2.1` starts at 66 GB and
   `mistral-medium-3.5:128b` at 80 GB, and `llama3.3:70b` is the old generation that has not paid
   here. So **whether a larger model moves the walls (2025 d9 p2, 0/22; 2024 d16 p2, 0/7) cannot
   be tested at 64 GB** and stays open. *(Superseded: both walls fell once Part 2 carried its
   Part 1 statement, 3/5 and 3/3, `part2-prompt-omits-part1.md`; all three candidates below have
   run, ✅ DONE 2026-11-08.)* What the machine can test is lineage: three 30B-class
   models from makers other than the reference's, **pulled 2026-10-12, not yet run**
   (correction 2026-11-01: `gemma4:31b` and `muse-glimmer:30b` had been removed in between and
   were pulled again that day):

   | model | size | why |
   |---|---|---|
   | `gemma4:31b` | ~20 GB | Google; the 12B sibling already runs under the harness |
   | `ornith-1.5:35b` | 23 GB | newest of the three; maker and architecture not stated on its page |
   | `muse-glimmer:30b` | 18 GB | Meta, tuned for tool use and failure recovery |

   **Before any candidate runs (added 2026-10-13):** the prompt context changed
   (`part2-prompt-omits-part1.md`), and two of the four entry-check cells are Part 2s. In order:
   (a) the registered d19 A/B, legacy against `aoc` context, 20 trials — ✅ **DONE 2026-10-13:
   6/20 → 19/19**, every solve a first draft. d19 p2 leaves the "sometimes" band, so a new band
   must be found on this machine before k1-vs-k3 is re-run under the new conditions;
   (b) the walls under `aoc` context, 3 trials each (2024 d16, 2025 d9; each Part Two now runs
   after its Part One in the same trial) — ✅ **DONE 2026-10-13: d16 p2 0/7 → 3/3, d9 p2 0/2
   reached.** d16 p2 leaves the entry cells;
   (b2) fix the example pairing (`example-tests-mispaired.md`, found in (b)) — ✅ **DONE
   2026-10-14:** a verified program failed its own example test on 25 of 46 audited problems,
   now 3 of 46 (`example_tests=page`, the default);
   (c) **re-run the reference** on the four entry-check cells under the new defaults — its row on
   record (6/12) is a legacy-context result and no longer the comparison. ✅ **DONE 2026-10-31:
   d15 p1 3/3, d15 p2 3/3, d9 p1 6/6, d9 p2 3/5** (the first run stopped and left only its log;
   2025 d9 rerun). The walls fell for the reference itself, so the entry-check cells no longer
   separate models and must be re-chosen in (f).

   **Re-earning the Part 2 record (added 2026-10-13).** (a) and (b) moved two of two re-run
   Part 2s from failing to solved every time, so the legacy Part 2 record is not evidence of
   capability. After (b2) and (c), in order:
   (d) rescan, under the new defaults at `samples_per_model=1`, 3 trials each, every Part 2
   recorded as failing or "sometimes" on any machine, to find which walls and bands survive.
   Part 1 results are unaffected by the prompt defect and are not re-run for it. ✅ **DONE
   2026-11-01** for the reference's 15 (`m5pro-rescan-part2-aoc.md`): 13/71 on record → 32/40
   reached, eight solved every time. Still failing: 2024 d21 p1 0/3, d24 p1 1/3, d17 p2 1/3,
   2025 d10 p2 1/3. Part 2s failed only by other models were not rescanned;
   (e) k1-vs-k3 on the band (d) finds — d19 p2, this machine's one informative problem, is now
   solved on every first draft. The band from (c) and (d): 2024 d9 p2, d14 p2, d17 p2, d24 p1;
   2025 d4 p2, d10 p2, d9 p2 (3 of 9 first drafts at k3). ✅ **DONE 2026-11-01**
   (`m5pro-band-k1-vs-k3-aoc.md`): 9/19 trials at k1, 11/21 at k3, no measurable lift. The
   cells split at the draft level into 8–9 of 9 and 0–1 of 9, so only 2025 d9 p2 sits at a rate
   where sampling can pay; a powered arm-1 test needs it at more trials;
   (f) re-choose the arm-3 entry cells from what still fails in (c) and (d), then the candidates.

   **Resume (paused 2026-11-01 18:47).** Ornith's entry check is done; gemma's stopped at 3 of 30
   cells and restarts from the beginning. In order:
   1. ✅ **DONE 2026-11-05: criterion not met** (`arm3-precheck-gemma4-31b.md`): 2024 d14 p2
      1/3, the other cells 0/3; 5.9 h, against the 8–9 h estimated.
      `gemma4:31b` entry check, the command in `arm3-precheck-gemma4-31b.md`.
   2. ✅ **DONE 2026-11-06: criterion met on 2024 d14 p2**, 3/3 and 9 of 9 drafts
      (`arm3-precheck-muse-glimmer-30b.md`); also the first verified 2024 d21. 9.8 h. Its decider
      held 2026-11-06: 10/10 against the reference's 1/10 at k1 (p = 0.0001), 1 h.
      `muse-glimmer:30b` entry check, the command in `arm3-precheck-muse-glimmer-30b.md`. About
      10–11 h (its plumbing check ran at 1.8× gemma's time; gemma's entry check took 5.9 h).
   3. ✅ **DONE 2026-11-02: 1/10 against 1/10, the lead does not hold**
      (`arm3-precheck-ornith-1-5-35b.md`); no ensemble for Ornith. Ran first, 1.9 h.
      2024 d14 p2 decider, Ornith against the reference at k1, 10 trials each:
      ```
      B="temperature=0.7,samples_per_model=1,enable_thinking=false,enable_fallback_models=false"
      venv/bin/python experiment.py --problems 2024:14.2 --trials 10 --config "name=m5pro-d14p2-ornith-k1-n10,models=ornith-1.5:35b,$B"
      venv/bin/python experiment.py --problems 2024:14.2 --trials 10 --config "name=m5pro-d14p2-ref-k1-n10,models=qwen3.8:27b,$B"
      ```
      Register the prediction first. It can run before 1 and 2.
   4. ✅ **DONE 2026-11-08: muse's lead held; the portfolio test** (`arm3-portfolio-test.md`, registered
      2026-11-06). Replaces the ensemble against each member at 3 drafts, which would have measured
      6 draws against 3. Stage A, muse on 14 cells the reference solves (three batches, about
      2–4 h each) → stage B, choose cells with winners both ways → stage C, the ensemble at 3 + 3
      against each model alone at 6, about 20–27 h in parts. No cell where the reference wins → no
      stage C; arm 3 is recorded as one-way dominance.
      Stage A done 2026-11-08, 5.9 h: two reference-favoured cells, 2024 d15 p2 and d20 p2.
      ✅ **Deciders done 2026-11-08: neither holds** (d15 p2 reference 0/10; d20 p2 9/10 against
      6/10 over all trials, 9/9 against 6/7 over trials that reached Part 2, p = 0.44). Stage C not run; arm 3 recorded as one-way (`arm3-portfolio-test.md`).

   **Procedure, per model, in that order** (steps 1 and 2 done 2026-11-01 for all three: 6/6 each
   on the plumbing check, predictions in `arm3-precheck-gemma4-31b.md`,
   `arm3-precheck-ornith-1-5-35b.md` and `arm3-precheck-muse-glimmer-30b.md`):
   1. Plumbing check, `--trials 3` on `2024:1` at `samples_per_model=1`: does it emit runnable
      code with `enable_thinking=false`? A model that cannot is dropped, and that is recorded.
   2. Register a prediction in a new `dev/progress/arm3-precheck-<model>.md` and commit it.
   3. Entry check on the cells the reference misses under the new defaults (re-chosen
      2026-11-01; the earlier cells, 2024 d15 and 2025 d9, no longer separate models):
      ```
      venv/bin/python experiment.py --problems 2024:14.2,2024:17.2,2024:21,2024:24.2,2025:10.2 --trials 3 \
        --config "name=m5pro-arm3-<model>-k3,models=<MODEL>,temperature=0.7,samples_per_model=3,enable_thinking=false,enable_fallback_models=false"
      ```
      Expect about 9 hours each, at the reference's pace on these cells. The comparison rows are
      `m5pro-band-k1-vs-k3-aoc.md` (k3) and, for 2024 d21 p1, the rescan's 0/3 at k1.
   4. **Entry criterion** (`ensemble-precheck-negative.md`): run an ensemble only if the candidate
      solves something the reference reliably misses. Made concrete for these cells: the candidate
      solves, in at least 2 of 3 trials, a cell the reference solved in at most 1 of 3. Those
      were d15 p2 and d9 p2, which the reference now solves 3/3 and 3/5; the candidates from (d)
      confirmed in (e) are 2024 d24 p2 (0/3 at k3), 2025 d10 p2 (0/3), 2024 d14 p2 and d17 p2
      (1/3 each), and 2024 d21 p1 (0/3 at k1). The entry-check command takes
      `--problems 2024:14.2,2024:17.2,2024:21,2024:24.2,2025:10.2`. Met → a 10-trial decider at k1
      on that cell (one-sided Fisher p < 0.05), then the two-model ensemble against each member alone. Not met → record the
      failure; arm 3 stays untested.
      **The criterion is biased toward the candidate** (noted 2026-11-06): the cells were chosen
      because the reference failed them, so the reference's rate on them is understated by
      selection, and a candidate measured fresh is not. The decider re-measures both models on
      the cell; a lead from the entry check alone is never reported as a result.

   Optional and separate: `qwen3.8:27b-q8_0` (30 GB), the reference at 8-bit, on the same four
   cells. It tests whether 4-bit quantization costs anything on the walls. Not pulled.
5. **AoC 2026** (§4b) opens 2026-12-01. **Undecided as of 2026-10-13** (maintainer): not
   committed to, not ruled out. *(2026-11-08: one of the two open items, above.)* Work continues on the 2024–2025 data, which is enough for the
   three arms; they are orchestration comparisons. Running 2026 would add the contamination test
   and the first real use of the `UNVERIFIED` path, and would need the submitter decision below.

### Answered (2026-08-15 → 17), so no longer roadmap items

- **"Find a stronger model."** Done, and the answer was not the expected one: **generation beats
  size**. A 17 GB 2026 *generalist* (`qwen3.8:27b`) swept 2024 d4–7 **8/8**, where an 18 GB
  newer-generation MoE got 6/8 and a **larger** 19 GB 2024 code-specialist managed only 4/8 — below
  what 12B models achieved on half the RAM. Scaling an older generation up does not reproduce the
  gain. (`dev/progress/m2max-qwen38-27b-d4-7.md` and siblings.)
- **The central thesis — "does sampling+voting still add correctness at a *strong* model's own
  frontier?"** Measured: **42% → 75%**, and now decomposed — 1 sample+repair 42%, 3 samples no repair
  58%, 3 samples+repair **75%**. Each partial configuration beats one sample with repair, and the combination beats both; the
  one-draft, no-repair corner was not run, so the two levers cannot be separated.
  (`passk-ab-d13-d15.md`.) *(2026-11-11: measured under the original harness; not re-established
  under the corrected one, `m5pro-d9p2-replication.md`.)*
- **The d4–7 comparison set is retired** (solved out at 100%); **d8–15 is the working instrument**
  (56%), and the frontier band within it is classified.

### 1. Generality — ✅ ANSWERED (2026-08-18/19)

**The findings generalise.** AoC 2025 (never previously measured) was fetched, scanned and tested:

- **Scan, 2025 d1–12:** 16/23 (70%), **+16 verified solutions** (`generality-2025-scan.md`). A real
  frontier exists out of sample; the **Part 1/Part 2 cliff recurs** (83% vs 55%).
- **Band classification:** only **2 of 10** problems are "sometimes" — 2025's frontier is **bimodal**
  (4 reliable / 2 sometimes / 4 walls) where 2024's was mostly near-misses, making it a *harder*
  venue for the sampling claim (`band-2025-classification.md`).
- **Replication of the central claim:** k1→k3 lifted both "sometimes" problems from **25–33% to
  100%**, while the wall held at 0 and the control stayed at 100% — all four cells as predicted,
  with the prediction registered in advance (`passk-replication-2025.md`).

**Ledger: 43 verified solutions across two years, 0 wrong.**

Remaining under this heading: **widen the replication.** Two "sometimes" problems × 3 trials is a
successful replication attempt, not a confirmation at scale. More frontier problems — 2024 d16–25
(uncached), or a third year — would firm up the effect size rather than just its direction.
*(2026-11-08: 2024 d16–25 has since been scanned and banded, and arm 1 was narrowed under the
corrected prompts. 2026-11-11: not re-established under them, `m5pro-d9p2-replication.md`; the
open items are at the top of this file.)*

### 2. Draw diversity — temperature RULED OUT; strategy-level diversity is the live lever

*(Corrected 2026-10-31: with the Part 1 statement in the prompt the reference solves 2025 d9 p2 in
3 of 5 trials, `part2-prompt-omits-part1.md`.)* **One problem resists everything:** 2025 d9 p2, **0 of 10** problem-trials across
`samples_per_model` ∈ {1,3}, `max_repair_iterations` ∈ {0,2}, `temperature` ∈ {0.7,1.0} — the
project's most reproducible negative result, and the benchmark any decorrelation claim must clear.

> **Corrected 2026-10-31.** Every one of those trials posed Part Two without the Part One
> statement. Under the site's conditions the reference solves 2025 d9 p2 in 3 of 5 trials at
> k3 (`part2-prompt-omits-part1.md`). It is a "sometimes" problem, not a benchmark for
> decorrelation; that needs a problem found to fail under the new defaults.

> **Corrected 2026-08-20.** This said *two* problems, adding 2024 d15 p2 at "0/11, never solved
> once". That was wrong: **d15 p2 has solved 2 of 16 times (~12%)** — the tally summed only the
> arms where it failed. It is a very-low-rate "sometimes", not a wall, and it is in the ledger.
> Neither problem has **ever timed out** (0 timeout attempts on record); they fail by wrong answers
> and crashes. See `dev/progress/CORRECTION-d15p2-is-not-a-wall.md`.

**Tried and failed (2026-08-20):** raising temperature 0.7 → 1.0 at k3 moved neither wall and
slightly hurt a working problem (6/12 → 5/12, `temperature-diversity-negative.md`). The
correlated-draws *diagnosis* may still hold, but temperature is the wrong *instrument*: sampling
more wildly from the same flawed understanding yields noisier versions of the same approach.

The distinction to carry forward:

- **Parameter-level diversity** (temperature, top-p) — perturbs token choice *within* an approach.
  **Tested. Does not help.**
- **Strategy-level diversity** — changes *which* approach is attempted. **Untested, and now the
  best-motivated direction in the project.**

Ordered by cost:

**THE FILTER (adopted 2026-08-21, after five falsified hypotheses):** *interventions that add no new
information do not help, however well-targeted the wording.* Before running anything, ask **what does
the model learn that it did not already know?** If the answer is "nothing", expect a null. Sampling
works because it adds independent draws; repair works because it adds a traceback. Temperature added
variance without information and failed; reworded feedback added exhortation without information and
failed (`targeted-feedback-negative.md`).

1. **Targeted feedback — BUILT AND TESTED; both variants are NULL (2026-08-20/21).** Implemented and gated
   behind `SolverConfig.efficiency_feedback` (renamed `targeted_feedback` when re-aimed at wrong
   answers), with tests, and it fires only on timeouts — but
   **neither target problem ever times out** *(under the defective Part 2 prompt; with the Part 1
   statement, 9 of 2025 d9 p2's 12 failed attempts timed out, `part2-prompt-omits-part1.md`)*, so it is inert on them and its A/B was stopped before
   it could produce a false negative. The "execution-bound" premise came from long *wall-clock*,
   which is generation plus repair, not execution. Re-aim it at the failure modes that actually
   occur (wrong answers, crashes) or find problems that genuinely time out. The
   repair prompt currently says only that the answer was not accepted; it should say *"this timed
   out on the real input — propose an asymptotically faster approach"*. This is a prompt change
   aimed exactly at the observed failure, testable against two known-resistant problems.
2. **Prompt variants across draws — DEMOTED by the filter.** Rewording without new information is
   the same class as the null above. Cheap, but now a low prior; run it only if the promoted options
   are blocked.
3. **Cross-generation model mixing — PROMOTED.** *(Done: pre-checked 2026-08-22,
   `ensemble-precheck-negative.md`; arm 3 measured one-way 2026-11-08, `arm3-portfolio-test.md`.)* A second model's differing answer *is* new
   information. The M1's ensemble failed with two *same-tier, same-generation* models; mixing
   `qwen3.8:27b` with `qwen3-coder:30b` (different architecture *and* generation) is untested, and is
   arm 3 ("decorrelated portfolios") of the README thesis.
4. **Feed back a failing case the model has not seen — PROMOTED, best fit for the filter.** Both
   target problems pass the worked example and fail the real input, so the distinguishing case is
   precisely what the model never sees. Constructing one without leaking the expected answer is the
   hard part and the interesting design problem.

**Caution learned the hard way:** four mechanistic hypotheses in this line of work have now been
falsified by the next run. Treat each of the above as a *measurement to make*, not a fix to apply —
and A/B it against the two resistant benchmarks before believing it. *(2026-11-08: neither
benchmark resists under the corrected prompts; see §4.)*

### 3. The economic arm of the thesis — blocked on an instrument fix

✅ **Done 2026-08-23** (`economic-arm-moe-vs-generalist.md`); see Sequencing, step 3. The plan as
written:

Arm 2 of the README thesis is a *cost* claim: many cheap draws beat one expensive pass at equal
spend. The pair to test it exists — `qwen3-coder:30b` is ~4× faster than `qwen3.8:27b` — as
**MoE at k=5 vs generalist at k=1 at matched wall-clock**. **Do not run it until the token-accounting
bug is fixed** (below): a cost claim measured with broken cost accounting is worthless.

### 4. Instrument gaps — logged, unfixed, each one small

- **A hardcoded answer of 1–3 characters is not caught.** The literal-answer check exempts
  answers shorter than 4 characters (they collide with ordinary constants), and the constant-output
  check inspects only a `solve()` function, so a bare `print(42)` script producing a short
  accepted answer would score CORRECT. Every recorded solution reads `input.txt`, so none does
  this. Left unfixed because the check also runs in experiment scoring, so changing it changes the
  instrument.

- ~~**A stopped run lost every result**~~ — ✅ **FIXED 2026-10-26.** The result JSON was
  written only at the end, so run 3 of the M5 Pro queue, stopped during its last cell, left 11
  finished cells in its log and none in a result file. It is now rewritten after every result.

- ~~**Example tests were paired with the wrong input block**~~ — ✅ **FIXED 2026-10-14**
  (`example-tests-mispaired.md`): 25 of 46 verified programs failed their own example test, now 3.
- **Examples worked under other parameters than the real input** (2024 d14 p1, d18 p1, 2025 d8
  p1; **open**). The pairing is right and a correct program still fails it, so those repairs get
  a false failure. Nothing in the markup marks them.
- **Part Two has no example test when Part One worked several examples** (**open**, deliberate):
  its results refer back by description. Five of 55 audited cells.
- ~~**Every Part 2 prompt omitted the Part 1 statement**~~ — ✅ **FIXED 2026-10-13**
  (`part2-prompt-omits-part1.md`). The model was shown only the "Part Two" article — no rules, no
  input format. On 2024 d19 p2, 16 of 26 drafts that guessed the input format were correct and 0
  of 54 that did not. `problem_context=aoc` (the default now) shows what a solver on the site has:
  Part One's statement and accepted answer, the recorded Part One program, a preview of the input.
  `problem_context=legacy` reproduces every earlier run. **The Part 1/Part 2 cliff and every
  Part 2 "wall" are unestablished as capability findings until re-run**. *(Re-run: 2024 d19 p2
  6/20 → 19/19 on 2026-10-13, and the rescan of 2026-11-01 left the cliff not established,
  `m5pro-rescan-part2-aoc.md`.)*
- ~~**The analysis call ignored the configured temperature**~~ — ✅ **FIXED 2026-10-13** (same
  doc). `analysis_temperature=model_default` reproduces earlier runs.
- ~~**Part Two was attempted cold, without having solved Part One**~~ — ✅ **FIXED 2026-10-13**
  (same doc). A Part Two is attempted only in a trial that solved Part One, with that trial's own
  program; otherwise it is `not_reached` and in no denominator. A requested Part Two brings its
  Part One into the run.
- ~~**Part Two examples were not paired with Part One's example input**~~ — ✅ **FIXED
  2026-10-13**, as a guarded heuristic: right in 11 of 13 checked cases (misses: 2024 d2, d3).
  Feedback only, never a veto. **Open:** the 2 in 13.
- ~~**No "too high / too low" on a wrong answer**~~ — ✅ **FIXED 2026-10-13**. Only the two words
  reach the feedback builder. The site's wait between wrong submissions is not simulated.
- ~~**An unseen year cannot reach Part Two without submission.**~~ Decided 2026-11-12: AoC 2026
  submits from a dedicated account (`aoc2026-registration.md`); the step is built (2026-11-13).

- ~~**Token accounting is stale across repair attempts**~~ — ✅ **FIXED 2026-08-22**
  (`token-accounting-fix.md`). `improve_solution` never updated `last_token_usage`, so repair
  attempts reported the previous generation's counts. Fixing it surfaced a **second bug in the same
  call**: repair ran at Ollama's **model default temperature**, not the configured one — which means
  the temperature experiment's manipulation reached only ~1/3 of generations (corrected in that
  doc). Historical result JSONs carry duplicated repair token counts and should be treated as lower
  bounds on repair cost.
  **Correction 2026-10-12: that fix stopped at the provider.** The solver never read the repair's
  usage, so repair records kept copying their draft's tokens and time, in every run before and
  after it (642 of 642). ✅ **Fixed at the record 2026-10-12** (`repair-accounting-unwired.md`).
  Old token totals are neither upper nor lower bounds; the draft-only sum is a lower bound. Arm 2's
  3.35× becomes "at least 3.09×".
- ~~**Repair calls that yield no new candidate leave no record.**~~ ✅ **FIXED 2026-10-13**: each
  is recorded as a `repair` / `no_candidate` attempt with its own tokens and time. Attempt counts
  from that date include them.
- ~~**Solver crashes are scored as model failures.**~~ ✅ **FIXED 2026-10-13**: outcome
  `harness_error`, in no denominator, counted on its own line. Was: An exception out of the solve path lands in the
  same bucket as "the model could not do it" — which is how a `KeyError` corrupted results for eight
  months undetected (`strategy-keyerror-d8.md`). Wants a distinct `HARNESS_ERROR` outcome.
  A second instance, 2026-10-12: 2024 d25 has no Part 2, but the harness attempted one and scored
  it `no_candidate`, so the d16–25 scan prints 9/20 for what is 9/19. ✅ **That instance is fixed**
  (`final-day-no-part2.md`), and the general gap was fixed 2026-10-13: solver crashes score
  `harness_error` (`shared/experiment/results.py`).
- ~~**Error-shaped answers are scored `wrong`.**~~ ✅ **FIXED 2026-10-13**: scored `error`, and
  under `aoc` context the output is shown back to the model. Was: Generated code that catches its own exception and
  prints `An error occurred: …` then `0` is recorded as a wrong answer, understating crashes.

### 4b. Contamination — the cheapest clean test this project could run

AoC 2024/2025 predate every model used here and their solutions are public, so the capability results
cannot separate "more capable" from "has seen this benchmark"
(`RESULTS.md`, contamination section). The orchestration comparisons are largely robust — same model,
same problems, only the strategy varies — but the capability ladder is not.

**AoC 2026 (December) would be genuinely unseen** for any model released before it, and the harness
already handles a live year: fetch with `AOC_SESSION`, and problems with no cached answer score as
`UNVERIFIED` rather than contaminating the totals. The `UNVERIFIED` path is implemented but has
never run on a real unseen problem (2025 d12 p2 has no puzzle, `final-day-no-part2.md`); exercise
it deliberately in the first days of the event. Re-running the
capability ladder and one orchestration arm on unseen problems would convert the weakest claims here
into clean ones, and is the single highest-value experiment left.

This is also the natural moment to wire Milestone F: a live year is the first time there has been an
unsolved answer to submit.

**Run 2026-12-01 to 12-12** (`aoc2026-results.md`): the `UNVERIFIED` path ran on every trial,
scored once each answer was accepted. Part 1 first drafts solved at the 2024–2025 rate (28/36
against 23/30), and the held-out context test confirmed the headline. The capability ladder was
not re-run on 2026, and no portfolio test was run there (maintainer's decision, 2026-12-17).

### 5. Submission phase (Milestone F) — built for AoC 2026

`submission/` is the separate step of the AoC 2026 registration (2026-11-13): after the trials it
ranks every recorded answer and posts one at a time from the experiment account, within a budget
per part and per night, never repeating an answer and never inside the wait AoC states (parsed
from each reply, with a margin). The solve loop never sees the replies. It halts on any reply it
does not recognise. Tests: `tests/unit/test_submission.py`.

### Optional, unblocked (small cleanups)

The Milestone C deferred cleanups are done (PR #26), and so are the 2026-11-09 ones: `mypy` is
clean on all code and runs in CI, `OllamaProvider` takes its model as a required argument (the
stale `codellama:7b` default is gone), and autopep8 is 2.3.2 (formatter output byte-identical to
2.0.4 on all 74 recorded and fixture programs). Generated code runs without `.env` secrets and under resource limits,
including an 8 GB memory cap that macOS also enforces (`shared/sandbox.py`). A macOS sandbox profile
can also deny it the network (`execution.deny_network`, required by the AoC 2026 nightly run) and
confine it to its own run's files (`execution.confine_files`); both are off by default, so the
measurement path keeps network access and the user's file permissions.

## Documentation

Docs are realigned to the current state and kept fresh per PR: `README.md` (platform overview +
findings), `dev/docs/architecture.md` (design), `dev/progress/checkpoint.md` (live status), and
`dev/progress/*.md` (the committed baselines, A/Bs, and the capability frontier). Keep them in step
as future work lands.

## Sequencing — the path to a reportable result

A (measure) → B (sound instrument) → C (consolidate) → D (robustness) → E (orchestration) →
F (solver). **A–E are done**; the maintainer-gated blockers that followed (stronger model, pass@k
test, generality) are **all answered**. F stays deferred until there is an unsolved target.

What remains is the endgame (adopted at the 2026-08-22 review): the project has tested arm 1 of its
own thesis and neither of the other two. **Three steps finish every arm, then one step writes it up:**

1. ~~**Fix token accounting**~~ — ✅ **DONE 2026-08-22** (`token-accounting-fix.md`). Also fixed a
   second bug it exposed: repair ignored the configured temperature. Step 3 is unblocked.
2. ~~**Cross-generation model mixing A/B**~~ — ✅ **RESOLVED WITHOUT THE RUN, 2026-08-22**
   (`ensemble-precheck-negative.md`). A cheap pre-check profiled `qwen3-coder:30b` alone on the
   targets first: its solve set is a **strict subset** of `qwen3.8:27b`'s — it solves nothing the
   generalist cannot and *fails* d9 p1, which the generalist handles 3/3. Nothing to pool, so the
   ensemble was **not run** (1h45m spent instead of ~9h). Arm 3 stays **untested for want of a
   suitable pair** *(measured 2026-11-08 on the M5 Pro: one-way, `arm3-portfolio-test.md`)*; the entry criterion is now explicit: *measure each member individually on the
   targets first, and only run an ensemble if one solves something the others reliably miss.*
3. ~~**The economic A/B**~~ — ✅ **DONE 2026-08-23** (`economic-arm-moe-vs-generalist.md`).
   **Arm 2 splits by which cost you pay:** per verified solution the fast weak model at k=12 is
   **0.64× the wall-clock** (891 s vs 1,389 s) but **3.35× the tokens** (128,730 vs 38,460; *at least 3.09× after the 2026-10-12 correction*), and it
   does not reach the ceiling (7/8 vs 8/8). True for local GPU inference, false for token-metered
   APIs, and bounded by the cheap model's ceiling. Volume bought the stochastic failure (d5 p1,
   ~25%/draw parsing) and not the systematic one (d6 p2, 6/6 identical `TypeError`s).
4. ~~**Write `RESULTS.md`**~~ — ✅ **DONE 2026-08-23.** — the consolidated, self-contained findings report: the three arms as
   measured (including nulls), the statistics (2024 alone is marginal at p ≈ 0.061;
   with the 2025 replication, combined p ≈ 0.005), the corrections, and the information rule. The
   28 finding docs stay as the audit trail; `RESULTS.md` is the artifact a reader actually reads,
   and the deliverable for making the repo public. Written **last**, so it is complete rather than
   serially patched.
