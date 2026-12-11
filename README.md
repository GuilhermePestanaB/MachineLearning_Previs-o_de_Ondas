# Wave forecasting under interrupted coastal observations

**Research code for hybrid gap reconstruction, significant wave-height forecasting and high-wave exceedance prediction in Rio de Janeiro, Brazil.**

[Português (original documentation)](README.pt-BR.md) · [Scientific notebook](notebooks/MADOF_ML_Final_Consolidado_V2.ipynb) · [Reproduction guide](docs/reproducibility.md) · [How to cite](CITATION.cff)

> **Status:** consolidated V2 research code; manuscript in preparation for Ocean Dynamics. The computational reference is frozen at commit [`0f0b1d7`](https://github.com/GuilhermePestanaB/MachineLearning_Previs-o_de_Ondas/commit/0f0b1d760f442ef8633194de06f87a6389bcd308). This is a retrospective research prototype, not an operational warning system or a tool for navigation or safety decisions.

## Start here

The [consolidated notebook](notebooks/MADOF_ML_Final_Consolidado_V2.ipynb) is the single entry point for the study. It contains the complete pipeline, including the historical V1 experiment and the subsequent V2 episode-definition revision. The seven earlier notebooks are retained in [the development archive](notebooks/desenvolvimento/README.md) for provenance only; they are not prerequisites.

| Mode | Purpose | Inputs |
| --- | --- | --- |
| `MODO='sintetico'` | Reduced synthetic functional test | No real observations |
| `MODO='resultados'` (as published) | Verify and inspect previously exported artifacts | Four authorized result ZIPs |
| `MODO='completo'` | Reproduce the scientific experiment | Authorized frozen SiMCosta snapshot |

See the [step-by-step English guide](docs/reproducibility.md) before running. Use Python 3.13.18 and the scientific package versions in [requirements.txt](requirements.txt). No raw observations, derived data, trained models, checkpoints or manuscript files are distributed here.

## Scientific design

The study uses RJ-4 as the target buoy and CDRJ-1 as an auxiliary wave station. Observations are harmonized to 30-minute bins. The development period spans March 2024–February 2026, followed by a retrospective holdout from March to December 2026. Direct forecasts have lead times of 1, 3, 6, 12 and 24 hours.

- Compare retrospective reconstruction with chronological reconstruction restricted to information available by the forecast origin.
- Compare systems using observed inputs (A) and observed plus chronologically reconstructed inputs (B), on common measured targets and separate availability metrics.
- Assess incremental auxiliary-wave and wind information, fixed-model outage experiments and temporal block-bootstrap uncertainty.
- Assess high-wave exceedances at an experimental 2.5 m threshold, with P95 sensitivity and explicit missing-label/episode uncertainty. No operational alert threshold was validated.

The V2 revision follows inspection of the original holdout and is transparently reported as retrospective, not a second blind test. See [methodology](docs/methodology.md) and [methodological audit](docs/methodological_audit.md).

## Repository map

| Location | Role |
| --- | --- |
| [notebooks/](notebooks/README.md) | Frozen reference notebook and development history |
| [docs/](docs/README.md) | Scientific design, execution guide, audit and documentation in English and Portuguese |
| [data/](data/README.en.md) | Data access, provenance and station identifiers |
| [results/](results/README.en.md) | Artifact inventory and interpretation |
| [config/](config/protocolos.md) | Protocol identifiers, [ZIP checksums](config/checksums_sha256.txt), [frozen file inventory](config/frozen_code_git_blobs.tsv) |
| [tests/check_notebooks.py](tests/check_notebooks.py) | Structural, syntax and embedded V2 source integrity checks |
| [requirements.txt](requirements.txt) | Recorded direct scientific dependencies |

[Browse the notebooks](notebooks/README.md).

## Reproducibility and preservation

The 9 December 2026 reproduction comparison verified 121 internal checksums and found 121 of 125 archived internal files identical byte-for-byte; the remaining four were provenance records. This comparison was made by the project author with assistance, not by an independent research team. The final execution resumed frozen models from its reproduction directory. See the [reproduction report](docs/reproducibility.md) for scope and limitations.

All eight notebooks, scientific settings, tests, dependency file and recorded protocol/checksum files are byte-identical to the frozen commit. The publication-oriented update changes documentation only and does not refactor or retrain the pipeline.

## Data, attribution and citation

Data source: [SiMCosta/FURG](https://dados.simcosta.furg.br/home). Teaching reference: [André L. Belém, pythonverse](https://github.com/andrebelem/pythonverse). The project originated in MADOF/ASTOC 2026, PPG-DOT/UFF. The software citation metadata names the existing repository author; the eventual manuscript author list is not established by this repository.

Obtain authorization before redistributing data, derivatives or third-party material. The code's redistribution license has not yet been selected by the author and coauthors; public visibility does not grant an open-source license. Cite the frozen commit for computational reproducibility. No journal acceptance or DOI is claimed.
