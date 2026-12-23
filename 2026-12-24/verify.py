#!/usr/bin/env python3
"""verify.py: compare result.csv to reference_values.csv. Standard library only."""
import csv
import sys
import math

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

    # Map time to values; assume columns time,h
    times = []
    hs = []
    for row in results:
        try:
            t = float(row.get("time", row.get("Time", 0)))
            h = float(row.get("h", 0))
            times.append(t)
            hs.append(h)
        except:
            continue
    if not times:
        print("FAIL: no data in result.csv")
        sys.exit(1)

    final = hs[-1]
    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        tol = float(ref["tolerance_pct"])
        target = float(ref["value"])
        src = ref["source"]
        if "settling" in qty.lower():
            # last time outside 2% band of final
            band = 0.02 * abs(final)
            settle_t = 0.0
            for i in range(len(times)-1, -1, -1):
                if abs(hs[i] - final) > band:
                    settle_t = times[i]
                    break
            actual = settle_t
            # for settling, compare to target
            if abs(actual - target) / max(abs(target), 1e-6) * 100 <= tol:
                print(f"PASS {qty}: computed={actual:.3f} target={target} tol={tol}% ({src})")
            else:
                print(f"FAIL {qty}: computed={actual:.3f} target={target} tol={tol}% ({src})")
                all_pass = False
        elif "overshoot" in qty.lower():
            peak = max(hs) if final > 0 else min(hs)
            os_pct = 100 * (peak - final) / max(abs(final), 1e-6)
            actual = os_pct
            if abs(actual - target) / max(abs(target), 1) * 100 <= tol or abs(actual) < 1:
                print(f"PASS {qty}: {actual:.2f}% target={target}% ({src})")
            else:
                print(f"FAIL {qty}: {actual:.2f}% target={target}% ({src})")
                all_pass = False
        else:
            # value at time or final
            t_ref = float(ref["time_s"]) if ref["time_s"] else times[-1]
            # nearest
            idx = min(range(len(times)), key=lambda i: abs(times[i] - t_ref))
            actual = hs[idx]
            if abs(actual - target) / max(abs(target), 1e-6) * 100 <= tol:
                print(f"PASS {qty}: {actual:.4f} target={target} at t~{times[idx]} ({src})")
            else:
                print(f"FAIL {qty}: {actual:.4f} target={target} ({src})")
                all_pass = False
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
