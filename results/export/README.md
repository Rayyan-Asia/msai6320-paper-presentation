# Exported results

Built 2026-12-05 15:47 by `experiments/export_results.py` from saved files. No model needs to be rerun to analyse or plot these.
Runs recorded: 160 main (target 160), 10 retry. All phases finished.

| File | Contents |
|---|---|
| `all_runs.csv` | One row per run: model, thinking, disks, trial, outcome, tokens, seconds, validator message, settings. `solved`/`outcome` are the reporting score (see `experiments/scoring.py`); `live_solved` is what the run script recorded; `detail` is its validator message; `lenient_*` scores the last complete move list |
| `summary.csv` | Per series and disk count: runs, solved, cut off, wrong, accuracy, mean tokens and seconds |
| `moves.json` | One entry per run for animation: move list as `[disk, from_peg, to_peg]` (pegs 0-2, disks 1 = smallest), how many moves are legal, the first error. `source`: `answer` (final list), `answer_unfinished` (list cut off by the cap), `thinking_draft` (a list found only in the reasoning, **not** the model's answer), `none` |
| `prompts.json` | Exact system and user prompt for 1 to 8 disks |
| `environment.json` | Hardware, software versions, model digests, server settings |
| `accuracy`, `output_tokens`, `cut_off_share` (`.png`, `.svg`) | Figures for the main runs |
| `../hanoi_traces.jsonl` | Full answer and thinking text of every main run |
| `../hanoi_retry_traces.jsonl` | Same for the retries |
| `../overnight.log` | Run log with timestamps |
| `../preliminary/` | Early 6-run test with default server settings; shows `think=False` not working on `qwen3:4b`. Do not mix with the main results |

Read with care: small third-party-code run, not a reproduction of the paper (the paper uses a 64,000-token cap,
temperature 1.0, 25 samples per point and much larger models). `cut_off` means the token cap was hit.
