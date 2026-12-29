# VAYIZ MMR data collection plan

**Status:** Initial implementation plan  
**Geographic scope:** Mumbai Metropolitan Region (MMR)  
**Data strategy:** Combined public + government sources, with commercial sources considered where coverage and rights are verified.

## 1. Geographic scope

MMRDA describes MMR as 6,328 km² and lists nine municipal corporations, nine municipal councils and more than 1,000 villages. The official regional reference is:

- MMRDA overview: https://mmrda.maharashtra.gov.in/en/about-us/about-mmr
- MMRDA GIS portal: https://mmrda.maharashtra.gov.in/en/gis

The repository's initial candidate clusters are Mumbai, Thane, Bhiwandi-Nizampur, Navi Mumbai, Vasai-Virar, Panvel-Uran, Ambarnath and Matheran. They are broad candidate clusters only. They are not final monitoring sites, polygons, centroids or an assumption that every cluster has sufficient data.

The candidate list is stored in `config/mmr_study_areas.candidates.json`. Do not pass its broad cluster names or guessed coordinates into the current centroid-based weather collector.

## 2. First station-inventory finding

A CPCB CAAQMS station-list extract surfaced 27 entries relevant to the MMR candidate geography: Kalyan (1), Mumbai reporting group (21, including a Vasai West row as published), Navi Mumbai (4) and Thane (1). The source list identifies operating agency, coordinates and a published station code. The extracted subset is committed at `data/metadata/cpcb_mmr_station_inventory.csv`.

**This is a discovery inventory only.** It is not proof that all 27 stations are currently operating, provide every pollutant, have continuous historical data, or are all located within the final GIS boundary. The source PDF is a dated published snapshot and the current portal may change. Retain the source's reported city label; use coordinates and the authoritative MMR polygon for spatial assignment. Verify station operation, parameters, history, QA and download access individually before collection.

The current extract does not provide a verified station entry for every candidate cluster (for example Bhiwandi, Panvel-Uran, Ambarnath and Matheran). This is a coverage gap to investigate, not proof that no other monitors or datasets exist there.

Reference: CPCB CAAQMS station list — https://app.cpcbccr.com/ccr_docs/caaqms_list_All_India.pdf

## 3. Sampling design

Use a nested spatial design:

1. **MMR boundary:** authoritative regional polygon and administrative hierarchy.
2. **Candidate clusters:** broad locations used to organise discovery.
3. **Study areas:** verified neighbourhoods, industrial estates, transport corridors, construction zones, sensitive receptors and comparison locations.
4. **Modelling cells:** a consistent grid chosen after assessing source resolution and data density.
5. **Administrative reporting units:** municipal/locality polygons for reports and response assignment.

A 500 m or 1 km grid may be evaluated, but neither resolution is approved yet. Choose a grid only after reviewing monitor density, satellite pixel sizes, road data, computational needs and the spatial support of each dataset. A coarse satellite or reanalysis product must not be presented as street-level measurement.

## 4. Data-source onboarding order

### Priority A — air-quality station inventory

- Start with the CPCB CAAQMS station list: https://app.cpcbccr.com/ccr_docs/caaqms_list_All_India.pdf
- The first MMR-relevant subset is recorded in `data/metadata/cpcb_mmr_station_inventory.csv`.
- Discover additional public sensors through OpenAQ v3 locations: https://docs.openaq.org/resources/locations
- Inspect sensor/parameter metadata, provider, owner, coordinates, operating status, instruments and licence.
- Retrieve measurements from https://docs.openaq.org/resources/measurements only after recording sensor IDs and coverage.
- Keep CPCB/SPCB/reference monitors, community low-cost sensors and other provider classes distinct.
- Determine whether historical data is accessible, not merely whether a station appears on a map.

### Priority B — weather

- Screen IMD APIs for operational current observations and forecasts: https://api.imd.gov.in/public/api_reference.html
- Check IMD Data Service Portal for historical observations and gridded climatological products: https://dsp.imdpune.gov.in/
- Retain the existing Open-Meteo Archive collector as a complementary gridded reanalysis/model source. It is not a substitute for physical station observations.
- Capture wind direction and speed, temperature, humidity, precipitation and pressure where available. Preserve each source's native cadence and measurement class.

### Priority C — geography and satellite

- Obtain MMR and local administrative boundary layers through MMRDA GIS. Verify download availability, coordinate reference system, date and reuse terms.
- Use OpenStreetMap for roads and mapped features, observing ODbL obligations. Do not treat road geometry as traffic counts.
- Evaluate Copernicus Sentinel-5P products for atmospheric context. Record product, pixel support, overpass time, cloud/retrieval QA and missing pixels. Satellite retrievals are not ground monitors.

