from dataclasses import dataclass


@dataclass(frozen=True)
class BacktestResult:
    trades: int
    strategy_return: float
    buy_hold_return: float
    max_drawdown: float
    win_rate: float


def run_backtest(rows, model, train_size=120, threshold=0.55):
    if len(rows) <= train_size + 1:
        raise ValueError("Not enough rows for requested train_size")

    model.fit(rows[:train_size])
    equity = 1.0
    peak = 1.0
    max_drawdown = 0.0
    wins = 0
    trades = 0

    for index in range(train_size, len(rows) - 1):
        row = rows[index]
        next_row = rows[index + 1]
        probability = model.predict_probability(row)
        if probability < threshold:
            continue
        trades += 1
        daily_return = (next_row.close - row.close) / row.close
        equity *= 1 + daily_return
        if daily_return > 0:
            wins += 1
        peak = max(peak, equity)
        drawdown = (peak - equity) / peak
        max_drawdown = max(max_drawdown, drawdown)

    first = rows[train_size].close
    last = rows[-1].close
    buy_hold_return = (last - first) / first
    strategy_return = equity - 1
    win_rate = wins / trades if trades else 0.0

    return BacktestResult(
        trades=trades,
        strategy_return=round(strategy_return, 4),
        buy_hold_return=round(buy_hold_return, 4),
        max_drawdown=round(max_drawdown, 4),
        win_rate=round(win_rate, 4)
    )
