"""Structural validation for normalised area-level and sensor-level datasets."""
from __future__ import annotations

from pathlib import Path

import pandas as pd


def validate(path: str | Path) -> list[str]:
    errors: list[str] = []
    frame = pd.read_csv(path)
    if frame.empty:
        return ["Dataset is empty"]

    timestamp_col = next(
        (name for name in ("observed_at", "observed_at_utc", "timestamp") if name in frame.columns),
        None,
    )
    if timestamp_col is None:
        return ["Missing timestamp column (observed_at, observed_at_utc or timestamp)"]

    if "provider" not in frame.columns and "source" not in frame.columns:
        errors.append("Missing provider/source provenance column")
    if "measurement_type" not in frame.columns and "measurement_class" not in frame.columns:
        errors.append("Missing measurement_type/measurement_class column")

    entity_cols = [name for name in ("area_id", "sensor_id", "station_id", "location_id")
                   if name in frame.columns]
    if not entity_cols:
        errors.append("Missing spatial entity key (area_id, sensor_id, station_id or location_id)")
    else:
        key_cols = entity_cols + [timestamp_col]
        if "parameter" in frame.columns:
            key_cols.append("parameter")
        if frame.duplicated(key_cols).any():
            errors.append(
                f"Duplicate observation keys found for {key_cols}; inspect source granularity"
            )

    parsed = pd.to_datetime(frame[timestamp_col], errors="coerce", utc=True)
    if parsed.isna().any():
        errors.append(f"{timestamp_col} contains invalid timestamps")
    for col in ("latitude", "longitude"):
        if col in frame.columns:
            values = pd.to_numeric(frame[col], errors="coerce")
            if values.isna().any():
                errors.append(f"{col} contains missing or non-numeric coordinates")
    if "value" in frame.columns:
        values = pd.to_numeric(frame["value"], errors="coerce")
        if values.isna().all():
            errors.append("value contains no numeric observations")
    return errors
