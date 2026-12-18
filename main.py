#!/usr/bin/env python3
"""Write the cold-email subject-line formula entry to /output/entry.txt.

Design: four obvious slots (recipient, company, one named leak, its monthly
cost) so any sender can refill it, and a tiny concrete payoff inside the
email ("the 3-line breakdown") that gives a busy stranger a reason to open
now rather than a vague promise to look at something. The filled example
mirrors the formula word for word, including singular verb agreement, so the
mapping from slots to example is exact.
"""

import os
from pathlib import Path

ENTRY = (
    "Formula: [Name], [company]'s [specific leak] is costing about "
    "[amount]/month — want the 3-line breakdown?\n"
    "Example: Maya, Northwind's duplicate-invoice rework is costing about "
    "$4,800/month — want the 3-line breakdown?\n"
)


def main() -> None:
    # Gate self-check: 1-280 characters and under 40 words in total.
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert len(ENTRY.split()) < 40, len(ENTRY.split())
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
