# Handoff: MSAI6320 NLP paper presentation (primary) and project

Last updated: 2026-12-05 about 16:00 · Branch: main · History was rewritten on 2026-12-05; last commit before this handoff update: `eb0ec74` · Written on the Windows 11 laptop (RTX 3060 6 GB, 32 GB RAM), where work continues

Changed since the previous version: notebook draft added; overnight commits squashed; results, links, state and commands brought up to date; private links moved out of this public file.

## Instructions for the new session
Read this whole file, then the files under "Read first". Check that the repository matches "Current state" (it may have changed since). Tell the user in a few lines where things stand, then carry on with "Resume here" without waiting, unless an item is marked as waiting on the user.

**If another clone still has the pre-squash history** (any of the old checkpoint commits after `9548bf1`): do not merge or push it. Run `git fetch`, make sure there is no local work worth keeping, then `git reset --hard origin/main`. A clone that stopped at `9548bf1` or earlier can simply `git pull`.

This is the primary handoff. Related repos have their own (see "Read first"). Paths starting `/Users/Rayyan` are on the user's Mac; paths starting `C:\Users\rayya` are on the Windows laptop. On Windows the clones are under `C:\Users\rayya\Documents\Masters\Fall 2026\` (`NLP\msai6320-paper-presentation`, `NLP\msai6320-project`, `Computer Vision\computer-vision-research`). Quote paths: they contain spaces.

## Objectives
Course MSAI6320 (NLP), instructor Dr. Ahmed Shawahna, team of two students.
- **Presentation (5%)**, this repo: Apple paper *The Illusion of Thinking* (arXiv 2506.06941). Self-contained Jupyter Notebook used as the slides, about 20 minutes live, submitted with all supporting files through ITC no later than the presentation date. Required sections: introduction; methodology (with math); figures with attribution; implementation/demo or code walkthrough; critical analysis. Scope guidance is in `AGENTS.md`.
- **Project (40%)**, repo `msai6320-project`: reproduce the email politeness paper and add a contribution.
- Rest of grade: 4 assignments 20%, midterm 35%.
- Compute: the user's laptops or Google Colab (the user mentioned a Colab Pro account).

## Resume here
1. **Team review of `presentation.ipynb`** (draft). Open with `.venv\Scripts\python.exe -m jupyter lab presentation.ipynb`, run all cells, click through the replay controls (never clicked through in Jupyter), check the wording, especially the critique and "Our assessment" slides.
2. **Waiting on the user:** both presenters' names and the presentation date (placeholders `[name 1]`, `[name 2]`, `[date]` on the title slide), and whether the paper is approved.
3. Check the Lawsen numbers and quotes against https://arxiv.org/abs/2506.09250 (so far read only through an agent's summary).
4. Decide how to present: JupyterLab scrolling, or slides (`jupyter nbconvert --to slides` produced a file; its layout was not looked at). The first cell is a long data blob marked to be skipped and hidden; check it is out of the way in the chosen view.
5. Time a run-through (target 20 minutes; the minutes in the roadmap slide are estimates).
6. Remaining unchecked items in `AGENTS.md`: approval, date, official-code check, timing, ITC submission.
7. **Waiting on the user:** on 2026-12-05 they said they wanted "two things" and described only the replication. The second is unknown; ask.

## In progress
- Notebook draft written, runs end to end, not yet reviewed by the user or teammate.
- Nothing is running (see "Current state").

## Done
Earlier, on the Mac (up to 2026-12-04):
- Paper candidates searched and compared; the user chose the Apple paper for the presentation and the email politeness paper for the project. The earlier `candidate_papers.md` and `comparison.md` were deleted by the user.
- Two public GitHub repos created and `AGENTS.md` pushed. Lecture recording notes read for presentation guidance; scope section added to `AGENTS.md`.
- Added third-party puzzle code (unmodified) in `third_party/`, `experiments/run_hanoi.py`, `requirements.txt`, `WINDOWS_SETUP.md`. Dry run and plotting verified on the Mac.

