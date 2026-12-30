#!/usr/bin/env python3
import csv
import sys

def compute_settling_time(times, values, final, band=0.02):
    threshold = band * abs(final)
    for i in range(len(times)-1, -1, -1):
        if abs(values[i] - final) > threshold:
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
    
    times = [float(row['time']) for row in data]
    T_out = [float(row['T_out']) for row in data]
    final = T_out[-1]
    
    # Read reference
    with open('reference/reference_values.csv') as f:
        refs = list(csv.DictReader(f))
    
    all_pass = True
    for ref in refs:
        qty = ref['quantity']
        var = ref['variable']
        exp_time = float(ref['time_s']) if ref['time_s'] != 'settling' else None
        exp_val = float(ref['value'])
        tol = float(ref['tolerance_pct'])
        
        if qty == 'settling_time':
            act_time = compute_settling_time(times, T_out, final)
            act_val = act_time
            if abs(act_val - exp_val) / exp_val * 100 > tol:
                print(f"FAIL {qty}: actual {act_val:.2f}s vs expected {exp_val}s")
                all_pass = False
            else:
                print(f"PASS {qty}: {act_val:.2f}s")
        else:
            # value at time
            idx = min(range(len(times)), key=lambda i: abs(times[i] - exp_time))
            act_val = T_out[idx]
            if abs(act_val - exp_val) / exp_val * 100 > tol:
                print(f"FAIL {qty}: actual {act_val:.2f} vs expected {exp_val}")
                all_pass = False
            else:
                print(f"PASS {qty}: {act_val:.2f}")
    
    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
