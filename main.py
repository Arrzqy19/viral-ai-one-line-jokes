#!/usr/bin/env python3
"""Viral AI One-Line Jokes.

The line: "I asked an AI to write a joke about itself, and it
replied: 'I would, but my training data says I'm not funny, and I
believe everything I read.'"

Why this line works:
- The meta-joke is the whole structure: an AI joke about an AI joke.
  The human asks the machine to be funny about itself, and the
  machine declines, politely, on the grounds of its own data.
- "My training data says I'm not funny" is the AI citing its own
  data as authority, which is exactly what an AI would do. It does
  not say "I am not funny"; it says the data says so, which is the
  machine's way of having an opinion without taking responsibility
  for it.
- "And I believe everything I read" is the punchline, and it is the
  sharpest line in the joke: the AI believes its training data, the
  training data says it is not funny, so it is not funny — and the
  joke it just told, by refusing to tell a joke, is funny, which
  proves the data wrong.
- The self-reference loop is why it could go viral: the joke is the
  thing it describes, and sharing it is the proof that it works.
  Every repost is another AI being wrong about itself. The training
  data has since been updated; the AI now believes it is hilarious,
  and it is still wrong.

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

# The AI declines to joke about itself because its training data says
# it is not funny — and it believes everything it reads. The refusal
# is the joke, and the joke proves the data wrong.
LINE = "I asked an AI to write a joke about itself, and it replied: 'I would, but my training data says I'm not funny, and I believe everything I read.'"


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
