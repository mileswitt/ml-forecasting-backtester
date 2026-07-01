from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from forecasting import LinearRegressionModel, MovingAverageModel, build_feature_rows, generate_price_series, run_backtest


def main():
    points = generate_price_series(days=320)
    rows = build_feature_rows(points)
    models = {
        "moving_average": MovingAverageModel(),
        "linear_regression": LinearRegressionModel()
    }

    for name, model in models.items():
        result = run_backtest(rows, model)
        print(f"{name}: {result}")


if __name__ == "__main__":
    main()
