#!/usr/bin/env python3
"""Verify result.csv against reference_values.csv. Standard library only. Exit 0 iff all PASS."""
import csv, sys, os

def read_result(path):
    times, data = [], {}
    with open(path) as f:
        r = csv.DictReader(f)
        for row in r:
            t = float(row['time'])
            times.append(t)
            for k,v in row.items():
                if k == 'time': continue
                data.setdefault(k, []).append(float(v))
    return times, data

def read_ref(path):
    refs = []
    with open(path) as f:
        r = csv.DictReader(f)
        for row in r:
            refs.append(row)
    return refs

def main():
    if not os.path.exists('result.csv'):
        print('FAIL: result.csv missing')
        return 1
    times, data = read_result('result.csv')
    refs = read_ref('reference/reference_values.csv')
    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        tol = float(ref['tolerance_pct'])
        target = float(ref['value'])
        if var not in data:
            print(f'FAIL {qty}: variable {var} missing')
            all_pass = False
            continue
        series = data[var]
        if 'peak' in qty or ref.get('time_s','') == 'peak':
            actual = max(series)
        elif 'settling' in qty.lower():
            final = series[-1]
            band = 0.02 * abs(final) if final != 0 else 0.02
            actual = 0.0
            for i in range(len(series)-1, -1, -1):
                if abs(series[i] - final) > band:
                    actual = times[i]
                    break
        else:
            # value at last time or nearest
            t_target = float(ref['time_s']) if ref['time_s'] not in ('','peak') else times[-1]
            idx = min(range(len(times)), key=lambda i: abs(times[i]-t_target))
            actual = series[idx]
        rel = abs(actual - target) / abs(target) * 100 if target != 0 else abs(actual)*100
        status = 'PASS' if rel <= tol else 'FAIL'
        if status == 'FAIL': all_pass = False
        print(f'{status} {qty}: actual={actual:.6g} target={target} tol={tol}% (rel={rel:.2f}%) source={ref["source"]}')
    return 0 if all_pass else 1

if __name__ == '__main__':
    sys.exit(main())
