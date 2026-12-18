#!/usr/bin/env python3
"""text-stats — print simple statistics for a text file.

Usage:
    python text_stats.py examples/sample.txt
"""

import argparse
import sys
from pathlib import Path


def count_stats(text: str) -> dict:
    """Return basic statistics for the given text."""
    lines = text.splitlines()
    non_empty_lines = [line for line in lines if line.strip()]
    words = text.split()
    return {
        "chars": len(text),
        "chars_no_space": sum(1 for ch in text if not ch.isspace()),
        "words": len(words),
        "lines": len(lines),
        "non_empty_lines": len(non_empty_lines),
    }


def format_report(stats: dict, name: str) -> str:
    return "\n".join(
        [
            f"File        : {name}",
            f"Characters  : {stats['chars']}",
            f"Chars(no sp): {stats['chars_no_space']}",
            f"Words       : {stats['words']}",
            f"Lines       : {stats['lines']}",
            f"Non-empty   : {stats['non_empty_lines']}",
        ]
    )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Print simple statistics for a text file.")
    parser.add_argument("path", help="Path to a UTF-8 text file")
    args = parser.parse_args(argv)

    path = Path(args.path)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8")
    print(format_report(count_stats(text), path.name))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())