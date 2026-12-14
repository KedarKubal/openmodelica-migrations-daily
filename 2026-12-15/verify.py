#!/usr/bin/env python3
"""Verify simulation result.csv against reference/reference_values.csv.
Stdlib only. Exit 0 only if all quantities PASS.
Settling-time quantities are computed as the last time the signal is outside
a 2% band of its final value.
"""
import csv
import sys
from pathlib import Path

def main():
    res_path = Path("result.csv")
    ref_path = Path("reference/reference_values.csv")
    if not res_path.exists():
        print("FAIL: result.csv not found")
        return 1
    if not ref_path.exists():
        print("FAIL: reference_values.csv not found")
        return 1

    # Read result
    with res_path.open() as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    if not rows:
        print("FAIL: empty result.csv")
        return 1
    times = [float(r["time"]) for r in rows]
    # Assume variable name 'y' or first data column after time
    var = "y" if "y" in rows[0] else list(rows[0].keys())[1]
    values = [float(r[var]) for r in rows]
    final = values[-1]

    # Read references
    refs = []
    with ref_path.open() as f:
        reader = csv.DictReader(f)
        for r in reader:
            refs.append(r)

    all_pass = True
    for r in refs:
        qty = r["quantity"]
        tol = float(r["tolerance_pct"]) / 100.0
        target = float(r["value"])
        if qty == "settling_time":
            # last time outside 2% band of final
            band = 0.02 * abs(final) if final != 0 else 0.02
            outside = [t for t, v in zip(times, values) if abs(v - final) > band]
            actual = max(outside) if outside else 0.0
            ok = abs(actual - target) <= tol * abs(target) if target != 0 else abs(actual) <= tol
            status = "PASS" if ok else "FAIL"
            print(f"{status}: {qty} actual={actual:.4f} target={target} tol={tol*100}%")
            if not ok:
                all_pass = False
        else:
            # value at fixed time or peak
            if r.get("time_s") and r["time_s"].strip():
                t_target = float(r["time_s"])
                # nearest
                idx = min(range(len(times)), key=lambda i: abs(times[i] - t_target))
                actual = values[idx]
            else:
                actual = max(values) if qty == "peak" else values[-1]
            ok = abs(actual - target) <= tol * abs(target) if target != 0 else abs(actual) <= tol
            status = "PASS" if ok else "FAIL"
            print(f"{status}: {qty} actual={actual:.4f} target={target} tol={tol*100}%")
            if not ok:
                all_pass = False
    return 0 if all_pass else 1

if __name__ == "__main__":
    sys.exit(main())
