#!/usr/bin/env python3
"""Add a real PE file sample to the training dataset.

Usage:
    python scripts/add_to_dataset.py <file_path> <label> [--dataset <csv_path>]

Example:
    python scripts/add_to_dataset.py malware.exe wannacry
    python scripts/add_to_dataset.py clean.exe benign
"""

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from core.feature_extractor import NUM_FEATURES, extract_features, features_to_array, get_feature_names
from core.logger_setup import get_logger, setup_logging

logger = get_logger(__name__)

FEATURE_COLS = [f"feature_{i}" for i in range(1, NUM_FEATURES + 1)]
VALID_LABELS = {"wannacry", "benign"}


def add_file_to_dataset(file_path: Path, label: str, dataset_path: Path) -> bool:
    """Extract features from a PE file and append to dataset CSV.

    Args:
        file_path: Path to the PE file.
        label: Label for the sample ('wannacry' or 'benign').
        dataset_path: Path to the target dataset CSV.

    Returns:
        True if successful, False otherwise.
    """
    if label not in VALID_LABELS:
        logger.error("Invalid label '%s'. Must be one of: %s", label, VALID_LABELS)
        return False

    if not file_path.exists():
        logger.error("File not found: %s", file_path)
        return False

    logger.info("Extracting features from: %s", file_path.name)
    features = extract_features(file_path)

    if features is None:
        logger.error("Failed to extract features. Is this a valid PE/EXE file?")
        return False

    # Print extracted features for transparency
    feature_names = get_feature_names()
    logger.info("Extracted features:")
    for i, name in enumerate(feature_names):
        val = features[f"feature_{i+1}"]
        logger.info("  %-22s: %.4f", name, val)

    feature_row = features_to_array(features)
    feature_row.append(label)

    # Check if CSV exists, write header if not
    write_header = not dataset_path.exists() or dataset_path.stat().st_size == 0
    dataset_path.parent.mkdir(parents=True, exist_ok=True)

    with open(dataset_path, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if write_header:
            writer.writerow([*FEATURE_COLS, "label"])
        writer.writerow(feature_row)

    logger.info("Successfully added '%s' to %s with label '%s'", file_path.name, dataset_path, label)
    return True


def main() -> None:
    """CLI entry point."""
    parser = argparse.ArgumentParser(
        description="Add a real PE file sample to the training dataset",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python scripts/add_to_dataset.py malware.exe wannacry\n"
            "  python scripts/add_to_dataset.py clean_file.exe benign\n"
            "  python scripts/add_to_dataset.py sample.exe wannacry --dataset datasets/wannacry_lite.csv"
        ),
    )
    parser.add_argument("file_path", type=Path, help="Path to the PE/EXE file to add")
    parser.add_argument(
        "label",
        type=str,
        choices=list(VALID_LABELS),
        help="Label for this sample: 'wannacry' or 'benign'",
    )
    parser.add_argument(
        "--dataset",
        type=Path,
        default=Path("datasets/wannacry_lite.csv"),
        help="Path to the dataset CSV (default: datasets/wannacry_lite.csv)",
    )
    args = parser.parse_args()

    setup_logging()
    success = add_file_to_dataset(args.file_path, args.label, args.dataset)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
