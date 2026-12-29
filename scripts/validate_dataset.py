"""Basic structural validation for a normalised CSV dataset."""
from __future__ import annotations

import argparse
from pathlib import Path
import pandas as pd

REQUIRED_COLUMNS = {"area_id", "observed_at", "provider", "measurement_type"}


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        errors.append(f"Missing required columns: {sorted(missing)}")
        return errors
    if frame.empty:
        errors.append("Dataset is empty")
    if frame["area_id"].isna().any():
        errors.append("area_id contains null values")
    parsed = pd.to_datetime(frame["observed_at"], errors="coerce", utc=True)
    if parsed.isna().any():
        errors.append("observed_at contains invalid timestamps")
    if frame.duplicated(["area_id", "observed_at"]).any():
        errors.append("Duplicate area_id + observed_at keys found; check native granularity")
    return errors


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