2026-12-05, Windows laptop, machine setup:
- Installed GitHub CLI 2.106.1 as a portable zip (checksum checked) in `%LOCALAPPDATA%\Programs\GitHub CLI`; its `bin` is on the user PATH (shells opened before that do not see it). Logged in as `Rayyan-Asia`.
- Cloned the three course repos into their class folders (paths above).
- Installed Ollama 0.40.21 (portable zip, checksum verified, `%LOCALAPPDATA%\Programs\Ollama`, on user PATH); pulled `qwen3:4b`, `qwen3:4b-instruct`, `qwen3:8b`.
- Created a global Claude Code skill `/handoff` at `C:\Users\rayya\.claude\skills\handoff\SKILL.md` (manual invocation only; this file was last written with it). It exists on this laptop only.

2026-12-05, replication (finished):
- `.venv` (Python 3.12.10). Added `--think {both,on,off}`, a `seconds` column and `--retry-cutoffs` to `run_hanoi.py`; new `run_overnight.py`, `build_page.py`, `scoring.py`, `export_results.py`.
- Ran 160/160 main runs (01:41 to 13:30, log ends `ALL FINISHED`) and 10 retries. No "failed with code" or traceback in the log.
- Exported everything to `results/export/`, including per-run move lists (`moves.json`). 170 saved runs replayed: 0 disagreements with the scores.
- Results page with deviations-from-paper table and a Replay tab; checked in a headless browser; published (see "Artifacts").
- Notebook draft `presentation.ipynb` (38 cells): five required sections with slide metadata; paper Figures 3, 4, 6 with attribution; own simulator and validator; plots; results embedded in a data cell; replay with ipywidgets; optional live demo switched off (`RUN_LIVE`, never run with `True`). Ran end to end in a fresh venv with 0 errors (13 code cells). It was generated once by a session scratch script; **edit the notebook directly** from now on.
- Updated `README.md`, `requirements.txt` (added jupyterlab, ipykernel, ipywidgets), `AGENTS.md` ticks.
- At the user's request, squashed the 35 overnight checkpoint commits (`865e3a6..f7c4b97`) into `0dc5ebf`; the notebook commit became `eb0ec74`. Force-pushed with lease. The final tree was identical to the pre-squash one (diff empty).

## Decisions and reasons
- Presentation paper: Apple (easiest to understand and demo). Project paper: email politeness. This replaced earlier plans to use one paper for both (which is allowed).
- Presentation scope is light, per the instructor's lecture Q&A (see `AGENTS.md`). Improvement or contribution belongs to the project.
- The small-model run is framed as "what happens with small local models", not a replication of the paper's numbers.
- `qwen3:4b` cannot disable thinking: with `think=False` about 10k characters of reasoning landed in the answer (seen in traces). So the 4B comparison is `qwen3:4b` vs `qwen3:4b-instruct` (separately trained). `qwen3:8b` honours the switch, so it is the same-weights comparison.
- RAM use: `qwen3:8b` runs about 64% GPU / 36% CPU+RAM at 16k context. Server settings `OLLAMA_FLASH_ATTENTION=1`, `OLLAMA_KV_CACHE_TYPE=q8_0`, `OLLAMA_NUM_PARALLEL=1` moved `qwen3:4b` from 79% to 100% GPU.
- Run settings: context 16384, 12,000 output tokens, temperature 0.6, seed = trial (from our setup guide, **not** the paper, which uses 64,000, 1.0, 25 samples).
- Retries at 32,000 tokens (context 40,960) were run for 4B cut-offs up to 5 disks. The user then chose to skip the rest; `results/skip_retries` makes retry phases exit at once.
- Scoring: solved if the live script said so, or if an answer that was not cut off ends in a correct move list the upstream parser missed. This changed one run (4B instruct, 2 disks, trial 1). Raw CSVs keep live scores.
- The notebook embeds its data (compressed) so it is self-contained, and uses its own simulator so the walkthrough does not depend on third-party code. No model is rerun.
- Keep-awake is done by the runner process; it does not override closing the lid.

## Dead ends
- `think=False` on `qwen3:4b` (above). The early 6-run test is kept in `results/preliminary/`; do not mix it with the main results.
- An auto-sync script for checkpoints: the user rejected it ("No dont do a script"); it was stopped and deleted.
- Strict upstream parser mis-scored a correct answer that had `#` comments in a draft; fixed offline in `scoring.py`. A LaTeX-wrapped list that was checked was genuinely illegal.
- Windows gotchas: `winget` is missing; the GitHub CLI MSI failed (error 1603); `Get-FileHash`, `Get-AuthenticodeSignature` and `certutil` were unavailable in Claude Code's PowerShell (used `sha256sum` in Git Bash); `git` is not on PowerShell's PATH in Claude Code (use Git Bash); SSH clone fails with "publickey" (use HTTPS); use `.venv\Scripts\python.exe` rather than bare `python`.
- Bash heredocs collapsed backslashes in Windows paths written to files; use a file-editing tool for such text.
- Restarting Ollama right after killing it once failed with "port already in use"; retrying worked.
- Fetching the Lawsen PDF through the fetch agent was truncated; the v2 HTML worked.

