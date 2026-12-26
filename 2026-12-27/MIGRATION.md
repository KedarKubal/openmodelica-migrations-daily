# Migration: ASEHSA PID Control from AMESim/Simulink to OpenModelica

## Paper
**Title:** Dynamic Error Improved Model-Free Adaptive Control Method for Electro-Hydraulic Servo Actuators in Active Suspensions with Time Delay and Data Disturbances  
**Authors:** Hao Xiong, Dingxuan Zhao, Haiwu Zheng, Liqiang Zhao  
**Year:** 2026  
**DOI:** https://doi.org/10.3390/act15020130  
**Original tool:** AMESim (plant) + MATLAB/Simulink (control, co-simulation)  
**Open access:** Yes, full text read from MDPI.

## Migration Analysis
Source element | Modelica equivalent | Notes
--- | --- | ---
Hydraulic cylinder + servo valve dynamics (eqs 1-8, state space) | Custom equations in ASEHSA_PID | Full nonlinear orifice flows and pressure dynamics; many params ASSUMPTION
PID controller (Table 2) | Explicit equations Kp, Ki, Kd | Exact gains from paper
Sprung mass ms=500 kg, FL=2000 N | parameters | From text
Piston/rod diameters Table 1 | A1, A2 derived | Exact
Valve freq 100 Hz, xi=0.8 | omega_v, xi | Exact
Reference step (3-5s: 0.1→0.2) | y_ref=0.2, start x1=0.1 | Approximates the interval of interest
Solver | dassl, tol=1e-6, 0-5s | ASSUMPTION (paper does not specify method/tolerance)

### Assumptions (paper silent or incomplete)
- beta_e = 1.5e9 Pa (typical mineral oil)
- Cd = 0.6, w = 0.02 m, rho = 870 kg/m3
- V01, V02, Bp, Ff, Ci, Ce, Ps, Pr, kv
- No explicit time delay modeled in this PID migration (paper focuses on DE-IMFAC for delay)
- Volumes fixed-ish; no full AMESim component library
- Step simplified to constant y_ref=0.2 with IC=0.1 instead of full composite signal

### Reference values to reproduce
1. Settling (adjusted) time ≈ 1.45 s for PID step (Table 3, 3-5 s interval)
2. Overshoot 4.1% (Table 3)
3. Steady-state position 0.2 m

Paper solver settings: not stated. ASSUMPTION dassl, 1e-6.

Hand calculation (steady state): force balance A1*P1 - A2*P2 ≈ ms*g + FL + Ff ≈ 500*9.81 + 2000 + 100 ≈ 7005 N. With assumed areas A1≈0.001257 m2, A2≈0.000877 m2, pressures can balance around 5-10 MPa, consistent with supply. Dynamics (time constant, OS) depend on unmodeled exact valve/flow gains; model is approximate. Discrepancy expected due to ASSUMPTIONs; flagged.

## Run instructions
From day folder:
```
omc simulate.mos
python3 verify.py
```
CI will run after push. Never claim local simulation success here.
