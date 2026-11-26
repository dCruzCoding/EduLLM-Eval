import pandas as pd
import numpy as np
from sklearn.metrics import cohen_kappa_score


def calculate_metrics(df: pd.DataFrame) -> dict:
    """
    Calculate agreement and consistency metrics
    for one experimental condition.
    """

    reference = df["reference_score"].astype(int)
    predicted = df["model_score"].astype(int)

    # 1. Mean Absolute Error
    mae = np.mean(np.abs(reference - predicted))

    # 2. Exact agreement
    exact_agreement = np.mean(reference == predicted)

    # 3. Adjacent agreement (difference <= 1)
    adjacent_agreement = np.mean(
        np.abs(reference - predicted) <= 1
    )

    # 4. Quadratic weighted Cohen's kappa
    weighted_kappa = cohen_kappa_score(
        reference,
        predicted,
        labels=[0, 1, 2, 3],
        weights="quadratic"
    )

    # 5. Run-to-run variability
    run_variability = (
        df.groupby("item_id")["model_score"]
        .std()
        .mean()
    )

    return {
        "MAE": mae,
        "Exact Agreement": exact_agreement,
        "Adjacent Agreement": adjacent_agreement,
        "Weighted Kappa": weighted_kappa,
        "Run-to-run Variability": run_variability
    }


def compare_conditions(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate metrics separately for conditions A and B.
    """

    results = {}

    for condition in ["A", "B"]:
        condition_df = df[df["condition"] == condition]

        results[condition] = calculate_metrics(condition_df)

    return pd.DataFrame(results)