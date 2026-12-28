#!/usr/bin/env python3
"""verify.py - check simulation results against reference values.
Standard library only. Computes settling time as last time outside 2% band.
"""
import csv
import sys

def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def main():
    try:
        results = read_csv("result.csv")
        refs = read_csv("reference/reference_values.csv")
    except Exception as ex:
        print(f"FAIL: cannot read CSVs: {ex}")
        sys.exit(1)

    # Assume time in first column, variables after
    times = [float(r['time']) for r in results]
    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        t_spec = ref['time_s']
        val = float(ref['value'])
        tol = float(ref['tolerance_pct'])
        if t_spec == 'settling':
            # compute settling time: last time |sig - final| > 0.02*|final|
            sigs = [float(r[var]) for r in results]
            final = sigs[-1]
            band = 0.02 * abs(final)
            set_t = 0.0
            for i, (t, s) in enumerate(zip(times, sigs)):
                if abs(s - final) > band:
                    set_t = t
            actual = set_t
            # compare to val
            err_pct = abs(actual - val) / val * 100 if val else 0
            status = "PASS" if err_pct <= tol else "FAIL"
            print(f"{status}: {qty} computed settling={actual:.4f}s vs ref={val} (tol {tol}%)")
        else:
            # value at time
            t_target = float(t_spec)
            # find closest
            idx = min(range(len(times)), key=lambda i: abs(times[i] - t_target))
            actual = float(results[idx][var])
            err_pct = abs(actual - val) / val * 100 if val else 0
            status = "PASS" if err_pct <= tol else "FAIL"
            print(f"{status}: {qty} at t={t_target} actual={actual:.4f} vs ref={val} (tol {tol}%)")
        if status == "FAIL":
            all_pass = False
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
