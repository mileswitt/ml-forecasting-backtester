# ML Forecasting and Backtesting Pipeline

This project is a small forecasting and backtesting toolkit for experimenting with price-movement signals.

It intentionally keeps the core implementation dependency-light so it is easy to run and explain in interviews. The model layer includes simple baselines and a pure-Python linear regression model; the README documents where TensorFlow or scikit-learn models would plug in for a larger version.

## Project Status

Portfolio prototype. The feature engineering, model interface, backtesting engine, demo script, and tests are implemented. External market-data API ingestion is documented as a next step.

## What It Demonstrates

- Data ingestion and feature engineering
- Model training and prediction
- Walk-forward backtesting
- Baseline comparison
- Unit-tested evaluation logic

## Run

```bash
python -m unittest
python scripts/run_demo.py
```

## Resume-Safe Description

Built a Python forecasting and backtesting pipeline that ingests time-series market data, engineers rolling-window features, compares baseline/model strategies, and reports return and drawdown metrics.

## Extending It

- Add scikit-learn estimators behind the same model interface
- Add TensorFlow models for sequence prediction
- Pull live data from a market-data API
- Export HTML reports with charts
