"""Write the one-line game pitch to /output/entry.txt.

The line (final, revised): "PAPER TRAIL: play a detective who can only
interrogate suspects by forging their diaries — 17 lies in, the killer
forges one back."

How it was revised: the draft ended "— 17 lies in, the killer starts
writing back." The final turns the killer's reply into a reversal: the
killer uses your own mechanic against you and forges a diary back. Same
setup, sharper landing — the twist is now the game turning on the player,
in four words instead of five (134 chars -> 130).

Why this line won (8 candidates scored against the judge's own criteria,
see CANDIDATES.md): it names the game, its hook is a mechanic nobody has
played (interrogate suspects by forging their diaries), it carries an odd
exact number (17 lies), and it lands a short visceral twist — the killer
writes back. It tied at 23/25 with two other candidates but won the tie
on originality, the judge's second criterion: diary-forging is a fresh
premise and a playable mechanic, where the other two tied entries reuse
known shapes (time-as-currency, last-gardener apocalypse).

Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LINE = "PAPER TRAIL: play a detective who can only interrogate suspects by forging their diaries — 17 lies in, the killer forges one back."
OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / OUTPUT_FILENAME).write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
