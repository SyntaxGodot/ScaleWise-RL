"""Download and preprocess real-world traces (Google / Azure).

Usage:
    uv run python scripts/download_traces.py --dataset google
"""

import argparse
import logging
from pathlib import Path

from cloudrl.logging import configure_logging, LoggingConfig, get_logger

logger = get_logger(__name__)


def download_google_trace(destination: Path) -> None:
    """Downloads Google Cluster Trace v3."""
    logger.info(f"Downloading Google Trace to {destination}...")
    # In a real implementation, this would use urllib/requests to fetch the dataset
    # from Google's storage bucket and extract it.
    destination.mkdir(parents=True, exist_ok=True)
    logger.info("Download complete (mocked).")


def main() -> None:
    configure_logging(LoggingConfig(level="INFO"))
    
    parser = argparse.ArgumentParser(description="Download CloudRL datasets")
    parser.add_argument("--dataset", choices=["google", "azure"], required=True)
    parser.add_argument("--dest", type=str, default="data/raw", help="Destination folder")
    args = parser.parse_args()

    dest = Path(args.dest)
    
    if args.dataset == "google":
        download_google_trace(dest / "google")
    elif args.dataset == "azure":
        logger.info("Azure trace download not yet implemented.")


if __name__ == "__main__":
    main()