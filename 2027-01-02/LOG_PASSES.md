# LOG_PASSES.md

## Pass 1 - Generator
- Wrote HydraulicCylinderReduced.mo with second-order linearized dynamics from Eq. (18)
- Parameters from Table I + hand calc of ω_c, ζ
- simulate.mos with dassl, 0 to 1 s
- reference_values.csv with SS velocity and settling time
- verify.py with settling-time computation

## Pass 1 - Verifier
a) Equations: 2 states (v,a), 2 ders → balanced
b) All parameters valued, units, sources (Table I or ASSUMPTION/hand calc)
c) SI units consistent
d) No connectors used
e) ICs: v=0, a=0 consistent for step
f) simulate.mos: start=0 stop=1, dassl, tol=1e-6, produces result.csv via mv
g) Hand calc predicts SS=0.0206, Ts≈0.08; model should reproduce within tol (linearized)

No failures.

## Pass 2 - Updater
No changes needed.

## Pass 3
Confirmed. Status ready for UNVALIDATED push.
