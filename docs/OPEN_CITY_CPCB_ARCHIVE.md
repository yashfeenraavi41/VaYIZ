# CPCB-attributed Mumbai air-quality archive on OpenCity

## Discovery

OpenCity hosts a CKAN dataset named Mumbai Hourly Air Quality Reports. Its resource list includes two materially different data groups:

1. 2017–2023 hourly AQI files. These are AQI history, not pollutant concentration time series.
2. 2024–2025 15-minute files for selected stations. The published data dictionary includes PM2.5, PM10, NO, NO2, NOx, NH3, SO2, CO, ozone, selected VOCs and meteorological variables. Some columns are typed as text and require validation.

A listed 2024–25 Vasai West MPCB resource reports CSV format, approximately 11.2 MiB, and a Public Domain licence label. Do not assume every resource has the same period, variables, units or licence. Preserve the original file and per-resource metadata.

Dataset page:
https://data.opencity.in/dataset/mumbai-hourly-air-quality-reports

Example Vasai West 2024–25 resource:
https://www.data.opencity.in/dataset/a99667bf-a5b8-40ae-9553-1329847292f4/resource/25efcb30-ec14-4216-b8b7-afba19a24848

The page identifies CPCB as the source and the CPCB CAAQM data repository as the original source. OpenCity is the redistribution/hosting layer; record both source and hosting platform. Verify the licence and attribution against the resource metadata before redistributing or using it in a public model.

## Inventory resources

Install dependencies and run:

python scripts/discover_opencity_cpcb.py

This queries the CKAN package metadata and writes:
- data/metadata/opencity_cpcb_resource_inventory.csv
- data/raw/opencity_cpcb/package_metadata.json

The inventory command does not download CSV files.

## Download only selected resources

After reviewing the resource inventory, select IDs for the stations and periods needed:

python scripts/discover_opencity_cpcb.py --download-resource-ids "RESOURCE_ID_1,RESOURCE_ID_2"

Downloaded CSV files are saved under data/raw/opencity_cpcb/. The inventory records the local path and SHA-256 checksum.

Do not bulk-download every resource blindly. First compare the station list against the CPCB inventory and the eventual MMR boundary. Station names may differ between sources; use coordinates and source IDs to reconcile, not fuzzy name matching alone.

## Quality controls before use

- Inspect the original CSV header, date parsing, timestamp timezone and interval.
- Verify whether the field is concentration, AQI, meteorology or instrument metadata.
- Confirm units; do not assume CO or NOx units match other pollutants.
- Convert numeric-looking text only after recording parse failures.
- Check duplicates, missing intervals, zero/negative values, extreme values and instrument flags.
- Preserve 15-minute native observations. Create hourly aggregates only through an explicit aggregation rule with minimum completeness.
- Keep 2017–2023 AQI-only records separate from 2024–2025 pollutant concentration files.
- Confirm all station coordinates and MMR inclusion with the authoritative boundary.
- Do not treat a downloaded file as a calibrated reference dataset until measurement methods and QA are checked.
