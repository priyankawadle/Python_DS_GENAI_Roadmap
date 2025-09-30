#!/usr/bin/env python3
"""
Word Counter Script

Counts words in a text (from a file or direct input),
normalizes case, strips punctuation, and reports:
- total words
- unique words
- top 10 most frequent words

Usage examples:
    python scripts/word_counter.py --file sample.txt
    python scripts/word_counter.py --text "Hello world hello"
"""

import argparse
import json
import re
import sys
from collections import Counter
from typing import Dict, Tuple


def tokenize(text: str) -> list[str]:
    """Split text into lowercase words, ignoring punctuation."""
    return re.findall(r"\b\w+\b", text.lower())


def count_words(text: str) -> Tuple[int, int, Dict[str, int]]:
    """
    Count words in text.

    Returns:
        total_words (int)
        unique_words (int)
        frequencies (dict)
    """
    tokens = tokenize(text)
    total = len(tokens)
    freqs = Counter(tokens)
    unique = len(freqs)
    return total, unique, dict(freqs)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Count words in a text or file.")
    parser.add_argument(
        "--file",
        type=str,
        help="Path to input text file",
    )
    parser.add_argument(
        "--text",
        type=str,
        help="Direct text input (overrides --file if both provided)",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="docs/word_count.json",
        help="Output JSON file (default: word_count.json)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    # Determine input source
    if args.text:
        text = args.text
    elif args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            print(f"Error: File '{args.file}' not found.", file=sys.stderr)
            sys.exit(1)
    else:
        print("Error: Must provide either --text or --file", file=sys.stderr)
        sys.exit(1)

    total, unique, freqs = count_words(text)

    # Report
    result = {
        "total_words": total,
        "unique_words": unique,
        "top_10": sorted(freqs.items(), key=lambda x: (-x[1], x[0]))[:10],
    }

    # Save JSON
    with open(args.output, "w", encoding="utf-8") as out:
        json.dump(result, out, indent=2)

    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
