"""Funniest Late Excuse: One Sentence, Judged.

The joke's turn: a mundane GPS reroute escalates absurdly — the
speaker is not merely delayed by a wedding, but trapped in it,
mistaken for the best man, so leaving would mean ruining a stranger's
ceremony. The twist lands at the very end ("the best man"), and
"couldn't leave" (rather than "had to stay") makes the trap feel
involuntary, which is what sells the excuse.
"""

import os
import sys

LINE = "Sorry I'm late \u2014 my GPS rerouted me through a wedding, and I couldn't leave because the bride thought I was the best man."


def main() -> int:
    if not LINE or not LINE.strip():
        print("error: entry line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: entry line must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(LINE) <= 199:
        print(
            f"error: entry line is {len(LINE)} characters, must be 1-199",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
