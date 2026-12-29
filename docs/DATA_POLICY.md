# Data quality, provenance and research policy

## Non-negotiable rules

1. **Raw is immutable:** store the exact provider response, retrieval timestamp, request parameters (excluding secrets), provider, endpoint, licence/terms URL and checksum.
2. **No fabricated observations:** synthetic/example values are test fixtures only and must never enter training or reported results.
3. **Keep measurement types distinct:** reference monitor, low-cost sensor, satellite retrieval, modelled/reanalysis product and traffic estimate are different observation classes.
4. **Missing is not zero:** retain missingness indicators and document any imputation. Do not impute across long gaps without a justified method.
5. **Units are mandatory:** convert only through explicit, tested transformations; preserve source units in raw data.
6. **Quality flags travel with values:** calibration status, validation status, sensor health and provider QA flags must remain accessible downstream.
7. **Spatial support matters:** point readings, grid-cell estimates, road-segment estimates and polygon aggregates are not interchangeable. Record spatial resolution and aggregation method.
8. **No false source labels:** pollutant signatures can support hypotheses but rarely uniquely identify a source. Ground truth requires independent source-apportionment evidence or verified activity/event records.
9. **No leakage:** split chronologically for forecasting and hold out entire areas for spatial generalisation tests. Fit preprocessing only on training partitions.
10. **Reproducibility:** version source manifests, code, configurations, feature definitions and model parameters.

## Quality gates

A dataset is not ML-ready until it passes schema, unit, timestamp, duplicate, range, missingness, provenance and spatial-coverage checks. Thresholds must be pollutant- and provider-specific and documented rather than guessed globally.

## Imputation

Keep original values and add imputed flags. Fit imputation methods on training data only. Report results both with and without imputed periods when material.

## Source attribution

Do not translate NO2=traffic, SO2=industry, or PM10=dust as deterministic rules. These pollutants have multiple sources and atmospheric processes. Report ranked hypotheses with evidence, confidence/uncertainty and limitations; abstain when evidence is insufficient.

## Data governance

Check each provider's licence, attribution requirements, retention rules, API terms and permitted ML/training use before ingestion or redistribution. Do not bypass authentication, rate limits or paywalls.
