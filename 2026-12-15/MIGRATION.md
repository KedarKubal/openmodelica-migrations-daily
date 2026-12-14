# Migration: Constant Speed Control of Hydraulic Travel System Based on Neural Network Algorithm

**Paper:** Ye, H.; Ni, X.; Chen, H.; Li, D.; Pan, W. *Processes* 2022, 10, 944.  
**DOI:** https://doi.org/10.3390/pr10050944  
**Link:** https://www.mdpi.com/2227-9717/10/5/944  
**Original tool:** MATLAB/Simulink + Simcenter Amesim  

## Mapping table
| Source element | Modelica equivalent | Notes |
|---|---|---|
| Front-motor open-loop TF G(s)=62.19/(1.29e-4 s^3 + 4.9e-3 s^2 + s) | Canonical state-space equations | Exact from paper text |
| Z-N PID Kp=0.0925, Ki=0.0800, Kd=0.0800 (front) | Parallel ideal PID equations | Gains from paper text after Fig. 9 |
| Closed-loop step response | Explicit feedback equations | Unit step ASSUMPTION |

## Assumptions
- Solver: dassl, tolerance 1e-6, 0-20 s (paper silent).
- Reference is a unit step (paper tracks an unspecified target speed).
- Front-motor gain set used (paper lists two sets).
- Speed treated as normalized (units not critical for relative metrics).

## Reference values
- Settling time 6.0746 s (text §4.1 Z-N front).
- Peak 1.0938 (9.38 % overshoot, same paragraph; unit-step ASSUMPTION).
- Steady-state 1.0 (hand calculation: type-1 plant + I action).

Hand calculation reproduces steady-state exactly; settling time and overshoot are numerical targets only (cubic characteristic equation).

## Run instructions
1. `omc simulate.mos` (or the CI workflow).
2. `python3 verify.py` (expects result.csv and reference/reference_values.csv).

No simulation was executed by the migration engineer; the user's GitHub Actions workflow runs the model.
