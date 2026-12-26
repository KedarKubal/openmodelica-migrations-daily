# 2026-12-27: ASEHSA PID Migration

Migration of the PID case from the open-access paper on electro-hydraulic servo actuator for active suspension (AMESim + Simulink) to OpenModelica.

See MIGRATION.md for mapping, assumptions, and reference values.

## Files
- model/ASEHSA_PID.mo
- simulate.mos
- reference/reference_values.csv
- verify.py
- MIGRATION.md
- LOG_PASSES.md

Status: UNVALIDATED (CI will run simulation and verification).

Spot-check reference_values.csv against paper Table 3 before trusting CI results.
