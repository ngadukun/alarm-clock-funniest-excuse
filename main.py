#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — one line, spoken as the alarm clock."""

import os

LINE = "I rang on time \u2014 you hit snooze nine times, so technically I quit and you rehired me as a paperweight."


def main():
    print(LINE)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(script_dir, "output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
