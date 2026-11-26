#!/usr/bin/env python3
"""Rejected Olympic Sports.

Writes one original funny single-line sport the Olympics turned down
to /output/entry.txt. The event sounds like a real broadcast listing —
Competitive Napping, complete with a gold medal and a disqualification
rule — and the twist lands at the end: because snoring disqualifies
you, nobody can actually win, so the final never ends.

The line is 154 characters, inside the 200-character gate.
Deterministic: the same single line on every run, no network, no input.
"""

import os

# Built from parts so the joke's logic is explicit: the win condition
# (fall asleep first) and the disqualification (snoring) cancel each
# other out, which is exactly why the final can never end.
SPORT = "Competitive Napping"
RULE = (
    "first to fall asleep wins gold, but snoring is instant "
    "disqualification"
)
TWIST = "so the finalists have been awake, terrified, for nine days"
LINE = f"{SPORT}: {RULE} \u2014 {TWIST}."


def main() -> None:
    assert 1 <= len(LINE) <= 200, f"line is {len(LINE)} chars"
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
