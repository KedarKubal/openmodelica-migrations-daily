# Migration: Nonlinear Spherical Tank Level Control

**Paper:** Design and Performance Analysis of Level Control Strategies in a Nonlinear Spherical Tank  
**Authors:** (MDPI Processes 2023, 11(3), 720)  
**Year:** 2023  
**DOI:** https://doi.org/10.3390/pr11030720  
**Original tool:** MATLAB/Simulink (Fuzzy Logic Toolbox, Neural Network Toolbox, MPC Designer, etc.)  
**Full text:** Open access MDPI; parameters and model equation extracted from HTML/PDF snippets.

## Mapping Table

| Source element | Modelica equivalent | Notes |
|---------------|---------------------|-------|
| Nonlinear plant eq. (7): dh/dt = (Fin - β√h) / [π(2Rh - h²)] | Custom der(h) equation | SI units converted (cm→m, cm³/s→m³/s) |
| β = 19.69 cm²/s | parameter Real beta = 0.001969 | Table 1 |
| R = 25 cm | parameter Real R = 0.25 | Table 1 |
| Advanced controllers (FLC, ANN, ANFIS, MPC, NARMA-L2) | Simple PI with saturation | Gains ASSUMPTION; paper reports collective ~5s settling, <4s rise, no OS/SS error for 5 cm |
| Max Fin = 400 cm³/s | Fin_max = 0.0004, saturation | Paper constraint |
| Initial level | start=0.01 m | ASSUMPTION (not specified; low to show rise) |

## Assumptions
- Controller gains Kp=0.5, Ki=0.1 ASSUMPTION to target reported transient (paper does not publish classical PID gains).
- Solver: dassl, tolerance 1e-6, start=0 stop=20 s ASSUMPTION (paper does not specify Simulink solver settings).
- Initial height 1 cm ASSUMPTION.
- Units converted consistently to SI.
- Reference settling ~5 s and rise <4 s from abstract (approximate; Table 6 for specific controllers).

## Reference Values to Reproduce
1. Settling time ≈ 5 s for 5 cm setpoint (abstract; 2% band of final value).
2. Steady-state level = 0.05 m, SS error ≈ 0 (results section).
3. Rise time < 4 s (abstract, approx.).

**Hand calculation (steady state):** At h=0.05 m, Fout = beta * sqrt(h) = 0.001969 * sqrt(0.05) ≈ 4.4e-4 m³/s. Area A=π*(2*0.25*0.05 - 0.05²)≈0.0707 m². Open-loop local τ ≈ A / (dFout/dh) ≈ 0.0707 / (0.001969/(2*sqrt(0.05))) ≈ 160 s. Closed-loop with integral action reaches exact setpoint; controller accelerates response. Model should reach SS=0.05; settling depends on ASSUMPTION gains (may not exactly match paper's advanced controllers).

## Run Instructions
OpenModelica: omc simulate.mos  
Then: python3 verify.py  
Expect result.csv and PASS/FAIL per quantity.
