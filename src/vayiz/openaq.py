"""OpenAQ v3 discovery and hourly measurement collection."""
from __future__ import annotations

import json
import os
import re
import time
from pathlib import Path
from typing import Any

import pandas as pd
import requests

API_BASE = "https://api.openaq.org/v3"


class OpenAQClient:
    def __init__(self, api_key: str | None = None, timeout: int = 60) -> None:
        key = api_key or os.getenv("OPENAQ_API_KEY")
        if not key:
            raise RuntimeError(
                "OPENAQ_API_KEY is missing. Obtain a key from OpenAQ Explorer and "
                "set it as an environment variable; never commit it."
            )
        self.session = requests.Session()
        self.session.headers.update({
            "X-API-Key": key,
            "Accept": "application/json",
            "User-Agent": "VAYIZ-data-pipeline/0.1 (research use)",
        })
        self.timeout = timeout

    def get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{API_BASE}/{path.lstrip('/')}"
        response = self.session.get(url, params=params or {}, timeout=self.timeout)
        if response.status_code == 429:
            time.sleep(min(int(response.headers.get("Retry-After", "5")), 60))
            response = self.session.get(url, params=params or {}, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def pages(self, path: str, params: dict[str, Any], limit: int = 1000,
              max_pages: int = 100) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        for page in range(1, max_pages + 1):
            payload = self.get(path, {**params, "limit": limit, "page": page})
            batch = payload.get("results", [])
            results.extend(batch)
            found = (payload.get("meta") or {}).get("found")
            if not batch or (found is not None and len(results) >= int(found)):
                break
            if len(batch) < limit:
                break
        else:
            raise RuntimeError(f"Reached max_pages={max_pages}; narrow the query.")
        return results


def discover_locations(client: OpenAQClient, bbox: tuple[float, float, float, float],
                       raw_dir: str | Path = "data/raw/openaq/locations"
                       ) -> list[dict[str, Any]]:
    """Discover locations in WGS84 bbox: min_lon,min_lat,max_lon,max_lat.

    The bbox is a discovery envelope, not the official MMR polygon.
    """
    min_lon, min_lat, max_lon, max_lat = bbox
    if not (-180 <= min_lon < max_lon <= 180 and -90 <= min_lat < max_lat <= 90):
        raise ValueError("Invalid WGS84 bbox")
    records = client.pages("locations", {"bbox": ",".join(map(str, bbox))})
    out = Path(raw_dir)
    out.mkdir(parents=True, exist_ok=True)
    (out / "locations_discovery.json").write_text(
        json.dumps({
            "query_bbox_wgs84": bbox,
            "retrieved_at_utc": pd.Timestamp.now(tz="UTC").isoformat(),
            "results": records,
        }, indent=2),
        encoding="utf-8",
    )
    return records


def flatten_location_sensors(locations: list[dict[str, Any]]) -> pd.DataFrame:
    rows = []
    retrieved_at = pd.Timestamp.now(tz="UTC").isoformat()
    for loc in locations:
        coords = loc.get("coordinates") or {}
        owner, provider = loc.get("owner") or {}, loc.get("provider") or {}
        for sensor in loc.get("sensors") or []:
            parameter = sensor.get("parameter") or {}
            rows.append({
                "source": "OpenAQ", "retrieved_at_utc": retrieved_at,
                "location_id": loc.get("id"),
                "location_name": loc.get("name"), "locality": loc.get("locality"),
                "latitude": coords.get("latitude"), "longitude": coords.get("longitude"),
                "timezone": loc.get("timezone"), "is_mobile": loc.get("isMobile"),
                "is_monitor": loc.get("isMonitor"), "owner_id": owner.get("id"),
                "owner_name": owner.get("name"), "provider_id": provider.get("id"),
                "provider_name": provider.get("name"), "sensor_id": sensor.get("id"),
                "sensor_name": sensor.get("name"), "parameter_id": parameter.get("id"),
                "parameter": parameter.get("name"), "display_name": parameter.get("displayName"),
                "unit": parameter.get("units"),
                "licenses_json": json.dumps(loc.get("licenses") or [], ensure_ascii=False),
                "first_observation_utc": (loc.get("datetimeFirst") or {}).get("utc"),
                "last_observation_utc": (loc.get("datetimeLast") or {}).get("utc"),
                "inventory_status": "discovered_not_independently_verified",
            })
    return pd.DataFrame(rows)


def collect_sensor_hours(client: OpenAQClient, sensor_id: int, date_from: str,
                         date_to: str,
                         raw_dir: str | Path = "data/raw/openaq/hours"
                         ) -> list[dict[str, Any]]:
    if date_from >= date_to:
        raise ValueError("date_from must be earlier than date_to")
    records = client.pages(
        f"sensors/{sensor_id}/hours",
        {"datetime_from": date_from, "datetime_to": date_to},
        limit=1000,
    )
    out = Path(raw_dir)
    out.mkdir(parents=True, exist_ok=True)
    payload = {
        "source": "OpenAQ v3", "resource": f"/v3/sensors/{sensor_id}/hours",
        "sensor_id": sensor_id, "date_from": date_from, "date_to": date_to,
        "retrieved_at_utc": pd.Timestamp.now(tz="UTC").isoformat(),
        "aggregation": "hourly mean", "results": records,
    }
    safe_from = re.sub(r"[^0-9A-Za-z]+", "", date_from)
    safe_to = re.sub(r"[^0-9A-Za-z]+", "", date_to)
    (out / f"sensor_{sensor_id}_{safe_from}_{safe_to}.json").write_text(
        json.dumps(payload, indent=2), encoding="utf-8"
    )
    return records


def flatten_hour_records(records: list[dict[str, Any]], sensor_id: int,
                         location_id: int | None = None) -> pd.DataFrame:
    rows = []
    retrieved_at = pd.Timestamp.now(tz="UTC").isoformat()
    for item in records:
        period = item.get("datetimeFrom") or {}
        parameter, coverage = item.get("parameter") or {}, item.get("coverage") or {}
        rows.append({
            "source": "OpenAQ", "retrieved_at_utc": retrieved_at,
            "sensor_id": sensor_id, "location_id": location_id,
            "observed_at_utc": period.get("utc"),
            "period_end_utc": (item.get("datetimeTo") or {}).get("utc"),
            "value": item.get("value"), "parameter": parameter.get("name"),
            "unit": parameter.get("units"),
            "coverage_percent": coverage.get("percentComplete"),
            "observed_count": coverage.get("observedCount"),
            "expected_count": coverage.get("expectedCount"),
            "has_flags": (item.get("flagInfo") or {}).get("hasFlags"),
            "aggregation": "hourly_mean",
            "measurement_class": "upstream_provider_measurement_aggregated_by_openaq",
        })
    return pd.DataFrame(rows)
