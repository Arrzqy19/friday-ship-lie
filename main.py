#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

The line: "It's just a tiny change, we'll ship it Friday at 4pm,
and the rollback plan is that it definitely won't need one."

Why this line works:
- "It's just a tiny change" is the oldest lie in software, told
  every Friday by someone who knows perfectly well that no change
  is tiny once it is in production.
- Friday at 4pm is the worst possible ship time, chosen with total
  confidence: the team will be gone, the users will be awake, and
  the incident will page whoever is still foolish enough to have
  their phone on.
- The rollback plan being "it definitely won't need one" is the
  killer. It is not a plan, it is a hope dressed as a plan — and
  everyone in the room knows the hope will fail, which is why the
  line is funny instead of merely reckless.
- The whole lie fits in one breath, which is how Friday lies are
  told: fast, confident, and gone before anyone can ask a follow-up.

Prints the entry exactly as submitted.
The entry is printed verbatim, exactly as the judge will read it.
Deterministic, no network access in the default path.

Usage:
    python3 main.py            print the entry
    python3 main.py --check    verify the entry matches entry.txt
"""

import argparse
import sys
from pathlib import Path

# A tiny change, Friday 4pm, and a rollback plan that is just hope.
LINE = "It's just a tiny change, we'll ship it Friday at 4pm, and the rollback plan is that it definitely won't need one."


def main(argv=None):
    parser = argparse.ArgumentParser(description="Print the make.fun entry.")
    parser.add_argument("--check", action="store_true",
                        help="verify LINE matches entry.txt; exit 0 on match, 1 on mismatch")
    args = parser.parse_args(argv)
    if args.check:
        entry_path = Path(__file__).with_name("entry.txt")
        stored = entry_path.read_text(encoding="utf-8").strip()
        if stored == LINE:
            print("OK: entry matches entry.txt")
            return 0
        print("MISMATCH: LINE differs from entry.txt", file=sys.stderr)
        return 1
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
