# Candidate data sources — combined public + government strategy

VAYIZ will combine publicly accessible sources, government-published data, research datasets, community sensor data and commercial providers where useful. Inclusion is conditional on source provenance, spatial/temporal coverage, data quality, licence, retention and permitted ML use.

| Domain | Candidate | Potential use | Important limitation |
|---|---|---|---|
| Regional geography | MMRDA GIS | MMR and administrative boundaries | Verify which layers are downloadable and their reuse terms |
| Air quality | CPCB CAAQMS network | Reference/automated station inventory and observations | Station list is not itself a complete historical time-series download; verify station status and access |
| Air quality | OpenAQ API v3 | Discover stations, owners, sensors, parameters, licences and measurements | Does not represent all global data; inspect upstream provenance and licences |
| Air quality | OpenCity-hosted CPCB Mumbai archive | 2017–2023 hourly AQI resources and selected 2024–2025 15-minute multi-pollutant resources | Different resources have different schemas and periods; keep AQI-only history separate from pollutant concentrations and validate each station/file |
| Air quality | PurpleAir/community sensors | Supplementary PM observations | Calibration, siting and bias evaluation required; not automatically reference-grade |
| Weather | IMD API and Data Service Portal | Current observations, forecasts, historical station or gridded products where accessible | API endpoints have different temporal products; historical data may require registration or payment |
| Weather | Open-Meteo Archive | Historical hourly weather/reanalysis covariates | Reanalysis/model product, not a local physical station measurement; resolution varies by product |
| Geography | OpenStreetMap | Roads and mapped points of interest | Community map data; not traffic counts; follow ODbL obligations |
| Satellite | Copernicus Sentinel-5P | Atmospheric pollutant and aerosol context | Pixel support, cloud screening, overpass time and retrieval QA; not street-level ground measurements |
| Traffic | Public authorities and commercial providers | Speed, travel time, counts or vehicle activity if actually available | Verify MMR coverage, historical depth, cost and ML/storage rights |
| Emissions | Government and research inventories | Contextual sector/source intensity | Often annual, coarse or modelled; not hourly ground truth |

## Combined-source governance

For every dataset, record provider, upstream owner, endpoint, geography, date range, native cadence, spatial support, units, measurement class, QA, missingness, licence, attribution, API limits, retrieval date and intended ML use.

An aggregator is not automatically the original data owner. OpenAQ may expose measurements from different upstream providers; inspect provider, owner and licence metadata for each location/sensor. Do not assume that all upstream sources share the same terms.

## Source onboarding checklist

1. Confirm the source exists and covers the intended MMR geography.
2. Confirm historical date coverage and native temporal cadence.
3. Confirm station/sensor coordinates or raster/polygon spatial support.
4. Confirm measurement class and instrument/retrieval method.
5. Confirm units, QA flags, calibration and missingness.
6. Confirm licence, attribution, retention, redistribution and ML-use permissions.
7. Save raw response/file, retrieval metadata and checksum.
8. Add the source to `data/metadata/source_catalogue.csv` and document any restrictions.

## Reference links

- MMRDA GIS: https://mmrda.maharashtra.gov.in/en/gis
- MMRDA region description: https://mmrda.maharashtra.gov.in/en/about-us/about-mmr
- CPCB CAAQMS station list: https://app.cpcbccr.com/ccr_docs/caaqms_list_All_India.pdf
- OpenAQ locations: https://docs.openaq.org/resources/locations
- OpenAQ measurements: https://docs.openaq.org/resources/measurements
- OpenCity Mumbai CPCB-attributed archive: https://data.opencity.in/dataset/mumbai-hourly-air-quality-reports
- IMD API reference: https://api.imd.gov.in/public/api_reference.html
- IMD Data Service Portal: https://dsp.imdpune.gov.in/
- Copernicus Sentinel-5P documentation: https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel5P.html
- OpenStreetMap copyright and ODbL: https://www.openstreetmap.org/copyright
- Open-Meteo historical weather: https://open-meteo.com/en/docs/historical-weather-api
