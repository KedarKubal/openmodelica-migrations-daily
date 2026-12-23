# MIGRATION.md

## Paper
**Title:** Nonlinear Tank-Level Control Using Dahlin Algorithm Design and PID Control  
**Authors:** Tatijana Dlabač, Sanja Antić, Martin Ćalasan, Alenka Milovanović, Nikola Marvučić  
**Year:** 2023  
**DOI:** https://doi.org/10.3390/app13095414  
**Proprietary tool:** MATLAB/Simulink  

Full text read from MDPI open-access PDF.

## Mapping table
| Source element | Modelica equivalent | Notes |
|---|---|---|
| Linearized FOPDT G(s)=51.6/(9.9s+1) exp(-4.3s) (text after Fig.6, eq.29) | Custom equations: Tl*der(h)=K*delay(u,tau)-h | Direct from paper linearization of nonlinear tank |
| Dahlin / PID digital controller | Continuous PI: u = Kp*e + Ki*integ_e | ASSUMPTION: continuous approximation; paper uses digital ZOH + Dahlin |
| Setpoint step | parameter setpoint=1 | ASSUMPTION: normalized; paper shows height response curves |
| Nonlinear tank mass balance A*dH/dt = Qi - Qo (eq.1) | Not used; only linearized | Paper linearizes via step response |

## Assumptions
- Continuous PI gains (Kp=0.05, Ki=0.008) chosen to approximate the aperiodic Dahlin response reported (settling ~20 s, overshoot 0). Paper gives digital controller parameters and ZN/Takahashi tables but not the exact continuous gains used for the 20 s case.
- Setpoint normalized to 1 (paper responses are in height units; absolute values not required for relative metrics).
- Solver: dassl, tolerance 1e-6, stopTime=100 s (paper does not specify Simulink solver method/tolerance; ASSUMPTION).
- Delay implemented with Modelica delay() operator.
- No valve/pump dynamics beyond the FOPDT; paper focuses on level control of linearized model.

## Reference values to reproduce
1. Settling time ≈ 20 s (Dahlin controller, text: "setting time of Ts = 20 s", Table 3)
2. Overshoot = 0 (same source)
3. Steady-state error = 0 (SS = setpoint)

## Solver settings (paper)
Not explicitly stated. Assumed ode45-like or default variable-step in Simulink; we use dassl with tight tolerance for OpenModelica.

## Hand calculation
Plant FOPDT: SS gain K=51.6 so open-loop step of amplitude A gives h_ss = 51.6*A.  
With integral action in closed loop, theoretical SS = setpoint = 1 regardless of K (provided stable).  
Time constant of plant 9.9 s; desired closed-loop for Dahlin is aperiodic with assigned λ (1/λ =5 s mentioned in tables).  
Settling time ~4*τ_cl ≈20 s is consistent with the reported value for the modified Dahlin.  
Overshoot target of 0 is the design goal of Dahlin algorithm (no oscillation).  
The continuous PI approximation may not exactly match the digital ringing-free response; discrepancy possible and flagged.

## Run instructions
From the day folder: `omc simulate.mos` then `python3 verify.py`.  
CI will run the workflow.
