# VAYIZ — Area-Level Air Quality Intelligence

VAYIZ is an area-level environmental intelligence platform designed to connect environmental data collection, quality assurance, forecasting, evidence-based source investigation, hotspot prioritisation and intervention impact evaluation.

> **Initial geographic scope:** Mumbai Metropolitan Region (MMR). VAYIZ models individual neighbourhoods, industrial zones, traffic corridors, commercial districts, construction zones and custom polygons—not entire cities as single observations. The current MMR shortlist is provisional and must be converted into verified study-area boundaries and monitoring sites.

## Repository status

This repository establishes the reproducible data-engineering foundation and an initial MMR data-discovery plan. It does not yet contain downloaded and validated MMR datasets or trained models. Candidate areas and source links are not proof of measurement coverage.

## Principles

- Preserve immutable raw source files and record provenance, retrieval time, licence and source identifiers.
- Keep units, timestamps, coordinates, station/sensor IDs and spatial resolution explicit.
- Never silently treat missing, estimated, reanalysis or low-quality observations as reference measurements.
- Do not manufacture source labels or source-contribution percentages from pollutant thresholds.
- Prevent temporal and spatial leakage; evaluate on later periods and unseen areas.
- Retain uncertainty and abstain when coverage or evidence is inadequate.
- Respect provider terms, API keys, rate limits and redistribution restrictions.

## Repository layout

```
config/                 Area registry and MMR candidate-cluster configuration
data/raw/               Immutable provider responses (git-ignored)
data/processed/         Validated, standardised data (git-ignored)
data/integrated/        Area-time feature tables (git-ignored)
data/metadata/          Source catalogue, manifests and collection logs
docs/                   Data contracts, sources and methodology
scripts/                Command-line collection and validation entry points
src/vayiz/              Reusable Python package
tests/                  Automated tests
```

## Getting started

1. Create an environment: `python -m venv .venv`
2. Activate it and install: `pip install -e ".[dev]"`
3. Review `config/mmr_study_areas.candidates.json` and `docs/MMR_DATA_COLLECTION_PLAN.md`.
4. Do not use broad candidate clusters as centroid coordinates. First obtain authoritative MMR/local boundaries and station coordinates.
5. Configure real study areas only after their geometry and data coverage have been verified.
6. Run `python scripts/validate_dataset.py --help`.

## Data collection strategy

VAYIZ uses a combined public + government strategy, with commercial sources considered where coverage and usage rights are verified. Start with the CPCB CAAQMS station inventory and OpenAQ location/sensor discovery, then assess IMD historical/operational weather products, Open-Meteo reanalysis, MMRDA GIS, OpenStreetMap and Copernicus Sentinel-5P. See:

- [MMR data collection plan](docs/MMR_DATA_COLLECTION_PLAN.md)
- [OpenAQ v3 discovery and collection instructions](docs/OPENAQ_COLLECTION.md)
- [CPCB-attributed OpenCity Mumbai archive](docs/OPEN_CITY_CPCB_ARCHIVE.md)
- [Remaining MMR data acquisition checklist](docs/MMR_REMAINING_DATA_WORK.md)
- [CPCB MMR station inventory (published metadata; live status pending)](data/metadata/cpcb_mmr_station_inventory.csv)
- [Candidate source catalogue](data/metadata/source_catalogue.csv)
- [Collection manifest template](data/metadata/collection_manifest_template.csv)
- [Data sources](docs/DATA_SOURCES.md)
- [Data policy](docs/DATA_POLICY.md)
- [Data schema](docs/DATA_SCHEMA.md)

The existing Open-Meteo Archive collector retrieves historical hourly weather/reanalysis variables for configured area centroids. It has not yet been run for verified MMR study areas. Reanalysis is not a physical local-station measurement.

## Data and secrets

Do not commit raw datasets, credentials, personal information or large model artefacts. Use environment variables for secrets. Commit code, schemas, metadata, documentation and small synthetic test fixtures. Store larger permitted datasets in an approved object store or DVC-compatible remote and commit manifests/checksums.

## Research integrity

Forecasting, spatial estimation, pollution-regime discovery and source attribution are separate tasks and require separate targets and evaluation protocols. SHAP explains model behaviour; it does not establish the physical pollution source. See the methodology documentation before making scientific claims.
