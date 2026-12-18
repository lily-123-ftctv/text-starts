#!/usr/bin/env python3
"""word_freq — print the most frequent words in a text file."""

import argparse
import re
import sys
from collections import Counter
from pathlib import Path


def top_words(text: str, k: int = 5) -> list:
    words = re.findall(r"[A-Za-z']+", text.lower())
    return Counter(words).most_common(k)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Print the most frequent words.")
    parser.add_argument("path", help="Path to a UTF-8 text file")
    parser.add_argument("-k", type=int, default=5, help="How many words to show")
    args = parser.parse_args(argv)

    path = Path(args.path)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 1

    for word, count in top_words(path.read_text(encoding="utf-8"), args.k):
        print(f"{word:<15} {count}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
