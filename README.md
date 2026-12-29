# VAYIZ — Area-Level Air Quality Intelligence

VAYIZ is an area-level environmental intelligence platform designed to connect environmental data collection, quality assurance, forecasting, evidence-based source investigation, hotspot prioritisation and intervention impact evaluation.

> **Scope:** VAYIZ is not limited to one city. Each study area is represented explicitly and can be a neighbourhood, industrial zone, traffic corridor, commercial district, construction zone or a custom polygon. A pilot location can be configured later; no city is hard-coded.

## Repository status

This repository currently establishes the reproducible data-engineering foundation. It does not contain downloaded datasets or trained models yet. No example values should be interpreted as observations.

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
config/                 Area registry and collection configuration
data/raw/               Immutable provider responses (git-ignored)
data/processed/         Validated, standardised data (git-ignored)
data/integrated/        Area-time feature tables (git-ignored)
docs/                   Data contracts, sources and methodology
scripts/                Command-line collection and validation entry points
src/vayiz/              Reusable Python package
tests/                  Automated tests
```

## Quick start

1. Create an environment: `python -m venv .venv`
2. Activate it and install: `pip install -e ".[dev]"`
3. Copy `config/areas.example.json` to `config/areas.json` and define real study areas.
4. Set `OPEN_METEO_BASE_URL` only if using a compatible endpoint; no API key is needed for the public archive endpoint under its applicable terms.
5. Run `python scripts/validate_dataset.py --help`.

See [docs/DATA_POLICY.md](docs/DATA_POLICY.md), [docs/DATA_SOURCES.md](docs/DATA_SOURCES.md) and [docs/DATA_SCHEMA.md](docs/DATA_SCHEMA.md) before collecting data.

## Current collector

The initial weather collector retrieves historical hourly weather/reanalysis variables from Open-Meteo Archive for configured area centroids. It writes the provider response to raw JSON and a normalised CSV to processed storage. Reanalysis is not a physical local-station measurement and must be tagged accordingly.

## Data and secrets

Do not commit raw datasets, credentials, personal information or large model artefacts. Use environment variables for secrets. Commit only code, schemas, metadata, documentation and small synthetic test fixtures.

## Research integrity

Forecasting, spatial estimation, pollution-regime discovery and source attribution are separate tasks and require separate targets and evaluation protocols. SHAP explains model behaviour; it does not establish the physical pollution source. See the methodology documentation before making scientific claims.
