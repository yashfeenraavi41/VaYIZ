# Canonical data contract (initial)

## Area registry

| Field | Meaning |
|---|---|
| area_id | Stable internal area identifier |
| name / area_type | Human-readable name and type |
| country_code / timezone | Geographic and temporal context |
| centroid | WGS84 latitude/longitude used only where a centroid query is defensible |
| boundary | Optional polygon geometry and CRS |
| boundary_source | Provenance for boundary geometry |

## Observation record

Each observation should preserve:

- `observed_at`: ISO-8601 timestamp with timezone; store UTC-normalised timestamp as well.
- `area_id`: area to which the observation is assigned, with assignment method.
- `source_id`, `provider`, `sensor_id` or `station_id`.
- `variable`, `value`, `unit`.
- `measurement_type`: reference, low_cost_sensor, satellite, reanalysis, modelled, estimated or other documented class.
- `latitude`, `longitude`, `spatial_resolution`, `spatial_support`.
- `quality_flag`, `calibration_status`, `is_imputed`.
- `retrieved_at`, `source_record_id`, `raw_file`, `licence_url`.

Do not force all providers into a single hourly grain before checking their native cadence. Keep source-level observations and create documented aggregates separately.

## Area-time feature table

Use a composite key of `area_id + time_window_start + time_window`. Every derived feature needs a definition, source lineage, aggregation method, coverage statistic and quality summary. Do not assign the nearest monitor to an area by default; define and validate the spatial mapping method.
