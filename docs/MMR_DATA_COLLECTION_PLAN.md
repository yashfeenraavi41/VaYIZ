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

## 2. Sampling design

Use a nested spatial design:

1. **MMR boundary:** authoritative regional polygon and administrative hierarchy.
2. **Candidate clusters:** broad locations used to organise discovery.
3. **Study areas:** verified neighbourhoods, industrial estates, transport corridors, construction zones, sensitive receptors and comparison locations.
4. **Modelling cells:** a consistent grid chosen after assessing source resolution and data density.
5. **Administrative reporting units:** municipal/locality polygons for reports and response assignment.

A 500 m or 1 km grid may be evaluated, but neither resolution is approved yet. Choose a grid only after reviewing monitor density, satellite pixel sizes, road data, computational needs and the spatial support of each dataset. A coarse satellite or reanalysis product must not be presented as street-level measurement.

## 3. Data-source onboarding order

### Priority A — air-quality station inventory

- Start with the CPCB CAAQMS station list: https://app.cpcbccr.com/ccr_docs/caaqms_list_All_India.pdf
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

## 4. Required station and dataset inventory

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

## 5. Collection and storage workflow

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

## 6. Scientific safeguards

- No source label is assigned from one pollutant threshold.
- SHAP values explain model behaviour, not physical source truth.
- Keep reference observations, low-cost sensors, satellite retrievals, traffic estimates and reanalysis products distinguishable.
- Missing is not zero. Imputation must be flagged and fitted using training data only.
- Do not assign the nearest monitor to a whole neighbourhood without a validated method.
- Do not mix annual emissions inventories into hourly labels.
- Forecast evaluation uses chronological splits; spatial generalisation uses held-out areas.
- Report uncertainty and abstain when evidence or coverage is inadequate.

## 7. Current implementation status

| Work item | Status |
|---|---|
| MMR region reference identified | Discovery complete |
| Candidate cluster shortlist | Added; not final sites |
| CPCB station inventory source | Identified; extraction pending |
| OpenAQ location/sensor discovery | API documented; collection pending |
| IMD API and historical data portals | Identified; endpoint/access check pending |
| Open-Meteo weather collector | Existing code; not run for real MMR areas |
| MMR boundary download | Pending |
| Satellite product selection/download | Pending |
| Traffic coverage and rights | Pending |
| Integrated MMR dataset | Not yet created |

No real MMR observations have been downloaded or validated as part of this plan. This document is an auditable starting point, not a claim that a dataset already exists.
