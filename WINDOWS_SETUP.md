# Running on the Windows laptop (RTX 3060, 6 GB)

No CUDA toolkit setup is needed in this project: Ollama uses the NVIDIA GPU on its own. Keep the GPU driver up to date.

1. Install Ollama (https://ollama.com), Python 3.10+ and Git.
2. In PowerShell:

```powershell
git clone https://github.com/Rayyan-Asia/msai6320-paper-presentation.git
cd msai6320-paper-presentation
py -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
ollama pull qwen3:4b
```

3. Check the pipeline without a model: `python experiments/run_hanoi.py --dry-run` (every line should say `solved=True`).
4. Short test: `python experiments/run_hanoi.py --max-disks 3 --trials 1`, then run `ollama ps` to confirm the model is on the GPU.
5. Full run: `python experiments/run_hanoi.py`. It can take hours. It resumes where it stopped if interrupted.

Results go to `results/hanoi.csv`, `results/hanoi.png` and `results/hanoi_traces.jsonl`.

- Delete `results/hanoi*` before changing `--num-ctx`, `--num-predict` or `--temperature`; resume does not distinguish them.
- `done_reason=length` means the output was cut off by the token limit. Report these separately from wrong answers.
- If you run out of GPU memory, use `--num-ctx 8192 --num-predict 6000`.

This is a small-model run with a third-party implementation, not a reproduction of the paper's numbers.
