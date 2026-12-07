#!/usr/bin/env python3
"""The Friday Ship Lie-Off.

The line: "It's just a tiny change, we'll ship it Friday at 4pm, and
the rollback plan is that it definitely won't need one."

Why this line works:
- It stacks three Friday-deploy lies into one sentence. "Just a tiny
  change" shrinks the risk, "ship it Friday at 4pm" picks the worst
  possible hour of the week, and the rollback plan being "it
  definitely won't need one" is not a plan at all — it is optimism
  wearing a hi-vis vest.
- The punchline is the rollback plan that isn't one. Every engineer
  who has ever said "it won't need a rollback" has watched the
  dashboards at 4:47pm on a Friday while their weekend quietly
  evaporates. The lie is not the size of the change; it is the
  confidence that nothing can go wrong.
- It is relatable because the Friday-afternoon deploy is a shared
  trauma. The sentence sounds like something said with a smile in
  standup and remembered with dread at midnight, when the pager
  goes off and the rollback plan turns out to be a prayer.
- The line is a good lie because it is exactly the kind of thing
  people actually say before shipping on a Friday, right up until
  they are the one on call.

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

# Just a tiny change, shipped Friday at 4pm, with a rollback plan of
# pure confidence. What could possibly go wrong over the weekend?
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

# Revised 2026-12-07: the rollback plan is hope in a trench coat — ship it Friday and find out together.
