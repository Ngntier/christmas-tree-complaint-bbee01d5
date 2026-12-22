"""The Christmas tree finally gets its one sentence on Christmas morning."""

import os
from pathlib import Path

GRIEVANCES = (
    "Watered twice since December 1st",
    "redecorated nightly by the cat",
    "and holding your crooked star through it all",
)

PUNCHLINE = "so yes, let's do the 6 a.m. family photo before I shed on the presents."


def compose() -> str:
    # Three weeks of grievances, one dry payoff: the photo it never asked for.
    return ", ".join(GRIEVANCES) + " — " + PUNCHLINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(compose() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
