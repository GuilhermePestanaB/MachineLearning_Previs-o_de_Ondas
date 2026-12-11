# Result artifact guide

The four canonical result ZIPs are retained privately, not distributed through this repository.

| Filename | Content |
| --- | --- |
| MADOF_ML_Final_desenvolvimento.zip | V1 diagnosis, reconstruction, forecasting and classification |
| MADOF_ML_Final_holdout.zip | Retrospective temporal holdout V1 |
| MADOF_ML_Final_v2_desenvolvimento.zip | V2 episode, classification, calibration and decision revision |
| MADOF_ML_Final_v2_holdout.zip | Retrospective holdout revision V2 |

Use V1 for reconstruction, regression and counterfactual results, and V2 for the revised classification and episode tables. Do not count repeated episode rows across scenarios or leads as distinct events. Unavailable validated thresholds do not mean absence of risk.

The notebook verifies manifests and integrates results without retraining in `MODO='resultados'`. See the [reproduction report](../docs/reproducibility.md) and [checksum records](../config/checksums_sha256.txt). This repository contains no result ZIPs, data series or figures. Original documentation: [Portuguese](README.md).
