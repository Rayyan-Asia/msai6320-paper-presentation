# Handoff: MSAI6320 NLP paper presentation (primary) and project

Last updated: 2026-12-05 15:47 · Branch: main · HEAD: see git log · Windows 11 laptop (RTX 3060 6 GB, 32 GB RAM) · experiment finished

## Instructions for the new session
Read this whole file, then the files under "Read first". Check that the repository matches "Current state" (it may have changed since). Tell the user in a few lines where things stand, then carry on with "Resume here" without waiting to be asked, unless it is marked as waiting on the user.

This is the primary handoff. The separate project repo has its own: `/Users/Rayyan/Documents/Masters/NLP /Research/msai6320-project/HANDOFF.md`. The parent folder `Research/` is not a git repository. Note the space in the folder name `NLP ` (quote paths).

## Objectives
Course MSAI6320 (NLP), instructor Dr. Ahmed Shawahna, team of two students.
- **Presentation (5%)**, this repo: Apple paper *The Illusion of Thinking* (arXiv 2506.06941). Self-contained Jupyter Notebook used as the slides, about 20 minutes live, submitted with all supporting files through ITC no later than the presentation date. Required sections: introduction, methodology (with math), figures with attribution, implementation/demo or code walkthrough, critical analysis.
- **Project (40%)**, other repo: reproduce the email politeness paper and add a contribution.
- Rest of grade: 4 assignments 20%, midterm 35%.
- Constraint: runs on the user's laptop or Google Colab (the user mentioned a Colab Pro account).

## Resume here
Work continues on the user's Windows laptop. Paths in this file that start with `/Users/Rayyan` are on the Mac.
1. The experiment is finished (160/160 main runs, 2026-12-05 13:30). Do not rerun models; analyse `results/export/`.
2. A draft of `presentation.ipynb` exists (38 cells, runs end to end in a fresh venv). The user and teammate need to review it, fill in names and date, click through the replay controls in Jupyter, and time a ~20 minute run-through.
3. Remaining unchecked items in `AGENTS.md`: approval, date, official-code check, timing, ITC submission.

Waiting on the user: presentation date, both presenters' names, paper approval. The user also said on 2026-12-05 that they wanted "two things" and has described only the replication; ask about the second.

## In progress
Review of the notebook draft by the team. Nothing is running.

<!--progress-->
Checkpoint 2026-12-05 15:47: All 160 main runs finished (2026-12-05 13:30). Further cut-off retries were skipped.

```
160/160 runs
4B thinking                  n1:5/5 n2:5/5 n3:5/5 n4:2/5(cut 3) n5:0/5(cut 5) n6:0/5(cut 4) n7:0/5(cut 2) n8:0/5(cut 3)
4B instruct (no thinking)    n1:5/5 n2:5/5 n3:4/5 n4:2/5(cut 1) n5:2/5(cut 1) n6:0/5(cut 3) n7:0/5(cut 3) n8:0/5(cut 5)
8B thinking on               n1:5/5 n2:5/5 n3:5/5 n4:5/5 n5:2/5(cut 1) n6:0/5(cut 4) n7:0/5(cut 5) n8:0/5(cut 3)
8B thinking off              n1:5/5 n2:0/5 n3:3/5 n4:0/5 n5:0/5(cut 1) n6:0/5(cut 2) n7:0/5(cut 2) n8:0/5(cut 1)
```

- All 160 main runs finished on 2026-12-05 at 13:30. Solved out of 40 (1-8 disks, 5 trials): 8B thinking on 22, 4B instruct (no thinking) 18, 4B thinking 17, 8B thinking off 8.
- Same weights, thinking switched (8B): at 1-4 disks thinking on solved 20/20 and thinking off 8/20 (5/5, 0/5, 3/5, 0/5). At 5 disks 2/5 against 0/5.
- No model solved any run with 6, 7 or 8 disks under the 12,000-token cap.
- Many failures are cut-offs: runs hitting the cap were 17 (4B thinking), 13 (4B instruct), 13 (8B thinking on) and 6 (8B thinking off). The paper allows 64,000 tokens, so these do not show the paper's collapse.
- 8B with thinking off usually answered briefly and wrongly at small sizes (about 300 tokens on average at 2 disks, 0/5).
- 4B thinking at 5 disks with a 32,000 cap: all 5 trials rerun, none cut off, 0/5 solved. So at 5 disks that failure is not explained by the 12,000 cap. 6-8 disks were not retried.
- At 4 disks the 4 retried 4B cases solved, but each under 12,000 tokens: a different sample despite the same seed. Do not report 4 disks as 5/5.
- At 5 disks the 4B instruct model (2/5) did better than the 4B thinking model (0/5). They are separately trained models and the sample is small.
- qwen3:4b ignores think=False, so the 4B non-thinking comparison uses qwen3:4b-instruct.
- Of 54 unsolved main runs that gave a final move list, 51 made an illegal move and 3 were legal but stopped short of the goal.
<!--/progress-->

