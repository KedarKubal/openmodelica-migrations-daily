#!/usr/bin/env python3
"""verify.py - Check simulation results against paper reference values.
Standard library only. Exit 0 only if all pass.
For settling-time quantities, compute last time signal is outside 2% band of final value.
"""
import csv
import sys
import math

def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))

def main():
    try:
        results = read_csv("result.csv")
        refs = read_csv("reference/reference_values.csv")
    except Exception as e:
        print(f"ERROR reading files: {e}")
        sys.exit(1)

    # Assume first column is time
    times = [float(row["time"]) for row in results]
    all_pass = True

    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        source = ref["source"]

        if var not in results[0]:
            print(f"FAIL {qty}: variable {var} not in result.csv")
            all_pass = False
            continue

        values = [float(row[var]) for row in results]

        if "settling" in qty.lower():
            # Compute settling time: last time outside 2% band of final value
            final = values[-1]
            band = 0.02 * abs(final)
            settling_t = times[0]
            for t, v in zip(reversed(times), reversed(values)):
                if abs(v - final) > band:
                    settling_t = t
                    break
            measured = settling_t
            # Compare to target settling time
            rel_err = abs(measured - target) / target * 100 if target != 0 else 0
            status = "PASS" if rel_err <= tol_pct else "FAIL"
            print(f"{status} {qty}: measured settling={measured:.3f}s (target {target}s, tol {tol_pct}%) source: {source}")
        else:
            # Value at fixed time (last or interpolated)
            # Simple: use final if time_s near end, else nearest
            t_target = float(ref["time_s"])
            idx = min(range(len(times)), key=lambda i: abs(times[i] - t_target))
            measured = values[idx]
            rel_err = abs(measured - target) / abs(target) * 100 if target != 0 else abs(measured)*100
            status = "PASS" if rel_err <= tol_pct else "FAIL"
            print(f"{status} {qty}: measured={measured:.6g} at t~{times[idx]:.2f}s (target {target}, tol {tol_pct}%) source: {source}")

        if status == "FAIL":
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
