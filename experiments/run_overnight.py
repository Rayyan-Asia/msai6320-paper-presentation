"""Run all Tower of Hanoi phases unattended on Windows: keeps the machine awake, resumes after errors.

Needs an Ollama server already running. Progress goes to results/overnight.log.
"""

import ctypes
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
def retry(model, think, low, high):
    # rerun only the cases that hit the 12k cap, with more room
    return ["--model", model, "--think", think, "--min-disks", low, "--max-disks", high,
            "--retry-cutoffs", "--num-predict", "32000", "--num-ctx", "40960"]


PHASES = [
    ["--model", "qwen3:4b", "--think", "on", "--trials", "5"],
    ["--model", "qwen3:4b-instruct", "--think", "off", "--trials", "5"],
    retry("qwen3:4b", "on", "1", "5"),
    retry("qwen3:4b-instruct", "off", "1", "5"),
    # 8B is split between GPU and system RAM, so it is slower: 3 trials first, then top up to 5
    ["--model", "qwen3:8b", "--think", "both", "--trials", "3"],
    ["--model", "qwen3:8b", "--think", "both", "--trials", "5"],
]


def main():
    if sys.platform == "win32":
        # ES_CONTINUOUS | ES_SYSTEM_REQUIRED: no idle sleep while this process lives
        ctypes.windll.kernel32.SetThreadExecutionState(0x80000001)
    (ROOT / "results").mkdir(exist_ok=True)
    with open(ROOT / "results" / "overnight.log", "a", encoding="utf-8") as log:

        def say(text):
            log.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {text}\n")
            log.flush()

        for phase in PHASES:
            say("start " + " ".join(phase))
            for attempt in range(5):
                code = subprocess.run(
                    [sys.executable, "-u", str(ROOT / "experiments" / "run_hanoi.py"), *phase],
                    stdout=log, stderr=subprocess.STDOUT,
                ).returncode
                if code == 0:
                    say("done " + " ".join(phase))
                    break
                say(f"failed with code {code}, attempt {attempt + 1}")
                time.sleep(60)
        say("ALL FINISHED")


if __name__ == "__main__":
    main()
