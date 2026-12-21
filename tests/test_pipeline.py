"""Integration tests for pipeline reliability."""

import hashlib
from unittest.mock import patch

import pytest
import requests

from run_pipeline import run_pipeline


def snapshot(folder):
    return {
        str(path): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in folder.rglob("*")
        if path.is_file()
    }


def test_pipeline_idempotency(sample_records, tmp_path):
    with patch(
        "run_pipeline.fetch_market_data",
        return_value=sample_records
    ) as fetch:
        first = run_pipeline(tmp_path, "2026-01-01")
        before = snapshot(first)

        second = run_pipeline(tmp_path, "2026-01-01")

        assert first == second
        assert before == snapshot(second)
        assert len(before) == 7
        assert fetch.call_count == 1


def test_failure_protection(sample_records, tmp_path):
    with patch(
        "run_pipeline.fetch_market_data",
        return_value=sample_records
    ):
        successful = run_pipeline(tmp_path, "2026-01-01")

    before = snapshot(successful)

    with patch(
        "run_pipeline.fetch_market_data",
        side_effect=requests.ConnectionError("Test failure")
    ):
        with pytest.raises(requests.ConnectionError):
            run_pipeline(tmp_path, "2026-01-02")

    assert not (tmp_path / "2026-01-02").exists()
    assert before == snapshot(successful)
    assert not list(tmp_path.glob(".staging-*"))
