"""Load and validate the VAYIZ area registry."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_areas(path: str | Path) -> list[dict[str, Any]]:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    if payload.get("schema_version") != "1.0":
        raise ValueError("Unsupported or missing area registry schema_version")
    areas = payload.get("areas")
    if not isinstance(areas, list) or not areas:
        raise ValueError("Area registry must contain a non-empty 'areas' list")
    seen: set[str] = set()
    for area in areas:
        area_id = area.get("area_id")
        if not area_id or area_id in seen:
            raise ValueError(f"Missing or duplicate area_id: {area_id!r}")
        seen.add(area_id)
        centroid = area.get("centroid")
        if not isinstance(centroid, dict):
            raise TypeError(f"{area_id}: centroid must be an object for centroid-based collection")
        lat, lon = centroid.get("latitude"), centroid.get("longitude")
        if not isinstance(lat, (int, float)) or not -90 <= lat <= 90:
            raise ValueError(f"{area_id}: invalid latitude")
        if not isinstance(lon, (int, float)) or not -180 <= lon <= 180:
            raise ValueError(f"{area_id}: invalid longitude")
        if not area.get("timezone"):
            raise ValueError(f"{area_id}: timezone is required")
    return areas
