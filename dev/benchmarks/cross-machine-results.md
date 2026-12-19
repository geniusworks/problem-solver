# Cross-machine benchmark — AoC solve rates by model

The durable, committed record of what this project has measured, **keyed by machine**, so results
from different hardware compare apples-to-apples. The raw per-run JSONs live in `dev/experiments/`
(gitignored); the numbers below are the source of truth. Each row is one experiment run and links to
its full write-up in `dev/progress/`.

**How to add a machine:** fill in a row in *Machines*, run the reproduce commands (bottom), and append
result rows tagged with the machine `id`. Keep config columns identical across machines so a row on
`m2max-32` lines up with the same row on `m1-16`.

## Machines

| id | chip | RAM | cores | macOS | ollama | usable for models | notes |
|----|------|-----|-------|-------|--------|-------------------|-------|
| **m1-16** | Apple M1 | 16 GB | 8 | 26.5.2 (25F84) | 0.32.0 | ~dense-14B Q4 (~10 GB); ~10–11 GB usable after macOS | all runs below unless noted |
| **m2max-32** | Apple M2 Max | 32 GB | 12 | 26.6.1 (25G76) | **0.32.14** (was 0.32.11 until 2026-08-16) | ~dense-30B / 30B-MoE Q4 — `qwen2.5-coder:32b` (19 GB), `qwen3-coder:30b` (18 GB), `qwen3.8:27b` (17 GB), all 100% GPU | bring-up 2026-08-15 (`m2max-handoff.md` §3); Python 3.14; cold learning DB. **The 4/8 and 6/8 rows below ran on 0.32.11**; upgraded to pull `qwen3.8:27b`, which 0.32.11 refuses. Upgrade verified behaviour-neutral: 6/6 on a 3-trial control (`ollama-0.32.14-runtime-check.md`) |
| **m5pro-64** | Apple M5 Pro | 64 GB | 18 | 27.0.1 | **0.34.4** at bring-up; **0.40.11** on 2026-11-09 (upgrade date not recorded; result files record the version from 2026-11-09). autopep8 2.0.4 → 2.3.2 on 2026-11-09, before the d9 p2 power test and its pre-run check (formatter output byte-identical on all 74 recorded programs). **Memory cap on generated code from 2026-11-11:** 8 GB physical footprint per process, enforced by a watchdog (macOS ignores the address-space limit, so generated code had no memory cap before); all 69 ledger solutions verify under it, and the pre-run check gave 6/6 (`1ac712678732`, fingerprint unchanged; the first run of it, from the PR branch, was lost before export, so it was repeated from `main` on 2026-11-11 and exported). Before it, a runaway draft could run for its 60 s limit and slow the machine, which can inflate wall-clock times; verdicts are unaffected. **Candidates run in an empty directory from 2026-11-11:** each full-input run gets a fresh temporary directory holding only a copy of `input.txt`, instead of running inside `years/<year>/day<NN>/` beside the accepted answers and the ledger's solutions; all 69 ledger solutions give their accepted answers through the changed executor, and none of the 929 drafts saved with their code had opened a file other than its input; the pre-run check after it gave 6/6 (`1ac712678732`; run `20261112T052037Z_m5pro-precheck-isolation`, commit `1cf5669`). **The oracle's own runner too, from 2026-11-12:** the solve loop was isolated on 2026-11-11, but `shared/verification.py`, which the ledger gate and the experiment runner's final score use, still ran solutions inside the problem directory, where a program could have read the accepted answer and passed both the oracle and the overfit gate. It now runs them the same way; all 69 ledger solutions verify through it, and none of the 1,091 programs saved in result files reads any file but its input, so no recorded result changes and no model run was needed to check it. Each result file also records the Ollama host from 2026-11-12. **The timeout fires before the CPU limit, from 2026-11-12:** with the memory watchdog (2026-11-11) the 60 s timeout is checked every 0.2 s, and the CPU-time limit, also 60 s, could kill a program that kept a core busy first; the kill read as a crash ("Process failed: Unknown error"). It happened to 6 attempts, all in the speed-repair test, and all 6 time out at 60.1 to 60.2 s when re-executed after the fix, which sets the CPU limit 10 s above the timeout. Runs before the watchdog used an exact timeout and are unaffected. **Network denied to generated code, for the AoC 2026 runs only (`DENY_NETWORK`), from 2026-11-13:** a macOS sandbox profile on every path that runs it; off by default, so earlier runs and the 2024–2025 measurement path are unchanged. All 69 ledger solutions verify with it on, and the pre-run check with it on gave 6/6 (`1ac712678732`; run `20261113T183412Z_m5pro-precheck-sandbox`, commit `ef4c432`). **Example pairing, from 2026-12-19:** a result stated in the sentence that introduces its example now goes to that example, and `example_tests=page` applies under `problem_context=legacy` too, where the parser's pairs were used before (`example-tests-mispaired.md`). Feedback only, so no verdict changes; checked by the pairing audit (2024–2025 pairs identical on all 74 parts; on the 2026 pages all 18 accepted programs with a paired example reproduce it), no model run, as no run is planned | resident: `qwen3.8:27b` (17 GB; 18.2 GB loaded, 100% GPU), `qwen3.6:35b-a3b` (35.5B MoE, 22.6 GB, unmeasured). The ~40 GB class fits on paper; none pulled or measured | bring-up 2026-10-12; **Python 3.11.16** (m2max-32 ran 3.14) and a newer Ollama and macOS than every row below, so the first run was a `qwen3.8:27b` calibration on d4–7 at `--trials 3`: **23/24 against the M2 Max's 16/16, about 2.3× faster** (`m5pro-calibration-qwen38-d4-7.md`) |

