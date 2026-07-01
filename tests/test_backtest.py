import unittest

from forecasting import LinearRegressionModel, MovingAverageModel, build_feature_rows, generate_price_series, run_backtest


class BacktestTests(unittest.TestCase):
    def setUp(self):
        points = generate_price_series(days=260)
        self.rows = build_feature_rows(points)

    def test_feature_rows_have_targets(self):
        self.assertGreater(len(self.rows), 100)
        self.assertIn(self.rows[0].target_up, [0, 1])

    def test_moving_average_backtest_returns_metrics(self):
        result = run_backtest(self.rows, MovingAverageModel())
        self.assertGreaterEqual(result.trades, 0)
        self.assertGreaterEqual(result.max_drawdown, 0)

    def test_linear_regression_predicts_probability(self):
        model = LinearRegressionModel().fit(self.rows[:120])
        probability = model.predict_probability(self.rows[121])
        self.assertGreaterEqual(probability, 0)
        self.assertLessEqual(probability, 1)


if __name__ == "__main__":
    unittest.main()
