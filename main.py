"""Houseplant resignation one-liner.

Candidate selection: twelve drafts were scored against the winner pattern
(exact owner quote / audit discrepancy, witness proof only the plant knows,
exact time, named second actor, already-moved consequence, short close).
The audit line won: the owner's Sunday-watering claim to Priya is disproved
by the app log (47 logged, eight received by the roots), Priya has already
moved the plant at 6:04, and the three-word close leaves the owner the app
that did the lying. One grievance only: chronic under-watering.
"""

import os
import sys

LINE = (
    "I resign: you told Priya 'I water her Sundays,' but your app logged 47 "
    "and my roots got eight; she moved me at 6:04. Keep the app."
)


def main() -> int:
    # Gate guard: 1-200 characters, one non-blank line, no stray whitespace
    # or line breaks (the gate counts characters, so padding only hurts).
    if (
        not (1 <= len(LINE) <= 200)
        or LINE != LINE.strip()
        or "\n" in LINE
        or "\r" in LINE
    ):
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
