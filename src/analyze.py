"""Estimate profit and loss risk for three candidate oil regions."""

from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error
from sklearn.model_selection import train_test_split

RANDOM_STATE = 42
BUDGET = 100_000_000
REVENUE_PER_UNIT = 4_500
EXPLORED_WELLS = 500
DEVELOPED_WELLS = 200
BOOTSTRAP_SAMPLES = 1_000
MAX_ACCEPTABLE_LOSS_RISK = 0.025


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, required=True)
    return parser.parse_args()


def fit_region(path: Path) -> tuple[pd.Series, np.ndarray, float]:
    data = pd.read_csv(path)
    required = {"f0", "f1", "f2", "product"}
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"{path.name} is missing columns: {sorted(missing)}")
    X = data[["f0", "f1", "f2"]]
    y = data["product"]
    X_train, X_valid, y_train, y_valid = train_test_split(
        X, y, test_size=0.25, random_state=RANDOM_STATE
    )
    model = LinearRegression().fit(X_train, y_train)
    prediction = model.predict(X_valid)
    rmse = mean_squared_error(y_valid, prediction) ** 0.5
    return y_valid.reset_index(drop=True), prediction, rmse


def profit(target: pd.Series, prediction: np.ndarray) -> float:
    ranked = np.argsort(prediction)[-DEVELOPED_WELLS:]
    selected_reserves = target.iloc[ranked].sum()
    return float(selected_reserves * REVENUE_PER_UNIT - BUDGET)


def simulate(target: pd.Series, prediction: np.ndarray, seed: int) -> dict[str, float]:
    rng = np.random.default_rng(seed)
    profits = np.empty(BOOTSTRAP_SAMPLES)
    for iteration in range(BOOTSTRAP_SAMPLES):
        indices = rng.choice(len(target), size=EXPLORED_WELLS, replace=True)
        sampled_target = target.iloc[indices].reset_index(drop=True)
        sampled_prediction = prediction[indices]
        profits[iteration] = profit(sampled_target, sampled_prediction)
    lower, upper = np.quantile(profits, [0.025, 0.975])
    return {
        "expected_profit": float(profits.mean()),
        "ci_lower": float(lower),
        "ci_upper": float(upper),
        "loss_risk": float((profits < 0).mean()),
    }


def main() -> None:
    args = parse_args()
    rows = []
    for region in range(3):
        target, prediction, rmse = fit_region(args.data_dir / f"geo_data_{region}.csv")
        result = simulate(target, prediction, RANDOM_STATE + region)
        rows.append({"region": region + 1, "rmse": rmse, **result})

    results = pd.DataFrame(rows)
    results["eligible"] = results["loss_risk"] < MAX_ACCEPTABLE_LOSS_RISK
    print(results.to_string(index=False, float_format=lambda value: f"{value:,.3f}"))
    eligible = results[results["eligible"]]
    if eligible.empty:
        print("\nNo region satisfies the maximum accepted loss risk.")
    else:
        winner = eligible.loc[eligible["expected_profit"].idxmax()]
        print(f"\nRecommended region: {int(winner['region'])}")


if __name__ == "__main__":
    main()
