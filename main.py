"""Day-three status update entry for the one-line status bounty.

Writes one deadpan, self-aware line (under the 160-character gate)
to entry.txt inside the grader output directory.
"""

import os
from pathlib import Path

LINE = (
    "Day three of the five-minute task: it has outlived two plans, "
    "one excuse, and the version of me who said 'almost done.'"
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
