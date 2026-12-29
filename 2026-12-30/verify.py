import csv
import sys

def read_result(path):
    times = []
    omega = []
    with open(path) as f:
        reader = csv.DictReader(f)
        for row in reader:
            times.append(float(row['time']))
            omega.append(float(row['omega']))
    return times, omega

def compute_settling(times, signal, final, band=0.02):
    thresh = band * abs(final)
    for i in range(len(times)-1, -1, -1):
        if abs(signal[i] - final) > thresh:
            return times[i]
    return 0.0

def main():
    times, omega = read_result('result.csv')
    refs = []
    with open('reference/reference_values.csv') as f:
        reader = csv.DictReader(f)
        for row in reader:
            refs.append(row)
    all_pass = True
    final = 1.0  # unit step
    ss = omega[-1]
    peak = max(omega)
    os = (peak - final) / final * 100 if final != 0 else 0
    ts = compute_settling(times, omega, final)
    print(f"Computed: SS={ss:.4f}, OS={os:.2f}%, Ts={ts:.3f}s")
    for r in refs:
        q = r['quantity']
        tol = float(r['tolerance_pct'])
        if q == 'settling_time_omega':
            val = ts
            refv = float(r['value'])
        elif q == 'overshoot_pct':
            val = os
            refv = float(r['value'])
        elif q == 'steady_state_omega':
            val = ss
            refv = float(r['value'])
        else:
            continue
        err = abs(val - refv) / abs(refv) * 100 if refv != 0 else abs(val)
        status = 'PASS' if err <= tol else 'FAIL'
        if status == 'FAIL':
            all_pass = False
        print(f"{q}: {status} (got {val:.4f}, ref {refv}, err {err:.1f}%)")
    sys.exit(0 if all_pass else 1)

if __name__ == '__main__':
    main()
