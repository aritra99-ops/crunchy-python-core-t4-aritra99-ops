"""Execute the complete cryptocurrency market pipeline."""

import os
import shutil
import tempfile
from datetime import datetime, timezone
from pathlib import Path

from pipeline.fetch import fetch_market_data, save_raw_data
from pipeline.clean import clean_market_data, save_clean_data
from pipeline.analyse import analyse_market_data, save_analysis
from pipeline.deliver import deliver_reports
from pipeline.logger import setup_logger


def run_pipeline(output_root="outputs", run_date=None):
    logger = setup_logger()

    output_root = Path(output_root)
    output_root.mkdir(parents=True, exist_ok=True)

    run_date = run_date or datetime.now(
        timezone.utc
    ).date().isoformat()

    destination = output_root / run_date

    logger.info("Pipeline started | Date: %s", run_date)

    if destination.exists():
        logger.info(
            "Successful daily output already exists. Skipping."
        )
        return destination

    stage = "initialisation"

    try:
        with tempfile.TemporaryDirectory(
            prefix=".staging-",
            dir=output_root
        ) as temporary_dir:

            workspace = Path(temporary_dir) / "result"
            workspace.mkdir()

            stage = "fetch"
            logger.info("Stage 1: Fetch started")

            records = fetch_market_data()
            save_raw_data(
                records, workspace / "raw_market.json"
            )

            logger.info(
                "Fetch completed | Records: %s", len(records)
            )

            stage = "clean"
            logger.info("Stage 2: Clean started")

            cleaned = clean_market_data(records)
            save_clean_data(
                cleaned, workspace / "clean_market.csv"
            )

            logger.info(
                "Clean completed | Valid: %s | Removed: %s",
                len(cleaned),
                len(records) - len(cleaned)
            )

            stage = "analyse"
            logger.info("Stage 3: Analyse started")

            results = analyse_market_data(cleaned)
            save_analysis(
                results, workspace / "market_analysis.json"
            )

            logger.info("Analysis completed")

            stage = "deliver"
            logger.info("Stage 4: Deliver started")

            files = deliver_reports(results, workspace)

            logger.info(
                "Delivery completed | Reports: %s", len(files)
            )

            stage = "publish"

            (workspace / "SUCCESS.txt").write_text(
                f"Pipeline completed for {run_date}\n",
                encoding="utf-8"
            )

            os.rename(workspace, destination)

        logger.info(
            "PIPELINE SUCCESS | Output: %s", destination
        )

        return destination

    except Exception:
        logger.exception(
            "PIPELINE FAILED | Stage: %s", stage
        )
        logger.error(
            "Previous successful outputs remain unchanged."
        )
        raise


def main():
    try:
        run_pipeline()
        return 0
    except Exception:
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
