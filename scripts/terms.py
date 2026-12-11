#!/usr/bin/env python3
"""Regenerate (or check) the term definitions each handout repeats from earlier weeks.

Usage:
  python -B scripts/terms.py           rewrite the term blocks and definition anchors
  python -B scripts/terms.py --check   list out-of-date handouts; exit 1 if any

Add a term to scripts/terms_data/<course>.py when a handout uses it without defining it.
"""
import argparse
import sys

import terms_core


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    if args.check:
        findings = terms_core.check()
        for rel, where, kind, msg in findings:
            print(f"{rel}:{where}  {kind}  {msg}")
        print(f"terms: {len(findings)} findings")
        return 1 if findings else 0
    for course in terms_core.COURSES:
        for path, text in terms_core.expected(course).items():
            with open(path, encoding="utf-8") as fh:
                if fh.read() == text:
                    continue
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text)
            print("updated", path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
