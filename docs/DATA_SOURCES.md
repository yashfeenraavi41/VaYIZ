# Candidate data sources — verification required

This is a discovery shortlist, not a claim that every source covers every country, area, date range or variable. Verify current access, spatial/temporal coverage, licence and ML-use terms before collection.

| Domain | Candidate | Potential use | Important limitation |
|---|---|---|---|
| Air quality | OpenAQ API | Station/sensor observations and metadata | Coverage depends on upstream providers; inspect provenance, units, QA and terms |
| Air quality | PurpleAir | Community low-cost PM sensors | Calibration, siting and sensor bias need evaluation; not automatically reference-grade |
| Weather | Open-Meteo Archive | Historical hourly weather/reanalysis | Reanalysis/model product, not local physical station measurement; resolution varies by product |
| Geography | OpenStreetMap | Roads, land use and points of interest | Community map data; not traffic counts; follow ODbL attribution/share-alike obligations |
| Satellite | Copernicus / Sentinel products | Aerosol and atmospheric context | Retrievals have cloud, resolution, overpass and variable-specific constraints |
| Traffic | HERE / TomTom / other providers | Traffic speed, travel time or volume estimates | Coverage, history, cost and ML storage rights vary; verify geography before designing around it |
| Emissions | Published inventories and research datasets | Contextual source intensity | Often coarse, annual or modelled; not hourly ground truth |

## Government-data constraint

The project team has indicated that direct government data collection is currently unavailable. Clarify whether this excludes only direct requests/partnerships or also publicly accessible datasets whose upstream provider is a government agency. Open aggregators may re-host government-origin measurements; provenance must be inspected rather than assumed.

## Source onboarding checklist

Record provider, dataset/endpoint, geography, date range, native temporal cadence, spatial resolution, units, measurement class, missingness, QA/calibration, licence/terms, attribution, API limits, retrieval date and intended ML use. Reject a source if permitted use is unclear.
