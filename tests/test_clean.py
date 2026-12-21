"""Tests for data cleaning and validation."""

import pandas as pd
import pytest

from pipeline.clean import clean_market_data, save_clean_data


def test_valid_records(sample_records):
    assert len(clean_market_data(sample_records)) == 3


def test_duplicate_removal(sample_records):
    sample_records.append(sample_records[0].copy())
    assert len(clean_market_data(sample_records)) == 3


def test_missing_value_removal(sample_records):
    sample_records[0]["current_price"] = None
    assert len(clean_market_data(sample_records)) == 2


def test_negative_price_removal(sample_records):
    sample_records[0]["current_price"] = -100
    assert len(clean_market_data(sample_records)) == 2


def test_symbol_normalisation(sample_records):
    df = clean_market_data(sample_records)
    assert df.iloc[0]["symbol"] == "BTC"


def test_empty_input():
    with pytest.raises(ValueError):
        clean_market_data([])


def test_missing_columns():
    with pytest.raises(ValueError):
        clean_market_data([{"id": "bitcoin"}])


def test_save_clean_data(sample_records, tmp_path):
    df = clean_market_data(sample_records)
    path = save_clean_data(df, tmp_path / "clean.csv")
    assert len(pd.read_csv(path)) == 3
