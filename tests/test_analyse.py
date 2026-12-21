"""Tests for cryptocurrency market analysis."""

import json

import pandas as pd
import pytest

from pipeline.clean import clean_market_data
from pipeline.analyse import analyse_market_data, save_analysis


def test_total_market_cap(sample_records):
    result = analyse_market_data(clean_market_data(sample_records))
    assert result["total_market_cap_usd"] == 2000000


def test_total_volume(sample_records):
    result = analyse_market_data(clean_market_data(sample_records))
    assert result["total_volume_usd"] == 80000


def test_bitcoin_dominance(sample_records):
    result = analyse_market_data(clean_market_data(sample_records))
    assert result["bitcoin_dominance_pct"] == 60.0


def test_market_direction(sample_records):
    result = analyse_market_data(clean_market_data(sample_records))
    assert result["rising_coins"] == 1
    assert result["falling_coins"] == 1
    assert result["unchanged_coins"] == 1


def test_top_rankings(sample_records):
    result = analyse_market_data(clean_market_data(sample_records))
    assert result["top_gainers"][0]["symbol"] == "BTC"
    assert result["top_losers"][0]["symbol"] == "ETH"
    assert result["top_market_cap"][0]["symbol"] == "BTC"


def test_empty_dataset():
    with pytest.raises(ValueError):
        analyse_market_data(pd.DataFrame())


def test_invalid_columns():
    with pytest.raises(KeyError):
        analyse_market_data(pd.DataFrame({"name": ["Bitcoin"]}))


def test_save_analysis(sample_records, tmp_path):
    result = analyse_market_data(clean_market_data(sample_records))
    path = save_analysis(result, tmp_path / "analysis.json")
    assert json.loads(path.read_text()) == result
