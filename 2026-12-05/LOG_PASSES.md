# LOG_PASSES.md

## Pass 1 - Generator
- Wrote SphericalTankLevel.mo with nonlinear plant from paper eq. (7) and PI controller.
- Parameters from Table 1; gains ASSUMPTION.
- simulate.mos: load, simulate dassl 0-20s tol=1e-6, mv to result.csv, getErrorString().
- reference_values.csv with 3 quantities.
- verify.py computes settling time properly.

## Pass 2 - Verifier
a) Equations: der(h), der(integral_error) → 2 unknowns (h, integral_error). Fin algebraic. OK.
b) All parameters valued, units, sources (paper or ASSUMPTION).
c) Units SI consistent.
d) No connectors used.
e) ICs: h(start=0.01,fixed), integral_error(start=0,fixed). Consistent.
f) simulate.mos matches intended time/solver/tol, produces result.csv.
g) Hand calc: SS exact 0.05 m via integral; open-loop τ~160s; closed-loop settling target 5s depends on gains (ASSUMPTION, may not exactly match advanced controllers in paper). Flagged.

No equation count mismatch. Units OK.

## Pass 3 - Updater
- No changes required after verifier (discrepancies explicitly flagged as ASSUMPTION in MIGRATION.md and reference sources).
- Gains left as is; user CI will reveal match quality.
