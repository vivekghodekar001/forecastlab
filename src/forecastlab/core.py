"""Time-series forecasting benchmark on real UCI Air Quality CO readings."""
import io, urllib.request, zipfile
import numpy as np

AIRQ_URL = "https://archive.ics.uci.edu/ml/machine-learning-databases/00360/AirQualityUCI.zip"

def load_air_quality_daily():
    req = urllib.request.Request(AIRQ_URL, headers={"User-Agent": "Mozilla/5.0"})
    z = zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(req, timeout=120).read()))
    lines = [l for l in z.read("AirQualityUCI.csv").decode("latin-1").splitlines() if l.strip()]
    daily = {}
    for line in lines[1:]:
        p = line.split(";")
        try: v = float(p[2].replace(",", "."))
        except (ValueError, IndexError): continue
        if v != -200: daily.setdefault(p[0], []).append(v)
    return np.array([np.mean(daily[d]) for d in sorted(daily, key=lambda x: (x[6:], x[3:5], x[:2]))])

def naive_forecast(train, h): return np.repeat(train[-1], h)
def moving_average_forecast(train, h, window=7): return np.repeat(np.mean(train[-window:]), h)
def exp_smoothing_forecast(train, h, alpha=0.3):
    lvl = train[0]
    for x in train[1:]: lvl = alpha * x + (1 - alpha) * lvl
    return np.repeat(lvl, h)
def ridge_forecast(train, h, lags=14, alpha=1.0):
    X = np.array([train[i-lags:i] for i in range(lags, len(train))]); y = train[lags:]
    w = np.linalg.solve(X.T @ X + alpha * np.eye(lags), X.T @ y)
    hist = list(train); out = []
    for _ in range(h):
        p = float(np.dot(hist[-lags:], w)); out.append(p); hist.append(p)
    return np.array(out)

def evaluate(series, horizon=28):
    series = np.asarray(series, dtype=float)
    train, test = series[:-horizon], series[-horizon:]
    methods = {"naive": naive_forecast(train, horizon), "ma7": moving_average_forecast(train, horizon),
               "es": exp_smoothing_forecast(train, horizon), "ridge": ridge_forecast(train, horizon)}
    return {k: {"mae": round(float(np.mean(np.abs(test - v))), 4),
                "rmse": round(float(np.sqrt(np.mean((test - v) ** 2))), 4)} for k, v in methods.items()}
