#!/usr/bin/env python3
import csv
import sys

def compute_settling_or_rise(times, values, final, band=0.02, is_rise=False):
    if not times:
        return None
    target = final * (1 - band) if not is_rise else final * band
    for t, v in zip(times, values):
        if (not is_rise and abs(v - final) > band * abs(final)) or (is_rise and abs(v) < target):
            last_out = t
        else:
            if is_rise and abs(v) >= target:
                return t
    return times[-1] if not is_rise else None

def main():
    refs = []
    with open('reference/reference_values.csv') as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)
    results = {}
    with open('result.csv') as f:
        reader = csv.DictReader(f)
        for row in reader:
            t = float(row['time'])
            for ref in refs:
                var = ref['variable']
                if var in row:
                    if var not in results:
                        results[var] = {'times': [], 'vals': []}
                    results[var]['times'].append(t)
                    results[var]['vals'].append(float(row[var]))
    all_pass = True
    for ref in refs:
        q = ref['quantity']
        var = ref['variable']
        if var not in results:
            print(f'FAIL {q}: variable {var} not in result.csv')
            all_pass = False
            continue
        times = results[var]['times']
        vals = results[var]['vals']
        final = vals[-1]
        if 'rise_time' in q or 'settling' in q:
            computed = compute_settling_or_rise(times, vals, final if 'settling' in q else float(ref['value']), is_rise='rise' in q)
            expected = float(ref['value']) if 'rise' not in q else float(ref['time_s'])
            tol = float(ref['tolerance_pct']) / 100.0
            if computed is None or abs(computed - expected) / expected > tol:
                print(f'FAIL {q}: computed {computed} vs expected {expected}')
                all_pass = False
            else:
                print(f'PASS {q}: {computed}')
        else:
            # value at time
            # simple last value check
            expected = float(ref['value'])
            tol = float(ref['tolerance_pct']) / 100.0
            if abs(final - expected) / abs(expected) > tol:
                print(f'FAIL {q}: {final} vs {expected}')
                all_pass = False
            else:
                print(f'PASS {q}: {final}')
    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
