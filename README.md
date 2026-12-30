# Time-series forecasting — exploratory notebook archive

A historical exploratory notebook for a coded time-series forecasting competition. It is not a validated investment model, a deployable application, or a reliable forecast.

## Current evidence

`notebooks/analysis.ipynb` contains 18 saved cells, with archived errors in cells 3 and 4 (`NameError: train` undefined) and cell 9 (`IndexError`). Its hardcoded Kaggle train/test Parquet paths and working-directory output are unavailable. The original notebook and stored outputs are retained exactly so errors and incomplete analysis remain visible.

The saved environment in `requirements.txt` is a historical broad notebook freeze, including platform-specific dependencies, not a cross-platform reproducibility guarantee. The original data snapshot and independent held-out results were not available for a rerun.

## Read-only archive check

```sh
python -B repro/audit_archive.py
```

The command reports saved execution errors and notebook structure, then fails explicitly when error outputs remain. It does not execute notebook cells, download data, tune models, write results, or generate forecasts.

Keep the source archived rather than presenting incomplete exploratory work as a supported product.