## User preferences and corrections
- **Commit and push replication work in this repo as it goes** (2026-12-05: "so we are always in sync with the remote github repo"), including the handoff and the results page source. Said about this repo only.
- **No auto-sync script.**
- The results page must state the deviations from the paper and that they are due to hardware limitations. Done, with temperature, scope, format filtering, code and model pairing honestly marked as not (only) hardware. The notebook has the same table.
- Skip reruns that are not needed. Export results so nothing ever needs rerunning.
- Report status when asked; give short progress notes during long work.
- Use English (asked after the user pasted Arabic team notes).
- The user explicitly asked for the Apple PDF and project notes to be pushed to the public repos (after a warning). Ask before pushing anything new of a different kind.
- `AGENTS.md` is the point of reference for pending items in each repo; tick items there.
- Do not spawn subagents unless asked. (A web fetch agent was used only to read a public page.)
- In `computer-vision-research` the repo's own files say: no commit or push unless asked, and no AI authorship or co-authorship in commits or PRs. Follow that there.

## Open questions
For the user:
- Presentation date (unknown; it is now December 2026) and presenters' names.
- What was the second of the "two things"?
- Delete the local backup branch `backup/pre-squash-2026-12-05` once happy with the squash?
For the instructor or teammate:
- Is the Apple paper approved and registered on the course sheet? The registration deadline was 2026-11-08.
- Is the project paper confirmed?
- Should the teammate be added as a collaborator on the repos? (Asked earlier, not answered.)

## Current state
- Repos `msai6320-paper-presentation` and `msai6320-project` are **public** (checked 2026-12-05); `computer-vision-research` is public too.
- This repo: `main` level with `origin/main` after this update. Push auth is a repo-local git credential helper using `gh auth git-credential` over HTTPS.
- Local only, not in git: `.venv/`, `.handoff/private-links.md`, `results/dry_run*`, `__pycache__/`, branch `backup/pre-squash-2026-12-05` (old history, tip `180aee5`), Ollama and its models.
- `results/export/environment.json` records a pre-squash commit id; that commit exists only on the backup branch.
- `msai6320-project`: clone clean and level with origin on 2026-12-05; no work done there this session.
- `computer-vision-research`: this clone is **3 commits behind** origin (`e5739d1`, `701d511`, `134592e`, pushed from elsewhere); not pulled.
- Processes: the experiment runner has exited; leftover local preview web servers were stopped. The Ollama server is still running (safe to close). The Playwright browser tool processes belong to Claude Code. No scheduled wakeups or cron jobs.
- Old commit history on GitHub may stay reachable by commit id for a while despite the force push.
- The earlier committed versions of this file contained the results page link and the course registration sheet link. They are removed here but remain in git history.

## Research and results
### Paper (read from `Paper Presentation.pdf`, arXiv v3 dated 2025-11-20)
Read: abstract, introduction, related work, sections 3 and 4, conclusion, limitations, appendix A.1, A.2.1, A.3 and part of A.6. Not read closely: the other puzzles' appendix prompts, A.4, A.5, most appendix figures.
- Setup (4.1, A.3): 64,000 output tokens, temperature 1.0, 25 samples; Claude 3.7 Sonnet thinking/non-thinking, DeepSeek-R1/V3, o3-mini, DeepSeek-R1-Distill-Qwen-32B; samples filtered to the requested format; simulators check each move.
- Claims: three regimes; accuracy collapse; thinking tokens fall near collapse; giving the algorithm does not help; inconsistent first-failure moves; temperature 0 does not remove collapse (R1 keeps 18.2% at N=8 with sampling).
- A.1 answers critics (context limits, sampling, River Crossing N≥6, algorithm result, tools). River Crossing restricted to N<6; Tower of Hanoi to N≤12.
- Inconsistency: first failure at N=8 is "around 40 moves (15%)" in A.1 and "around move 50 (approximately 20%)" in A.6.
- Third-party Tower of Hanoi prompt wording matches appendix A.2.1 apart from a "botton" typo and spacing (compared by eye).

