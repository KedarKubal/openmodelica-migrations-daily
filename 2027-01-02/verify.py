#!/usr/bin/env python3
"""Verify simulation results against reference values from paper migration."""
import csv
import sys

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

    # Assume result.csv has time and y columns (OpenModelica default)
    times = [float(r['time']) for r in results]
    ys = [float(r['y']) for r in results]

    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        t_ref = float(ref['time_s'])
        val_ref = float(ref['value'])
        tol = float(ref['tolerance_pct']) / 100.0
        source = ref['source']

        if qty == 'settling_time_2pct':
            # Compute actual settling time: last time outside 2% band of final value
            final = ys[-1]
            band = 0.02 * abs(final)
            outside = [t for t, y in zip(times, ys) if abs(y - final) > band]
            actual_ts = max(outside) if outside else 0.0
            err = abs(actual_ts - val_ref) / max(abs(val_ref), 1e-9)
            passed = err <= tol
            print(f"{qty}: actual={actual_ts:.4f} ref={val_ref} err={err*100:.1f}% {'PASS' if passed else 'FAIL'} ({source})")
            if not passed:
                all_pass = False
        else:
            # Value at fixed time (or final)
            # Find closest time
            idx = min(range(len(times)), key=lambda i: abs(times[i] - t_ref))
            actual = ys[idx]
            err = abs(actual - val_ref) / max(abs(val_ref), 1e-9)
            passed = err <= tol
            print(f"{qty}: actual={actual:.6f} ref={val_ref} err={err*100:.1f}% {'PASS' if passed else 'FAIL'} ({source})")
            if not passed:
                all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
