<p align="center"><img src="assets/banner.png" alt="forecastlab banner" width="100%"></p>

<h1 align="center">forecastlab</h1>

<p align="center"><strong>Four forecasters. One honest scoreboard.</strong></p>

<p align="center">
  <img src="https://github.com/vivekghodekar001/forecastlab/actions/workflows/ci.yml/badge.svg" alt="CI">
  <img src="https://img.shields.io/badge/python-3.11-blue" alt="Python 3.11">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT">
  <a href="https://forecastlab-puce.vercel.app"><img src="https://img.shields.io/badge/live-demo-brightgreen" alt="Live demo"></a>
</p>

<p align="center">🚀 <strong>Live demo:</strong> <a href="https://forecastlab-puce.vercel.app">https://forecastlab-puce.vercel.app</a></p>

forecastlab benchmarks naive, moving-average, exponential-smoothing, and ridge-regression forecasters on real daily carbon-monoxide readings from the UCI Air Quality dataset (355 days). On this series the 7-day moving average honestly beats the ridge model — the scoreboard reports what the data says.

## Dataset

**UCI Air Quality — daily mean CO** — Real hourly CO sensor readings aggregated to daily means. Source: https://archive.ics.uci.edu/dataset/360/air+quality

## Results (measured on held-out real data)

| Metric | Value |
| --- | --- |
| naive MAE / RMSE | 0.674 / 0.7672 |
| ma7 MAE / RMSE | 0.5918 / 0.6612 |
| es MAE / RMSE | 0.6072 / 0.6823 |
| ridge MAE / RMSE | 0.6234 / 0.7003 |

## Features

- Four forecasters behind one evaluate() API
- Held-out 28-day evaluation with MAE/RMSE
- Web tool benchmarks any user-supplied series
- Forecast CSV export

## Quickstart

```bash
git clone https://github.com/vivekghodekar001/forecastlab.git
cd forecastlab
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Limitations

Univariate methods only; no exogenous variables (weather, holidays) or probabilistic intervals.

---
<p align="right"><sub>Trained and tested on a real public dataset · metrics measured on held-out data</sub></p>
