# Source

`puzzles.py` and `LICENSE` (Apache-2.0) are copied unmodified from
https://github.com/NeurometricAI/illusion-of-thinking at commit `8a71f824cb49a87efad19163beb261d32b7771d0`.

This is a third-party implementation, not Apple's code.

Known limitations seen when reading it:
- `parse_solution` only matches a move list written on one line. `experiments/run_hanoi.py` removes line breaks before calling it.
- `BlocksWorld.move` raises `IndexError` (not caught by `evaluate`) when moving from an empty stack.
