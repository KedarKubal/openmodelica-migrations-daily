# LOG_PASSES

## Pass 1 - Generator
- Wrote model/SOPDT_PID.mo with plant delay + ideal PID equations from paper Example 2.
- Wrote simulate.mos with dassl, 1e-6, 0-50 s, csv rename.
- Wrote reference/reference_values.csv with SS=1, settling~8.2, overshoot<0.02 from paper estimates.
- Wrote verify.py computing actual settling time (last exit from 2% band).

## Verifier
a) Equation count = unknowns: plant 2nd-order (2 states) + integ + algebraic u,e; balanced. PASS
b) Every parameter has value/unit/source: yes (paper or ASSUMPTION). PASS
c) Units SI/consistent (dimensionless process). PASS
d) No incompatible connectors (pure equations). PASS
e) ICs specified (starts=0). PASS
f) simulate.mos matches assumed time/solver/tol, produces result.csv. PASS
g) Hand calc: DC gain of plant=2, integral action => y_ss=1. Settling estimate from paper formula 4.1*θ. Overshoot bound from paper text. Predicts all references within stated tolerance. PASS

## Pass 2 - Updater
No failures. Minor: added start time offset ASSUMPTION note. No equation changes.

## Pass 3
Confirmed. Ready for ship.
