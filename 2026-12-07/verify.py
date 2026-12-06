#!/usr/bin/env python3
"""Verify simulation results against paper reference values."""
import csv
import sys

def read_result(path):
    times, values = [], []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            times.append(float(row['time']))
            values.append(float(row['h']))
    return times, values

def compute_settling(times, values, final, band=0.02):
    thresh = band * abs(final)
    last_outside = 0.0
    for t, v in zip(times, values):
        if abs(v - final) > thresh:
            last_outside = t
    return last_outside

def compute_reach(times, values, target):
    for t, v in zip(times, values):
        if v >= target:
            return t
    return times[-1]

def main():
    times, vals = read_result('result.csv')
    refs = []
    with open('reference/reference_values.csv') as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)

    all_pass = True
    final = 1.0
    for ref in refs:
        qty = ref['quantity']
        tol = float(ref['tolerance_pct'])
        if qty == 'steady_state_level':
            val = vals[-1]
            exp = float(ref['value'])
            ok = abs(val - exp) <= tol/100 * abs(exp)
            print(f"{qty}: got {val:.4f} expected {exp} -> {'PASS' if ok else 'FAIL'}")
            all_pass &= ok
        elif qty == 'settling_time_s':
            ts = compute_settling(times, vals, final)
            exp = float(ref['value'])
            ok = abs(ts - exp) <= tol/100 * abs(exp)
            print(f"{qty}: got {ts:.2f}s expected {exp}s -> {'PASS' if ok else 'FAIL'}")
            all_pass &= ok
        elif qty == 'time_to_setpoint_s':
            tr = compute_reach(times, vals, final)
            exp = float(ref['value'])
            ok = abs(tr - exp) <= tol/100 * abs(exp)
            print(f"{qty}: got {tr:.2f}s expected {exp}s -> {'PASS' if ok else 'FAIL'}")
            all_pass &= ok
    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
