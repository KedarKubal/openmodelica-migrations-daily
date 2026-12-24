import csv
import sys

def read_csv(path):
    with open(path) as f:
        return list(csv.DictReader(f))

def main():
    result = read_csv("result.csv")
    ref = read_csv("reference/reference_values.csv")
    # Simple verification: check final value near xref, compute overshoot and settling
    times = [float(r["time"]) for r in result]
    xs = [float(r["x"]) for r in result]
    final = xs[-1]
    peak = max(xs)
    overshoot = (peak - final)/final * 100 if final != 0 else 0
    # Settling: last time outside 2% band
    band = 0.02 * abs(final)
    settling = times[-1]
    for t, x in zip(reversed(times), reversed(xs)):
        if abs(x - final) > band:
            settling = t
            break
    print(f"Computed overshoot: {overshoot:.2f}%")
    print(f"Final value: {final:.4f}")
    print(f"Settling time: {settling:.2f}s")
    # Compare to refs (simplified)
    passed = True
    for r in ref:
        q = r["quantity"]
        val = float(r["value"]) if r["value"] else 0
        tol = float(r["tolerance_pct"])
        if q == "overshoot":
            if abs(overshoot - val) > tol:
                print(f"FAIL {q}: {overshoot} vs {val}")
                passed = False
            else:
                print(f"PASS {q}")
        elif q == "steady_state_error":
            err = abs(final - 0.01)/0.01 * 100
            if abs(err - val) > tol:
                print(f"FAIL {q}: {err} vs {val}")
                passed = False
            else:
                print(f"PASS {q}")
        elif q == "settling_time":
            if abs(settling - val) / val * 100 > tol:
                print(f"FAIL {q}: {settling} vs {val}")
                passed = False
            else:
                print(f"PASS {q}")
    sys.exit(0 if passed else 1)

if __name__ == "__main__":
    main()
