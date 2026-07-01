import csv
import math
import random
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class PricePoint:
    day: int
    close: float


def generate_price_series(days=260, seed=42):
    random.seed(seed)
    price = 100.0
    points = []
    for day in range(days):
        drift = 0.0008
        cycle = math.sin(day / 18) * 0.004
        shock = random.gauss(0, 0.012)
        price *= 1 + drift + cycle + shock
        points.append(PricePoint(day=day, close=round(price, 2)))
    return points


def load_csv(path):
    rows = []
    with Path(path).open(newline="") as handle:
        reader = csv.DictReader(handle)
        for index, row in enumerate(reader):
            rows.append(PricePoint(day=index, close=float(row["close"])))
    return rows
