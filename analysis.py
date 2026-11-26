"""Group-level binding IgG after dose two (Figure 4 source data)."""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from inputs import source, OUT

URL = "https://cdn.elifesciences.org/articles/84056/elife-84056-fig4-data1-v2.xlsx"
MONTHS = (1, 3, 6)


def forecast(months, averages, target):
    if max(months) >= target or np.any(np.asarray(averages) <= 0):
        raise ValueError("Expected positive means from earlier visits")
    slope, intercept = np.polyfit(months, np.log(averages), 1)
    return np.exp(intercept + slope * target), slope


def main():
    frame = pd.read_excel(source(URL), sheet_name="anti S+N IgG")
    rows = []
    for month in MONTHS:
        values = frame[f"V2-{month}m"].dropna()
        rows.append((month, len(values), values.mean(), values.sem()))
    audit = pd.DataFrame(rows, columns=["month", "n", "mean_AU_ml", "sem"])
    audit.to_csv(OUT / "visit_audit.csv", index=False)
    means = audit.mean_AU_ml.to_numpy()
    prediction, slope = forecast(MONTHS[:2], means[:2], 6)
    comp = pd.DataFrame(
        {
            "model": ["last group mean", "log-linear group mean"],
            "predicted": [means[1], prediction],
            "observed": means[2],
        }
    )
    comp["absolute_log_error"] = abs(np.log(comp.predicted / comp.observed))
    comp.to_csv(OUT / "model_comparison.csv", index=False)
    pd.DataFrame(
        [
            dict(
                training_visits=2,
                test_visits=1,
                slope_per_month=slope,
                descriptive_half_life_months=(
                    -np.log(2) / slope if slope < 0 else np.nan
                ),
            )
        ]
    ).to_csv(OUT / "fit_diagnostics.csv", index=False)
    plt.errorbar(
        MONTHS,
        means,
        yerr=1.96 * audit["sem"],
        fmt="o",
        label="Mean and approximate 95% CI",
    )
    grid = np.linspace(1, 6, 60)
    plt.plot(
        grid,
        means[0] * np.exp(slope * (grid - 1)),
        "--",
        label="Fit using months 1 and 3",
    )
    plt.xlabel("Months since dose two")
    plt.ylabel("Anti-S/N IgG (AU/mL)")
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "waning_curves.png", dpi=160)


if __name__ == "__main__":
    main()
