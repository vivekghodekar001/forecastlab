import numpy as np
from forecastlab.core import naive_forecast, moving_average_forecast, ridge_forecast, evaluate

S = np.array([10 + 0.1 * t + np.sin(t) for t in range(120)], dtype=float)

def test_naive_repeats_last():
    assert list(naive_forecast(S, 3)) == [S[-1]] * 3

def test_moving_average_value():
    assert abs(moving_average_forecast(S, 2)[0] - S[-7:].mean()) < 1e-9

def test_ridge_forecast_length_and_finite():
    f = ridge_forecast(S, 10)
    assert len(f) == 10 and np.all(np.isfinite(f))

def test_evaluate_returns_all_methods():
    m = evaluate(S, horizon=14)
    assert set(m) == {"naive", "ma7", "es", "ridge"}
    assert all(v["mae"] >= 0 and v["rmse"] >= v["mae"] - 1e-9 for v in m.values())
