"""Offline scoring of saved answers, applied the same way to every run.

The live run script marks an answer wrong when its line-joining step mangles it (seen once: an earlier draft list
containing # comments swallowed a correct final list). Rule used for reporting: solved if the live score says so,
or if the answer finished normally (not cut off) and its last complete list of moves solves the puzzle.
results/hanoi*.csv keep the original live scores.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "results"
sys.path.insert(0, str(ROOT / "third_party" / "illusion_of_thinking"))
sys.dont_write_bytecode = True

from puzzles import TowersOfHanoi  # noqa: E402

MOVE_LIST = re.compile(r"\[(?:\s*\[\s*\d+\s*,\s*\d+\s*,\s*\d+\s*\]\s*,?)+\s*\]")


def key(r):
    return r["model"], str(r["think"]), str(r["n"]), str(r["trial"])


def lenient(content, n):
    """Score the last complete list of move triples in the answer, however it is wrapped."""
    found = MOVE_LIST.findall(content)
    if not found:
        return False, "No complete list of moves found."
    text = re.sub(r",\]$", "]", re.sub(r"\s+", "", found[-1]))
    return TowersOfHanoi(n).evaluate("moves = " + text)


def answers(stem):
    path = RESULTS / f"{stem}_traces.jsonl"
    out = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            try:
                r = json.loads(line)
            except ValueError:  # a line still being written
                continue
            out[key(r)] = r["content"]
    return out


def rescore(rows, stem):
    """Add live_solved, lenient_solved and lenient_detail; set solved to the reporting rule."""
    saved = answers(stem)
    for r in rows:
        ok, detail = lenient(saved.get(key(r), ""), int(r["n"]))
        live = r["solved"] == "True"
        r["live_solved"] = str(live)
        r["lenient_solved"] = str(ok)
        r["lenient_detail"] = detail
        r["solved"] = str(live or (ok and r["done_reason"] != "length"))
    return rows
