# Data Quality Checker

Checks any CSV file and prints a health report (rows, columns, missing values, duplicates, negative values, quality score, PASS/FAIL).

## Setup
    pip install pandas

## Run
    python make_sample_data.py                      # optional: creates sales.csv with known problems
    python data_quality_checker.py sales.csv        # print report
    python data_quality_checker.py sales.csv --save # also save report_YYYY-MM-DD.txt
    python data_quality_checker.py sales.csv --threshold 90

## How the score works
A row is "good" if it has no missing value, is not a repeat of an earlier row, and has no negative number.
Quality score = good rows / total rows x 100. PASS if the score is above 95%.

## Student tasks
1. Read `count_missing`, `find_duplicates`, `find_negative_values` - each is one pandas idea.
2. Run the tool on your own CSV (e.g. the Project 1 sales file).
3. Change the threshold and see PASS flip to FAIL.
4. Extension ideas: flag impossible values (e.g. quantity = 0, dates in the future), add a column-by-column bar chart, check several files in a folder.

## Files
- data_quality_checker.py - the tool
- make_sample_data.py - builds a 500-row test file with 12 missing prices, 3 missing products, 2 negative prices, 7 duplicates
- sales.csv, report_*.txt - sample input and output
