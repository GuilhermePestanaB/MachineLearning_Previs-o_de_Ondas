# Methodological audit and scope

This English guide summarizes the existing [Portuguese audit](auditoria.md). The full private independent review is not redistributed.

| Issue | Implemented safeguard |
| --- | --- |
| Temporal leakage | Chronological partitioning, trailing features, expanding-window reconstruction, measured targets and causal tests |
| Missing observations | Separate retrospective/chronological policies and supported artificial outages; uncertainty and availability reported separately |
| A/B comparisons | Common target support, additional origins, fixed-model input perturbations and temporal block bootstrap |
| High waves | Known versus indeterminate labels, onset versus ongoing events, reference forecasts, monotonicity and support requirements |
| Temporal robustness | Fitting-only P95, overlapping sensitivity folds, frozen development and retrospective holdout |
| Episode uncertainty | V2 distinguishes confirmed separation from unknown separation; a gap is not evidence of calm |
| Reproducibility | Snapshot, protocol and source checksums, internal tests and exported artifact comparison |

## Why preserve both V1 and V2?

V1 required 24 consecutive hours of observed below-threshold heights to separate episodes. Inspection of the first 2026 holdout revealed that this could merge observed exceedances across months when the record was interrupted. V2 reports candidate groupings and censored separations while preserving conservative event eligibility. Calibration and decision were re-evaluated on the development partitions, and the original classifier outputs were retained and checked. None of the 50 development configurations supported a validated calibration or alert threshold.

The revised holdout is a retrospective post-correction analysis. It is not a new independent test. The original V1 and V2 procedures are both necessary for reproducing the historical result chain. Therefore the code, including the embedded V2 source, has not been rewritten for presentation.

## Residual limitations

Independent reproduction by another research team remains outstanding. The recorded final run recovered frozen models, and exported artifact comparison did not independently recompute every metric from the Parquet files or inspect binary weights. Actual telemetry latency, historical deployment consistency and remaining station metadata require confirmation. Data redistribution and code licensing are pending author authorization. No operational warning system was validated.
