#!/usr/bin/env python3
"""
Verify OpenModelica simulation results against reference values from the paper.
Computes settling time as the last time the signal is outside the 2% band of its final value.
Uses only standard library.
"""

import csv
import sys
import math

def read_csv(path):
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)

def get_time_series(result_rows, var):
    times = []
    values = []
    for row in result_rows:
        try:
            t = float(row['time'])
            v = float(row[var])
            times.append(t)
            values.append(v)
        except (KeyError, ValueError):
            continue
    return times, values

def compute_settling_time(times, values, final, band=0.02):
    """Last time |y - final| > band*|final| (or absolute if final~0)"""
    if abs(final) < 1e-6:
        threshold = band * max(abs(v) for v in values) if values else 1e-3
    else:
        threshold = band * abs(final)
    last_out = 0.0
    for t, v in zip(times, values):
        if abs(v - final) > threshold:
            last_out = t
    return last_out

def main():
    result = read_csv("result.csv")
    refs = read_csv("reference/reference_values.csv")

    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        times, values = get_time_series(result, var)
        if not values:
            print(f"FAIL {qty}: variable {var} not found")
            all_pass = False
            continue

        if qty == "settling_time":
            # Final value is the last value (or target if steady-state ref exists)
            final = values[-1]
            computed = compute_settling_time(times, values, final)
            error_pct = abs(computed - target) / target * 100 if target != 0 else abs(computed - target)*100
            passed = error_pct <= tol_pct
            print(f"{'PASS' if passed else 'FAIL'} {qty}: computed={computed:.3f} s, target={target:.3f} s, error={error_pct:.1f}% (tol {tol_pct}%)")
        elif qty == "peak_value":
            computed = max(values)
            error_pct = abs(computed - target) / abs(target) * 100 if target != 0 else abs(computed)*100
            passed = error_pct <= tol_pct
            print(f"{'PASS' if passed else 'FAIL'} {qty}: computed={computed:.4f}, target={target:.4f}, error={error_pct:.1f}% (tol {tol_pct}%)")
        else:
            # value at fixed time or steady (last)
            if float(ref["time_s"]) > 0:
                # find closest time
                idx = min(range(len(times)), key=lambda i: abs(times[i] - float(ref["time_s"])))
                computed = values[idx]
            else:
                computed = values[-1]
            error_pct = abs(computed - target) / abs(target) * 100 if abs(target) > 1e-9 else abs(computed)*100
            passed = error_pct <= tol_pct
            print(f"{'PASS' if passed else 'FAIL'} {qty}: computed={computed:.4f}, target={target:.4f}, error={error_pct:.1f}% (tol {tol_pct}%)")

        if not passed:
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
