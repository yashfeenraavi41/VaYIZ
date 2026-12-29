# OpenAQ v3 discovery and collection

## What the pipeline does

- Searches OpenAQ locations within a supplied WGS84 bounding box.
- Retains the raw location response.
- Produces one inventory row per sensor, preserving location, owner, provider, parameter, unit, observation dates and licence metadata.
- Downloads hourly aggregates only for sensor IDs explicitly selected after review.
- Retains raw measurement responses and writes a normalised CSV.

OpenAQ is an aggregator. Its records are upstream-provider measurements, not one homogeneous network. Its API does not represent all air-quality monitoring data. Check the upstream provider and licence for every sensor before research use or redistribution.

## Prerequisites

1. Create an OpenAQ Explorer account and obtain an API key.
2. Set OPENAQ_API_KEY in your shell environment. Never commit the key or share it in chat.
3. Install the project with: pip install -e .

PowerShell:
$env:OPENAQ_API_KEY="YOUR_KEY"

macOS/Linux:
export OPENAQ_API_KEY="YOUR_KEY"

## Step 1 — discover locations

Supply a broad WGS84 envelope in this order: minimum longitude, minimum latitude, maximum longitude, maximum latitude.

python scripts/discover_openaq.py --bbox "MIN_LON,MIN_LAT,MAX_LON,MAX_LAT"

Outputs:
- data/raw/openaq/locations/locations_discovery.json
- data/metadata/openaq_sensor_inventory.csv

The bbox is only a discovery envelope. Do not call every result an MMR station. Once an authoritative MMR polygon is obtained, spatially intersect the returned coordinates with it and record the inclusion method.

## Step 2 — review the inventory

For each sensor, verify location coordinate, mobile/stationary status, owner, provider, parameter, unit, instrument, first/last observation dates, licence and attribution. Also establish whether it is a regulatory/reference monitor, research monitor, community sensor or low-cost device.

A discovered sensor is not automatically a valid training target.

## Step 3 — collect hourly data

After reviewing sensor IDs and licences:

python scripts/collect_openaq.py --sensor-ids "123,456" --date-from "2025-01-01T00:00:00Z" --date-to "2026-01-01T00:00:00Z"

Outputs:
- raw responses under data/raw/openaq/hours/
- processed rows under data/processed/openaq/

The OpenAQ hours resource is an hourly mean, not necessarily a raw instrument reading. Preserve its aggregation class and coverage fields. Split long date ranges into smaller windows if requests time out or are rate limited.

## Known limitations

- An API key is required.
- MMR sensor availability has not yet been established.
- Data completeness, calibration, upstream rights and historical coverage vary by provider.
- A bounding box includes locations outside the exact regional polygon.
- No sensor is considered operational solely because it appears in discovery.
- The code has not downloaded observations until run with valid credentials.
