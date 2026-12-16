#!/usr/bin/env python3
"""Verify simulation results against reference values from the paper.
Standard library only. Exit 0 only if all quantities PASS.
For settling_time quantities, compute actual last time outside 2% band of final value.
"""
import csv
import sys
import math

def read_result(csv_path):
    times = []
    data = {}
    with open(csv_path, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            t = float(row['time'])
            times.append(t)
            for k, v in row.items():
                if k != 'time':
                    if k not in data:
                        data[k] = []
                    try:
                        data[k].append(float(v))
                    except ValueError:
                        data[k].append(float('nan'))
    return times, data

def compute_settling_time(times, signal, final_value, band_pct=2.0):
    if not times or not signal:
        return float('nan')
    band = abs(final_value) * (band_pct / 100.0)
    # Find last time the signal is outside the band
    settling = 0.0
    for t, s in zip(times, signal):
        if abs(s - final_value) > band:
            settling = t
    return settling

def main():
    try:
        times, data = read_result('result.csv')
    except Exception as e:
        print(f"FAIL: cannot read result.csv: {e}")
        sys.exit(1)

    refs = []
    try:
        with open('reference/reference_values.csv', 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                refs.append(row)
    except Exception as e:
        print(f"FAIL: cannot read reference: {e}")
        sys.exit(1)

    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        t_ref = float(ref['time_s'])
        val_ref = float(ref['value'])
        tol_pct = float(ref['tolerance_pct'])
        source = ref.get('source', '')

        if var not in data:
            print(f"FAIL: {qty} variable {var} not in result")
            all_pass = False
            continue

        signal = data[var]
        # Assume final is last value or the reference for SS
        final = signal[-1] if signal else val_ref

        if 'settling' in qty.lower():
            actual = compute_settling_time(times, signal, val_ref if abs(val_ref) > 0 else final)
            # For settling, value is the time
            error_pct = abs(actual - val_ref) / max(abs(val_ref), 1e-6) * 100
            status = "PASS" if error_pct <= tol_pct else "FAIL"
            print(f"{status}: {qty} computed={actual:.4f}s ref={val_ref}s tol={tol_pct}% error={error_pct:.1f}% ({source})")
        else:
            # Value at fixed time or SS (time_s < 0 means use final or any)
            if t_ref < 0:
                actual = final
            else:
                # find closest time
                idx = min(range(len(times)), key=lambda i: abs(times[i] - t_ref))
                actual = signal[idx]
            error_pct = abs(actual - val_ref) / max(abs(val_ref), 1e-6) * 100
            status = "PASS" if error_pct <= tol_pct else "FAIL"
            print(f"{status}: {qty} actual={actual:.4f} ref={val_ref} tol={tol_pct}% error={error_pct:.1f}% ({source})")

        if status == "FAIL":
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
