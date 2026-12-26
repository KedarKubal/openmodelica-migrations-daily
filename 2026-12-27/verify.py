#!/usr/bin/env python3
"""verify.py - Check simulation results against paper reference values.
Uses only standard library. For settling time, computes last time outside 2% band.
Exit 0 only if all pass."""
import csv
import sys
import math

def read_csv(path):
    with open(path, newline='') as f:
        reader = csv.DictReader(f)
        return list(reader)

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

    time_col = "time"
    times = [float(r[time_col]) for r in results]
    all_pass = True

    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        tol_pct = float(ref["tolerance_pct"])
        target = float(ref["value"]) if ref["value"] else None
        source = ref["source"]

        var_name = var
        signal = [float(r[var_name]) for r in results]

        if "settling" in qty.lower():
            yf = signal[-1]
            band = 0.02 * abs(yf) if abs(yf) > 1e-6 else 0.02
            settle_t = 0.0
            for t, y in zip(times, signal):
                if abs(y - yf) > band:
                    settle_t = t
            computed = settle_t
            if target is not None:
                err_pct = abs(computed - target) / target * 100 if target != 0 else abs(computed)*100
                passed = err_pct <= tol_pct
                print(f"{'PASS' if passed else 'FAIL'} {qty}: computed={computed:.3f}s target={target}s err={err_pct:.1f}% ({source})")
                all_pass = all_pass and passed
            else:
                print(f"INFO {qty}: computed={computed:.3f}s")
        else:
            t_spec = float(ref["time_s"]) if ref["time_s"] else times[-1]
            idx = min(range(len(times)), key=lambda i: abs(times[i] - t_spec))
            computed = signal[idx]
            if target is not None:
                err_pct = abs(computed - target) / abs(target) * 100 if target != 0 else abs(computed)*100
                passed = err_pct <= tol_pct
                print(f"{'PASS' if passed else 'FAIL'} {qty}: computed={computed:.4f} target={target} err={err_pct:.1f}% ({source})")
                all_pass = all_pass and passed

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
