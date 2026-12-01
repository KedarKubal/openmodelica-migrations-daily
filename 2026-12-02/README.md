# 2026-12-02 Migration

Quarter-car suspension with passive and Bingham MR damper from Eshkabilov (arXiv:1609.07588), originally in MATLAB/Simulink.

## Files
- model/QuarterCarMRDamper.mo
- simulate.mos
- reference/reference_values.csv
- verify.py
- MIGRATION.md
- LOG_PASSES.md

## How to run (after CI or locally)
cd 2026-12-02
omc simulate.mos
python3 verify.py

Spot-check reference_values.csv against paper Table 1 and text for 0.075 m step.
