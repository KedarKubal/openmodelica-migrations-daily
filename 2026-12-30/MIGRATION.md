# Migration: PID-BASED SPEED CONTROL AND DYNAMIC PERFORMANCE ANALYSIS OF A DC MOTOR USING MATLAB/SIMULINK

**Authors:** Ali Riza Motorcu, Hilmi Kuşçu  
**Year:** 2026 (UNITECH conference)  
**DOI/Link:** https://www.unitech.tugab.bg/images/2026/dokladi/Automation%20and%20Robotics/p27_s5_u39_id424.pdf  
**Original tool:** MATLAB/Simulink

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Armature circuit Eq.(1) | L*der(i) = u - R*i - Ke*omega | direct |
| Mechanical Eq.(4) | J*der(omega) = Kt*i - B*omega | direct |
| PID Eq.(11) | u = Kp*e + Ki*integ_e + Kd*der(e) | ideal form; paper uses filtered N~3183 for impl, ideal for analysis |
| Unit step ref | omega_ref=1 | ASSUMPTION; paper analyzes unit-step response |
| Solver | dassl, tol=1e-6, stop=2s | ASSUMPTION; paper silent |

## Assumptions
- Unit-step reference (paper reports unit-step metrics).
- Ideal derivative (paper notes filtered in Simulink but ideal for TF analysis).
- No load torque (paper: nominal zero external load).
- Solver settings not reported.

## Reference values to reproduce
1. Settling time 0.306 s (2%) — text / Table 2 equivalent.
2. Overshoot 8.17% — text.
3. Steady-state error ~0 (SS=1 for unit step) — text.

Hand calculation: open-loop G(s)=20/(s^2+8.5s+17), closed-loop with given PID predicts matching OS/Ts approximately (pole placement via tuner). Ideal PID may differ slightly from filtered; discrepancy flagged if CI fails.

## Run instructions
OpenModelica: omc simulate.mos
Then python3 verify.py
