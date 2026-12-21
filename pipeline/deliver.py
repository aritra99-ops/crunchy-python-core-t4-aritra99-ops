"""Generate cryptocurrency market reports and charts."""

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt


ANALYSIS_FILE = Path("data/market_analysis.json")
REPORT_DIR = Path("reports")



def chart_label(coin, field="name"):
    """Return a portable chart label."""
    for key in (field, "name", "symbol"):
        value = str(coin.get(key, "")).strip()
        if value and value.isascii():
            return value
    return "Unicode asset"


def generate_summary(results, output_dir=REPORT_DIR):
    """Generate a human-readable market summary."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "market_summary.txt"

    lines = [
        "CRYPTOCURRENCY MARKET REPORT",
        "=" * 50,
        "",
        "Source: CoinGecko",
        "Currency: USD",
        "",
        "MARKET OVERVIEW",
        "-" * 50,
        f"Cryptocurrencies: {results['total_cryptocurrencies']}",
        f"Total market cap: ${results['total_market_cap_usd']:,.2f}",
        f"24h trading volume: ${results['total_volume_usd']:,.2f}",
        f"Average 24h change: {results['average_24h_change_pct']:.2f}%",
        f"Bitcoin dominance (dataset): {results['bitcoin_dominance_pct']:.2f}%",
        f"Rising coins: {results['rising_coins']}",
        f"Falling coins: {results['falling_coins']}",
        f"Unchanged coins: {results['unchanged_coins']}",
        "",
        "TOP GAINERS",
        "-" * 50
    ]

    for coin in results["top_gainers"]:
        lines.append(
            f"{coin['name']} ({coin['symbol']}): "
            f"{coin['price_change_percentage_24h']:+.2f}%"
        )

    lines.extend(["", "TOP LOSERS", "-" * 50])

    for coin in results["top_losers"]:
        lines.append(
            f"{coin['name']} ({coin['symbol']}): "
            f"{coin['price_change_percentage_24h']:+.2f}%"
        )

    lines.extend([
        "",
        "TOP CRYPTOCURRENCIES BY MARKET CAP",
        "-" * 50
    ])

    for rank, coin in enumerate(results["top_market_cap"], 1):
        lines.append(
            f"{rank}. {coin['name']}: "
            f"${coin['market_cap']:,.2f}"
        )

    lines.extend([
        "",
        "=" * 50,
        "Statistics cover the collected dataset only.",
        "For educational purposes, not investment advice."
    ])

    temporary_path = output_path.with_suffix(".tmp")
    temporary_path.write_text(
        "\n".join(lines) + "\n",
        encoding="utf-8"
    )
    temporary_path.replace(output_path)

    return output_path


def generate_market_cap_chart(results, output_dir=REPORT_DIR):
    """Generate a market capitalisation chart."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    coins = results["top_market_cap"]

    names = [chart_label(coin) for coin in coins]
    values = [coin["market_cap"] / 1e9 for coin in coins]

    fig, ax = plt.subplots(figsize=(11, 6))

    try:
        ax.barh(names, values, color="#2563eb")
        ax.invert_yaxis()
        ax.set_title(
            "Top Cryptocurrencies by Market Capitalisation",
            fontsize=14,
            fontweight="bold"
        )
        ax.set_xlabel("Market Capitalisation (USD Billions)")
        ax.grid(axis="x", alpha=0.2)
        ax.set_axisbelow(True)

        fig.tight_layout()

        output_path = output_dir / "market_cap.png"
        temporary_path = output_dir / "market_cap.tmp.png"

        fig.savefig(temporary_path, dpi=150)
        temporary_path.replace(output_path)

        return output_path
    finally:
        plt.close(fig)


def generate_price_change_chart(results, output_dir=REPORT_DIR):
    """Generate a chart showing gainers and losers."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    coins = (
        results["top_gainers"]
        + results["top_losers"]
    )

    names = [chart_label(coin, "symbol") for coin in coins]

    changes = [
        coin["price_change_percentage_24h"]
        for coin in coins
    ]

    colors = [
        "#16a34a" if change > 0 else "#dc2626"
        for change in changes
    ]

    fig, ax = plt.subplots(figsize=(11, 6))

    try:
        if coins:
            ax.bar(names, changes, color=colors)
        else:
            ax.text(
                0.5, 0.5,
                "No price changes available",
                ha="center",
                va="center",
                transform=ax.transAxes
            )

        ax.axhline(0, color="black", linewidth=0.8)
        ax.set_title(
            "Top Cryptocurrency Gainers and Losers",
            fontsize=14,
            fontweight="bold"
        )
        ax.set_ylabel("24-Hour Price Change (%)")
        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)

        fig.tight_layout()

        output_path = output_dir / "price_changes.png"
        temporary_path = output_dir / "price_changes.tmp.png"

        fig.savefig(temporary_path, dpi=150)
        temporary_path.replace(output_path)

        return output_path
    finally:
        plt.close(fig)


def deliver_reports(results, output_dir=REPORT_DIR):
    """Generate all market report files."""
    return [
        generate_summary(results, output_dir),
        generate_market_cap_chart(results, output_dir),
        generate_price_change_chart(results, output_dir)
    ]


def main():
    with ANALYSIS_FILE.open(encoding="utf-8") as file:
        results = json.load(file)

    files = deliver_reports(results)

    print("Market reports generated successfully.")

    for path in files:
        print(f"Created: {path}")


if __name__ == "__main__":
    main()
