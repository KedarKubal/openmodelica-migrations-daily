#!/usr/bin/env python3
import csv
import sys

def compute_settling_time(times, values, final, band=0.02):
    thresh = band * abs(final)
    for i in range(len(times)-1, -1, -1):
        if abs(values[i] - final) > thresh:
            return times[i]
    return times[0]

def main():
    # Read result.csv
    try:
        with open('result.csv') as f:
            reader = csv.DictReader(f)
            data = list(reader)
    except Exception as e:
        print(f"FAIL: cannot read result.csv: {e}")
        sys.exit(1)

    # Read reference
    with open('reference/reference_values.csv') as f:
        refs = list(csv.DictReader(f))

    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        tol = float(ref['tolerance_pct'])
        if qty == 'settling_time' or qty == 'reach_time':
            times = [float(row['time']) for row in data]
            vals = [float(row[var]) for row in data]
            final = vals[-1]
            actual = compute_settling_time(times, vals, final)
            target = float(ref['value']) if ref['value'] else None
            if target is None:
                print(f"FAIL {qty}: no target")
                all_pass = False
                continue
            if abs(actual - target)/target *100 <= tol:
                print(f"PASS {qty}: {actual:.3f} vs {target} within {tol}%")
            else:
                print(f"FAIL {qty}: {actual:.3f} vs {target} (tol {tol}%)")
                all_pass = False
        else:
            # value at time
            t = float(ref['time_s'])
            # find closest
            closest = min(data, key=lambda r: abs(float(r['time']) - t))
            actual = float(closest[var])
            target = float(ref['value'])
            if abs(actual - target)/abs(target)*100 <= tol:
                print(f"PASS {qty}: {actual:.4f} vs {target}")
            else:
                print(f"FAIL {qty}: {actual:.4f} vs {target}")
                all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