## Which models fit each machine (measured)

**m1-16 — fits & works** (Q4_K_M unless noted): `qwen2.5-coder:7b` (4.7 GB), `qwen3.5:9b` (6.6 GB),
`gemma4:12b` (7.6 GB), `phi4` (9.1 GB, tight), plus the small early-pool coders (`deepseek-coder:6.7b`,
`llama3.1:8b`).

**m1-16 — does NOT work** (swaps / incompatible; removed): `qwen2.5-coder:32b` (19.9 GB, swaps),
`qwq:32b` (19.9 GB, swaps), `llama3.3:70b` (42.5 GB, swaps), `qwen3-coder-next` (80B MoE, 51.7 GB,
swaps), `deepseek-r1:14b` (9 GB — *fits* but reasoning-native: ignores `think=false`, over-reasons,
inline `<think>` format incompatible with the pipeline). **These are the models to try on m2max-32.**

## Results (machine × model × config → solve rate)

> **Every row dated before 2026-10-13 is a legacy-context result:** Part 2s were posed without
> the Part 1 statement (`dev/progress/part2-prompt-omits-part1.md`). They reproduce with
> `problem_context=legacy,analysis_temperature=model_default`. Rows run under the new default
> are marked `ctx=aoc` in the config column and are not comparable with the legacy rows: there a
> Part 2 is attempted only in trials that solved Part 1, and its rate is over those trials.

> **Fingerprint note (2026-08-20):** adding the `efficiency_feedback` field to `SolverConfig`
> changed every config hash — the k3 settings recorded as `bb22870d2a6d` in earlier findings now
> hash to `ea658112193a`. Nothing about those runs changed: `efficiency_feedback=False` is exactly
> the behaviour they had, so they remain valid baselines. Only the hash moved. Fingerprints identify
> a *config space*, and that space genuinely grew.

All 2024, temperature 0.7 unless noted; "samp" = `samples_per_model`; "tk-off" = `enable_thinking=false`.

