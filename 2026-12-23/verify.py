#!/usr/bin/env python3
"""verify.py - Compare result.csv against reference_values.csv. Standard library only."""
import csv
import sys

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def main():
    try:
        results = read_csv("result.csv")
        refs = read_csv("reference/reference_values.csv")
    except Exception as e:
        print(f"ERROR reading files: {e}")
        sys.exit(1)

    # Build time-series for variables of interest
    series = {}
    for row in results:
        t = float(row["time"])
        for col in row:
            if col != "time":
                series.setdefault(col, []).append((t, float(row[col])))

    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        tol_pct = float(ref["tolerance_pct"])
        target = float(ref["value"]) if ref["value"] else None
        src = ref["source"]

        if var not in series:
            print(f"FAIL {qty}: variable {var} missing")
            all_pass = False
            continue

        data = series[var]
        data.sort()

        if "settling" in qty.lower():
            # Compute last time outside 2% band of final value
            final = data[-1][1]
            band = 0.02 * abs(final) if final != 0 else 0.02 * abs(target or 1)
            settling = 0.0
            for t, y in reversed(data):
                if abs(y - final) > band:
                    settling = t
                    break
            measured = settling
            print(f"Settling time computed: {measured:.4f} s (final={final:.6g})")
        else:
            # Value at specified time (or last if time empty)
            t_ref = float(ref["time_s"]) if ref["time_s"] else data[-1][0]
            measured = next((y for t, y in data if abs(t - t_ref) < 1e-3), data[-1][1])

        if target is None:
            print(f"SKIP {qty}: no target")
            continue

        err_pct = abs(measured - target) / abs(target) * 100 if target != 0 else abs(measured) * 100
        status = "PASS" if err_pct <= tol_pct else "FAIL"
        if status == "FAIL":
            all_pass = False
        print(f"{status} {qty}: measured={measured:.6g} target={target:.6g} err={err_pct:.2f}% (tol={tol_pct}%) [{src}]")

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
