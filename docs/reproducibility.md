# Reproduction and verification

## Before running

Use the [frozen notebook](../notebooks/MADOF_ML_Final_Consolidado_V2.ipynb) with Python 3.13.18 and the recorded direct scientific versions in [requirements.txt](../requirements.txt). The full transitive environment, operating system and BLAS configuration are not locked. Use a fresh kernel; do not install packages into a session with loaded models.

```bash
git clone https://github.com/GuilhermePestanaB/MachineLearning_Previs-o_de_Ondas.git
cd MachineLearning_Previs-o_de_Ondas
python -m venv .venv
# Activate the virtual environment for your OS.
python -m pip install -r requirements.txt
python tests/check_notebooks.py
jupyter lab
```

The structural test does not train models or verify real-data metrics. The notebook also provides internal synthetic tests. Local Jupyter users set `USAR_DRIVE=False`; Colab users may mount their own Drive.

## Choose one execution mode

| Setting | Use |
| --- | --- |
| `MODO='sintetico'` | Reduced synthetic end-to-end test, no scientific evidence |
| `MODO='resultados'` | Read and validate the four existing authorized ZIPs; no training |
| `MODO='completo'` | Reproduce the original experiment using authorized data |

For results mode, put all four exact canonical ZIP filenames in the directory specified by `PASTA_ARQUIVOS`, or retain the original Drive directory structure. See [artifact inventory](../results/README.en.md).

For full reproduction, place the authorized unchanged `diagnostico_comparativo_simcosta.zip` at `SNAPSHOT`. Check its SHA-256 against [the recorded checksums](../config/checksums_sha256.txt). Reacquiring data via API may produce a different dataset; do not treat that as an identical reproduction.

### Pass 1 — development

In the notebook configuration, set the following values (leave all other scientific settings unchanged):

```python
MODO = 'completo'
FONTE = 'snapshot'
USAR_CHECKPOINTS = True
FORCAR_RETREINO = True
DIRETORIO_REPRODUCAO = 'reproduction_01'
ANALISES_SUPLEMENTARES = False
EXECUTAR_HOLDOUT = False
HASH_PROTOCOLO_APROVADO = ''
HASH_V2_APROVADO = ''
```

Use a new directory name. Run all cells. If interrupted after generating valid checkpoints in this reproduction, resume with `FORCAR_RETREINO=False` in the same directory rather than overwrite frozen files. Only load your own verified joblib artifacts; deserializing untrusted joblib files is unsafe.

### Pass 2 — retrospective holdout

Inspect development artifacts and record the printed V1 and V2 hashes. Restart the kernel, keep the same reproduction directory and set `FORCAR_RETREINO=False`, `EXECUTAR_HOLDOUT=True` and both approval hashes to the values generated in that run. Run all cells. The two-pass procedure prevents inadvertent evaluation before protocol approval. Do not choose parameters based on holdout results.

Compare all four output archives and their internal manifests with the historical references. ZIP-level checksums may differ due to packaging and provenance; investigate scientific discrepancies instead of forcing matches. Keep authorized input and outputs outside version control.

## Recorded reproduction — 9 December 2026

| Archive | Verified internal checksums | Internal files identical to historical run |
| --- | ---: | ---: |
| V1 development | 46 | 47/47 |
| V1 holdout | 39 | 38/40 |
| V2 development | 19 | 19/20 |
| V2 holdout | 17 | 17/18 |
| Total | 121 | 121/125 |

Four different files were provenance records: `manifesto_final.json` and `protocolo_congelado.csv` in V1 holdout, and `manifesto_v2.json` in each V2 archive. Exported time series, numerical tables and figures matched byte-for-byte. V1's protocol hash matched; V2's hash incorporates parent artifacts and changed. The final log resumed frozen models from the reproduction directory; it does not show the full earlier training. This is verification of exported artifacts, not independent recomputation of all Parquet metrics or replication by an external team.

## Frozen code

The [computational commit](https://github.com/GuilhermePestanaB/MachineLearning_Previs-o_de_Ondas/commit/0f0b1d760f442ef8633194de06f87a6389bcd308) and [file inventory](../config/frozen_code_git_blobs.tsv) preserve the exact eight notebooks, environment specification, tests and protocol records. These are Git blob IDs (not SHA-256 checksums). For example, verify a local copy with:

```bash
git hash-object notebooks/MADOF_ML_Final_Consolidado_V2.ipynb
```

Expected: `cee8f9d51d5ba7cad50584ffc318df8c9947f32e`.

The publication-oriented update changed no executable source or dependency. The frozen branch is a convenient backup; the commit SHA is the permanent reference.

See also the [original Portuguese report](reprodutibilidade.md) and [protocol identifiers](../config/protocolos.md).
