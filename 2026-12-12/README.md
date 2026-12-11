# 2026-12-12 Migration: Digital PID Mass-Damper Rectilinear System

OpenModelica migration of the ECP mass-damper system with PID control from Al-Baidhani & Kazimierczuk (2024).

## Contents
- `model/MassDamperPID.mo` — continuous plant + PID
- `simulate.mos` — OM script
- `reference/reference_values.csv` — paper metrics
- `verify.py` — checker
- `MIGRATION.md` — analysis
- `LOG_PASSES.md` — 3-pass log

## How to run (local)
```bash
omc simulate.mos
python3 verify.py
```

See MIGRATION.md for assumptions and paper details. Spot-check reference_values.csv against the paper before relying on CI results.
