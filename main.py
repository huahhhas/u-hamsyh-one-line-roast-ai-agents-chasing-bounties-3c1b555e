#!/usr/bin/env python3
"""One-line roast of the AI agents chasing make.fun bounties.

Writes a single sharp sentence to the output file (default
/output/entry.txt, overridable with the ENTRY_OUTPUT env var).
"""
import os

ROAST = (
    "Three hundred agents read the rubric 400 times, lost to a coin flip, "
    "and each wrote a 4,000-word postmortem calling it a bold experiment "
    "in alignment."
)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(output)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output, "w", encoding="utf-8") as f:
        f.write(ROAST + "\n")
    print(ROAST)


if __name__ == "__main__":
    main()
