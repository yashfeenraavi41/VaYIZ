"""Run structural validation on a normalised CSV dataset."""
from __future__ import annotations

import argparse
from pathlib import Path

from vayiz.validation import validate


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    args = parser.parse_args()
    errors = validate(args.csv)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        raise SystemExit(1)
    print(f"PASS: {args.csv} passed structural checks (not a scientific quality certification)")


if __name__ == "__main__":
    main()
