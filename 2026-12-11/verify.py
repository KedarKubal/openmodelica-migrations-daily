#!/usr/bin/env python3
"""Verify simulation results against reference values from the paper."""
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

    # Extract time and theta
    times = [float(r['time']) for r in results]
    thetas = [float(r['theta']) for r in results]
    final = thetas[-1] if thetas else 0.0
    band = 0.02 * abs(final) if final != 0 else 0.002  # 2% band

    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        target = float(ref['value']) if ref['value'] else None
        tol = float(ref['tolerance_pct']) / 100.0
        source = ref['source']

        if qty == 'settling_time':
            # Last time outside 2% band of final value
            settled_time = times[-1]
            for i in range(len(times)-1, -1, -1):
                if abs(thetas[i] - final) > band:
                    settled_time = times[i]
                    break
            actual = settled_time
            ok = abs(actual - target) / target <= tol if target else False
            status = "PASS" if ok else "FAIL"
            print(f"{status}: {qty} actual={actual:.3f}s target={target}s tol={tol*100}% source={source}")
            if not ok:
                all_pass = False
        elif qty == 'peak_overshoot_pct':
            peak = max(thetas)
            overshoot = 100 * (peak - final) / abs(final) if final != 0 else 0
            ok = abs(overshoot - target) / target <= tol if target else False
            status = "PASS" if ok else "FAIL"
            print(f"{status}: {qty} actual={overshoot:.2f}% target={target}% tol={tol*100}% source={source}")
            if not ok:
                all_pass = False
        else:
            print(f"UNKNOWN quantity: {qty}")
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
