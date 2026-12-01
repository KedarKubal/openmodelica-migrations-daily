#!/usr/bin/env python3
"""Verify simulation results against reference values from paper."""
import csv
import sys

def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def main():
    try:
        results = read_csv("result.csv")
        refs = read_csv("reference/reference_values.csv")
    except Exception as e:
        print(f"ERROR reading files: {e}")
        sys.exit(1)

    # Map time to values; assume time column is 'time'
    time_col = "time"
    data = {float(row[time_col]): row for row in results}

    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        t = float(ref["time_s"])
        expected = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        # Find closest time
        closest_t = min(data.keys(), key=lambda x: abs(x - t))
        actual = float(data[closest_t][var])
        tol = abs(expected) * tol_pct / 100
        if abs(actual - expected) <= tol:
            print(f"PASS {qty}: {actual:.6g} within {tol_pct}% of {expected}")
        else:
            print(f"FAIL {qty}: {actual:.6g} vs {expected} (tol {tol_pct}%)")
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
