"""Tests for written reports and visualisations."""

import matplotlib.image as mpimg
import pytest

from pipeline.clean import clean_market_data
from pipeline.analyse import analyse_market_data
from pipeline.deliver import (
    generate_summary,
    generate_market_cap_chart,
    generate_price_change_chart,
    deliver_reports,
    chart_label
)


@pytest.fixture
def results(sample_records):
    return analyse_market_data(clean_market_data(sample_records))


def test_summary_created(results, tmp_path):
    path = generate_summary(results, tmp_path)
    assert path.exists()
    assert "MARKET OVERVIEW" in path.read_text()


def test_summary_statistics(results, tmp_path):
    path = generate_summary(results, tmp_path)
    assert "$2,000,000.00" in path.read_text()


def test_market_cap_chart(results, tmp_path):
    path = generate_market_cap_chart(results, tmp_path)
    assert mpimg.imread(path).size > 0


def test_price_change_chart(results, tmp_path):
    path = generate_price_change_chart(results, tmp_path)
    assert mpimg.imread(path).size > 0


def test_all_reports(results, tmp_path):
    files = deliver_reports(results, tmp_path)
    assert len(files) == 3
    assert all(path.exists() for path in files)


def test_unicode_chart_label():
    coin = {"name": "币安", "symbol": "BNB"}
    assert chart_label(coin) == "BNB"


def test_invalid_summary(tmp_path):
    with pytest.raises(KeyError):
        generate_summary({}, tmp_path)


def test_invalid_chart_data(tmp_path):
    with pytest.raises(KeyError):
        generate_market_cap_chart({}, tmp_path)
