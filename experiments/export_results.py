"""Write results/export/: everything needed to analyse and present the runs without rerunning any model.

Reads only saved files (plus model and version info from a running Ollama server, if there is one).
"""

import csv
import importlib.metadata
import json
import platform
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
OUT = RESULTS / "export"
sys.path[:0] = [str(ROOT / "third_party" / "illusion_of_thinking"), str(ROOT / "experiments")]
sys.dont_write_bytecode = True

from build_page import DISKS, SERIES, summarise  # noqa: E402
from scoring import MOVE_LIST, key, rescore  # noqa: E402
from puzzles import TowersOfHanoi  # noqa: E402

# file stem -> (output token cap, context size)
SOURCES = {"hanoi": (12000, 16384), "hanoi_retry": (32000, 40960)}
LABELS = {(m, t): label for m, t, label in SERIES}


def read_csv(path):
    if not path.exists():
        return []
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def write_csv(path, rows):
    if rows:
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)


def all_runs():
    out = []
    for stem, (cap, ctx) in SOURCES.items():
        for r in rescore(read_csv(RESULTS / f"{stem}.csv"), stem):
            solved = r["solved"] == "True"
            out.append({
                "run_set": "main" if stem == "hanoi" else "retry",
                "series": LABELS[(r["model"], r["think"])],
                **r,
                "outcome": "solved" if solved else "cut_off" if r["done_reason"] == "length" else "wrong",
                "optimal_moves": 2 ** int(r["n"]) - 1,
                "num_predict": cap,
                "num_ctx": ctx,
                "temperature": 0.6,
                "seed": r["trial"],
            })
    return out


TRIPLE = re.compile(r"\[\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\]")
PARTIAL = re.compile(r"\[\s*\[\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\](?:\s*,\s*\[\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\])*")


def pick_moves(content, thinking):
    """Return (source, moves): the answer's last complete list, else an unfinished one, else a draft from thinking."""
    for source, found in (("answer", MOVE_LIST.findall(content)),
                          ("answer_unfinished", PARTIAL.findall(content)),
                          ("thinking_draft", MOVE_LIST.findall(thinking))):
        if found:
            return source, [[int(x) for x in m] for m in TRIPLE.findall(found[-1])]
    return "none", []


def replay(n, moves):
    """Apply moves [disk, from, to] from the start position until the first illegal one."""
    pegs = [list(range(n, 0, -1)), [], []]
    for i, (disk, src, dst) in enumerate(moves):
        if src not in (0, 1, 2) or dst not in (0, 1, 2):
            error = "no such peg"
        elif not pegs[src] or pegs[src][-1] != disk:
            error = f"disk {disk} is not on top of peg {src}"
        elif pegs[dst] and pegs[dst][-1] < disk:
            error = f"disk {disk} cannot go on smaller disk {pegs[dst][-1]}"
        else:
            pegs[dst].append(pegs[src].pop())
            continue
        return i, error, pegs
    return len(moves), None, pegs


def move_log(runs):
    out = []
    for stem in SOURCES:
        path = RESULTS / f"{stem}_traces.jsonl"
        if not path.exists():
            continue
        saved = {}
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except ValueError:  # a line still being written
                continue
            saved[key(r)] = r
        run_set = "main" if stem == "hanoi" else "retry"
        for run in (r for r in runs if r["run_set"] == run_set):
            trace = saved.get(key(run), {})
            n = int(run["n"])
            source, moves = pick_moves(trace.get("content", ""), trace.get("thinking", ""))
            legal, error, pegs = replay(n, moves)
            out.append({"run_set": run_set, "series": run["series"], "model": run["model"], "think": run["think"],
                        "disks": n, "trial": int(run["trial"]), "outcome": run["outcome"], "source": source,
                        "moves": moves, "legal_moves": legal, "first_error": error, "pegs_after_legal_moves": pegs,
                        "reached_goal": pegs[2] == list(range(n, 0, -1))})
    return out


def summary(runs):
    out = []
    for run_set in ("main", "retry"):
        rows = [r for r in runs if r["run_set"] == run_set]
        for series in summarise(rows):
            for n, c in zip(DISKS, series["cells"]):
                if c:
                    out.append({"run_set": run_set, "series": series["label"], "disks": n, **c,
                                "accuracy": round(c["solved"] / c["runs"], 3)})
    return out


