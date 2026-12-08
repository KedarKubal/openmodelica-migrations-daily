#!/usr/bin/env python3
"""Verify OpenModelica result against paper reference values.
Standard library only. Exit 0 only if all pass.
"""
import csv
import sys

def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))

def main():
    try:
        results = read_csv("result.csv")
        refs = read_csv("reference/reference_values.csv")
    except Exception as ex:
        print(f"ERROR reading files: {ex}")
        sys.exit(1)

    # Map time -> omega
    times = [float(r["time"]) for r in results]
    omegas = [float(r["omega"]) for r in results]

    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        if qty == "steady_state_speed":
            # Final value
            final = omegas[-1]
            err = abs(final - target) / abs(target) * 100 if target != 0 else abs(final)
            status = "PASS" if err <= tol_pct else "FAIL"
            print(f"{qty}: {status} (got {final:.4f}, target {target}, err {err:.2f}%)")
            if status == "FAIL":
                all_pass = False
        elif qty == "settling_time":
            # Last time outside 2% band of final value
            final = omegas[-1]
            band = 0.02 * abs(final)
            settling = times[-1]
            for i in range(len(times)-1, -1, -1):
                if abs(omegas[i] - final) > band:
                    settling = times[i]
                    break
            err = abs(settling - target) / abs(target) * 100 if target != 0 else abs(settling)
            status = "PASS" if err <= tol_pct else "FAIL"
            print(f"{qty}: {status} (got {settling:.4f}s, target {target}s, err {err:.2f}%)")
            if status == "FAIL":
                all_pass = False
        else:
            print(f"Unknown quantity {qty}: FAIL")
            all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