### Outside critique (via a fetch agent's summary of arXiv v2 HTML; verify before presenting)
A. Lawsen, "Comment on The Illusion of Thinking..." (document header "The Illusion of the Illusion of Thinking"), arXiv:2506.09250v2, 2025-06-16. Points: about 10 tokens per move, so a final list fits 64k up to about N=12-13; River Crossing N≥6 with boat capacity 3 is unsolvable; scoring cannot separate "cannot" from "will not enumerate"; solution length is a poor difficulty measure; asking for a Lua program gave high accuracy at N=15 (preliminary, no counts). v2 removed Claude as co-author and corrected sections 4 and 6.

### Our measurements (laptop, Ollama, 1-8 disks, 5 trials, 12,000-token cap)
Solved of 5 for 1..8 disks:

| Series | Solved | of 40 | Cut off | Wrong | Model time |
|---|---|---|---|---|---|
| 4B thinking | 5,5,5,2,0,0,0,0 | 17 | 17 | 6 | 1.47 h |
| 4B instruct (no thinking) | 5,5,4,2,2,0,0,0 | 18 | 13 | 9 | 1.20 h |
| 8B thinking on | 5,5,5,5,2,0,0,0 | 22 | 13 | 5 | 5.38 h |
| 8B thinking off | 5,0,3,0,0,0,0,0 | 8 | 6 | 26 | 2.10 h |

Mean output tokens / seconds per run, 1..8 disks:
- 4B thinking: 696,3073,3626,11153,12000,11993,10610,11184 / 9,41,49,187,204,204,175,187
- 4B instruct: 327,684,2675,7605,7643,11041,11173,12000 / 5,8,35,117,118,184,187,205
- 8B off: 124,317,392,777,2892,5295,5707,3499 / 11,23,28,56,230,426,457,276
- 8B on: 323,981,1350,5096,9257,10782,12000,8997 / 24,72,99,383,725,869,975,719

Reading:
- 8B same weights, 1-4 disks: thinking on 20/20, off 8/20.
- Retries at 32,000: 4 disks 4/4 solved but all under 12,000 tokens (a new sample despite the same seed; do **not** report 4 disks as 5/5). 5 disks: all 5 4B thinking trials finished uncut (11,468-17,242 tokens), 0/5; one instruct retry (7,376 tokens) wrong. 6-8 disks and all 8B cut-offs not retried.
- Of 54 unsolved main runs with a final move list: 51 had an illegal move, 3 were legal but short of the goal.
- Move sources over 170 runs: final answer 129, unfinished list 26, thinking draft only 13, none 2.
- Our collapse is mostly under a small cap with small models; it neither confirms nor refutes the paper. Token trends at high disk counts are flattened by the cap. No per-move timing was recorded.

### Feasibility, other work, candidates (from the Mac sessions)
- One web search found no official Apple code. Third-party follow-up https://github.com/11inaki11/Rethinking-The-Illusion-of-Thinking (no license; Gemini/DeepSeek), paper https://arxiv.org/pdf/2507.01231 ; blog critique https://www.seangoedecke.com/illusion-of-thinking/ . None of these three were checked in the Windows session.
- Lecture Q&A transcript is a rough machine transcript; only clear parts were used.
- Email politeness paper: see the project repo's handoff.
- Candidates not chosen (search snippets or partial reading): *Mind the Gap* (tokenization in multiple-choice QA, EMNLP 2025); *Calibration Across Layers* (EMNLP 2025); *SLM-Bench* (Findings of EMNLP 2025); *From Tokens to Thoughts* (Shani, Jurafsky, LeCun, Shwartz-Ziv); *Beyond Exponential Decay* (arXiv 2505.24187).

## Links and URLs
Private links (results page, course registration sheet, lecture notes) were left out of this public file. They are in `.handoff/private-links.md` (local only; the lecture notes link and Notion page id are in that file on the Mac).

Repositories
- https://github.com/Rayyan-Asia/msai6320-paper-presentation : this repo
- https://github.com/Rayyan-Asia/msai6320-project : project repo
- https://github.com/Rayyan-Asia/computer-vision-research : MSAI6330 research repo
- https://github.com/NeurometricAI/illusion-of-thinking : puzzle code (Apache-2.0, commit `8a71f824cb49a87efad19163beb261d32b7771d0`)
- https://github.com/alipanahroshad-oss/email-politeness-corpus : project paper's code/data (named in abstract; not opened)

