# Scientific methodology

The [consolidated V2 notebook](../notebooks/MADOF_ML_Final_Consolidado_V2.ipynb) is the authoritative implementation. This document is an English guide to the existing design.

## Research questions

1. How does hybrid reconstruction perform relative to persistence, retrospective interpolation and climatology as gap duration and auxiliary information vary?
2. How does auxiliary wave history and wind information contribute to significant wave-height forecasting across lead times?
3. Does chronological reconstruction improve forecast availability and paired predictive skill, and how many additional forecasts can be verified?
4. Does the observational record support probabilistic anticipation of high waves and calibrated decision thresholds?

## Experimental design and safeguards

- RJ-4 is the target station, CDRJ-1 the auxiliary wave station. The 30-minute grid is stored in UTC with partitions defined by local Brasília dates.
- The original development window starts 1 March 2024; fitting, selection, calibration, decision and internal test are chronologically separated. The retrospective holdout starts 1 March 2026 and ends before 6 December 2026 (local bin-start convention). Overlapping F1–F3 folds are sensitivity analyses, not independent replicates.
- Retrospective gap filling may use interpolation across observed boundaries. Chronological reconstruction uses the elapsed gap age and contemporaneous/past inputs, with expanding historical reconstruction fits applied only to subsequent data. The first quarter remains unimputed. The final reconstruction policy is frozen after the fitting period. Only measured values are training and verification targets; imputed heights are predictors in B, never ground truth. Actual telemetry availability is an operational assumption, not a verified property of the archived data.
- Linear/logistic models, random forests and MLPs are candidates. Direct predictions span 1, 3, 6, 12 and 24 h. Separate A/B models compare complete systems; a fixed-model outage experiment complements this without establishing general causal attribution.
- Compare error on common measured targets, coverage, additional verifiable origins and extreme-condition errors separately. Use temporal block-bootstrap intervals (48, 96 and 168 h; 96 h reference).
- Exceedance analysis uses 2.5 m as an experimental threshold and fitting-period P95 as sensitivity. Incomplete future labels may be indeterminate. Brier score, average precision and reference predictions inform evaluation. Calibration and threshold selection require sufficient eligible events, including at least eight eligible episodes.
- V2 distinguishes confirmed and indeterminate episode separation due to gaps. Candidate episodes are not necessarily independent, and missing records are not evidence of calm conditions. Classifier weights are preserved, calibration and decisions are re-evaluated on development data, and raw estimates are checked for equality.
- Fourier and wavelet analyses are optional and exploratory, not mandatory model inputs.

## Interpretation and limitations

The comparison is conditional on measured targets and station availability. Long/simultaneous gaps and rare high-wave conditions are sparsely supported. The post-holdout V2 revision is retrospective and cannot establish a second blind test. No operational alert threshold was validated. Single-site results do not establish transferability or performance of a live warning service.

Original detailed documentation: [Portuguese methodology](metodologia.md).