Run history (2026-12-05): started 01:41; 4B thinking done 03:10; 4B instruct done 04:22; 4B retries up to 5 disks done 06:02; 8B 3 trials done 10:25; 8B top-up done 13:30 (`ALL FINISHED`). Later retries were skipped.

## Done
- Paper candidates searched and compared; the user chose the Apple paper for the presentation and the email politeness paper for the project. The earlier `candidate_papers.md` and `comparison.md` were deleted by the user.
- Two public GitHub repos created, local folders initialised, files and `AGENTS.md` pushed. Verified by `git fetch` and `git status` on 2026-12-04: both clean and level with `origin/main` (before the HANDOFF.md files were written).
- Read the lecture recording page in Notion for presentation guidance and added a scope section to this repo's `AGENTS.md`.
- Added third-party puzzle code (NeurometricAI/illusion-of-thinking, Apache-2.0, unmodified) in `third_party/`, `experiments/run_hanoi.py`, `requirements.txt` and `WINDOWS_SETUP.md`. Dry run (optimal solver instead of a model) and plotting verified on the Mac; not tried on Windows or with Ollama. The run script joins multi-line move lists because the upstream parser only reads one line.
- (Before 2026-12-05) no notebook or README content had been written.
- 2026-12-05, Windows: `.venv` (Python 3.12.10), requirements installed, dry run passed, short real run with default server settings solved 6/6 (1-3 disks, 1 trial). Those rows were discarded because of the thinking-switch problem below and different server settings.
- Added `--think {both,on,off}` and a `seconds` column to `experiments/run_hanoi.py`; added `experiments/run_overnight.py` and `experiments/build_page.py`; `.gitignore` now excludes `.venv/`, `__pycache__/`, `.handoff/`.
- Installed Ollama 0.40.21 (portable zip, checksum verified, `%LOCALAPPDATA%\Programs\Ollama`) and pulled `qwen3:4b`, `qwen3:4b-instruct`, `qwen3:8b`.
- Both 4B main grids and the 4B retries up to 5 disks completed (numbers in the checkpoint block above).
- Added `experiments/scoring.py` (one offline scoring rule; fixed one correct instruct answer at 2 disks that the live script mis-read; raw CSVs keep live scores) and `experiments/export_results.py` (`results/export/`: all runs, summary, prompts, environment, figures, README). `results/preliminary/` keeps the early 6-run test.
- Results page has a "How this differs from the original paper" table on its Results tab.
- Notebook draft `presentation.ipynb`: five required sections with slide metadata, paper Figures 3, 4, 6 with attribution, own simulator/validator, results embedded in a hidden data cell, replay (ipywidgets), optional live demo switched off (`RUN_LIVE`; never run with `True`). It was generated once by a session scratch script; edit the notebook directly from now on.
- Checked for the notebook: the third-party Tower of Hanoi prompt wording matches the paper's appendix A.2.1 (read and compared by eye; "botton" typo). Paper inconsistency noted: first failure at N=8 is ~move 40 (15%) in A.1 and ~move 50 (20%) in A.6.
- Outside critique: A. Lawsen, arXiv:2506.09250v2, https://arxiv.org/abs/2506.09250 (read through a fetch agent's summary of the HTML; check quotes and numbers against the source before presenting).
- Full run finished: 160 main runs and 10 retries. Added `results/export/moves.json` (per-run move lists) and a Replay tab on the results page; all 170 replays agree with the scores (checked in a headless browser and by script).
- Of 54 unsolved main runs that gave a final move list, 51 contain an illegal move and 3 are legal but stop short of the goal.