def figures(runs):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    series = summarise([r for r in runs if r["run_set"] == "main"])
    colours = ["#257de0", "#f47230", "#00b894", "#f2a600"]
    for name, ylabel, value in [
        ("accuracy", "Accuracy", lambda c: c["solved"] / c["runs"]),
        ("output_tokens", "Average output tokens (cap 12,000)", lambda c: c["tokens"]),
        ("cut_off_share", "Share of runs cut off at the cap", lambda c: c["cut"] / c["runs"]),
    ]:
        plt.figure(figsize=(8, 4.5))
        drawn = False
        for s, colour, marker in zip(series, colours, "os^D"):
            points = [(n, value(c)) for n, c in zip(DISKS, s["cells"]) if c]
            if points:
                plt.plot(*zip(*points), marker=marker, color=colour, label=s["label"])
                drawn = True
        plt.xlabel("Number of disks")
        plt.ylabel(ylabel)
        plt.xticks(list(DISKS))
        plt.grid(alpha=0.25)
        if drawn:
            plt.legend()
        for ext in ("png", "svg"):
            plt.savefig(OUT / f"{name}.{ext}", dpi=200, bbox_inches="tight")
        plt.close()


def command(*args):
    try:
        return subprocess.run(args, capture_output=True, text=True, timeout=30, cwd=ROOT).stdout.strip()
    except Exception as error:  # missing tool is not fatal for an export
        return f"unavailable: {error}"


def ollama(path):
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434" + path, timeout=10) as response:
            return json.load(response)
    except Exception:
        return None


def environment():
    path = OUT / "environment.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    models = ollama("/api/tags")
    return {
        "exported": time.strftime("%Y-%m-%d %H:%M"),
        "os": platform.platform(),
        "python": platform.python_version(),
        "packages": {p: importlib.metadata.version(p) for p in ("ollama", "matplotlib")},
        "gpu": command("C:/Windows/System32/nvidia-smi.exe", "--query-gpu=name,memory.total,driver_version", "--format=csv,noheader"),
        "ram_gb": 32,
        "ollama_version": (ollama("/api/version") or {}).get("version", old.get("ollama_version")),
        # keep the last known model list if the server is off
        "models": [{"name": m["name"], "digest": m["digest"], "size_bytes": m["size"], **m.get("details", {})}
                   for m in models["models"]] if models else old.get("models"),
        "server_env": {"OLLAMA_FLASH_ATTENTION": "1", "OLLAMA_KV_CACHE_TYPE": "q8_0", "OLLAMA_NUM_PARALLEL": "1",
                       "OLLAMA_MAX_LOADED_MODELS": "1", "OLLAMA_KEEP_ALIVE": "30m"},
        "puzzle_code": "third_party/illusion_of_thinking (see SOURCE.md)",
        "repo_commit_at_export": command("git", "rev-parse", "HEAD"),
    }


README = """# Exported results

Built {when} by `experiments/export_results.py` from saved files. No model needs to be rerun to analyse or plot these.
Runs recorded: {main} main (target 160), {retry} retry. {state}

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
"""


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    runs = all_runs()
    write_csv(OUT / "all_runs.csv", runs)
    write_csv(OUT / "summary.csv", summary(runs))
    log_of_moves = move_log(runs)
    (OUT / "moves.json").write_text(json.dumps(log_of_moves, separators=(",", ":")), encoding="utf-8")
    prompts = {}
    for n in DISKS:
        puzzle = TowersOfHanoi(n)
        prompts[n] = {"system": puzzle.SYSTEM_PROMPT, "user": puzzle.user_prompt()}
    (OUT / "prompts.json").write_text(json.dumps(prompts, indent=1), encoding="utf-8")
    (OUT / "environment.json").write_text(json.dumps(environment(), indent=1), encoding="utf-8")
    figures(runs)
    log = RESULTS / "overnight.log"
    finished = log.exists() and "ALL FINISHED" in log.read_text(encoding="utf-8", errors="replace")
    count = lambda s: sum(r["run_set"] == s for r in runs)
    (OUT / "README.md").write_text(README.format(
        when=time.strftime("%Y-%m-%d %H:%M"), main=count("main"), retry=count("retry"),
        state="All phases finished." if finished else "**Run still in progress: this export is partial.**"),
        encoding="utf-8")
    print(f"exported {len(runs)} runs to {OUT}")


if __name__ == "__main__":
    main()
