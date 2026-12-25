# Migration: Flow Control of Tractor Multi-Channel Hydraulic Tester

**Paper:** Li et al., Agriculture 2025, 15(11), 1190. DOI: 10.3390/agriculture15111190
**Original tools:** AMESim 2020.1 + MATLAB/Simulink R2022a

## Mapping
| Source | Modelica | Notes |
|--------|----------|-------|
| AMESim valve/flow plant | custom first-order equations | ASSUMPTION: full TF (incl. resistance torque, friction) not fully extracted |
| PSO-Fuzzy-PID gains (Table 5) | equation-based PID | Kp=9.16, Ki=0.08, Kd=0.5 |
| Step setpoints 40/100/200 L/min | parameter + step at 0.1 s | low-flow case used for refs |

## Assumptions
- Plant gain K and tau (chosen for rough consistency with ~0.3-0.7 s response times)
- Solver (dassl, 1e-6) – paper silent
- Fuzzy details omitted; only final PID used
- Units SI (L/min → m³/s)

## Reference values
- Settling 0.76 s, OS 0.1 % (Table 7, low-flow PSO)
- SS ≈ setpoint (abstract / Table 8 error < ±0.5 L/min)

Hand calc: integral action forces SS = setpoint; settling order-of-magnitude consistent with reported times. Exact numerical match not expected without true plant TF – discrepancy flagged.

## Run
```bash
omc simulate.mos
python3 verify.py
```
