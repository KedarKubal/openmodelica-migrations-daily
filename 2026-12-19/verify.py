#!/usr/bin/env python3
import csv, sys
import math

def compute_settling(times, values, final, band=0.02):
    thresh = band * abs(final)
    last_out = 0.0
    for t, v in zip(times, values):
        if abs(v - final) > thresh:
            last_out = t
    return last_out

def main():
    # Read result.csv (OpenModelica CSV)
    times, wms = [], []
    with open('result.csv') as f:
        reader = csv.DictReader(f)
        for row in reader:
            times.append(float(row['time']))
            wms.append(float(row['wm']))
    final = wms[-1] if wms else 0
    settling = compute_settling(times, wms, final)

    # Read references
    refs = []
    with open('reference/reference_values.csv') as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)

    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        tol = float(ref['tolerance_pct'])
        if 'settling' in qty:
            actual = settling
            expected = float(ref['value'])
        else:
            actual = final
            expected = float(ref['value'])
        err = abs(actual - expected) / expected * 100 if expected else 0
        status = 'PASS' if err <= tol else 'FAIL'
        if status == 'FAIL':
            all_pass = False
        print(f"{qty}: expected {expected}, actual {actual:.4f}, err {err:.2f}% -> {status}")

    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
