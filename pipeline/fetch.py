"""Fetch cryptocurrency market data from CoinGecko."""

import json
from pathlib import Path

import requests


BASE_URL = "https://api.coingecko.com/api/v3/coins/markets"
RAW_FILE = Path("data/raw_market.json")


def fetch_market_data(limit=100):
    """Retrieve cryptocurrency market records."""
    params = {
        "vs_currency": "usd",
        "order": "market_cap_desc",
        "per_page": limit,
        "page": 1,
        "sparkline": "false",
        "price_change_percentage": "24h"
    }

    response = requests.get(
        BASE_URL,
        params=params,
        timeout=30
    )
    response.raise_for_status()

    records = response.json()

    if not isinstance(records, list) or not records:
        raise ValueError("Invalid or empty API response.")

    return records


def save_raw_data(records, output_path=RAW_FILE):
    """Save raw records without appending duplicates."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    temporary_path = output_path.with_suffix(".tmp")

    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)

    temporary_path.replace(output_path)

    return output_path


def main():
    records = fetch_market_data()
    output_path = save_raw_data(records)

    print(f"Successfully fetched {len(records)} records.")
    print(f"Raw data saved to: {output_path}")


if __name__ == "__main__":
    main()
