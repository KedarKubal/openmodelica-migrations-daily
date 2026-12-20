#!/usr/bin/env python3
"""Verify OpenModelica result.csv against reference_values.csv.
Settling time = last time outside 2% band of final value.
Exit 0 only if all quantities PASS.
"""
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

    if not results:
        print("FAIL: empty result.csv")
        sys.exit(1)

    times = [float(r["time"]) for r in results]
    all_pass = True

    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        if var not in results[0]:
            print(f"FAIL {qty}: variable {var} missing")
            all_pass = False
            continue

        vals = [float(r[var]) for r in results]
        final = vals[-1]

        if qty.startswith("settling"):
            band = 0.02 * abs(final) if final != 0 else 0.02
            settle = times[0]
            for t, v in zip(reversed(times), reversed(vals)):
                if abs(v - final) > band:
                    settle = t
                    break
            measured = settle
            ok = abs(measured - target) <= (tol_pct / 100.0) * abs(target) if target else abs(measured) < 1e-6
        elif qty.startswith("overshoot"):
            peak = max(vals) if final > 0 else min(vals)
            measured = 100.0 * (peak - final) / abs(final) if final != 0 else 0
            ok = abs(measured - target) <= (tol_pct / 100.0) * max(abs(target), 0.1)
        else:
            measured = final
            ok = abs(measured - target) <= (tol_pct / 100.0) * abs(target) if target else abs(measured) < 1e-6

        status = "PASS" if ok else "FAIL"
        print(f"{status} {qty}: measured={measured:.6g} target={target} tol={tol_pct}%")
        if not ok:
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
