"""Collect OpenAQ hourly aggregates for explicitly selected sensor IDs."""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from vayiz.openaq import OpenAQClient, collect_sensor_hours, flatten_hour_records


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sensor-ids", required=True, help="Comma-separated reviewed sensor IDs")
    parser.add_argument("--date-from", required=True, help="ISO date/time")
    parser.add_argument("--date-to", required=True, help="ISO date/time")
    parser.add_argument("--output", default="data/processed/openaq/openaq_hourly.csv")
    args = parser.parse_args()
    sensor_ids = [int(v.strip()) for v in args.sensor_ids.split(",") if v.strip()]
    if not sensor_ids:
        parser.error("At least one sensor ID is required")
    client = OpenAQClient()
    frames = []
    for sensor_id in sensor_ids:
        records = collect_sensor_hours(client, sensor_id, args.date_from, args.date_to)
        if records:
            frames.append(flatten_hour_records(records, sensor_id))
        print(f"Sensor {sensor_id}: {len(records)} hourly records")
    if not frames:
        raise SystemExit("No measurements returned; this is not evidence of zero pollution.")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    result = pd.concat(frames, ignore_index=True)
    result.to_csv(output, index=False)
    print(f"Saved {len(result)} rows to {output}")
    print("Raw API responses are retained under data/raw/openaq/hours/.")


if __name__ == "__main__":
    main()
