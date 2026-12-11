# Notebooks

## Reference for the manuscript

[**MADOF_ML_Final_Consolidado_V2.ipynb**](MADOF_ML_Final_Consolidado_V2.ipynb)

Run this notebook alone, following the [reproduction guide](../docs/reproducibility.md). Its scientific code, cell order, parameters, comments and embedded V2 source are preserved byte-for-byte from the [frozen computational commit](https://github.com/GuilhermePestanaB/MachineLearning_Previs-o_de_Ondas/commit/0f0b1d760f442ef8633194de06f87a6389bcd308). The notebook intentionally retains Portuguese source comments and historical identifiers to preserve hashes and checkpoint compatibility.

The pipeline covers data acquisition and snapshot checks, quality control, predictor construction, hybrid reconstruction, A/B forecasting, exceedance classification, protocol registration, testing, export, V2 episode revision and integrated result verification.

## Exploratory analyses

Fourier, wavelets, cross-wavelet transform (XWT) and wavelet coherence (WTC) are optional exploratory material already embedded in the frozen notebook (section 9; `ANALISES_SUPLEMENTARES=False` by default). They are not required predictive features. Autocorrelation and inter-buoy correlations support the physical interpretation. No code has been extracted, removed or reorganized.

## Development archive

The [seven historical notebooks](desenvolvimento/README.md) remain in their original paths. They document earlier experiments, but should not be used as the final manuscript implementation.