Papers and datasets
- https://arxiv.org/abs/2506.06941 : The Illusion of Thinking
- https://arxiv.org/abs/2506.09250 , https://arxiv.org/html/2506.09250v2 : Lawsen comment (PDF at https://arxiv.org/pdf/2506.09250 fetched only partly)
- https://github.com/11inaki11/Rethinking-The-Illusion-of-Thinking , https://arxiv.org/pdf/2507.01231 , https://www.seangoedecke.com/illusion-of-thinking/ : other follow-ups (above)
- https://aclanthology.org/2026.findings-emnlp.22.pdf : project paper PDF (link from AI-generated notes; not opened)
- https://papers.cool/venue/2026.findings-emnlp.22@ACL : listing confirming the project paper exists
- https://huggingface.co/datasets/ralipanah/email-politeness-corpus : dataset link from notes; unverified
- https://arxiv.org/abs/2509.15020 , https://aclanthology.org/2025.emnlp-main.988/ , https://huggingface.co/papers/2509.15020 : Mind the Gap
- https://aclanthology.org/2025.emnlp-main.742 : Calibration Across Layers
- https://aclanthology.org/2025.findings-emnlp.1165/ : SLM-Bench
- https://arxiv.org/abs/2505.24187 : Beyond Exponential Decay

Tools
- https://github.com/cli/cli/releases/tag/v2.106.1 : GitHub CLI release installed
- https://github.com/ollama/ollama/releases/download/v0.40.21/ollama-windows-amd64.zip (checksums: `sha256sum.txt` in the same release)
- https://ollama.com

## Artifacts
- **`presentation.ipynb`** (this repo): the presentation draft.
- **"Tower of Hanoi Replication"** results page (private artifact; link in `.handoff/private-links.md`): tabs Results, Replay, Method, Progress. Source committed as `results/progress.html` (opens locally in a browser). To update: edit `results/page_notes.json` or `experiments/build_page.py`, run it, publish `results/progress.html` as `index.html` to the same artifact. Last published version 1796478831-38df.
- `results/export/` (see its `README.md`): all runs, summary, move logs, prompts, environment, figures. Full model text in `results/hanoi_traces.jsonl` and `results/hanoi_retry_traces.jsonl`.
- Global skill `/handoff` (Windows laptop only).

## Read first
- `AGENTS.md`: requirements, scope guidance, checklist.
- `results/export/README.md`: what the data files hold.
- `presentation.ipynb`: large file (about 1 MB with figures and data); open in Jupyter or read cell by cell.
- `Paper Presentation.pdf`: the paper (39 pages).
- Only if working elsewhere: `HANDOFF.md` and `AGENTS.md` in `msai6320-project` and in `computer-vision-research` (pull that one first).

## Commands
Windows, from the repo root, PowerShell. Verified on this laptop unless marked.
- Open the notebook (untested interactively): `.venv\Scripts\python.exe -m jupyter lab presentation.ipynb`
- Re-execute the notebook: `.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace presentation.ipynb`
- Slides export: `.venv\Scripts\python.exe -m jupyter nbconvert --to slides presentation.ipynb`
- New environment: `py -m venv .venv` then `.venv\Scripts\python.exe -m pip install -r requirements.txt` (a fresh venv made with the existing `.venv` Python worked; `py` itself untested here)
- Re-export data, no model needed: `.venv\Scripts\python.exe experiments\export_results.py`
- Rebuild results page and print summary: `.venv\Scripts\python.exe experiments\build_page.py`
- Ollama server (only for new runs or the live demo): `$env:OLLAMA_FLASH_ATTENTION='1'; $env:OLLAMA_KV_CACHE_TYPE='q8_0'; $env:OLLAMA_NUM_PARALLEL='1'; & "$env:LOCALAPPDATA\Programs\Ollama\ollama.exe" serve`
- Experiment (not needed again; resumes and skips saved runs): `.venv\Scripts\python.exe -u experiments\run_overnight.py`
- Pipeline check without a model: `.venv\Scripts\python.exe experiments\run_hanoi.py --dry-run`
- Undo the squash if ever needed (untested): `git reset --hard backup/pre-squash-2026-12-05` then `git push --force-with-lease`; this also drops commits made after the squash.