| machine | model (Q4_K_M) | config | problem set | trials | solved | rate | source |
|---------|----------------|--------|-------------|--------|--------|------|--------|
| m1-16 | qwen2.5-coder:7b | default samp1 | d1–3 | 5 | 12/30 | 40% | `baseline-2024-d1-3.md` |
| m1-16 | qwen2.5-coder:7b | samp1 | d1–3 | 3 | 7/18 | 39% | `milestone-e-self-consistency.md` |
| m1-16 | qwen2.5-coder:7b | **samp3** | d1–3 | 3 | 11/18 | **61%** | `milestone-e-self-consistency.md` |
| m1-16 | qwen2.5-coder:7b | samp1, robust extraction | d1–3 | 5 | 13/30 | 43% | `milestone-d-extraction.md` |
| m1-16 | qwen2.5-coder:7b | samp1, error diagnostics | d1–3 | 2 | 6/12 | 50% | `milestone-d-error-categories.md` |
| m1-16 | qwen2.5-coder:7b | tk-off samp1 (comparison arm for the 9b row) | d1–7 | 1 | 2/14 | 14% | `reasoning-model-9b.md` |
| m1-16 | qwen3.5:9b | tk-off samp3, 300 s execution timeout | d4, d5, d6 p2 | 1 | 0/3 | 0% | `9b-timeout-investigation.md` |
| m1-16 | qwen2.5-coder:7b | samp3 | d4–7 | 1 | 1/8 | 13% | `scale-2024-d4-7.md` |
| m1-16 | qwen2.5-coder:7b | samp3 | d8–12 | 1 | 2/10 | 20% | `benchmark-2024-d1-12.md` |
| m1-16 | qwen3.5:9b | tk-off samp1 | d1–7 | 1 | 6/14 | 43% | `reasoning-model-9b.md` |
| m1-16 | qwen3.5:9b | tk-off samp1 | d4–7 | 1 | 2/8 | 25% | `model-bakeoff-gemma4-vs-9b.md` |
| m1-16 | qwen3.5:9b | **tk-off samp3** | d4–7 | 1 | 5/8 | **63%** | `9b-confirmation-d4-7.md` |
| m1-16 | gemma4:12b | tk-off samp1 | d4–7 | 1 | 5/8 | 63% | `model-bakeoff-gemma4-vs-9b.md` |
| m1-16 | gemma4:12b | **tk-off samp3** | d4–7 | 1 | 5/8 | **63%** | `gemma4-samp3-confirmation.md` |
| m1-16 | gemma4:12b + qwen3.5:9b | tk-off samp3 **ensemble** | d4–7 | 1 | 5/8 | 63% | `ensemble-samp3-d4-7.md` |
| **m2max-32** | **qwen2.5-coder:32b** | **tk-off samp3** | d4–7 | 1 | **4/8** | **50%** | `m2max-qwen25coder32b-d4-7.md` |
| **m2max-32** | **qwen3-coder:30b** (MoE) | **tk-off samp3** | d4–7 | 1 | **6/8** | **75%** | `m2max-qwen3coder30b-d4-7.md` |
| **m2max-32** | **qwen3.8:27b** (generalist)† | **tk-off samp3** | d4–7 | 1 | **8/8** | **100%** | `m2max-qwen38-27b-d4-7.md` |
| **m2max-32** | **qwen3.8:27b** | tk-off **samp1** | 2024 d8–15 | 1 | 9/16 | 56% | `m2max-qwen38-frontier-scan-d8-15.md` |
| **m2max-32** | qwen3.8:27b | tk-off samp1 | 2024 band d9/11/13/15 | 3 | 9/24 | 38% | `m2max-qwen38-frontier-scan-d8-15.md` |
| **m2max-32** | **qwen3.8:27b** | tk-off **samp1** | **2025** d1–12 | 1 | **16/23** | **70%** | `generality-2025-scan.md` |
| **m2max-32** | qwen3.8:27b | tk-off **samp1 + repair2** (k1) | 2024 d13+d15 band | 3+3 pooled (the k1 run and the band-classify row's d13/d15 cells, same fingerprint) | **10/24** | **42%** | `passk-ab-d13-d15.md` |
| **m2max-32** | qwen3.8:27b | tk-off **samp3, repair0** (parallel3) | 2024 d13+d15 band | 3 | **7/12** | **58%** | `topology-parallel3.md` |
| **m2max-32** | qwen3.8:27b | tk-off **samp3 + repair2** (k3) | 2024 d13+d15 band | 3 | **9/12** | **75%** | `passk-ab-d13-d15.md` |
| **m2max-32** | **qwen3.8:27b** | tk-off **samp1** | **2025** band d2/4/9/10/11 | 3 | 14/30 | 47% | `band-2025-classification.md` |
| **m2max-32** | **qwen3.8:27b** | tk-off **samp3** | **2025** d9/d11 | 3 | **9/12** | **75%** | `passk-replication-2025.md` |
| **m2max-32** | **qwen3.8:27b** | tk-off samp3 **temp 1.0** | 2024 d15 + 2025 d9 | 3 | 5/12 | 42% | `temperature-diversity-negative.md` |
| **m2max-32** | qwen3-coder:30b | tk-off samp3 | 2024 d15 + 2025 d9 | 3 | 3/12 | 25% | `ensemble-precheck-negative.md` |
| **m2max-32** | qwen3.8:27b | tk-off samp3, **targeted feedback** | 2024 d15 + 2025 d9 | 3 | 5/12 | 42% | `targeted-feedback-negative.md` |
| **m2max-32** | qwen3.8:27b | tk-off samp3 **(econ)** | d4–7 | 1 | **8/8** | 100% | `economic-arm-moe-vs-generalist.md` |
| **m2max-32** | qwen3-coder:30b | tk-off **samp12 (econ)** | d4–7 | 1 | **7/8** | 88% | `economic-arm-moe-vs-generalist.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp3, fallback off **(calibration)**‡ | d4–7 | 3 | **23/24** | 96% | `m5pro-calibration-qwen38-d4-7.md` |
| **m5pro-64** | **qwen3.6:35b-a3b** (MoE) | tk-off samp3, fallback off | 2024 d15 + 2025 d9 | 3 | **7/12** | 58% | `arm3-precheck-qwen36-35b.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp3, fallback off‡ | 2024 d15 + 2025 d9 | 3 | 6/12 | 50% | `arm3-precheck-qwen36-35b.md` |
| **m5pro-64** | qwen3.8:27b | tk-off **samp1**, fallback off | 2024 **d16–25** | 1 | **9/19** | **47%** | `m5pro-scan-2024-d16-25.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off | 2024 d16–25 **band** (the 10 misses) | 3 | 4/30 | 13% | `m5pro-band-2024-d16-25.md` |
| **m5pro-64** | qwen3.8:27b | tk-off **samp3**, fallback off | 2024 d19 p1+p2, d20 p1, d16 p2 (k1-vs-k3 cells) | 3 | 8/12 | 67% | `m5pro-passk-2024-d16-25.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off | 2024 d19 p2 only | 20 | 6/20 | 30% | `m5pro-d19p2-power.md` |
| **m5pro-64** | qwen3.8:27b | tk-off **samp3**, fallback off | 2024 d19 p2 only | 20 | 10/20 | 50% | `m5pro-d19p2-power.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc** | 2024 d19 p1 then p2 | 20 | 38/39 (p1 19/20, p2 19/19; 1 not reached) | 97% | `part2-prompt-omits-part1.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc** | 2024 d16, 2025 d9, p1 then p2 | 3 | 8/11 (d16 p1 3/3, p2 3/3; d9 p1 2/3, p2 0/2; 1 not reached) | 73% | `part2-prompt-omits-part1.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d1 p1 then p2 (plumbing check) | 3 | 6/6 | 100% | `example-tests-mispaired.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp3, fallback off, **ctx=aoc, example_tests=page** | 2024 d15 + 2025 d9, p1 then p2 (stopped in its last cell; from the log, GPU shared) | 3 | 10/11 (d15 p1 3/3, p2 3/3; d9 p1 3/3, p2 1/2) | 91% | `part2-prompt-omits-part1.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp3, fallback off, **ctx=aoc, example_tests=page** | 2025 d9 p1 then p2 | 3 | 5/6 (p1 3/3, p2 2/3) | 83% | `part2-prompt-omits-part1.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 15 Part 2s the reference had failed (2024 d6, 9, 11, 13, 14, 17, 18, 20–22, 24; 2025 d2, 4, 10, 11), p1 then p2 | 3 | 72/85 (p1 40/45, p2 32/40; 5 not reached) | 85% | `m5pro-rescan-part2-aoc.md` |
| **m5pro-64** | qwen3.8:27b | tk-off **samp3**, fallback off, **ctx=aoc, example_tests=page** | k1-vs-k3 band: 2024 d9, d14, d17, d24; 2025 d4, d10; p1 then p2 | 3 | 26/36 (p1 18/18, p2 8/18) | 72% | `m5pro-band-k1-vs-k3-aoc.md` |
| **m5pro-64** | gemma4:31b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d1 p1 then p2 (plumbing check) | 3 | 6/6 | 100% | `arm3-precheck-gemma4-31b.md` |
| **m5pro-64** | ornith-1.5:35b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d1 p1 then p2 (plumbing check) | 3 | 6/6 | 100% | `arm3-precheck-ornith-1-5-35b.md` |
| **m5pro-64** | muse-glimmer:30b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d1 p1 then p2 (plumbing check) | 3 | 6/6 | 100% | `arm3-precheck-muse-glimmer-30b.md` |
| **m5pro-64** | ornith-1.5:35b | tk-off **samp3**, fallback off, **ctx=aoc, example_tests=page** | arm-3 entry cells: 2024 d14, d17, d21, d24; 2025 d10 | 3 | 13/25 (d14 p2 3/3; d17 p2, d24 p2 0/3; d21 p1 0/3; 2025 d10 p1 1/3, p2 0/1; 5 not reached) | 52% | `arm3-precheck-ornith-1-5-35b.md` |
| **m5pro-64** | ornith-1.5:35b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d14 p1 then p2 (decider) | 10 | 8/17 (p1 7/10, p2 1/7; 3 not reached) | 47% | `arm3-precheck-ornith-1-5-35b.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d14 p1 then p2 (decider) | 10 | 11/20 (p1 10/10, p2 1/10) | 55% | `arm3-precheck-ornith-1-5-35b.md` |
| **m5pro-64** | gemma4:31b | tk-off **samp3**, fallback off, **ctx=aoc, example_tests=page** | arm-3 entry cells: 2024 d14, d17, d21, d24; 2025 d10 | 3 | 13/27 (d14 p2 1/3; d17 p2, d24 p2, 2025 d10 p2 0/3; d21 p1 0/3; Part 1s 12/12; 3 not reached) | 48% | `arm3-precheck-gemma4-31b.md` |
| **m5pro-64** | muse-glimmer:30b | tk-off **samp3**, fallback off, **ctx=aoc, example_tests=page** | arm-3 entry cells: 2024 d14, d17, d21, d24; 2025 d10 | 3 | 18/28 (d14 p2 3/3; d17 p2 1/3; d21 p1 1/3, p2 1/1; d24 p2, 2025 d10 p2 0/3; 2 not reached) | 64% | `arm3-precheck-muse-glimmer-30b.md` |
| **m5pro-64** | muse-glimmer:30b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d14 p1 then p2 (decider) | 10 | 20/20 (p1 10/10, p2 10/10) | 100% | `arm3-precheck-muse-glimmer-30b.md` |
| **m5pro-64** | muse-glimmer:30b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | portfolio stage A: 14 Part 2s the reference solves (2024 d6, 9, 11, 13, 15, 16, 18, 19, 20, 22; 2025 d2, 4, 9, 11) and their Part 1s, three batches | 3 | 74/82 (Part 2 34/40 reached, 34/42 counting the 2 not reached as failures; Part 1 40/42) | 90% | `arm3-portfolio-test.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d15 p1 then p2 (decider) | 10 | 7/17 (p1 7/10, p2 0/7; 3 not reached) | 41% | `arm3-portfolio-test.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d20 p1 then p2 (decider) | 10 | 18/19 (p1 9/10, p2 9/9; 1 not reached) | 95% | `arm3-portfolio-test.md` |
| **m5pro-64** | muse-glimmer:30b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d20 p1 then p2 (decider) | 10 | 13/17 (p1 7/10, p2 6/7; 3 not reached) | 76% | `arm3-portfolio-test.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page**, child env without `.env` secrets | 2024 d1–2, both parts (plumbing check after `shared/sandbox.py`) | 3 | 12/12 | 100% | ledger 68 → 69 (first verified 2024 d2 p2); Ollama 0.40.11 |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2024 d1 p1 then p2 (pre-run check, venv from `requirements.lock`) | 3 | 6/6 | 100% | `m5pro-d9p2-power-aoc.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page** | 2025 d9 p1 then p2 (power test, k1) | 20 | 20/35 (p1 15/20, p2 5/15; 5 not reached) | 57% | `m5pro-d9p2-power-aoc.md` |
| **m5pro-64** | qwen3.8:27b | tk-off **samp3**, fallback off, **ctx=aoc, example_tests=page** | 2025 d9 p1 then p2 (power test, k3) | 20 | 33/40 (p1 20/20, p2 13/20) | 82% | `m5pro-d9p2-power-aoc.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page, gate_part_two=false** | 2024 d1 p2 only (plumbing check) | 3 | 3/3 | 100% | `m5pro-d9p2-replication.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page, gate_part_two=false** | 2025 d9 p2 only (replication, k1, seven blocks of 5) | 35 | 13/35 | 37% | `m5pro-d9p2-replication.md` |
| **m5pro-64** | qwen3.8:27b | tk-off **samp3**, fallback off, **ctx=aoc, example_tests=page, gate_part_two=false** | 2025 d9 p2 only (replication, k3, seven blocks of 5) | 35 | 16/35 | 46% | `m5pro-d9p2-replication.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page**, 8 GB memory cap | 2024 d1 p1 then p2 (pre-run check after the memory cap; run `20261112T034130Z_m5pro-precheck-memcap`, commit `370ec58`) | 3 | 6/6 | 100% | `dev/results/` (machine row above) |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page**, 8 GB memory cap | 2024 d1 p1 then p2 (pre-run check after running candidates in an empty directory; run `20261112T052037Z_m5pro-precheck-isolation`, commit `1cf5669`) | 3 | 6/6 | 100% | `dev/results/` (machine row above) |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page**, 8 GB memory cap | 2024 d1 p1 then p2 (pre-run check after the CPU-time limit moved 10 s above the timeout; run `20261112T232725Z_m5pro-precheck-cpulimit`, commit `edd1733`) | 3 | 6/6 | 100% | `dev/results/` (machine row above) |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page**, 8 GB memory cap, **network denied** | 2024 d1 p1 then p2 (pre-run check with the network-denying sandbox profile the AoC 2026 runs use; run `20261113T183412Z_m5pro-precheck-sandbox`, commit `ef4c432`) | 3 | 6/6 | 100% | `dev/results/` (machine row above) |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page, gate_part_two=false**, 8 GB memory cap | 2025 d9 p2 only (speed-directed repair, `targeted_feedback` off, seven blocks of 5) | 35 | 8/35 | 23% | `m5pro-d9p2-speed-repair.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, example_tests=page, gate_part_two=false, targeted_feedback**, 8 GB memory cap | 2025 d9 p2 only (speed-directed repair, `targeted_feedback` on, seven blocks of 5; on-b5 and on-b6 rerun after a harness race) | 35 | 12/35 | 34% | `m5pro-d9p2-speed-repair.md` |
| **m5pro-64** | qwen3.8:27b | tk-off **samp3**, **require_oracle=false**, 8 GB memory cap, **network denied**, no answer cached | AoC 2026 d1–12 p1 (nightly, experiment account, commit `ff1d917`) | 3 | 26/36 (first drafts 28/36) | 72% | `aoc2026-results.md`; `dev/results/aoc2026/` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=legacy, require_oracle=false**, 8 GB memory cap, **network denied**, no answer cached | AoC 2026 d1–11 p2, cold arm | 3 | 4/33 (first drafts 6/33) | 12% | `aoc2026-results.md` |
| **m5pro-64** | qwen3.8:27b | tk-off samp1, fallback off, **ctx=aoc, gate_part_two=false, require_oracle=false**, 8 GB memory cap, **network denied**, no answer cached | AoC 2026 d1–11 p2, context arm | 3 | 21/33 (first drafts 20/33) | 64% | `aoc2026-results.md` |

† ran on ollama **0.32.14**; the two rows above ran on 0.32.11. Upgrade verified behaviour-neutral
(6/6 on a 3-trial control, `ollama-0.32.14-runtime-check.md`).

‡ ran on ollama **0.34.4**, Python 3.11.16, with `enable_fallback_models=false` (fingerprint
`d0e67ebf4cee`). The matching `m2max-32` rows had the fallback on and it never fired.

### Headline reads (m1-16)

- **Self-consistency is the biggest orchestration win:** samp1 → samp3 on d1–3 lifts 39% → 61%.
- **Model matters more than the original baseline assumed:** on the hard d4–7 days, `qwen2.5-coder:7b`
  gets 1/8; both `qwen3.5:9b` and `gemma4:12b` reach 5/8. The "7B is too weak past the easy problems"
  was measured, not assumed.
- **gemma4:12b and qwen3.5:9b are co-leaders at 5/8 — a tie, not a gemma4 win** (`gemma4-samp3-confirmation.md`).
  The deciding test (gemma4 samp3 vs the 9b's 5/8) came back **5/8**: gemma4 matched but did not beat
  the 9b, and did not crack d5 p2 / d6 p2. gemma4's edge is *per-draw efficiency* (it reached 5/8 at
  samples=1), not a higher ceiling.
- **Ensemble tested — the 6/8 union did NOT hold** (`ensemble-samp3-d4-7.md`). A combined
  `gemma4:12b|qwen3.5:9b` samp3 run got **5/8**, same as gemma4 alone, at ~2.2× wall. Both models
  fully participated, but neither solved d7 p2 this run: the 9b's earlier d7 p2 "crack" was a
  low-probability draw, not a robust competency, so there was nothing stable for the ensemble to pool.
  Decorrelated-error ensembling pays only when members' distinct solves are *reproducible* — the lever
  for d7 p2 is more samples or a stronger model, not a second same-tier model.
- **Hard ceiling that no m1-16 model has cracked:** 2024 d5 p2 and d6 p2 (d6 p2 is Python-speed-bound
  even with a correct brute force). These are the natural first targets for a stronger model on
  m2max-32.

### Headline reads (m2max-32)

- **The 30B tier did NOT beat 16 GB — `qwen2.5-coder:32b` samp3 got 4/8, *below* the M1's 5/8**
  (`m2max-qwen25coder32b-d4-7.md`). It solved every Part 1 and no Part 2, cracking neither d5 p2 nor
  d6 p2. Its solved set is exactly the M1 leaders' set minus **d4 p2**, where it produced nine
  wrong answers with no convergence — a problem `qwen3.5:9b` (6.6 GB) solves.
- **Size within a generation is not the lever.** A 32B code-specialist from late 2024 loses to 9B/12B
  models from a newer generation on the same set. What lifted 1/8 → 5/8 on the M1 was newer models,
  not bigger ones; scaling the old generation up does not reproduce it.
- **The "efficiency-bound" story needs qualifying.** For this model, d5 p2 failed on **input
  parsing** in all 7 attempts (`invalid literal for int(): '93|48'`) — it never reached an
  algorithm, let alone a slow one. Two of five d7 p2 attempts died the same way. Only d6 p2 still
  fits the timeout narrative.
- **`qwen3-coder:30b` (MoE) is the project's best result: 6/8 (75%)** — the first capability gain any
  hardware or model change has bought (`m2max-qwen3coder30b-d4-7.md`). It **cracked d5 p2, which no
  model or config had ever solved** (+1 ledger entry, now 13), plus d4 p2 and d7 p2 that the dense
  32B missed — in **39 min vs the 32B's 2h12m**.
- **Generation beats size, under a controlled comparison.** Same machine, runtime, config, problem
  set and day: the *smaller* 18 GB MoE scored 6/8 where the 19 GB dense 2024-generation model scored
  4/8, at 3.4× less wall-clock. Read "model capability" as *generation*, not parameter count.
- **"d5 p2 / d6 p2 are efficiency-bound" is retired.** The winning d5 p2 solution is a Kahn's-
  algorithm topological sort — a *better algorithm*, not a faster one. d6 p2 is now the only
  uncracked problem on the set, and even it failed via immediate `TypeError`s (6/6), not timeouts.
- **Failure style differs by model and it matters:** the dense 32B produced 27 confidently-wrong
  answers vs 5 errors; the MoE produced 4 wrong vs 11 crashes. For a proposer–verifier loop, crashes
  are the cheaper failure — detectable, and they carry an actionable traceback into repair.
- **Cross-model parsing trap:** day 5's two-section input (`a|b` rules, blank line, `1,2,3` updates)
  broke *both* models — the 32B on `'93|48'` (7/7 attempts, d5 p2), the MoE on `'75,47,61,53,29'`
  (3/4 attempts, d5 p1). Model-independent, and attackable by prompt/harness — a real orchestration
  lever rather than a capability wall.
- **`qwen3.8:27b` swept the set 8/8 (100%) — d4–7 is now retired as a capability instrument**
  (`m2max-qwen38-27b-d4-7.md`). It cracked **d6 p2, the last problem nothing had ever solved**
  (ledger now 14). Per-attempt it is in a different league: **20/24 = 83%** of its candidates verify,
  against the MoE's 45% and the dense 32B's 22%.
- **The generation ladder is monotonic, and runs backwards to size:** 19 GB dense 2024 specialist
  4/8 → 18 GB MoE newer specialist 6/8 → **17 GB dense 2026 *generalist* 8/8**. The winner is the
  smallest and is not a coder, so the effect is general model quality, not code specialization.
- **Strongest pass@k evidence to date:** attempt ordering gives **pass@1 = 6/8, pass@3 = 8/8**, and
  the two problems sampling bought were **d5 p2 and d6 p2 — the two hardest on the set**. Easy
  problems solved 3/3, where extra draws add nothing. Exactly the predicted shape, now replicated
  across two models and two architectures. Still not the controlled A/B.
- **Cost caveat:** Qwen3.8 is the *slowest* (2h 40m vs the MoE's 39 m). Best capability, worst
  wall-clock; the MoE remains the efficient choice per unit compute.
- **THE FINDINGS GENERALISE — first out-of-sample year.** `qwen3.8:27b` on **AoC 2025 d1–12**
  (never measured) scored **16/23 (70%)**, adding **16 verified solutions → ledger 41**
  (`generality-2025-scan.md`). A real frontier exists out of sample; the **Part 1/Part 2 cliff
  recurs** (83% vs 55%, six of seven misses are Part 2s); and **day 9 fell in both years**, both
  times by computing wrong answers rather than crashing. *(2026-11-08: the cliff and the day-9
  failures were measured with Part 2 posed without its Part 1 statement; under the corrected
  prompts the cliff is not established, `dev/progress/m5pro-rescan-part2-aoc.md`.)*
- **THE CENTRAL CLAIM REPLICATES OUT OF SAMPLE.** k1→k3 on the 2025 band: **d9 p1 25%→100%** and
  **d11 p2 25%→100%** (1 of 4 pooled with the scan, as the Fisher test counts it), while the wall (d9 p2) held at 0 and the control (d11 p1) stayed 100%
  (`passk-replication-2025.md`). Stronger than a 2024 repeat because **2025 was the unfavourable
  venue** — its frontier is bimodal (4 reliable / 2 sometimes / 4 walls vs 2024's 5-of-8
  near-misses), flagged in advance as working against sampling. It replicated anyway.
  *(2026-11-08: measured under the defective Part 2 prompt. Under the corrected prompts three
  drafts gave no measurable lift over one, and the 2025 "walls" were mostly solved;
  `dev/progress/m5pro-band-k1-vs-k3-aoc.md`, `m5pro-rescan-part2-aoc.md`.)*
- **A standing boundary with one confirmed member:** **2025 d9 p2 (0/10; 0/22 across three models by 2026-10-12)** resists every
  configuration tried — k ∈ {1,3}, repair ∈ {0,2}, temperature ∈ {0.7,1.0}. *(Corrected 2026-08-20:
  2024 d15 p2 was listed here as a second wall at "0/11". It is not — it has solved **2 of 16**
  times (~12%). Neither problem has ever timed out; both fail by wrong answers and crashes.
  `dev/progress/CORRECTION-d15p2-is-not-a-wall.md`.)* *(Corrected 2026-10-31: with the Part 1
  statement in the prompt the reference solves 2025 d9 p2 in 3 of 5 trials, and 9 of its 12
  failed attempts timed out, so it is neither a wall nor free of timeouts;
  `dev/progress/part2-prompt-omits-part1.md`.)*
- **Temperature is NOT the lever (negative result).** 0.7 → 1.0 at k3 moved neither wall and slightly
  hurt a working problem: **6/12 → 5/12** (`temperature-diversity-negative.md`). Parameter-level
  diversity perturbs tokens within an approach; these failures appear to need **strategy-level**
  diversity (prompt for a different algorithm, or a different model) — untested.
- **Caveat on the 2025 scan: 70% vs 2024's 56% is set composition, not a year difference** —
  2025 d1–12 includes the easy early days, 2024 d8–15 does not. The *structure* transfers; the
  rate is not comparable.
- **Ledger 54** by the end of the M2 Max runs (`solutions/README.md`; 69 now), oracle-clean
  throughout.

### Headline reads (m5pro-64)

- **2025 d9 p2, registered speed-directed repair, one draft: `targeted_feedback` off 8/35 → on
  12/35** (`m5pro-d9p2-speed-repair.md`). One-sided Fisher p = 0.21: inconclusive. The gap is in
  first drafts (4 → 10), which the flag does not touch; repair rescued 4 trials off and 2 on, and
  none of 43 repairs after a timeout or memory-cap stop solved. Blocks on-b5 and on-b6 were rerun
  after a harness race (2/5 each, as the originals); the figures count the rerun.
- **2025 d9 p2, registered replication, every trial posed Part 2 with the verified Part 1
  program: k1 13/35 → k3 16/35** (`m5pro-d9p2-replication.md`). One-sided Fisher p = 0.31: not
  re-established. Drafts were correct 20% of the time (28/140), which predicts 49% at k3 against
  a measured 46%: the draws were independent again; the prediction had assumed 27%.
- **The arm-3 decider: `muse-glimmer:30b` 10/10 against the reference's 1/10 on 2024 d14 p2**
  (one-sided Fisher p = 0.0001, `arm3-precheck-muse-glimmer-30b.md`). Stage A then found no cell
  where the reference's lead held at 10 trials, so no ensemble was run (`arm3-portfolio-test.md`).
- **The "sometimes" band under the corrected harness: k1 9/19 → k3 11/21**, no measurable lift;
  the cells split into solved by nearly every draft or nearly none (`m5pro-band-k1-vs-k3-aoc.md`).
- **13 Part 2s the reference had failed, rescanned with the Part 1 statement: 2/53 → 29/37**
  single-draft trials (`m5pro-rescan-part2-aoc.md`). Selected on prior failure, and two smaller
  settings changed alongside; the controlled test is the next line.
- **2024 d19 p2 with only the context changed: 6/20 → 19/19** single drafts, 20 trials each, same
  machine, a day apart; one-sided Fisher p = 2.6e-6 (`part2-prompt-omits-part1.md`).
- **2025 d9 p2 at 20 trials per arm, corrected harness: k1 5/15 → k3 13/20** over trials that
  reached Part 2 (`m5pro-d9p2-power-aoc.md`). One-sided Fisher p = 0.065: inconclusive under the
  registered readings. First drafts were correct 27% of the time (20/75), which predicts 61% at k3
  against a measured 65%: the draws behave as independent, as on d19 p2. k1 lost five trials to
  Part 1; k3 lost none.
- **The reference model reproduces on the new runtime: `qwen3.8:27b` 23/24 on d4–7 over three
  trials**, against 16/16 on the M2 Max (`m5pro-calibration-qwen38-d4-7.md`). The one miss is d6 p2,
  the set's hardest problem, which verified only 3 of 6 draws on the M2 Max. Excluding it, 90% of
  attempts verify on both machines.
- **About 2.3× faster at the same token volume:** 4,383 s per trial against 9,602–11,112 s.
- **Limit:** this rules out a gross regression, not a small one. A frontier comparison that turns on
  a few points should re-run its `qwen3.8:27b` baseline here.
- **`qwen3.6:35b-a3b` solves the same problems as the reference on the arm-3 targets: 7/12 against
  6/12, same machine** (`arm3-precheck-qwen36-35b.md`). Entry criterion not met, ensemble not run —
  a third failure at the entry condition, this time by redundancy, not domination.
- **It did so in about a third of the wall-clock** (4,590 s against 13,236 s) with no token penalty
  (221k against 230k per solve). Observed on four problems, not tested.
- **2025 d9 p2 is now 0 of 22 problem-trials across three models.** *(Corrected 2026-10-31:
  3 of 5 at three drafts with the Part 1 statement, `dev/progress/part2-prompt-omits-part1.md`.
  2026-11-11: 31 of 58 three-draft trials across three runs, `m5pro-d9p2-replication.md`.)*
- **A frontier exists on 2024 d16–25 too: 9/19 (47%) on a single-sample scan**
  (`m5pro-scan-2024-d16-25.md`), +9 verified solutions → ledger **52**. **Part 1 8/10, Part 2 1/9**
  — the widest Part 1/Part 2 gap of the three scans. The harness printed 9/20 because it scored a
  nonexistent d25 p2 as a miss; fixed the same day (`final-day-no-part2.md`).
- **The d16–25 band is bimodal: 2 "sometimes", 8 at 0/4** (`m5pro-band-2024-d16-25.md`). d20 p1
  3/4 and d19 p2 1/4, pooled with the scan. Ledger **54**. Two of the three classified bands are
  now bimodal, so 2024 d8–15 (5 of 8 "sometimes") looks like the favourable exception.
  *(2026-11-08: measured under the defective Part 2 prompt. Under the corrected prompts the
  reference solves d16, d18, d20 and d22 p2 3 of 3 and d17 p2 sometimes, and `muse-glimmer:30b`
  solved d21; `m5pro-rescan-part2-aoc.md`, `part2-prompt-omits-part1.md`,
  `arm3-precheck-muse-glimmer-30b.md`.)*
- **k1 vs k3 on that band: all four cells as registered, on thin evidence**
  (`m5pro-passk-2024-d16-25.md`). d19 p2 1/4 → 2/3, d20 p1 3/4 → 3/3, the wall d16 p2 0/4 → 0/3,
  control 3/3. One informative problem at n=3 (Fisher p 0.37), and one of its two solves came
  through repair, not the extra draw. d16 p2 gave the same wrong answer in 13 of 13 first drafts.
  *(Corrected 2026-10-13: with the Part 1 statement in the prompt d16 p2 went 3 of 3,
  `part2-prompt-omits-part1.md`.)*
- **d19 p2 at 20 trials per arm: 6/20 → 10/20** (`m5pro-d19p2-power.md`). Both registered
  predictions held; p = 0.17 alone, 0.095 pooled with the earlier draws. First drafts are correct
  20% of the time (16/80), which predicts 49% at k3 against a measured 50%: the draws behave as
  independent. Repair converted 1 of 52. First runs with real repair cost: about a quarter of a
  draft.

## What to run on m2max-32 (the next machine)

*Done 2026-08-15 to 08-23: all three ran (rows above), and `qwen3.8:27b` solved d5 p2 and d6 p2.
Kept as the plan that was run; current open items are in `dev/progress/checkpoint.md`.*

> **Running on the M2 Max? Start with `dev/benchmarks/m2max-handoff.md`** — full operational handoff
> (setup, exact commands, the pass@k thesis-test design, and the gotchas). The summary below stands.


The point of 32 GB is the model tier that swamps 16 GB. Suggested first runs, all at samp3, d4–7
(directly comparable to the m1-16 rows above):

1. `qwen2.5-coder:32b` (Q4, ~20 GB) — the code-specialized 32B the M1 couldn't hold.
2. `qwen3-coder:30b` (MoE, ~18 GB — the tag for Qwen3-Coder-30B-A3B; confirmed to pull fine,
   2026-08-15) — the current-gen local coder leader that needs the headroom.
3. Re-run `gemma4:12b` / `qwen3.5:9b` samp3 there too, to separate *machine speed* from *model
   capability* (same model, more RAM → faster, same solve rate expected).

The decisive question for m2max-32: does a bigger model crack **d5 p2 / d6 p2**, which every 16 GB
model failed?

## Reproduce (same on any machine)

```
# self-consistency A/B (d1-3)
venv/bin/python experiment.py --problems 2024:1-3 --trials 3 \
  --config "name=samp1,models=<MODEL>,temperature=0.7,samples_per_model=1" \
  --config "name=samp3,models=<MODEL>,temperature=0.7,samples_per_model=3"

# hard-days capability run (d4-7, the cross-machine comparison set)
venv/bin/python experiment.py --problems 2024:4-7 --trials 1 \
  --config "name=<MODEL>-samp3,models=<MODEL>,temperature=0.7,samples_per_model=3,enable_thinking=false"

# verify every recorded solution against the oracle
venv/bin/python dev/verify_solutions.py
```

Add `enable_thinking=false` for reasoning models (qwen3.5, etc.) or they over-reason and never emit
code. Rows recorded before 2026-10-13 reproduce only with
`problem_context=legacy,analysis_temperature=model_default,example_tests=parser` (see `AGENTS.md`). The AoC 2026 context test's cold arm (`aoc2026-p2-cold`) recorded `example_tests=page` but ran with the parser's pairs; it reproduces with `example_tests=parser`. Record wall clock alongside solve rate — on a faster machine the same model should keep its
solve rate but run quicker; a *capability* gain shows up only as more problems solved.
