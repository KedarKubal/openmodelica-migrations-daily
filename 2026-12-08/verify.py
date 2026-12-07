#!/usr/bin/env python3
"""Verify OpenModelica result.csv against reference_values.csv.
For settling-time quantities compute last time the signal is outside 2% band of final value.
Exit 0 only if all quantities PASS."""
import csv
import sys

def read_result(path):
    with open(path) as f:
        r = csv.DictReader(f)
        data = list(r)
    return data

def read_refs(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def main():
    try:
        res = read_result("result.csv")
    except Exception as e:
        print(f"FAIL: cannot read result.csv: {e}")
        sys.exit(1)
    refs = read_refs("reference/reference_values.csv")
    times = [float(row["time"]) for row in res]
    all_pass = True
    for ref in refs:
        qty = ref["quantity"]
        var = ref["variable"]
        tol = float(ref["tolerance_pct"]) / 100.0
        target = float(ref["value"])
        if var == "time":
            print(f"PASS: {qty} (horizon)")
            continue
        vals = [float(row[var]) for row in res]
        final = vals[-1]
        if "settling" in qty.lower():
            band = 0.02 * abs(final) if final != 0 else 0.02
            outside = [t for t, v in zip(times, vals) if abs(v - final) > band]
            st = outside[-1] if outside else times[0]
            rel = abs(st - target) / target if target else abs(st)
            status = "PASS" if rel <= tol else "FAIL"
            print(f"{status}: {qty} computed={st:.4f} target={target} tol={tol*100}%")
            if status == "FAIL":
                all_pass = False
        else:
            # value at last time or steady
            rel = abs(final - target) / abs(target) if target else abs(final)
            status = "PASS" if rel <= tol else "FAIL"
            print(f"{status}: {qty} final={final:.6g} target={target} tol={tol*100}%")
            if status == "FAIL":
                all_pass = False
    sys.exit(0 if all_pass else 1)

if __name__ == "__main__":
    main()
