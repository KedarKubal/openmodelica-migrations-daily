# Migration: Static and Dynamic Simulation of an Induction Motor Using Matlab/Simulink

**Paper:** Le Roux, P.F.; Ngwenyama, M.K. Energies 2022, 15, 3564. https://doi.org/10.3390/en15103564
**Original tool:** MATLAB/Simulink

## Mapping
| Source | Modelica | Notes |
|--------|----------|-------|
| Table 1 params (rs, rr, Ls, Lr, Lm, J) | parameter Real | Exact from paper |
| dq equations | plain equations | Simplified stationary approx |
| Load torque 40 Nm | parameter | Calculated from P and Ns |

## Assumptions
- Friction neglected (paper silent)
- Voltage phasor simplified
- Solver dassl / 1e-6 (paper silent on exact settings)
- Settling from text approx.

## Reference values
- SS speed ~188 rad/s (sync speed calc)
- Settling ~0.8 s (text difference ~0.2 s full vs half)

## Run
In OpenModelica: run simulate.mos then python verify.py
