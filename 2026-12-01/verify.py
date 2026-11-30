#!/usr/bin/env python3
"""Verify simulation results against paper reference values."""
import csv
import sys

def read_result(path):
    with open(path) as f:
        reader = csv.DictReader(f)
        rows = list(reader)
    return rows

def final_value(rows, var):
    return float(rows[-1][var])

def settling_time(rows, var, final, band=0.02):
    """Last time the signal leaves the ±2% band of final value."""
    if not rows:
        return None
    times = [float(r['time']) for r in rows]
    vals = [float(r[var]) for r in rows]
    lo, hi = final * (1 - band), final * (1 + band)
    last_outside = 0.0
    for t, v in zip(times, vals):
        if v < lo or v > hi:
            last_outside = t
    return last_outside

def rise_time(rows, var, final):
    """10%-90% rise time."""
    times = [float(r['time']) for r in rows]
    vals = [float(r[var]) for r in rows]
    t10 = t90 = None
    for t, v in zip(times, vals):
        if t10 is None and v >= 0.1 * final:
            t10 = t
        if t90 is None and v >= 0.9 * final:
            t90 = t
            break
    if t10 is not None and t90 is not None:
        return t90 - t10
    return None

def main():
    try:
        rows = read_result("result.csv")
    except Exception as e:
        print(f"FAIL: cannot read result.csv: {e}")
        sys.exit(1)

    refs = []
    with open("reference/reference_values.csv") as f:
        reader = csv.DictReader(f)
        for r in reader:
            refs.append(r)

    all_pass = True
    final_omega = final_value(rows, "omega")

    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol = float(ref["tolerance_pct"]) / 100.0
        src = ref["source"]

        if qty.startswith("settling_time"):
            actual = settling_time(rows, var, final_omega)
            metric = "settling_time"
        elif qty.startswith("rise_time"):
            actual = rise_time(rows, var, final_omega)
            metric = "rise_time"
        else:
            actual = final_omega
            metric = "steady_state"

        if actual is None:
            print(f"FAIL: {qty} could not be computed")
            all_pass = False
            continue

        rel_err = abs(actual - target) / abs(target) if target != 0 else abs(actual)
        status = "PASS" if rel_err <= tol else "FAIL"
        if status == "FAIL":
            all_pass = False
        print(f"{status}: {qty} ({metric}) actual={actual:.4f} target={target} tol=±{tol*100}% source={src}")

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
