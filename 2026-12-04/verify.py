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
        print(f"FAIL: cannot read CSVs: {e}")
        sys.exit(1)

    # Map time to values; assume columns time, theta, ...
    times = [float(row["time"]) for row in results]
    thetas = [float(row["theta"]) for row in results]
    final = thetas[-1] if thetas else 0.0

    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol = float(ref["tolerance_pct"]) / 100.0
        if qty == "steady_state":
            actual = final
            ok = abs(actual - target) <= tol * abs(target) if target else abs(actual) < 0.05
            print(f"{'PASS' if ok else 'FAIL'}: {qty} actual={actual:.4f} target={target} tol={tol*100}%")
        elif qty == "settling_time":
            # last time outside 2% band of final
            band = 0.02 * abs(final)
            outside = [t for t, th in zip(times, thetas) if abs(th - final) > band]
            actual = max(outside) if outside else 0.0
            ok = abs(actual - target) <= tol * target
            print(f"{'PASS' if ok else 'FAIL'}: {qty} actual={actual:.4f} target={target} tol={tol*100}%")
        elif qty == "peak_value":
            actual = max(thetas)
            ok = abs(actual - target) <= tol * target
            print(f"{'PASS' if ok else 'FAIL'}: {qty} actual={actual:.4f} target={target} tol={tol*100}%")
        else:
            print(f"FAIL: unknown quantity {qty}")
            ok = False
        all_pass = all_pass and ok
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
