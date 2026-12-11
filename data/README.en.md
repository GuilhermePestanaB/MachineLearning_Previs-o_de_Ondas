# Input data and provenance

Source: [SiMCosta/FURG](https://dados.simcosta.furg.br/home). API access is not permission to redistribute observations or derivatives. Real datasets and checkpoints remain private pending applicable authorization.

| Station | API ID | Role |
| --- | ---: | --- |
| RJ-4 | 12 | Target spectral significant wave height and local environmental variables |
| RJ-3 | 3 | Historical comparison |
| CDRJ-1 | 518 | Auxiliary wave observations and sea/swell partitions |
| DHN-304 | 304 | Relative water level |

Comparative acquisition covers 2023–December 2026 with station-specific intervals. The development grid is 30 minutes, 1 March 2024–1 March 2026 (exclusive bin-start end). The retrospective holdout runs from 1 March to before 6 December 2026. See the [notebook](../notebooks/MADOF_ML_Final_Consolidado_V2.ipynb) for field names, processing, masks and time boundaries.

## Authorized reproduction input

The only real-data input required for the snapshot-based complete run is `diagnostico_comparativo_simcosta.zip`. Obtain authorized access from the data provider or study author; do not repackage it. Its expected SHA-256 is recorded in [checksums](../config/checksums_sha256.txt). Previous intermediate ZIPs are not required for training from scratch. Reacquisition via API is subject to access conditions and potential dataset changes.

See the [reproduction guide](../docs/reproducibility.md). Do not commit credentials, data, derivatives or binary models. The [Portuguese data documentation](README.md) remains unchanged.
