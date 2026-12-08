# Migration: Auto-Regression Model-Based Off-Line PID Controller Tuning

## Paper
- Title: Auto-Regression Model-Based Off-Line PID Controller Tuning: An Adaptive Strategy for DC Motor Control
- Authors: José A. Niembro-Ceceña et al.
- Year: 2022
- DOI: 10.3390/mi13081264
- Link: https://www.mdpi.com/2072-666x/13/8/1264
- Proprietary tool: MATLAB/Simulink

## Mapping
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| First-order plant G(s) = Ks/(tau s +1) | tau*der(omega) = Ks*Va - omega | Simplified model from paper Sec. 2.1.1 |
| PID (Kp, Ki, Kd) | explicit equations for e, integral, Va | Parallel form |
| Closed-loop speed control | omega_ref - omega | Setpoint ASSUMPTION 240 rad/s for 9V equiv. |

## Assumptions
- Exact motor params (Ra, La, J, B, Kt, Kb) not extracted from Table 1 (HTML tables incomplete); used simplified first-order with Ks=26.6667, tau=0.025 from text/Fig. descriptions.
- No actuator saturation or anti-windup (paper silent).
- Solver: dassl, tol=1e-6, stop=0.5s (paper uses Simulink, method unspecified).
- Setpoint is constant 240 rad/s corresponding to 9V open-loop.

## Reference values
- SS speed: 240 rad/s (paper text/Fig.8 approx.)
- Settling time: 0.2 s (paper text)

## Hand calculation
Plant SS: omega = Ks * Va. For closed-loop with integral action, SS error=0 so omega=240, Va=240/Ks=9V, consistent.
Time constant tau=0.025s; with PID, expected faster settling ~0.2s as reported.

## Run
From folder: omc simulate.mos
Then: python3 verify.py
