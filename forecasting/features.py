from dataclasses import dataclass


@dataclass(frozen=True)
class FeatureRow:
    day: int
    close: float
    short_return: float
    long_return: float
    volatility: float
    target_up: int


def pct_change(current, previous):
    if previous == 0:
        return 0.0
    return (current - previous) / previous


def build_feature_rows(points, short_window=5, long_window=20):
    rows = []
    for index in range(long_window, len(points) - 1):
        current = points[index].close
        short_previous = points[index - short_window].close
        long_previous = points[index - long_window].close
        short_return = pct_change(current, short_previous)
        long_return = pct_change(current, long_previous)
        recent_returns = [
            pct_change(points[i].close, points[i - 1].close)
            for i in range(index - short_window + 1, index + 1)
        ]
        mean_return = sum(recent_returns) / len(recent_returns)
        volatility = sum((value - mean_return) ** 2 for value in recent_returns) / len(recent_returns)
        target_up = int(points[index + 1].close > current)
        rows.append(
            FeatureRow(
                day=points[index].day,
                close=current,
                short_return=short_return,
                long_return=long_return,
                volatility=volatility,
                target_up=target_up
            )
        )
    return rows