## Decisions and reasons
- Presentation paper: Apple (easiest to understand and demo). Project paper: email politeness. This replaced earlier plans to use one paper for both (which is allowed).
- Presentation scope is light, per the instructor's lecture Q&A: cover problem, previous approaches, proposed solution, contributions, results. Implementation is encouraged but optional; implementing a small key piece is enough; no need to match paper numbers; improvement/contribution belongs to the project. The notebook format and five sections come from the assignment email and still apply.
- A Colab-scale experiment with small models must be framed as "do the regimes appear in small models?", not as a replication.
- `qwen3:4b` cannot disable thinking: with `think=False` the reply was about 10k characters of reasoning in the answer field (verified in traces). So the 4B comparison is `qwen3:4b` vs `qwen3:4b-instruct` (different training, not the same weights). `qwen3:8b` does honour the switch (tiny test: no thinking text with off, 1856 characters with on).
- Using system RAM: `qwen3:8b` runs about 64% GPU / 36% CPU+RAM at 16k context (about 14 tok/s on a tiny prompt).
- Server settings `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_NUM_PARALLEL=1`: moved `qwen3:4b` from 79% to 100% on GPU; observed about 74 tok/s on a 2-disk run vs about 36 before.
- Kept the setup guide's 16384 context, 12000 output tokens, temperature 0.6.
- Keep-awake is done by the runner process, without changing the power plan (sleeps after 2 h on AC otherwise). It does not override closing the lid.
- 12,000-token cap is not from the paper. Verified in `Paper Presentation.pdf` (section 4.1 and appendix): 64,000 output tokens, temperature 1.0, 25 samples per point. Ours: 12,000, 0.6, 5. Do not present our cut-offs as evidence of the paper's collapse.
- 2026-12-05 about 02:13: user said "Keep going" after being offered a higher-cap retry; runner restarted with retry phases (32,000 tokens, 40,960 context, only cut-off cases, into `results/hanoi_retry.*`). Order: 4B thinking, 4B instruct, retry up to 5 disks, 8B 3 trials, 8B top-up to 5, retry 6-8 disks, retry 8B. The late retries may take many hours.

## Dead ends
- `think=False` on `qwen3:4b` (see above).
- On this laptop: `winget` is missing; some PowerShell cmdlets (`Get-FileHash`, `Get-AuthenticodeSignature`) fail to load in Claude Code's shell; `git`, `python` are not on PowerShell/Git Bash PATH consistently (use `.venv\Scripts\python.exe`; git works in Git Bash).
- Restarting Ollama immediately after killing it once failed with "port already in use"; retrying a moment later worked.

## User preferences and corrections
- 2026-12-05 about 08:00: the user chose to skip the remaining retries (6-8 disks and 8B). `results/skip_retries` makes retry phases exit at once; they were also removed from `run_overnight.py`. This replaces the earlier phase order above. Remaining: finish 8B with 3 trials, then top up to 5.
- 2026-12-05: the artifact must state the deviations from the paper and that they are due to hardware limitations. Done on the Results tab, with temperature, scope, code and model-pairing differences honestly marked as not (only) hardware. Keep this in the notebook too.
- Use English (the user interrupted to ask this after pasting Arabic team notes).
- The user asked for work to be committed and pushed to these two repos when AGENTS.md files were added/updated. Ask before pushing anything new of a different kind.
- `AGENTS.md` is the point of reference for pending items: each repo's file covers only its own work. Tick items off there as they are done.
- The user explicitly asked for the Apple PDF and the project notes to be pushed to the public repos (after being warned).
- Do not spawn subagents unless asked.
- 2026-12-05: asked to run overnight, keep the handoff and artifact updated as it goes, put results in a tab of the artifact, and make use of the 32 GB RAM.
- 2026-12-05: the user asked to commit and push changes and results as the work goes, so the GitHub repo stays in sync (said during the replication in this repo).

## Open questions
- Scheduled presentation date (unknown; may be close, it is now December).
- Has the instructor approved the Apple paper, and was it registered on the course sheet? The registration deadline was 2026-11-08.
- Is the project paper confirmed with the instructor and teammate?
- Should teammate be added as a collaborator on the repos? (Asked, not answered.)

## Current state
- Code, handoff, results and the results page source (`results/progress.html`) are committed and pushed to `origin/main` at each checkpoint; the newest runs may be local only. Repo is public. Push auth: this repo's local git config uses `gh auth git-credential` over HTTPS.
- Running: the experiment runner has exited. The Ollama server may still be running (started from a session scratch folder); safe to close.
- `gh` is logged in as `Rayyan-Asia` (git protocol SSH, but no working SSH key here; the repo was cloned over HTTPS).

## Research and results
**Apple paper (read: abstract, introduction, parts of the setup; not all 39 pages).** Four puzzles: Tower of Hanoi, Checker Jumping, River Crossing, Blocks World. Checks final answers and reasoning traces with simulators. Claims: accuracy collapse beyond a complexity threshold; reasoning tokens rise then fall; three regimes (standard models better at low complexity, reasoning models at medium, both fail at high). Models include Claude 3.7 Sonnet thinking/non-thinking, DeepSeek-R1/V3, o3-mini. Public rebuttals exist (from background knowledge, not checked in this work; find and cite them before using in critical analysis).

**Feasibility (judgement, not tested).** Simulators are roughly 50-100 lines each and run on a laptop. Hanoi at 10 disks needs 1,023 moves, so long generations are the compute cost. Suggested small models: Qwen3 (about 0.6-4B, thinking on/off), DeepSeek-R1-distill 1.5B; 4-8B on Colab Pro L4/A100, vLLM helps. Small models will likely collapse at low complexity.

