#!/usr/bin/env python3
"""Verify simulation results against reference values from the paper."""
import csv
import sys
from pathlib import Path

def read_csv(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))

def main():
    result_path = Path("result.csv")
    ref_path = Path("reference/reference_values.csv")
    if not result_path.exists():
        print("FAIL: result.csv not found")
        return 1
    results = read_csv(result_path)
    refs = read_csv(ref_path)

    # Build time series
    times = [float(r["time"]) for r in results]
    vC = [float(r["vC"]) for r in results]

    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        if qty == "steady_state_voltage":
            final = vC[-1]
            err = abs(final - target) / target * 100 if target else 0
            status = "PASS" if err <= tol_pct else "FAIL"
            print(f"{status}: {qty} final={final:.4f} target={target} tol={tol_pct}% err={err:.2f}%")
            if status == "FAIL":
                all_pass = False
        elif qty == "peak_voltage":
            peak = max(vC)
            err = abs(peak - target) / target * 100
            status = "PASS" if err <= tol_pct else "FAIL"
            print(f"{status}: {qty} peak={peak:.4f} target={target} tol={tol_pct}% err={err:.2f}%")
            if status == "FAIL":
                all_pass = False
        elif qty == "settling_time_s":
            # 2% band of final value
            final = vC[-1]
            band = 0.02 * abs(final)
            outside = [t for t, v in zip(times, vC) if abs(v - final) > band]
            sett = max(outside) if outside else 0.0
            err = abs(sett - target) / target * 100 if target else 0
            status = "PASS" if err <= tol_pct else "FAIL"
            print(f"{status}: {qty} sett={sett:.4f} target={target} tol={tol_pct}% err={err:.2f}%")
            if status == "FAIL":
                all_pass = False
        else:
            print(f"SKIP: unknown quantity {qty}")
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())
