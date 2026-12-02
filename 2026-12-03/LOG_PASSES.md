# LOG_PASSES.md

## Pass 1 (Generator)
- Wrote ActiveSuspensionPID.mo with plant equations + optimal PID from Table 3.
- simulate.mos: dassl, 0-20 s, 1e-6, csv + mv.
- reference_values.csv: settling 4.5 s, SS 0.05, peak 0.0795.
- verify.py: settling-time computation (2% band), peak max, SS last value.

## Pass 2 (Verifier)
- Equation count: balanced (states + algebraic).
- Parameters: all sourced from Table 1 / Table 3.
- Units: SI consistent.
- ICs: all zero as paper.
- Hand calc: SS exact 0.05 m; open-loop 3500/Ks≈0.2385 m matches paper 0.24 m.
- No failures. Minor: peak tolerance set to 10% because exact peak time not tabulated.

## Pass 3 (Updater)
- No changes required. Model ready for CI.
- Flagged solver as ASSUMPTION in MIGRATION.md.
