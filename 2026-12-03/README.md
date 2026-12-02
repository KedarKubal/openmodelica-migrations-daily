# Day 2026-12-03 – Active Suspension Optimal PID Migration

Migration of the quarter-car active suspension with GA-optimal PID from:

**Provatas & Ipsakis, Processes 2023, 11(9), 2715**  
https://doi.org/10.3390/pr11092715

Original tool: MATLAB/Simulink

See MIGRATION.md for mapping, assumptions and reference values.

## Files
- model/ActiveSuspensionPID.mo
- simulate.mos
- reference/reference_values.csv
- verify.py
- MIGRATION.md
- LOG_PASSES.md

## CI
After push, trigger:  
`gh workflow run run.yml -f day=2026-12-03`  
or Actions tab → run-model.

Spot-check reference_values.csv against Table 4 of the paper.
