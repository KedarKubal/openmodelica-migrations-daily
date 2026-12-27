#!/usr/bin/env python3
"""verify.py - Check simulation results against reference values from paper."""
import csv
import sys

def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))

def main():
    try:
        results = read_csv("result.csv")
        refs = read_csv("reference/reference_values.csv")
    except Exception as e:
        print(f"ERROR reading files: {e}")
        sys.exit(1)

    # Map time to values; assume columns include time and variables
    # OpenModelica CSV has time, then variables
    if not results:
        print("FAIL: empty result.csv")
        sys.exit(1)

    # Find column names
    times = [float(row["time"]) for row in results]
    all_pass = True

    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        tol = float(ref["tolerance_pct"]) / 100.0
        src = ref["source"]

        if var not in results[0]:
            print(f"FAIL {qty}: variable {var} not in result.csv")
            all_pass = False
            continue

        vals = [float(row[var]) for row in results]

        if "settling" in qty.lower():
            # Compute last time outside 2% band of final value
            final = vals[-1]
            band = 0.02 * abs(final) if final != 0 else 0.02
            settle_t = 0
            for i in range(len(times)-1, -1, -1):
                if abs(vals[i] - final) > band:
                    settle_t = times[i]
                    break
            target = float(ref["value"]) if ref["value"] else 6.09
            ok = abs(settle_t - target) / target <= tol if target else True
            status = "PASS" if ok else "FAIL"
            print(f"{status} {qty}: computed settling={settle_t:.3f}s (target {target}s, {src})")
            if not ok:
                all_pass = False
        else:
            # Value at fixed time or final
            t_target = float(ref["time_s"]) if ref["time_s"] else times[-1]
            # Find closest
            idx = min(range(len(times)), key=lambda i: abs(times[i] - t_target))
            actual = vals[idx]
            target = float(ref["value"])
            ok = abs(actual - target) / (abs(target) + 1e-6) <= tol
            status = "PASS" if ok else "FAIL"
            print(f"{status} {qty}: actual={actual:.4f} at t={times[idx]:.2f}s (target {target}, {src})")
            if not ok:
                all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
