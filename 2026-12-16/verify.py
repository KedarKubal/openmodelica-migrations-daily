#!/usr/bin/env python3
import csv, sys, os

def read_result(path):
    with open(path) as f:
        r = csv.DictReader(f)
        data = list(r)
    return data

def read_refs(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def main():
    res = read_result("result.csv")
    refs = read_refs("reference/reference_values.csv")
    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        t_target = float(ref["time_s"])
        val_target = float(ref["value"])
        tol = float(ref["tolerance_pct"]) / 100.0
        # simple nearest-time or final for SS; peak needs max
        times = [float(row["time"]) for row in res]
        vals = [float(row[var]) for row in res]
        if "peak" in qty:
            actual = max(vals)
            t_act = times[vals.index(actual)]
        else:
            # last value or nearest to t_target
            idx = min(range(len(times)), key=lambda i: abs(times[i] - t_target))
            actual = vals[idx]
            t_act = times[idx]
        err = abs(actual - val_target) / max(abs(val_target), 1e-9)
        status = "PASS" if err <= tol else "FAIL"
        if status == "FAIL":
            all_pass = False
        print(f"{status} {qty}: actual={actual:.4g} target={val_target} (tol {tol*100}%) at t~{t_act:.3f}")
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
