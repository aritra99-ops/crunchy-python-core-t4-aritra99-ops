"""Analyse cleaned cryptocurrency market data."""

import json
from pathlib import Path

import pandas as pd


CLEAN_FILE = Path("data/clean_market.csv")
ANALYSIS_FILE = Path("data/market_analysis.json")


def analyse_market_data(df):
    """Calculate market statistics and rankings."""
    if df.empty:
        raise ValueError("Cannot analyse an empty dataset.")

    total_market_cap = float(df["market_cap"].sum())
    total_volume = float(df["total_volume"].sum())

    bitcoin_cap = float(
        df.loc[df["id"] == "bitcoin", "market_cap"].sum()
    )

    bitcoin_dominance = (
        bitcoin_cap / total_market_cap * 100
        if total_market_cap > 0 else 0.0
    )

    changes = df["price_change_percentage_24h"]

    ranking_columns = [
        "name",
        "symbol",
        "current_price",
        "market_cap",
        "price_change_percentage_24h"
    ]

    gainers = df[changes > 0].nlargest(
        5, "price_change_percentage_24h"
    )[ranking_columns]

    losers = df[changes < 0].nsmallest(
        5, "price_change_percentage_24h"
    )[ranking_columns]

    top_coins = df.nlargest(
        10, "market_cap"
    )[ranking_columns]

    return {
        "total_cryptocurrencies": int(len(df)),
        "total_market_cap_usd": round(total_market_cap, 2),
        "total_volume_usd": round(total_volume, 2),
        "average_24h_change_pct": round(float(changes.mean()), 4),
        "bitcoin_dominance_pct": round(bitcoin_dominance, 4),
        "rising_coins": int((changes > 0).sum()),
        "falling_coins": int((changes < 0).sum()),
        "unchanged_coins": int((changes == 0).sum()),
        "top_gainers": gainers.to_dict(orient="records"),
        "top_losers": losers.to_dict(orient="records"),
        "top_market_cap": top_coins.to_dict(orient="records")
    }


def save_analysis(results, output_path=ANALYSIS_FILE):
    """Save analysis results using atomic file replacement."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    temporary_path = output_path.with_suffix(".tmp")

    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(
            results, file, indent=4,
            ensure_ascii=False, allow_nan=False
        )

    temporary_path.replace(output_path)

    return output_path


def main():
    df = pd.read_csv(CLEAN_FILE)

    results = analyse_market_data(df)
    output_path = save_analysis(results)

    print("Market analysis completed successfully.")
    print("Cryptocurrencies:", results["total_cryptocurrencies"])
    print("Rising coins:", results["rising_coins"])
    print("Falling coins:", results["falling_coins"])
    print("Unchanged coins:", results["unchanged_coins"])
    print("Bitcoin dominance within dataset:",
          results["bitcoin_dominance_pct"], "%")
    print(f"Analysis saved to: {output_path}")


if __name__ == "__main__":
    main()
