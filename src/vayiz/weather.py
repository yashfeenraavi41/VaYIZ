"""Historical weather collection from Open-Meteo Archive."""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

import pandas as pd
import requests

BASE_URL = os.getenv("OPEN_METEO_ARCHIVE_URL", "https://archive-api.open-meteo.com/v1/archive")
HOURLY_VARIABLES = [
    "temperature_2m", "relative_humidity_2m", "precipitation",
    "surface_pressure", "wind_speed_10m", "wind_direction_10m",
]


def collect_weather(
    area: dict[str, Any], start_date: str, end_date: str,
    raw_dir: str | Path = "data/raw/weather",
    processed_dir: str | Path = "data/processed/weather",
) -> Path:
    """Collect one area's archive response; returns the normalised CSV path.

    Validate date range, product resolution, timezone and provider terms before
    running at scale. Raw JSON is retained separately for traceability.
    """
    raw_dir, processed_dir = Path(raw_dir), Path(processed_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)
    area_id = area["area_id"]
    params = {
        "latitude": area["centroid"]["latitude"],
        "longitude": area["centroid"]["longitude"],
        "start_date": start_date,
        "end_date": end_date,
        "hourly": ",".join(HOURLY_VARIABLES),
        "timezone": area["timezone"],
    }
    response = requests.get(BASE_URL, params=params, timeout=60)
    response.raise_for_status()
    payload = response.json()
    raw_path = raw_dir / f"{area_id}_{start_date}_{end_date}.json"
    raw_path.write_text(json.dumps({
        "provider": "Open-Meteo Archive", "request_parameters": params,
        "measurement_type": "reanalysis_or_modelled_weather", "response": payload,
    }, indent=2), encoding="utf-8")
    hourly = payload.get("hourly")
    if not hourly or "time" not in hourly:
        raise ValueError(f"Provider response has no hourly time series for {area_id}")
    frame = pd.DataFrame(hourly).rename(columns={"time": "observed_at"})
    frame.insert(0, "area_id", area_id)
    frame["provider"] = "Open-Meteo Archive"
    frame["measurement_type"] = "reanalysis_or_modelled_weather"
    frame["retrieved_at_utc"] = pd.Timestamp.now(tz="UTC").isoformat()
    frame["raw_file"] = str(raw_path)
    out = processed_dir / f"{area_id}_{start_date}_{end_date}.csv"
    frame.to_csv(out, index=False)
    return out
