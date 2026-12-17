# LOG_PASSES.md

## Pass 1 (Generator)
- Wrote model/BuckConverterPID.mo with averaged plant + PID equations.
- simulate.mos: dassl, 0-0.05 s, tol 1e-6, outputFormat=csv, mv to result.csv.
- reference_values.csv from Table 2 and text.
- verify.py with settling-time computation.

## Verifier checks
a) eq count: 4 eqs (2 plant + 2 PID dynamics), 4 unknowns (iL,vC,integral,d) → OK  
b) all params valued, units, sourced → OK  
c) SI units → OK  
d) no connectors → OK  
e) ICs specified → OK  
f) simulate.mos matches assumed time/solver → OK  
g) Hand calc predicts SS=5 V; paper 4.971 V NOT reproduced exactly (flagged). Peak/settling approximate.

## Pass 2
- No failures requiring model change. Added explicit max/min for duty.
- Updated notes on discrepancy.

## Pass 3
- Confirmed self-consistent. Ready for ship.