### Priority D — traffic and emissions

- Screen public transport/traffic authority datasets and commercial providers for actual MMR coverage, historical depth, spatial granularity, costs, storage rights and ML-use terms.
- Do not infer vehicle counts or vehicle classes from traffic-colour tiles.
- Identify emissions inventories with explicit year, pollutant, source sector, spatial resolution and methodology. Annual inventories are contextual features, not hourly source labels.

## 5. Required station and dataset inventory

Before training, create a verified inventory with at least:

- stable source and station/sensor IDs;
- provider, owner and operating agency;
- coordinates and coordinate reference system;
- area/polygon assignment method and distance to candidate areas;
- pollutant/variable and unit;
- measurement class and instrument;
- start/end timestamps and native cadence;
- completeness and missingness;
- QA/calibration and operational status;
- licence, attribution, retention and ML-use terms;
- retrieval timestamp, raw-file path and checksum.

A station's presence in a published inventory does not prove that its historical observations can be downloaded.

## 6. Collection and storage workflow

1. Download authoritative boundaries and station metadata.
2. Create a station inventory and spatial coverage map.
3. Confirm provider access and licence for each source.
4. Collect immutable raw API responses/files with request metadata and checksums.
5. Parse into source-specific processed tables without discarding provider fields.
6. Run timestamp, unit, duplicate, range, missingness, QA and spatial checks.
7. Create documented area/time aggregates only after selecting a defensible spatial assignment method.
8. Build task-specific datasets with lineage and quality summaries.
9. Validate chronologically and hold out entire locations for spatial generalisation.

Raw, processed and integrated datasets remain outside Git by default. Commit code, schemas, manifests, small metadata tables and reproducible instructions. Use an approved object store or DVC-compatible remote for larger files; do not commit credentials or restricted data.

## 7. Scientific safeguards

- No source label is assigned from one pollutant threshold.
- SHAP values explain model behaviour, not physical source truth.
- Keep reference observations, low-cost sensors, satellite retrievals, traffic estimates and reanalysis products distinguishable.
- Missing is not zero. Imputation must be flagged and fitted using training data only.
- Do not assign the nearest monitor to a whole neighbourhood without a validated method.
- Do not mix annual emissions inventories into hourly labels.
- Forecast evaluation uses chronological splits; spatial generalisation uses held-out areas.
- Report uncertainty and abstain when evidence or coverage is inadequate.

## 8. Current implementation status

| Work item | Status |
|---|---|
| MMR region reference identified | Discovery complete |
| Candidate cluster shortlist | Added; not final sites |
| CPCB MMR-relevant station subset | 27 published entries catalogued; per-station verification fields added; live status and historical access pending |
| OpenAQ location/sensor discovery | v3 discovery + sensor inventory code committed; execution requires API key and verified discovery envelope |
| OpenCity-hosted CPCB Mumbai archive | Resource listing found; CKAN discovery/selective download script committed; actual files not yet downloaded |
| IMD API and historical data portals | Identified; endpoint/access check pending |
| Open-Meteo weather collector | Existing code; not run for real MMR areas |
| MMR boundary download | Pending |
| Satellite product selection/download | Pending |
| Traffic coverage and rights | Pending |
| Integrated MMR dataset | Not yet created |

No real MMR observations have been downloaded or validated as part of this plan. The station inventory is published metadata, not a downloaded measurement dataset. This document is an auditable starting point, not a claim that a training dataset already exists.


## 9. New implementation artifacts

- `src/vayiz/openaq.py`: OpenAQ v3 client, bbox discovery, sensor metadata flattening and hourly collection.
- `scripts/discover_opencity_cpcb.py`: discover CPCB-attributed OpenCity resources and selectively download reviewed CSVs.
- `docs/OPEN_CITY_CPCB_ARCHIVE.md`: distinguish 2017–2023 AQI-only data from 2024–2025 15-minute multi-pollutant resources.
- `scripts/discover_openaq.py`: create a sensor inventory from a user-supplied discovery envelope.
- `scripts/collect_openaq.py`: collect hourly aggregates for reviewed sensor IDs.
- `docs/OPENAQ_COLLECTION.md`: credentials, discovery, licence review and collection instructions.
- `data/metadata/collection_manifest_template.csv`: provenance and reproducibility manifest template.
- `data/metadata/cpcb_mmr_station_inventory.csv`: original published metadata retained, with additional blank verification fields for live status, parameters, history, QA, access and rights.

These are code and metadata templates only. They do not mean that OpenAQ or CPCB time-series data have been downloaded.
