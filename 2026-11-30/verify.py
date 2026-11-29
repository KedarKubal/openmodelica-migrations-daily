#!/usr/bin/env python3
"""verify.py - Check simulation results against reference values from paper."""
import csv
import sys
import math

def read_csv(path):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))

def compute_settling_time(times, values, final, band=0.02):
    """Last time outside 2% band of final value."""
    if not times:
        return None
    threshold = abs(final) * band
    last_out = 0.0
    for t, v in zip(times, values):
        if abs(v - final) > threshold:
            last_out = t
    return last_out

def main():
    try:
        results = read_csv("result.csv")
        refs = read_csv("reference/reference_values.csv")
    except Exception as e:
        print(f"ERROR reading files: {e}")
        sys.exit(1)

    # Assume columns time, F or similar; need to map
    # For simplicity, extract time and F
    times = []
    forces = []
    for row in results:
        try:
            times.append(float(row.get("time", row.get("Time", 0))))
            # Assume variable named F or force
            fval = float(row.get("F", row.get("force", 0)))
            forces.append(fval)
        except:
            continue

    if not times:
        print("FAIL: no data in result.csv")
        sys.exit(1)

    final_f = forces[-1]
    all_pass = True

    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        target = float(ref["value"])
        tol_pct = float(ref["tolerance_pct"])
        source = ref["source"]

        if "settling" in qty.lower():
            # Compute actual settling
            st = compute_settling_time(times, forces, final_f)
            actual = st if st is not None else 0
            rel_err = abs(actual - target) / target * 100 if target != 0 else 0
            status = "PASS" if rel_err <= tol_pct else "FAIL"
            print(f"{status}: {qty} computed={actual:.4f} target={target} tol={tol_pct}% source={source}")
            if status == "FAIL":
                all_pass = False
        else:
            # For others, check at end or peak approx
            if "overshoot" in qty.lower():
                peak = max(forces)
                actual = (peak - final_f) / final_f * 100 if final_f != 0 else 0
            elif "rise" in qty.lower():
                # Approx rise to 90%
                thresh = 0.9 * final_f
                actual = next((t for t, f in zip(times, forces) if f >= thresh), times[-1])
            else:
                actual = final_f
            rel_err = abs(actual - target) / abs(target) * 100 if target != 0 else abs(actual)
            status = "PASS" if rel_err <= tol_pct else "FAIL"
            print(f"{status}: {qty} actual={actual:.4f} target={target} err={rel_err:.1f}% tol={tol_pct}% source={source}")
            if status == "FAIL":
                all_pass = False

    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
