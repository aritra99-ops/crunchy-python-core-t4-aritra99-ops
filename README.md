# Automated Cryptocurrency Market Analytics Pipeline

[![Pipeline Status](https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops/actions/workflows/pipeline.yml/badge.svg)](https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops/actions/workflows/pipeline.yml)

## Project Overview

An automated Python data pipeline developed as the capstone project for the CrunchyCode Python Core Developer Internship.

The project collects cryptocurrency market data from the CoinGecko API, validates and processes the collected records, calculates market statistics, and generates readable reports and visualisations.

The pipeline is configured to execute daily through GitHub Actions without requiring a local computer to remain active.

## Pipeline Architecture

```mermaid
flowchart LR
    A[CoinGecko API] --> B[Fetch]
    B --> C[Clean]
    C --> D[Analyse]
    D --> E[Deliver]
    E --> F[Reports and Charts]
```

## Key Features

- Automated collection of cryptocurrency market data.
- Data cleaning, validation and duplicate removal.
- Market statistics and cryptocurrency ranking analysis.
- Automated text reports and graphical visualisations.
- Daily scheduled execution using GitHub Actions.
- Rotating execution logs.
- Protection of previous successful outputs during failures.
- Idempotent execution to prevent duplicate daily outputs.
- Automated testing with 34 passing pytest tests.
- Downloadable execution artifacts through GitHub Actions.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Requests | API communication |
| Pandas | Data processing and analysis |
| Matplotlib | Data visualisation |
| Pytest | Automated testing |
| GitHub Actions | Scheduled cloud execution |
| Python Logging | Execution and error tracking |
| Git | Version control |

## Project Structure

```text
crunchy-python-core-t4-aritra99-ops/
├── .github/
│   └── workflows/
│       └── pipeline.yml
├── pipeline/
│   ├── __init__.py
│   ├── fetch.py
│   ├── clean.py
│   ├── analyse.py
│   ├── deliver.py
│   └── logger.py
├── tests/
│   ├── conftest.py
│   ├── test_fetch.py
│   ├── test_clean.py
│   ├── test_analyse.py
│   ├── test_deliver.py
│   └── test_pipeline.py
├── data/
├── reports/
├── logs/
├── outputs/
├── run_pipeline.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops.git
cd crunchy-python-core-t4-aritra99-ops
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## Running the Pipeline

```bash
python run_pipeline.py
```

Successful daily outputs are stored inside the `outputs/` directory using date-based folders.

## Pipeline Stages

### 1. Fetch

Retrieves cryptocurrency market records from the CoinGecko API and stores the raw data in JSON format.

### 2. Clean

Validates the collected records, handles invalid data, removes duplicates and produces a structured CSV dataset.

### 3. Analyse

Processes the cleaned dataset to calculate market statistics and cryptocurrency rankings.

### 4. Deliver

Generates a written market summary and graphical reports for human-readable interpretation.

## Sample Visualisations

### Market Capitalisation

![Market Capitalisation](reports/market_cap.png)

### Cryptocurrency Price Changes

![Price Changes](reports/price_changes.png)

## Sample Outputs

- [Raw market data](data/raw_market.json)
- [Cleaned market dataset](data/clean_market.csv)
- [Market analysis](data/market_analysis.json)
- [Written market summary](reports/market_summary.txt)
- [Execution logs](logs/pipeline.log)
- [Pytest report](reports/pytest_report.txt)

## Automated Testing

Run the complete test suite:

```bash
python -m pytest tests/ -v
```

The project contains 34 automated tests covering the individual pipeline stages, invalid inputs, API failures, report generation, idempotency and failure protection.

Latest verified local result:

```text
34 passed
```

## Reliability and Failure Handling

The pipeline records execution progress and errors using rotating file logs.

Successful daily outputs are protected from incomplete executions. If a pipeline stage fails, the error is recorded and previous successful results remain available.

Repeated execution for a date with an existing successful output is skipped to prevent unnecessary duplication.

Automated test logging is isolated from production execution logs.

## Automated Cloud Execution

GitHub Actions is configured to run the pipeline daily. The workflow installs dependencies, executes automated tests, runs the pipeline, uploads execution evidence and commits successful outputs.

Manual execution is also supported for verification and troubleshooting.

[View GitHub Actions execution history](https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops/actions)

## Execution Evidence

| Date | Execution Type | Result |
|---|---|---|
| 21 December 2026 | Local pipeline execution | Successful |
| 21 December 2026 | Manual GitHub Actions run #1 | Successful |
| 21 December 2026 | Manual GitHub Actions run #2 | Successful |
| 21 December 2026 | Manual GitHub Actions run #3 | Successful |

The manual cloud executions verify workflow operation. Three successful scheduled executions have been verified on 22, 23 and 24 December 2026. Supporting evidence is provided below.

## Data Source

Cryptocurrency market data is provided by the CoinGecko API.

https://www.coingecko.com/en/api

This project is intended for educational and analytical purposes.

## Author

**Aritra Mandal**

B.Tech in Computer Science and Engineering

Python Core Developer Intern - CrunchyCode

[GitHub Profile](https://github.com/aritra99-ops)


## Verified Scheduled Execution Evidence

The pipeline successfully executed automatically through GitHub Actions on three consecutive days without manual intervention.

| Date | Workflow | Fetched | Valid | Reports | Status |
|---|---|---:|---:|---:|---|
| 22 December 2026 | [Run #4](https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops/actions/runs/50981381393) | 100 | 99 | 3 | Success |
| 23 December 2026 | [Run #5](https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops/actions/runs/51256622304) | 100 | 100 | 3 | Success |
| 24 December 2026 | [Run #6](https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops/actions/runs/51518129921) | 100 | 100 | 3 | Success |

### Execution Results

- Successful scheduled executions: 3
- Total records fetched: 300
- Valid records processed: 299
- Invalid records removed: 1
- Reports generated: 9
- Automated tests passed: 34

### Supporting Evidence

- [Execution logs](logs/pipeline.log)
- [Pytest report](reports/pytest_report.txt)
- [22 December outputs](outputs/2026-12-22)
- [23 December outputs](outputs/2026-12-23)
- [24 December outputs](outputs/2026-12-24)
- [GitHub Actions history](https://github.com/aritra99-ops/crunchy-python-core-t4-aritra99-ops/actions)

