"""Clean and validate cryptocurrency market data."""

import json
from pathlib import Path

import pandas as pd


RAW_FILE = Path("data/raw_market.json")
CLEAN_FILE = Path("data/clean_market.csv")

REQUIRED_COLUMNS = [
    "id",
    "symbol",
    "name",
    "current_price",
    "market_cap",
    "total_volume",
    "price_change_percentage_24h"
]

NUMERIC_COLUMNS = [
    "current_price",
    "market_cap",
    "total_volume",
    "price_change_percentage_24h"
]


def clean_market_data(records):
    """Remove invalid and duplicate market records."""
    if not isinstance(records, list) or not records:
        raise ValueError("No market records available.")

    df = pd.DataFrame(records)

    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df[REQUIRED_COLUMNS].copy()

    for column in ["id", "symbol", "name"]:
        df[column] = df[column].astype("string").str.strip()
        df[column] = df[column].replace("", pd.NA)

    for column in NUMERIC_COLUMNS:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.replace(
        [float("inf"), float("-inf")],
        float("nan")
    )

    df = df.dropna(subset=REQUIRED_COLUMNS)

    df = df[
        (df["current_price"] > 0)
        & (df["market_cap"] >= 0)
        & (df["total_volume"] >= 0)
    ]

    df = df.drop_duplicates(subset="id")

    df["symbol"] = df["symbol"].str.upper()

    df = df.sort_values(
        "market_cap", ascending=False
    ).reset_index(drop=True)

    if df.empty:
        raise ValueError("No valid records remain after cleaning.")

    return df


def save_clean_data(df, output_path=CLEAN_FILE):
    """Save cleaned records using atomic file replacement."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    temporary_path = output_path.with_suffix(".tmp")

    df.to_csv(temporary_path, index=False)
    temporary_path.replace(output_path)

    return output_path


def main():
    with RAW_FILE.open(encoding="utf-8") as file:
        records = json.load(file)

    cleaned = clean_market_data(records)
    output_path = save_clean_data(cleaned)

    print(f"Input records: {len(records)}")
    print(f"Valid records: {len(cleaned)}")
    print(f"Removed records: {len(records) - len(cleaned)}")
    print(f"Cleaned data saved to: {output_path}")


if __name__ == "__main__":
    main()
