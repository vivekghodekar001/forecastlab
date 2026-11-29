import json, sys
sys.path.insert(0, "src")
from forecastlab.core import benchmark
print(json.dumps({"synthetic_series_benchmark_horizon_28": benchmark()}, indent=2))
