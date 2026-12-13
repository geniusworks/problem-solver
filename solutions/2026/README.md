# AoC 2026 solutions

The programs `qwen3.8:27b` wrote for the 19 parts of Advent of Code 2026 that were accepted, in the
registered nightly run of 2026-12-01 to 2026-12-12 (`dev/progress/aoc2026-registration.md`,
results in `dev/progress/aoc2026-results.md`). They were published after the event's last puzzle.

## How they were chosen

For each accepted part, the program is the first trial that solved it, by start time, from the run
records in `accounts/experiment/experiments/` (gitignored), and in that trial the first attempt
whose answer was the accepted one. On Day 3 Part 1 and Day 9 Part 1 no trial ended solved: every
draft failed a worked example, and the accepted answer was posted from the pooled candidates. For
those two the program is the first draft of the first trial that printed the accepted answer.

The programs saved by the run under `accounts/experiment/solutions/` were not used: they were
written before any answer was accepted, and some are not the program that produced it (Day 2
Part 2's prints `None`).

## How they were cleaned

Comments and docstrings were removed, since some quoted the puzzle text. Both Day 2 programs fell
back to the puzzle's worked example when `input.txt` was missing; that line now raises an error
instead. The code is otherwise as the model wrote it. Each program was run against the experiment
account's input before and after cleaning, under the repository's sandboxed runner and overfit
check (`shared/verification.py`), and printed the accepted answer both times.

Day 6 Part 2 keeps three coordinate pairs (`P1`, `P2`, `P3`) that the puzzle states and the
program needs. No file contains example input, puzzle text or a multi-line string.

## Not here

- Day 7, Day 9 and Day 10 Part 2, and Day 12 Part 1: no accepted answer.
- Day 12 Part 2: not reachable without every other star.

## Verified solutions

The answers are the experiment account's; another account has different inputs and answers. To
re-run the check where the account's data is present:

```bash
AOC_ACCOUNT=experiment venv/bin/python dev/verify_solutions.py --dir solutions/2026
```

| Year | Day | Part | Answer | LLM Model | Trial started (UTC) | Trial | Solution File |
|------|-----|------|--------|-----------|---------------------|-------|---------------|
|2026|1|1|39288496|qwen3.8:27b|2026-12-01|Part 1, trial 0, draft 0|solutions/2026/2026_day01_part1.py|
|2026|1|2|102181716|qwen3.8:27b|2026-12-01|Part 2 cold, trial 0, draft 0|solutions/2026/2026_day01_part2.py|
|2026|2|1|3505|qwen3.8:27b|2026-12-02|Part 1, trial 0, draft 0|solutions/2026/2026_day02_part1.py|
|2026|2|2|5869|qwen3.8:27b|2026-12-02|Part 2 with context, trial 0, draft 0|solutions/2026/2026_day02_part2.py|
|2026|3|1|347|qwen3.8:27b|2026-12-03|Part 1, trial 0, draft 0 (trial unsolved)|solutions/2026/2026_day03_part1.py|
|2026|3|2|1579|qwen3.8:27b|2026-12-03|Part 2 with context, trial 0, draft 0|solutions/2026/2026_day03_part2.py|
|2026|4|1|8221|qwen3.8:27b|2026-12-04|Part 1, trial 0, draft 0|solutions/2026/2026_day04_part1.py|
|2026|4|2|1837|qwen3.8:27b|2026-12-04|Part 2 with context, trial 0, draft 0|solutions/2026/2026_day04_part2.py|
|2026|5|1|21013|qwen3.8:27b|2026-12-05|Part 1, trial 0, draft 0|solutions/2026/2026_day05_part1.py|
|2026|5|2|39895704|qwen3.8:27b|2026-12-05|Part 2 with context, trial 0, draft 0|solutions/2026/2026_day05_part2.py|
|2026|6|1|1360|qwen3.8:27b|2026-12-06|Part 1, trial 0, draft 0|solutions/2026/2026_day06_part1.py|
|2026|6|2|46,37|qwen3.8:27b|2026-12-06|Part 2 with context, trial 0, draft 0|solutions/2026/2026_day06_part2.py|
|2026|7|1|14998,12951|qwen3.8:27b|2026-12-07|Part 1, trial 0, draft 1|solutions/2026/2026_day07_part1.py|
|2026|8|1|gvhjrvqpmrhjqpmg|qwen3.8:27b|2026-12-08|Part 1, trial 0, draft 0|solutions/2026/2026_day08_part1.py|
|2026|8|2|qvrmgjqpmgvhjqpr|qwen3.8:27b|2026-12-08|Part 2 with context, trial 0, draft 0|solutions/2026/2026_day08_part2.py|
|2026|9|1|8058812105|qwen3.8:27b|2026-12-09|Part 1, trial 0, draft 0 (trial unsolved)|solutions/2026/2026_day09_part1.py|
|2026|10|1|26040268800|qwen3.8:27b|2026-12-10|Part 1, trial 0, draft 1|solutions/2026/2026_day10_part1.py|
|2026|11|1|27248337|qwen3.8:27b|2026-12-11|Part 1, trial 0, draft 0|solutions/2026/2026_day11_part1.py|
|2026|11|2|207873533846238|qwen3.8:27b|2026-12-11|Part 2 with context, trial 1, draft 0|solutions/2026/2026_day11_part2.py|
