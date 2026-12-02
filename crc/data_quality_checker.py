"""
Data Quality Checker
--------------------
Checks any CSV file and prints a health report:
  - total rows and columns
  - missing values per column
  - duplicate rows
  - negative / impossible values
  - quality score (good rows / total rows) and PASS / FAIL

Usage:
    python data_quality_checker.py sales.csv
    python data_quality_checker.py sales.csv --threshold 90
    python data_quality_checker.py sales.csv --save          # saves report_YYYY-MM-DD.txt
"""

import argparse
import sys
from datetime import date

import pandas as pd

PASS_THRESHOLD = 95.0  # percent


# ---------------------------------------------------------------- loading
def load_csv(path):
    """Read the CSV file into a DataFrame. Exit with a clear message on failure."""
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        sys.exit(f"Error: file not found -> {path}")
    except pd.errors.EmptyDataError:
        sys.exit(f"Error: file is empty -> {path}")
    except Exception as err:
        sys.exit(f"Error: could not read {path}: {err}")


# ---------------------------------------------------------------- checks
def count_missing(df):
    """Return a Series: column name -> number of missing values (only columns with > 0)."""
    missing = df.isnull().sum()
    return missing[missing > 0]


def find_duplicates(df):
    """Return a boolean Series: True for every repeated row (first copy is kept as 'good')."""
    return df.duplicated()


def find_negative_values(df):
    """
    Return a dict: numeric column name -> boolean Series marking negative values.
    Any numeric column with at least one negative value is reported.
    """
    bad = {}
    for col in df.select_dtypes(include="number").columns:
        mask = df[col] < 0
        if mask.any():
            bad[col] = mask
    return bad


def calculate_score(df, dup_mask, negative_masks):
    """
    A row is 'good' if it has no missing value, is not a duplicate,
    and has no negative value. Score = good rows / total rows * 100.
    """
    total = len(df)
    if total == 0:
        return 0.0, 0

    bad_rows = df.isnull().any(axis=1) | dup_mask
    for mask in negative_masks.values():
        bad_rows = bad_rows | mask

    good_rows = total - int(bad_rows.sum())
    return good_rows / total * 100, good_rows


# ---------------------------------------------------------------- report
def build_report(df, file_name, threshold=PASS_THRESHOLD):
    """Run all checks and return the report as a list of text lines."""
    missing = count_missing(df)
    dup_mask = find_duplicates(df)
    negative_masks = find_negative_values(df)
    score, good_rows = calculate_score(df, dup_mask, negative_masks)
    status = "PASS" if score > threshold else "FAIL"

    missing_text = ", ".join(f"{col} {n}" for col, n in missing.items()) or "none"
    negative_text = ", ".join(f"{col} {int(m.sum())}" for col, m in negative_masks.items()) or "none"

    lines = [
        "=" * 55,
        "DATA QUALITY REPORT",
        f"File: {file_name}   Date: {date.today()}",
        "=" * 55,
        f"Rows: {len(df)} | Columns: {len(df.columns)}",
        f"Missing values: {missing_text}",
        f"Duplicates: {int(dup_mask.sum())} | Negative values: {negative_text}",
        f"Good rows: {good_rows} of {len(df)}",
        f"Quality score: {score:.1f}% -> {status}  (threshold: above {threshold:g}%)",
        "=" * 55,
    ]
    return lines


def save_report(lines, folder="."):
    """Extra challenge: save the report with today's date in the file name."""
    file_name = f"{folder}/report_{date.today()}.txt"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return file_name


# ---------------------------------------------------------------- main
def main():
    parser = argparse.ArgumentParser(description="Check a CSV file and print a data health report.")
    parser.add_argument("csv_file", help="path to the CSV file")
    parser.add_argument("--threshold", type=float, default=PASS_THRESHOLD,
                        help="PASS if quality score is above this percent (default 95)")
    parser.add_argument("--save", action="store_true",
                        help="save the report to report_YYYY-MM-DD.txt")
    args = parser.parse_args()

    df = load_csv(args.csv_file)
    lines = build_report(df, args.csv_file, args.threshold)
    print("\n".join(lines))

    if args.save:
        print(f"Report saved to {save_report(lines)}")


if __name__ == "__main__":
    main()