**Official code.** One web search found no official Apple repository. Other third-party follow-up: https://github.com/11inaki11/Rethinking-The-Illusion-of-Thinking (no license; Gemini/DeepSeek), paper https://arxiv.org/pdf/2507.01231 ; critique https://www.seangoedecke.com/illusion-of-thinking/

**Third-party code used.** https://github.com/NeurometricAI/illusion-of-thinking

**Lecture Q&A.** The Notion transcript is a rough, garbled machine transcript; only the clear parts were used (summarised under "Decisions and reasons"). Full dump saved at `/Users/Rayyan/.claude/projects/-Users-Rayyan-Documents-Masters-NLP--Research/dd12648e-349d-4fe5-bff5-c3ed0a580301/tool-results/mcp-notion-API-retrieve-page-markdown-1795459435598.txt` (may not persist). It can be re-fetched with the `mcp__notion__API-retrieve-page-markdown` tool, using the page id in `.handoff/private-links.md` (local only).

**Email politeness paper.** See the project repo's HANDOFF.md.

**Earlier candidates, not chosen (from search snippets or partial reading).**
- *Mind the Gap* (tokenization in multiple-choice QA, EMNLP 2025): inference only; no code link seen.
- *Calibration Across Layers* (EMNLP 2025): calibration direction in the residual stream.
- *SLM-Bench* (Findings of EMNLP 2025): small-model benchmark.
- *From Tokens to Thoughts* (Shani, Jurafsky, LeCun, Shwartz-Ziv): rate-distortion view of LLM concepts; math-heavy; human categorization datasets released.
- *Beyond Exponential Decay* (arXiv 2505.24187): two-rate error model; no new experiments.

## Links and URLs
Results page
- https://claude.ai/artifact/HwjtbKxvthSLm9iyJmEz3P : "Tower of Hanoi Replication" (private)

Repositories
- https://github.com/Rayyan-Asia/msai6320-paper-presentation : this repo (public)
- https://github.com/Rayyan-Asia/msai6320-project : project repo (public)
- https://github.com/alipanahroshad-oss/email-politeness-corpus : project paper's code/data (named in abstract; not opened)

Course
- https://docs.google.com/spreadsheets/d/1qcoyAGIbIPCTdtdDc6UA6pt2KS2JhYh8 : paper registration sheet
- Lecture recording notes (Neural Networks lecture, includes presentation Q&A): link kept in `.handoff/private-links.md` (local only, not committed)

Papers and datasets
- https://arxiv.org/abs/2506.06941 : The Illusion of Thinking
- https://aclanthology.org/2026.findings-emnlp.22.pdf : project paper PDF (link from AI-generated notes; not opened)
- https://papers.cool/venue/2026.findings-emnlp.22@ACL : listing that confirms the project paper exists
- https://huggingface.co/datasets/ralipanah/email-politeness-corpus : dataset link from the notes; unverified, nothing found by search
- https://arxiv.org/abs/2509.15020 , https://aclanthology.org/2025.emnlp-main.988/ , https://huggingface.co/papers/2509.15020 : Mind the Gap
- https://aclanthology.org/2025.emnlp-main.742 : Calibration Across Layers
- https://aclanthology.org/2025.findings-emnlp.1165/ : SLM-Bench
- https://arxiv.org/abs/2505.24187 : Beyond Exponential Decay

## Artifacts
- **Tower of Hanoi Replication** (private): https://claude.ai/artifact/HwjtbKxvthSLm9iyJmEz3P : tabs Results, Replay, Method, Progress. Static snapshot; its exact source is committed as `results/progress.html`, so it can be opened locally or republished from any machine. Update: edit `results/page_notes.json`, run `experiments/build_page.py`, publish `results/progress.html` as `index.html` to that artifact.
- `AGENTS.md` (this repo) and `msai6320-project/AGENTS.md`: requirements and checklists.

## Read first
- `AGENTS.md`: requirements and the pending checklist.
- `Paper Presentation.pdf`: the Apple paper.
- `../msai6320-project/HANDOFF.md`: only if working on the project.

## Commands
- Export everything (no model reruns): `.venv\Scripts\python.exe experiments\export_results.py` writes `results/export/` (see its README). Run it once more after `ALL FINISHED`, then commit and push.
- Windows, from the repo root. Server (PowerShell): `$env:OLLAMA_FLASH_ATTENTION='1'; $env:OLLAMA_KV_CACHE_TYPE='q8_0'; $env:OLLAMA_NUM_PARALLEL='1'; & "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" serve`
- Overnight run / resume: `.venv\Scripts\python.exe -u experiments\run_overnight.py`
- Rebuild page and print summary: `.venv\Scripts\python.exe experiments\build_page.py`
- Pipeline check: `.venv\Scripts\python.exe experiments\run_hanoi.py --dry-run`
- Mac (earlier): `pdftotext "Paper Presentation.pdf" <scratchpad>/paper.txt`

