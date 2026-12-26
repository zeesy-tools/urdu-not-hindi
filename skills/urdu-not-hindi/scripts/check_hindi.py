#!/usr/bin/env python3
"""Flag Devanagari and common Hindi-only words in Urdu / Roman Urdu text.

Usage: check_hindi.py [FILE...]   (no FILE: read stdin)
Exit code 1 if anything is found.
"""
import re
import sys

DEVANAGARI = re.compile("[\u0900-\u0963\u0966-\u097F\uA8E0-\uA8FF]+")  # danda U+0964/5 is shared punctuation

WORDS = {
    "dhanyavaad": "shukriya", "dhanyavad": "shukriya", "dhanyawad": "shukriya",
    "kripya": "meherbani kar ke", "kripaya": "meherbani kar ke",
    "namaste": "assalam o alaikum", "namaskar": "assalam o alaikum",
    "samasya": "masla", "prashn": "sawaal", "sahayata": "madad",
    "prayog": "istemal", "upyog": "istemal", "uplabdh": "dastiyab",
    "vishesh": "khaas", "parantu": "lekin", "kintu": "lekin", "yadi": "agar",
    "avashyak": "zaroori", "aavashyak": "zaroori", "adhik": "zyada",
    "sambhav": "mumkin", "shabd": "lafz", "bhasha": "zubaan",
    "vyapar": "karobar", "suvidha": "sahulat", "vishwas": "yaqeen",
}
HINDI_WORD = re.compile(r"\b(" + "|".join(WORDS) + r")\b", re.IGNORECASE)


def check(text):
    """Return a list of (line_number, found, suggestion)."""
    hits = []
    for number, line in enumerate(text.split("\n"), 1):
        hits += [(number, m.group(), "rewrite in Urdu or Roman Urdu") for m in DEVANAGARI.finditer(line)]
        hits += [(number, m.group(), WORDS[m.group().lower()]) for m in HINDI_WORD.finditer(line)]
    return hits


def main(paths):
    found = False
    for path in paths or ["-"]:
        if path == "-":
            text = sys.stdin.buffer.read().decode("utf-8", "replace")
        else:
            with open(path, encoding="utf-8", errors="replace") as handle:
                text = handle.read()
        for number, word, fix in check(text):
            found = True
            print(f"{path}:{number}: {word} -> {fix}")
    return 1 if found else 0


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    sys.exit(main(sys.argv[1:]))
