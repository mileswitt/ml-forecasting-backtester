class MovingAverageModel:
    def fit(self, rows):
        return self

    def predict_probability(self, row):
        signal = row.short_return * 0.7 + row.long_return * 0.3
        if signal > 0.015:
            return 0.7
        if signal < -0.015:
            return 0.3
        return 0.5


class LinearRegressionModel:
    def __init__(self, learning_rate=0.2, epochs=120):
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.weights = [0.0, 0.0, 0.0]
        self.bias = 0.0

    def fit(self, rows):
        for _ in range(self.epochs):
            for row in rows:
                features = [row.short_return, row.long_return, row.volatility * 100]
                prediction = self._linear(features)
                error = prediction - row.target_up
                for index, value in enumerate(features):
                    self.weights[index] -= self.learning_rate * error * value
                self.bias -= self.learning_rate * error
        return self

    def predict_probability(self, row):
        features = [row.short_return, row.long_return, row.volatility * 100]
        value = self._linear(features)
        return max(0.0, min(1.0, value))

    def _linear(self, features):
        return self.bias + sum(weight * value for weight, value in zip(self.weights, features))
