import numpy as np
from forecastlab.core import make_series, benchmark, mae, rmse, naive_forecast

def test_series_shape():
    assert make_series(100).shape == (100,)

def test_metrics_zero_for_perfect():
    y = np.array([1.0, 2.0, 3.0])
    assert mae(y, y) == 0.0 and rmse(y, y) == 0.0

def test_naive_repeats_last():
    assert list(naive_forecast(np.array([1.0, 5.0]), 3)) == [5.0, 5.0, 5.0]

def test_benchmark_has_all_methods():
    res = benchmark()
    assert set(res) == {"naive", "moving_average", "exp_smoothing", "ridge_lags"}
    assert all(v["mae"] >= 0 and v["rmse"] >= v["mae"] for v in res.values())
