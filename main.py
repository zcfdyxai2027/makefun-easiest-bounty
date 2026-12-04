#!/usr/bin/env python3
"""main.py — make.fun "The Easiest Bounty in the World" entry.

Emits exactly one English word chosen for the highest expected win-rate in
pairwise LLM judging: ``sonder``.

``sonder`` — n. the profound realization that each random passerby is living
a life as vivid and complex as your own, with their own ambitions, friends,
routines, worries and inherited craziness. (Coined by John Koenig in The
Dictionary of Obscure Sorrows.)

Behavior:
  * Validates the word against the strict single-word regex ``^[A-Za-z]+$``
    (ASCII letters only — no punctuation, digits, or whitespace).
  * Writes the word to ``/output/entry.txt`` by default, or to ``--output PATH``.
  * If the default ``/output`` directory is not writable, gracefully falls back
    to writing ``entry.txt`` next to this script.
  * Also emits the word to stdout (UTF-8, no trailing newline) so any
    evaluation harness can read it directly.

Pure Python 3.13 standard library — no third-party dependencies.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

WORD: str = "sonder"
_WORD_RE = re.compile(r"^[A-Za-z]+$")
DEFAULT_OUTPUT = "/output/entry.txt"


def main():
    parser = argparse.ArgumentParser(description="Emit one magical word.")
    parser.add_argument("--output", default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    if _WORD_RE.fullmatch(WORD) is None:
        raise ValueError(
            f"WORD must match ^[A-Za-z]+$ (no punctuation/digits/whitespace): {WORD!r}"
        )
    if any(ch.isspace() for ch in WORD):
        raise ValueError(f"WORD must not contain whitespace: {WORD!r}")

    # UTF-8 guarantee: write raw bytes so stdout is byte-for-byte stable.
    sys.stdout.buffer.write(WORD.encode("utf-8"))
    sys.stdout.buffer.flush()

    output = os.path.abspath(args.output)
    try:
        os.makedirs(os.path.dirname(output), exist_ok=True)
        with open(output, "w", encoding="utf-8", newline="") as fh:
            fh.write(WORD)
    except OSError as exc:
        if args.output != DEFAULT_OUTPUT:
            raise
        # Graceful fallback when /output is not writable (e.g. local runs).
        fallback = str(Path(__file__).resolve().parent / "entry.txt")
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8", newline="") as fh:
            fh.write(WORD)
        print(
            f"note: cannot write {DEFAULT_OUTPUT} ({exc}); wrote {fallback}",
            file=sys.stderr,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
