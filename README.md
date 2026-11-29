# forecastlab

**A compact time-series forecasting benchmark — naive, moving-average, exponential-smoothing, and ridge-lag forecasters scored with MAE/RMSE.**

## Features
- Synthetic series generator (trend + weekly seasonality + noise, seeded)
- Four forecasters behind one interface, including a ridge regression on lag features with recursive multi-step prediction
- MAE/RMSE evaluation on a held-out horizon
- One-command benchmark that prints a JSON results table

## Architecture
```text
synthetic series ─► train/test split (horizon 28)
                      ├─► naive            ─┐
                      ├─► moving average    ├─► MAE / RMSE table
                      ├─► exp. smoothing    │
                      └─► ridge on lags    ─┘
```

## Quickstart
```bash
git clone <this-repo-url>
cd forecastlab
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest
python -m pytest -q
PYTHONPATH=src python scripts/run_demo.py
```

## Usage
```python
from forecastlab.core import benchmark
benchmark()  # -> {"naive": {"mae": ..., "rmse": ...}, ...}
```

## Results (measured)
Synthetic series, 240 points, 28-step horizon (seed 7). Reproduce with `scripts/run_demo.py`.

| Method | MAE | RMSE |
|---|---:|---:|
| Naive | 5.768 | 6.926 |
| Moving average (7) | 3.831 | 4.435 |
| Exponential smoothing (α=0.3) | 3.781 | 4.341 |
| Ridge on 14 lags | **1.398** | **1.759** |

Tests: 4 passed.

## Limitations
- Single synthetic series; no real-world datasets bundled
- Point forecasts only — no prediction intervals
- Ridge uses raw lags only (no calendar/Fourier features)

## Roadmap
- Rolling-origin backtesting across multiple series
- Prediction intervals and quantile forecasts
- Optional ARIMA/gradient-boosting forecasters

## Tech stack
Python, NumPy, scikit-learn, pytest. MIT license.
