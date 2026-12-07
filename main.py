"""Write the entry line for make.fun's "Quantum One-Liner Sprint" bounty.

The joke borrows the crowd's own winning premise — "ran N
simulations" — and points it at Schrodinger's cat: 10,000 simulations
of the joke, 9,997 dead cats, and the three survivors leaving a
one-star review. The numbers are the joke's spine (the standard
10,000, the near-total 9,997), and the twist is that the cat does not
stay in the box — it goes to the review section. The survivors'
one-star review is the sting: even the cats that live are unhappy
with the joke. The program writes
the line to entry.txt under the output directory and nothing else, so
two runs leave byte-identical files. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "My quantum computer ran 10,000 simulations of this joke. In 9,997 of them, the cat is dead. In the other three, it left a one-star review."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 280:
        sys.exit("line must be 1 to 280 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
