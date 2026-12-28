"""Reproducible exploratory analysis for PhonePe Pulse CSV files.

Expected input files are stored in ../data/raw relative to this script.
Outputs are written to ../outputs. This script does not claim unique-user counts.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

FILES = {
    "aggregated_transaction": "aggregated_transaction.csv",
    "aggregated_user": "aggregated_user.csv",
    "map_transaction": "map_transaction.csv",
    "map_user": "map_user.csv",
    "top_transaction": "top_transaction.csv",
    "top_user": "top_user.csv",
}


def load_table(filename: str) -> pd.DataFrame:
    path = RAW / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}. Place all six CSV files in data/raw/.")
    df = pd.read_csv(path)
    return df.drop(columns=["Unnamed: 0"], errors="ignore")


def main() -> None:
    data = {name: load_table(filename) for name, filename in FILES.items()}

    # Basic quality report
    quality = []
    for name, df in data.items():
        quality.append({
            "table": name,
            "rows": len(df),
            "columns": len(df.columns),
            "missing_cells": int(df.isna().sum().sum()),
            "duplicate_rows": int(df.duplicated().sum()),
        })
    pd.DataFrame(quality).to_csv(OUT / "data_quality.csv", index=False)

    tx = data["aggregated_transaction"]
    annual = (tx.groupby("year", as_index=False)
                .agg(transactions=("trans_counts", "sum"),
                     transaction_value=("amount", "sum"))
                .sort_values("year"))
    annual.to_csv(OUT / "annual_transaction_trend.csv", index=False)

    state = data["top_transaction"]
    by_state = (state.groupby("states", as_index=False)
                    .agg(transactions=("trans_counts", "sum"),
                         transaction_value=("amount", "sum"))
                    .sort_values("transactions", ascending=False))
    by_state.to_csv(OUT / "state_transaction_summary.csv", index=False)

    by_type = (tx.groupby("trans_type", as_index=False)
                 .agg(transactions=("trans_counts", "sum"),
                      transaction_value=("amount", "sum"))
                 .sort_values("transactions", ascending=False))
    by_type.to_csv(OUT / "transaction_type_summary.csv", index=False)

    # Chart: yearly transaction count
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(annual["year"], annual["transactions"], marker="o")
    ax.set_title("PhonePe Pulse — Annual Transaction Count")
    ax.set_xlabel("Year")
    ax.set_ylabel("Transactions")
    ax.grid(True, alpha=0.25)
    fig.tight_layout()
    fig.savefig(OUT / "annual_transaction_trend.png", dpi=160)
    plt.close(fig)

    print(f"Analysis complete. Outputs saved in: {OUT}")


if __name__ == "__main__":
    main()
