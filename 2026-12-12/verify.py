#!/usr/bin/env python3
"""verify.py - Check simulation results against paper reference values.
Uses only stdlib. For settling_time, computes last time outside 2% band of final value.
Exit 0 only if all pass."""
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

    if not results:
        print("FAIL: empty result.csv")
        sys.exit(1)

    # Assume columns time, pos (from Modelica CSV)
    times = [float(r['time']) for r in results]
    pos = [float(r['pos']) for r in results]
    final = pos[-1]

    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        target = float(ref['value']) if ref['value'] else None
        tol_pct = float(ref['tolerance_pct'])
        src = ref['source']

        if qty == 'settling_time_s':
            band = 0.02 * abs(final)
            # last time outside band
            settling = 0.0
            for t, p in zip(times, pos):
                if abs(p - final) > band:
                    settling = t
            actual = settling
            print(f"Settling time computed as last exit from 2% band: {actual:.4f} s (target {target} s from {src})")
        elif qty == 'peak_overshoot_pct':
            peak = max(pos)
            actual = 100.0 * (peak - final) / abs(final) if final != 0 else 0
            print(f"Peak overshoot: {actual:.2f}% (target {target}% from {src})")
        elif qty == 'steady_state':
            actual = final
            print(f"Steady-state pos: {actual:.4f} (target {target} from {src})")
        else:
            print(f"Unknown quantity {qty}")
            all_pass = False
            continue

        if target is not None:
            err_pct = abs(actual - target) / abs(target) * 100 if target != 0 else abs(actual)
            passed = err_pct <= tol_pct
            status = "PASS" if passed else "FAIL"
            print(f"{status}: {qty} actual={actual:.4f} target={target} tol={tol_pct}% err={err_pct:.1f}%")
            if not passed:
                all_pass = False
        else:
            print(f"INFO: {qty} = {actual}")

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
