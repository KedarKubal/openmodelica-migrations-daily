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

    # Map time to y
    data = []
    for row in results:
        try:
            t = float(row["time"])
            y = float(row["y"])
            data.append((t, y))
        except (KeyError, ValueError):
            continue
    if not data:
        print("FAIL: no data in result.csv")
        sys.exit(1)

    data.sort(key=lambda x: x[0])
    final_y = data[-1][1]
    all_pass = True

    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        source = ref["source"]

        if qty == "steady_state":
            actual = final_y
            ok = abs(actual - target) <= abs(target) * tol_pct / 100
            print(f"{'PASS' if ok else 'FAIL'}: {qty} actual={actual:.4f} target={target} tol={tol_pct}% ({source})")
            all_pass &= ok
        elif qty == "settling_time":
            # last time outside 2% band of final value
            band = 0.02 * abs(final_y)
            settling = 0.0
            for t, y in data:
                if abs(y - final_y) > band:
                    settling = t
            actual = settling
            ok = abs(actual - target) <= abs(target) * tol_pct / 100
            print(f"{'PASS' if ok else 'FAIL'}: {qty} actual={actual:.4f} target={target} tol={tol_pct}% ({source})")
            all_pass &= ok
        elif qty == "overshoot":
            peak = max(y for t, y in data)
            actual = (peak - final_y) / abs(final_y) if final_y != 0 else peak
            ok = actual <= target * (1 + tol_pct / 100)  # target is max overshoot fraction
            print(f"{'PASS' if ok else 'FAIL'}: {qty} actual={actual:.4f} target<={target} tol={tol_pct}% ({source})")
            all_pass &= ok
        else:
            print(f"SKIP: unknown quantity {qty}")

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
