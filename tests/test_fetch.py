"""Tests for cryptocurrency data fetching."""

import json
from unittest.mock import Mock, patch

import pytest
import requests

from pipeline.fetch import fetch_market_data, save_raw_data


def test_successful_fetch(sample_records):
    with patch("pipeline.fetch.requests.get") as get:
        get.return_value.json.return_value = sample_records
        assert fetch_market_data() == sample_records


def test_request_limit(sample_records):
    with patch("pipeline.fetch.requests.get") as get:
        get.return_value.json.return_value = sample_records
        fetch_market_data(limit=10)
        assert get.call_args.kwargs["params"]["per_page"] == 10


def test_empty_response():
    with patch("pipeline.fetch.requests.get") as get:
        get.return_value.json.return_value = []
        with pytest.raises(ValueError):
            fetch_market_data()


def test_invalid_response():
    with patch("pipeline.fetch.requests.get") as get:
        get.return_value.json.return_value = {"error": "invalid"}
        with pytest.raises(ValueError):
            fetch_market_data()


def test_connection_failure():
    with patch(
        "pipeline.fetch.requests.get",
        side_effect=requests.ConnectionError
    ):
        with pytest.raises(requests.ConnectionError):
            fetch_market_data()


def test_http_failure():
    with patch("pipeline.fetch.requests.get") as get:
        get.return_value.raise_for_status.side_effect = (
            requests.HTTPError("HTTP 429")
        )
        with pytest.raises(requests.HTTPError):
            fetch_market_data()


def test_save_raw_data(sample_records, tmp_path):
    path = save_raw_data(sample_records, tmp_path / "raw.json")
    assert json.loads(path.read_text()) == sample_records


def test_raw_data_overwrite(sample_records, tmp_path):
    path = tmp_path / "raw.json"
    save_raw_data(sample_records, path)
    save_raw_data(sample_records, path)
    assert len(json.loads(path.read_text())) == 3
