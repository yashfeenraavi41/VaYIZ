from __future__ import annotations

import pandas as pd

from scripts.validate_dataset import validate


def test_sensor_level_long_data_allows_different_parameters_at_same_time(tmp_path):
    path = tmp_path / "sensor.csv"
    pd.DataFrame([
        {"sensor_id": 7, "observed_at_utc": "2025-01-01T00:00:00Z",
         "parameter": "pm25", "source": "OpenAQ", "measurement_class": "hourly"},
        {"sensor_id": 7, "observed_at_utc": "2025-01-01T00:00:00Z",
         "parameter": "no2", "source": "OpenAQ", "measurement_class": "hourly"},
    ]).to_csv(path, index=False)
    assert validate(path) == []


def test_sensor_level_duplicate_parameter_timestamp_is_flagged(tmp_path):
    path = tmp_path / "duplicate.csv"
    pd.DataFrame([
        {"sensor_id": 7, "observed_at_utc": "2025-01-01T00:00:00Z",
         "parameter": "pm25", "source": "OpenAQ", "measurement_class": "hourly"},
        {"sensor_id": 7, "observed_at_utc": "2025-01-01T00:00:00Z",
         "parameter": "pm25", "source": "OpenAQ", "measurement_class": "hourly"},
    ]).to_csv(path, index=False)
    assert any("Duplicate observation keys" in error for error in validate(path))


def test_area_wide_weather_data_remains_supported(tmp_path):
    path = tmp_path / "weather.csv"
    pd.DataFrame([{
        "area_id": "area_1", "observed_at": "2025-01-01T00:00:00Z",
        "provider": "Open-Meteo", "measurement_type": "reanalysis_or_modelled_weather",
    }]).to_csv(path, index=False)
    assert validate(path) == []
