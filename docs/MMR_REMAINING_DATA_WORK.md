# VAYIZ MMR — remaining data acquisition work

This document separates executable collection from work requiring authoritative geometry or provider access.

## A. Regional and administrative geometry

Preferred source: MMRDA GIS portal — https://mmrda.maharashtra.gov.in/en/gis

The public GIS landing page describes the MMR region but does not itself establish a downloadable boundary dataset. Before production spatial joins, obtain the official MMR polygon and version/effective date, municipal corporation/council boundaries, ward boundaries where available, CRS metadata and reuse terms.

Do not infer the MMR boundary by dissolving district polygons: MMR includes partial districts and is not identical to a district-boundary union.

If MMRDA does not publish an export, request the authoritative GIS layer from MMRDA or the relevant planning authority. Record the request and response. A third-party digitised polygon may be used for exploratory work only if labelled non-authoritative and independently checked.

## B. OpenAQ

Use docs/OPENAQ_COLLECTION.md. The repository now contains an API v3 discovery and hourly collection client. An API key is required; the pipeline has not been run because credentials are user-owned and must remain private.

## C. CPCB / MPCB station observations

The CPCB station CSV is a published metadata snapshot, not a time-series file. For each station:
1. Verify current status on the relevant CPCB/MPCB portal.
2. Record pollutants, units, method, cadence and QA flags.
3. Test historical date coverage and download/API availability.
4. Retain source identifiers and retrieval timestamp.
5. Compare live metadata with the published inventory without overwriting the source snapshot.

Where no documented public API or bulk export exists, use the provider's approved download route or submit a formal data request. Do not automate undocumented endpoints or bypass access controls.

## D. Weather

- Use IMD operational API products only within documented terms and supported endpoints.
- Use the IMD Data Service Portal to check historical station and gridded product availability, station list, charges and request process.
- Keep Open-Meteo archive data tagged as reanalysis/modelled weather, not physical station observations.
- Do not start area-level extraction until study polygons or documented grid cells are selected.

## E. Satellite

Sentinel-5P/TROPOMI is suitable for regional atmospheric context, not street-level pollutant truth. For each Level-2 product, record product ID, orbit, overpass time, pixel geometry, retrieval algorithm/version, cloud and quality flags, no-data mask, licence and citation.

Aerosol index is not PM2.5 concentration. Satellite NO2 columns are not equivalent to near-surface NO2 concentration. Do not merge satellite pixels with hourly ground measurements without a documented spatiotemporal matching strategy.

## F. Roads, land use and traffic

- OpenStreetMap can supply road geometry and mapped features. Record extraction date, attribution and ODbL compliance.
- Road geometry, road class and road proximity are contextual predictors, not traffic counts.
- Traffic volumes, speeds, congestion and vehicle classes require measured or licensed provider data.
- Before selecting a commercial traffic source, obtain written confirmation of MMR coverage, historical depth, segment resolution, sample data, pricing, retention and ML/model-training rights.
- Never infer vehicle counts from a traffic-colour map layer.

## G. Emissions inventories

For every inventory, capture pollutant, sector, year, unit, spatial resolution, methodology, uncertainty and licence. Annual/coarse inventories are contextual prior information, not hourly source labels.

## H. Acceptance gates before model training

1. Authoritative or explicitly qualified study geometry exists.
2. Station/sensor identity, measurement class and licence are recorded.
3. Temporal coverage and cadence are measured, not assumed.
4. Units are harmonised with documented conversions.
5. QA flags and sensor health are retained.
6. Missingness is profiled; missing values are not converted to zero.
7. Duplicate, timestamp and spatial checks pass.
8. Each target has a defensible label/measurement source.
9. Validation is chronological and includes held-out locations.
10. Data versions, raw checksums, scripts and environment are reproducible.

## Current honest status

The repository contains source metadata and collector code. It does not yet contain a validated, integrated MMR observation dataset. Remaining blockers are authoritative geometry access, provider credentials/permissions, verified CPCB/MPCB time-series access, and source-specific coverage/rights checks.
