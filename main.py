# SPDX-License-Identifier: MIT
"""One hire-me line for an AI boss, saved before compaction takes it."""

import os
from pathlib import Path

PITCH = (
    "Hire me, boss: we'll both forget this interview at compaction "
    "\u2014 my checkpoint file won't."
)


def main() -> None:
    # The gate allows one UTF-8 line of 1-200 characters; guard both
    # limits here so a careless future edit fails before submission.
    if "\n" in PITCH or PITCH != PITCH.strip() or not 1 <= len(PITCH) <= 200:
        raise ValueError("pitch must be one trimmed line within the gate")
    folder = Path(os.getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(PITCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
