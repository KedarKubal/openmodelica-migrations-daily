# 2026-12-01 – BLM57050 DC Motor Closed-Loop Migration

Migrated from MATLAB/Simulink (Nugraha et al. 2025) to OpenModelica.

## Contents
- `model/DCMotorClosedLoop.mo` – plant + unity-feedback equations
- `simulate.mos` – load + simulate (dassl, 0–5 s, 1e-4) → result.csv
- `reference/reference_values.csv` – Table 2 targets
- `verify.py` – checks SS, settling time (2% band), rise time
- `MIGRATION.md` – mapping, assumptions, hand calc
- `LOG_PASSES.md` – G-V-U record

## Quick start
```bash
omc simulate.mos
python3 verify.py
```

See root LOG.md for status.
