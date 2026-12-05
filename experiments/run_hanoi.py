"""Small-model Tower of Hanoi run, thinking on vs off, using Ollama."""

import argparse
import csv
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "third_party" / "illusion_of_thinking"))

from puzzles import TowersOfHanoi  # noqa: E402

FIELDS = ["model", "think", "n", "trial", "solved", "done_reason", "output_tokens", "seconds", "detail"]


def flatten_moves(text):
    # the upstream parser needs `moves = [[...]]` on a single line
    return re.sub(
        r"moves\s*=\s*(\[\s*\[.*?\]\s*,?\s*\])",
        lambda m: "moves = " + re.sub(r",\]$", "]", re.sub(r"\s+", "", m.group(1))),
        text,
        flags=re.DOTALL,
    )


def optimal_moves(n, src=0, dst=2, via=1):
    if n == 0:
        return []
    return optimal_moves(n - 1, src, via, dst) + [[n, src, dst]] + optimal_moves(n - 1, via, dst, src)


def ask(args, puzzle, think, trial):
    if args.dry_run:
        content = "moves = " + json.dumps(optimal_moves(puzzle.n), indent=1)
        return content, "", "dry-run", 0

    from ollama import Client

    response = Client().chat(
        model=args.model,
        messages=[
            {"role": "system", "content": puzzle.SYSTEM_PROMPT},
            {"role": "user", "content": puzzle.user_prompt()},
        ],
        think=think,
        options={
            "num_ctx": args.num_ctx,
            "num_predict": args.num_predict,
            "temperature": args.temperature,
            "seed": trial,
        },
    )
    message = response.message
    return message.content, message.thinking or "", response.done_reason, response.eval_count


def plot(csv_path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    with open(csv_path, newline="") as f:
        rows = list(csv.DictReader(f))
    series = sorted({(r["model"], r["think"]) for r in rows})
    for model, think in series:
        mine = [r for r in rows if (r["model"], r["think"]) == (model, think)]
        ns = sorted({int(r["n"]) for r in mine})
        acc = []
        for n in ns:
            at_n = [r for r in mine if int(r["n"]) == n]
            acc.append(sum(r["solved"] == "True" for r in at_n) / len(at_n))
        plt.plot(ns, acc, marker="o", label=f"{model}, thinking {'on' if think == 'True' else 'off'}")
    plt.xlabel("Number of disks")
    plt.ylabel("Accuracy")
    plt.ylim(-0.05, 1.05)
    plt.legend()
    plt.savefig(csv_path.with_suffix(".png"), dpi=150, bbox_inches="tight")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", default="qwen3:4b")
    parser.add_argument("--min-disks", type=int, default=1)
    parser.add_argument("--max-disks", type=int, default=8)
    parser.add_argument("--trials", type=int, default=5)
    parser.add_argument("--num-ctx", type=int, default=16384)
    parser.add_argument("--num-predict", type=int, default=12000)
    parser.add_argument("--temperature", type=float, default=0.6)
    parser.add_argument("--think", choices=["both", "on", "off"], default="both",
                        help="qwen3:4b cannot disable thinking, so use on; qwen3:4b-instruct: off")
    parser.add_argument("--retry-cutoffs", action="store_true",
                        help="only rerun cases cut off in results/hanoi.csv; writes results/hanoi_retry.*")
    parser.add_argument("--dry-run", action="store_true", help="use the optimal solver instead of a model")
    args = parser.parse_args()
    if args.retry_cutoffs and (ROOT / "results" / "skip_retries").exists():
        print("retries skipped: results/skip_retries exists", flush=True)
        return
    if args.dry_run:
        args.model = "optimal-solver"

    out_dir = ROOT / "results"
    out_dir.mkdir(exist_ok=True)
    name = "dry_run" if args.dry_run else "hanoi_retry" if args.retry_cutoffs else "hanoi"
    cut = set()
    if args.retry_cutoffs:
        with open(out_dir / "hanoi.csv", newline="") as f:
            cut = {(r["model"], r["think"], r["n"], r["trial"]) for r in csv.DictReader(f)
                   if r["solved"] != "True" and r["done_reason"] == "length"}
    csv_path = out_dir / f"{name}.csv"
    traces_path = out_dir / f"{name}_traces.jsonl"

    done = set()
    if csv_path.exists():
        with open(csv_path, newline="") as f:
            done = {(r["model"], r["think"], r["n"], r["trial"]) for r in csv.DictReader(f)}

    is_new = not csv_path.exists()
    with open(csv_path, "a", newline="") as f, open(traces_path, "a", encoding="utf-8") as traces:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if is_new:
            writer.writeheader()
        for n in range(args.min_disks, args.max_disks + 1):
            for think in {"both": (False, True), "on": (True,), "off": (False,)}[args.think]:
                for trial in range(args.trials):
                    if (args.model, str(think), str(n), str(trial)) in done:
                        continue
                    if args.retry_cutoffs and (args.model, str(think), str(n), str(trial)) not in cut:
                        continue
                    puzzle = TowersOfHanoi(n)
                    start = time.time()
                    content, thinking, done_reason, tokens = ask(args, puzzle, think, trial)
                    solved, detail = puzzle.evaluate(flatten_moves(content))
                    row = dict(zip(FIELDS, [args.model, think, n, trial, solved, done_reason, tokens, round(time.time() - start, 1), detail]))
                    writer.writerow(row)
                    f.flush()
                    traces.write(json.dumps({**row, "content": content, "thinking": thinking}) + "\n")
                    traces.flush()
                    print(f"n={n} think={think} trial={trial} solved={solved} ({done_reason}, {tokens} tokens)", flush=True)

    plot(csv_path)


if __name__ == "__main__":
    main()
