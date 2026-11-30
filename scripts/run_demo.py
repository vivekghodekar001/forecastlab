from forecastlab.core import load_air_quality_daily, evaluate

if __name__ == "__main__":
    s = load_air_quality_daily()
    print(f"Daily CO series: {len(s)} days")
    for k, v in evaluate(s).items(): print(k, v)
