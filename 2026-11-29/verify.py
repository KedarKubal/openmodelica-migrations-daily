#!/usr/bin/env python3
import csv, sys
from pathlib import Path

def read_result(path):
    with open(path) as f:
        r = csv.DictReader(f)
        data = list(r)
    return data

def settling_time(times, vals, final, band=0.02):
    thresh = abs(final) * band if abs(final) > 1e-9 else 0.001
    last = 0
    for t, v in zip(times, vals):
        if abs(v - final) > thresh:
            last = t
    return last

def main():
    res = read_result("result.csv")
    times = [float(row["time"]) for row in res]
    travel = [float(row["travel"]) for row in res]
    refs = []
    with open("reference/reference_values.csv") as f:
        for row in csv.DictReader(f):
            refs.append(row)
    fails = 0
    for ref in refs:
        q = ref["quantity"]
        var = ref["variable"]
        tol = float(ref["tolerance_pct"]) / 100
        if q.startswith("settling"):
            actual = settling_time(times, travel, 0.0)
            target = float(ref["value"])
            ok = abs(actual - target) / max(abs(target), 1e-6) <= tol
            print(f"{q}: actual={actual:.3f} target={target} {'PASS' if ok else 'FAIL'}")
            if not ok: fails += 1
        else:
            # value at time or peak approx
            t_target = float(ref["time_s"]) if ref["time_s"] else None
            if t_target:
                # nearest
                idx = min(range(len(times)), key=lambda i: abs(times[i] - t_target))
                actual = travel[idx]
            else:
                actual = max(travel) if "over" in q else 0
            target = float(ref["value"])
            ok = abs(actual - target) / max(abs(target), 1e-6) <= tol or (abs(target)<1e-6 and abs(actual)<0.005)
            print(f"{q}: actual={actual:.4f} target={target} {'PASS' if ok else 'FAIL'}")
            if not ok: fails += 1
    sys.exit(0 if fails == 0 else 1)

if __name__ == "__main__":
    main()
