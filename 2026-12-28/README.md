# 2026-12-28 Migration: Rotary Inverted Pendulum (RIP) from MATLAB/Simulink Simscape

Migrated the plant model and approximate stabilization from the 2024 open-access paper on modeling/simulation/control of a rotary inverted pendulum using RL-based approaches.

See MIGRATION.md for mapping, assumptions, and reference values.

## Files
- model/RotaryInvertedPendulum.mo
- simulate.mos
- reference/reference_values.csv
- verify.py
- MIGRATION.md
- LOG_PASSES.md

## Notes
Simplified nonlinear model + PD (full multi-controller/RL not fully migrated due to incomplete tabulated details). Discrepancies flagged. CI will run simulation and verification.
