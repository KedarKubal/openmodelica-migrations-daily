# 2026-12-18: Buck Converter PID Migration

Migration of Samosir et al. (2023) formula-based PID for DC-DC buck converter from MATLAB/Simulink to OpenModelica.

See MIGRATION.md for details, assumptions, and reference values.

## Files
- model/BuckConverterPID.mo
- simulate.mos
- reference/reference_values.csv
- verify.py
- MIGRATION.md
- LOG_PASSES.md

Run: `omc simulate.mos && python verify.py`
