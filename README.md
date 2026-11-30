<table align="center"><tr><td><img src="assets/logo.webp" alt="forecastlab logo" width="96"></td><td>

# forecastlab

**Four forecasters. One honest scoreboard.**

</td></tr></table>

<p align="center"><img src="assets/banner.png" alt="forecastlab banner" width="100%"></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/forecastlab/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://forecastlab-puce.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://forecastlab-puce.vercel.app">https://forecastlab-puce.vercel.app</a></p>

## Overview

A forecasting benchmark on 355 days of real carbon-monoxide readings. Naive, moving-average, exponential-smoothing and ridge forecasters are scored on the same held-out 28 days — and the moving average honestly wins. A live mode forecasts from Open-Meteo CO data.

## Highlights

- Four methods scored on identical held-out data
- Ridge with lag features, intercept, weekly lags and trend
- Prediction band from residual dispersion
- Live Open-Meteo CO mode
- Input-first: paste your own numeric series and forecast it with any method

## Architecture

```mermaid
flowchart LR
  A[Daily CO series] --> B[Train window]
  B --> C[4 forecasters]
  C --> D[28-day forecast]
  D --> E[MAE / RMSE scoreboard]
```

## Dataset

| Field | Value |
| --- | --- |
| Name | UCI Air Quality — daily mean CO |
| Source | https://archive.ics.uci.edu/dataset/360/air+quality |
| Size | 355 |
| Notes | Real hourly CO sensor readings aggregated to daily means. |

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| ma7 | MAE 0.5918 · RMSE 0.6612 |
| ridge | MAE 0.6056 · RMSE 0.7076 |
| es | MAE 0.6072 · RMSE 0.6823 |
| naive | MAE 0.674 · RMSE 0.7672 |

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/forecastlab.git
cd forecastlab
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Usage

```python
from forecastlab.core import load_daily_co, ridge_forecast
series = load_daily_co()
print(ridge_forecast(series, horizon=28))
```

## Project structure

```text
forecastlab/
├── src/forecastlab/        # core logic (dataset loaders, models, evaluation)
├── scripts/run_demo.py    # end-to-end demo on the real dataset
├── tests/test_core.py     # offline unit tests (no network)
├── index.html             # live interactive demo
├── assets/                # logo + banner
└── Dockerfile             # containerized run
```

## Design

The live demo uses a **Spatial glass terminal with bento analytics** interface: a compact tabbed app shell (tool first, results and methods one tap away) so the working tool fits the viewport with minimal scrolling.

## Limitations

Single-city univariate series; missing-value gaps removed before daily aggregation.

## Roadmap

- Expand automated tests around edge cases
- Add dataset versioning notes when upstream data changes
- Benchmark against one additional baseline

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
