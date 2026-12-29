import json

import pytest

from vayiz.areas import load_areas


def test_load_example_area(tmp_path):
    payload = {
        "schema_version": "1.0",
        "areas": [{
            "area_id": "a1", "timezone": "UTC",
            "centroid": {"latitude": 0, "longitude": 0}
        }]
    }
    path = tmp_path / "areas.json"
    path.write_text(json.dumps(payload), encoding="utf-8")
    assert load_areas(path)[0]["area_id"] == "a1"


def test_duplicate_area_ids_rejected(tmp_path):
    area = {"area_id": "a1", "timezone": "UTC", "centroid": {"latitude": 0, "longitude": 0}}
    path = tmp_path / "areas.json"
    path.write_text(json.dumps({"schema_version": "1.0", "areas": [area, area]}), encoding="utf-8")
    with pytest.raises(ValueError, match="duplicate"):
        load_areas(path)
