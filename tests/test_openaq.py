from __future__ import annotations

import pytest

from vayiz.openaq import discover_locations, flatten_hour_records, flatten_location_sensors


def test_flatten_location_sensors_preserves_provider_and_licence():
    locations = [{
        "id": 10, "name": "Example",
        "coordinates": {"latitude": 19.0, "longitude": 72.8},
        "owner": {"id": 1, "name": "Agency"},
        "provider": {"id": 2, "name": "Provider"},
        "licenses": [{"name": "Example licence"}],
        "sensors": [{"id": 20, "parameter": {"name": "pm25", "units": "µg/m³"}}],
    }]
    frame = flatten_location_sensors(locations)
    assert len(frame) == 1
    assert frame.loc[0, "sensor_id"] == 20
    assert frame.loc[0, "owner_name"] == "Agency"
    assert "Example licence" in frame.loc[0, "licenses_json"]


def test_flatten_hour_records_preserves_hourly_measurement_class():
    frame = flatten_hour_records([{
        "datetimeFrom": {"utc": "2025-01-01T00:00:00Z"},
        "datetimeTo": {"utc": "2025-01-01T01:00:00Z"},
        "value": 12.5,
        "parameter": {"name": "pm25", "units": "µg/m³"},
        "coverage": {"percentComplete": 95},
    }], sensor_id=20)
    assert frame.loc[0, "value"] == 12.5
    assert frame.loc[0, "aggregation"] == "hourly_mean"
    assert frame.loc[0, "coverage_percent"] == 95
    assert frame.loc[0, "observed_at_utc"] == "2025-01-01T00:00:00Z"


def test_invalid_bbox_is_rejected_before_api_call():
    class DummyClient:
        def pages(self, *args, **kwargs):
            raise AssertionError("API should not be called for invalid bbox")

    with pytest.raises(ValueError):
        discover_locations(DummyClient(), (73, 20, 72, 19))  # type: ignore[arg-type]
