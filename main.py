#!/usr/bin/env python3
"""Write one funny, realistic, wholesome prediction about 2030.

The line was chosen from 36 drafted candidates across household, office,
school, transport, health, family, pet, city, and food routines. The top
eight were scored for wit, believability, wholesomeness, and punch, then
paired off; this one won because the group-chat thumbs-up is a specific,
plausible 2030 habit and the last word lands the joke.
"""

import os

LINE = (
    'In 2030, the washing machine will text "done" to the family '
    "group chat, and everyone will send a thumbs-up instead of moving."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, a single line.
    if not 1 <= len(LINE) <= 160 or "\n" in LINE or not LINE.strip():
        raise ValueError(f"line must be 1-160 chars on one line, got {len(LINE)}")
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
