# 2026-12-08 — Water Hydraulic Cylinder (AMESim → OpenModelica)

Migration of Deng et al., *Modeling and Simulation of the Water Hydraulic Cylinder System Based on AMESim*, J. Phys.: Conf. Ser. 1637 (2020) 012146.

## Contents
- `model/WaterHydraulicCylinder.mo` — piston dynamics
- `simulate.mos` — OpenModelica script (0–10 s, dassl)
- `reference/reference_values.csv` — targets from paper text
- `verify.py` — PASS/FAIL checker (2 % settling band)
- `MIGRATION.md` — mapping, assumptions, hand calc
- `LOG_PASSES.md` — generator-verifier log

## Run locally
```bash
omc simulate.mos && python3 verify.py
```

See root LOG.md for status.
