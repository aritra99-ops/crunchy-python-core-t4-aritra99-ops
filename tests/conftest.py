"""Shared fixtures for pipeline tests."""

import pytest


@pytest.fixture
def sample_records():
    return [
        {
            "id": "bitcoin",
            "name": "Bitcoin",
            "symbol": "btc",
            "current_price": 60000,
            "market_cap": 1200000,
            "total_volume": 50000,
            "price_change_percentage_24h": 5.0
        },
        {
            "id": "ethereum",
            "name": "Ethereum",
            "symbol": "eth",
            "current_price": 3000,
            "market_cap": 600000,
            "total_volume": 20000,
            "price_change_percentage_24h": -3.0
        },
        {
            "id": "solana",
            "name": "Solana",
            "symbol": "sol",
            "current_price": 150,
            "market_cap": 200000,
            "total_volume": 10000,
            "price_change_percentage_24h": 0.0
        }
    ]


@pytest.fixture(autouse=True)
def isolate_pipeline_logs(monkeypatch):
    """Prevent automated tests from modifying production logs."""
    import logging

    logger = logging.Logger("pipeline_test")
    logger.addHandler(logging.NullHandler())

    monkeypatch.setattr(
        "run_pipeline.setup_logger",
        lambda: logger
    )
