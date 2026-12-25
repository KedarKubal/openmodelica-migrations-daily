#!/usr/bin/env python3
import csv, sys
from pathlib import Path

def read_result(path):
    times, vals = [], []
    with open(path) as f:
        r = csv.DictReader(f)
        for row in r:
            times.append(float(row['time']))
            vals.append(float(row['Q']))
    return times, vals

def settling_time(times, vals, final, band=0.02):
    thresh = band * abs(final)
    last = 0.0
    for t, v in zip(times, vals):
        if abs(v - final) > thresh:
            last = t
    return last

def main():
    times, vals = read_result('result.csv')
    refs = list(csv.DictReader(open('reference/reference_values.csv')))
    all_pass = True
    final = vals[-1]
    for ref in refs:
        q = ref['quantity']
        tol = float(ref['tolerance_pct'])
        if q == 'settling_time':
            st = settling_time(times, vals, float(ref['value']))
            target = float(ref['value'])
            ok = abs(st - target) / target * 100 <= tol
            print(f"{q}: computed={st:.3f} target={target} {'PASS' if ok else 'FAIL'}")
        elif q == 'steady_state':
            target = float(ref['value'])
            ok = abs(final - target) / target * 100 <= tol
            print(f"{q}: final={final:.6f} target={target} {'PASS' if ok else 'FAIL'}")
        else:
            # overshoot approx from max
            mx = max(vals)
            os_pct = (mx - final) / final * 100 if final else 0
            target = float(ref['value'])
            ok = abs(os_pct - target) <= tol
            print(f"{q}: approx={os_pct:.2f} target={target} {'PASS' if ok else 'FAIL'}")
        all_pass = all_pass and ok
    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
