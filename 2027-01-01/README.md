# 2027-01-01: DC Motor PID Speed Control Migration

Migrated comparative P/PI/PID DC motor speed control (Gaol et al., 2025) from MATLAB/Simulink to OpenModelica.

- Plant parameters exact (Table 1).
- PID gains ASSUMPTION (auto-tuned, not reported).
- Targets: Table 2 PID metrics (SS, settling, overshoot).

See MIGRATION.md for mapping, assumptions, and run steps. CI runs the model; do not claim local convergence.
