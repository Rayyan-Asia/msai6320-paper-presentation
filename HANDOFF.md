# Handoff: MSAI6320 NLP paper presentation (primary) and project

Last updated: 2026-12-04 · Branch: main · HEAD: 8cecdee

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
Work continues on the user's Windows laptop (NVIDIA RTX 3060, 6 GB). Paths in this file that start with `/Users/Rayyan` are on the Mac; on Windows use the cloned repo.
1. Follow `WINDOWS_SETUP.md`: setup, `--dry-run`, short test, then the full run. No real model has been run yet.
2. Create the `.ipynb` skeleton with the five required sections and load `results/hanoi.csv` into it. Read the methodology and appendix of `Paper Presentation.pdf` properly (only parts read so far); compare its prompts and settings with the third-party code.
3. Then the remaining unchecked items in `AGENTS.md`.

Early on, ask the user for the presentation date and whether the paper is approved.

## Done
- Paper candidates searched and compared; the user chose the Apple paper for the presentation and the email politeness paper for the project. The earlier `candidate_papers.md` and `comparison.md` were deleted by the user.
- Two public GitHub repos created, local folders initialised, files and `AGENTS.md` pushed. Verified by `git fetch` and `git status` on 2026-12-04: both clean and level with `origin/main` (before the HANDOFF.md files were written).
- Read the lecture recording page in Notion for presentation guidance and added a scope section to this repo's `AGENTS.md`.
- Added third-party puzzle code (NeurometricAI/illusion-of-thinking, Apache-2.0, unmodified) in `third_party/`, `experiments/run_hanoi.py`, `requirements.txt` and `WINDOWS_SETUP.md`. Dry run (optimal solver instead of a model) and plotting verified on the Mac; not tried on Windows or with Ollama. The run script joins multi-line move lists because the upstream parser only reads one line.
- No notebook or README content has been written. Both READMEs are GitHub auto-generated stubs.

## Decisions and reasons
- Presentation paper: Apple (easiest to understand and demo). Project paper: email politeness. This replaced earlier plans to use one paper for both (which is allowed).
- Presentation scope is light, per the instructor's lecture Q&A: cover problem, previous approaches, proposed solution, contributions, results. Implementation is encouraged but optional; implementing a small key piece is enough; no need to match paper numbers; improvement/contribution belongs to the project. The notebook format and five sections come from the assignment email and still apply.
- A Colab-scale experiment with small models must be framed as "do the regimes appear in small models?", not as a replication.

## User preferences and corrections
- Use English (the user interrupted to ask this after pasting Arabic team notes).
- The user asked for work to be committed and pushed to these two repos when AGENTS.md files were added/updated. Ask before pushing anything new of a different kind.
- `AGENTS.md` is the point of reference for pending items: each repo's file covers only its own work. Tick items off there as they are done.
- The user explicitly asked for the Apple PDF and the project notes to be pushed to the public repos (after being warned).
- Do not spawn subagents unless asked.

## Open questions
- Scheduled presentation date (unknown; may be close, it is now December).
- Has the instructor approved the Apple paper, and was it registered on the course sheet? The registration deadline was 2026-11-08.
- Is the project paper confirmed with the instructor and teammate?
- Should teammate be added as a collaborator on the repos? (Asked, not answered.)

## Current state
- Both repos were committed and pushed at the user's request so work can continue on the Windows laptop. `.handoff/` is local to the Mac and is not on GitHub, so the Notion lecture link is unavailable on other devices unless the user shares it.
- No background processes, servers, agents or scheduled wakeups.
- `gh` CLI is logged in as `Rayyan-Asia`.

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
No published Artifact pages or Claude Docs. Living documents:
- `AGENTS.md` (this repo): requirements, scope, pending checklist. Already current.
- `msai6320-project/AGENTS.md`: same for the project. Already current.
- The Notion lecture page was only read, never edited.

## Read first
- `AGENTS.md`: requirements and the pending checklist.
- `Paper Presentation.pdf`: the Apple paper.
- `../msai6320-project/HANDOFF.md`: only if working on the project.

## Commands
- Check state: `git -C "/Users/Rayyan/Documents/Masters/NLP /Research/msai6320-paper-presentation" status -sb`
- Extract paper text: `pdftotext "Paper Presentation.pdf" <scratchpad>/paper.txt`
- Pipeline check: `python experiments/run_hanoi.py --dry-run`; full setup in `WINDOWS_SETUP.md`.
