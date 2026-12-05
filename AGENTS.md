# AGENTS.md: Paper Presentation

Point of reference for continuing sessions. Read this first, then continue from any unchecked item below. Tick items off and add notes as work is done.

## Context

- Course: MSAI6320 (NLP), Dr. Ahmed Shawahna. Team of two students. Weight: 5% of the grade.
- Task: present a recent NLP-related paper (published 2025 or 2026) using a self-contained Jupyter Notebook that serves as the slides. About 20 minutes, live in class.
- Paper: *The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity* (Shojaee, Mirzadeh, et al., Apple). arXiv 2506.06941 (v3, Nov 2025). Local copy: `Paper Presentation.pdf` (39 pages).
- The paper needs instructor approval, and each team must pick a unique paper (first come, first served).

## Paper summary (for reference)

- Evaluates large reasoning models (LRMs) vs standard LLMs on four controllable puzzles: Tower of Hanoi, Checker Jumping, River Crossing, Blocks World. Complexity is a single dial (e.g. number of disks).
- Claims: accuracy collapses beyond a complexity threshold; reasoning effort (tokens) rises then falls despite remaining budget; three regimes (standard models win at low complexity, LRMs win at medium, both collapse at high).
- Frontier models in the paper: Claude 3.7 Sonnet (thinking/non-thinking), DeepSeek-R1/V3, o3-mini.

## Required notebook sections (from the professor)

1. Introduction: problem, significance, background.
2. Methodology: detailed approach, key components, relevant math.
3. Figures and visualizations: original or reproduced, with attribution.
4. Implementation/demonstration: re-implementation or demo of key components, or a detailed code walkthrough.
5. Critical analysis: strengths, limitations, relation to other work, research directions.

## Deliverables

- Completed notebook (`.ipynb`), also used live.
- All supporting code, data, documents needed to run or understand it.
- Submit through ITC no later than the scheduled presentation date.

## Scope guidance (from the lecture Q&A, Neural Networks lecture)

- Cover: problem statement, what previous approaches did, proposed solution, main contributions, results.
- Implementation is encouraged but optional. Implementing only the key novel contribution (or a small piece) is enough; do not implement the whole paper.
- We do not need to match the paper's numbers. Showing results the authors published (e.g. from their GitHub, if any) is welcome.
- Improving on the paper is NOT expected for the presentation; that belongs to the project. The presentation is meant to be a starting point for the project.
- Lecture Q&A does not mention the notebook-as-slides format; that comes from the assignment email, so keep following the five required sections above.

So the minimum viable demo is a Tower of Hanoi simulator and move validator plus a plot of solution length vs number of disks (laptop only). A single small open-model run on Colab is an optional extra. The other three puzzles are not needed.

## Pending items

- [ ] Get instructor approval for this paper and confirm it is registered on the course sheet (registration deadline was Nov 8, 2026; check status).
- [ ] Find out the scheduled presentation date.
- [ ] Check the arXiv page for official code (none found in the PDF text or one web search).
- [x] Get puzzle simulators: third-party Apache-2.0 code in `third_party/illusion_of_thinking/`; Hanoi run script in `experiments/run_hanoi.py` (dry run and plotting verified on the Mac).
- [x] Run the small-model experiment on the Windows laptop (RTX 3060, 6 GB). Done 2026-12-05: 160 runs (Qwen3 4B, 4B instruct, 8B thinking on/off; 1-8 disks; 5 trials; 12,000-token cap). Data in `results/export/`; see `HANDOFF.md` for caveats.
- [ ] Create the notebook skeleton with the five required sections.
- [ ] Write the introduction and background.
- [ ] Write the methodology (puzzle definitions, complexity measures, how answers and reasoning traces are verified).
- [ ] Reproduce or redraw key figures with attribution.
- [ ] Implement the minimum demo: Tower of Hanoi simulator, move validator, and a plot of optimal solution length (2^n - 1) vs disks. Optional: a small open-model run on Colab; other puzzles only if time allows.
- [ ] Write the critical analysis (strengths, limitations such as output-length limits and puzzle representativeness, related work, future directions).
- [ ] Time a full run-through (target 20 minutes).
- [ ] Add a `requirements.txt` and confirm the notebook runs end to end from a clean environment.
- [ ] Submit the notebook and supporting files through ITC.

## Working notes

- Keep compute light: the notebook should run on a laptop or Google Colab.
- Do not copy paper text or figures without attribution.
