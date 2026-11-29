import numpy as np
from sklearn.linear_model import Ridge

def make_series(n=240, seed=7):
    # Synthetic series: trend + weekly seasonality + noise.
    rng = np.random.default_rng(seed)
    t = np.arange(n)
    return 50 + 0.08 * t + 6 * np.sin(2 * np.pi * t / 7) + rng.normal(0, 1.5, n)

def mae(y, p): return float(np.mean(np.abs(np.asarray(y) - np.asarray(p))))
def rmse(y, p): return float(np.sqrt(np.mean((np.asarray(y) - np.asarray(p)) ** 2)))

def naive_forecast(train, horizon):
    return np.repeat(train[-1], horizon)

def moving_average_forecast(train, horizon, window=7):
    return np.repeat(np.mean(train[-window:]), horizon)

def exp_smoothing_forecast(train, horizon, alpha=0.3):
    level = train[0]
    for x in train[1:]:
        level = alpha * x + (1 - alpha) * level
    return np.repeat(level, horizon)

def ridge_forecast(train, horizon, lags=14):
    X = np.array([train[i - lags:i] for i in range(lags, len(train))])
    y = train[lags:]
    model = Ridge(alpha=1.0).fit(X, y)
    hist = list(train[-lags:]); preds = []
    for _ in range(horizon):
        p = float(model.predict(np.array([hist[-lags:]]))[0])
        preds.append(p); hist.append(p)
    return np.array(preds)

def benchmark(series=None, horizon=28):
    series = make_series() if series is None else np.asarray(series, dtype=float)
    train, test = series[:-horizon], series[-horizon:]
    methods = {"naive": naive_forecast, "moving_average": moving_average_forecast,
               "exp_smoothing": exp_smoothing_forecast, "ridge_lags": ridge_forecast}
    return {name: {"mae": round(mae(test, fn(train, horizon)), 3),
                   "rmse": round(rmse(test, fn(train, horizon)), 3)}
            for name, fn in methods.items()}
