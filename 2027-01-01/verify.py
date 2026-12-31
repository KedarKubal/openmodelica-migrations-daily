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
            values.append(float(row['omega']))
    return times, values

def settling_time(times, values, final, band=0.02):
    thresh = band * abs(final)
    last_outside = 0.0
    for t, v in zip(times, values):
        if abs(v - final) > thresh:
            last_outside = t
    return last_outside

def main():
    times, omega = read_result('result.csv')
    refs = []
    with open('reference/reference_values.csv') as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)

    all_pass = True
    final = omega[-1]
    peak = max(omega)
    ts = settling_time(times, omega, final)

    for ref in refs:
        qty = ref['quantity']
        target = float(ref['value'])
        tol = float(ref['tolerance_pct'])
        if qty == 'steady_state_speed':
            val = final
        elif qty == 'settling_time_2pct':
            val = ts
        elif qty == 'overshoot_pct':
            val = 100.0 * (peak - final) / final if final else 0
        else:
            val = float('nan')
        err = abs(val - target) / abs(target) * 100 if target else 0
        status = 'PASS' if err <= tol else 'FAIL'
        if status == 'FAIL':
            all_pass = False
        print(f"{status}: {qty} = {val:.4g} (target {target}, tol ±{tol}%, err {err:.1f}%) source={ref['source']}")

    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
