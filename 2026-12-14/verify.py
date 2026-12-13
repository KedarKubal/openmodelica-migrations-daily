#!/usr/bin/env python3
"""Verify simulation results against paper reference values."""
import csv
import sys

def read_result(path):
    times, data = [], {}
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            t = float(row['time'])
            times.append(t)
            for k, v in row.items():
                if k != 'time':
                    data.setdefault(k, []).append(float(v))
    return times, data

def read_ref(path):
    refs = []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)
    return refs

def compute_settling(times, signal, final, band=0.02):
    thresh = abs(final) * band
    outside = [i for i, v in enumerate(signal) if abs(v - final) > thresh]
    if not outside:
        return 0.0
    return times[outside[-1]]

def main():
    times, data = read_result('result.csv')
    refs = read_ref('reference/reference_values.csv')
    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        tgt = float(ref['value'])
        tol = float(ref['tolerance_pct'])
        if var not in data:
            print(f'FAIL {qty}: variable {var} missing')
            all_pass = False
            continue
        sig = data[var]
        if qty == 'settling_time':
            final = sig[-1]
            act = compute_settling(times, sig, final)
            err = abs(act - tgt) / abs(tgt) * 100 if tgt != 0 else abs(act)
            status = 'PASS' if err <= tol else 'FAIL'
            print(f'{status} {qty}: computed={act:.4f}s target={tgt} tol={tol}% err={err:.1f}%')
            if status == 'FAIL':
                all_pass = False
        elif qty == 'ss_voltage':
            act = sig[-1]
            err = abs(act - tgt) / abs(tgt) * 100 if tgt != 0 else abs(act)
            status = 'PASS' if err <= tol else 'FAIL'
            print(f'{status} {qty}: act={act:.2f} target={tgt} tol={tol}% err={err:.1f}%')
            if status == 'FAIL':
                all_pass = False
        elif qty == 'overshoot_pct':
            final = sig[-1]
            peak = max(sig) if final < 0 else min(sig)  # for negative voltage
            os = abs(peak - final) / abs(final) * 100
            err = abs(os - tgt) / tgt * 100 if tgt != 0 else abs(os)
            status = 'PASS' if err <= tol else 'FAIL'
            print(f'{status} {qty}: act={os:.1f}% target={tgt} tol={tol}% err={err:.1f}%')
            if status == 'FAIL':
                all_pass = False
        else:
            print(f'SKIP {qty}')
    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
