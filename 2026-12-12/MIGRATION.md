# MIGRATION.md - 2026-12-12

## Paper
**Title:** Design and Implementation of Digital PID Control for Mass-Damper Rectilinear Systems  
**Authors:** Humam Al-Baidhani, Marian K. Kazimierczuk  
**Year:** 2024  
**DOI:** 10.3390/math12182921  
**Link:** https://www.mdpi.com/2227-7390/12/18/2921  
**Proprietary tool:** MATLAB/Simulink (digital PID simulation, automatic solver 0.001 fixed step)

## System
ECP mass-damper rectilinear system (no spring). Continuous plant transfer function from paper Eq. (7):  
\[ G(s) = \frac{140}{s(s + 5.5)} \]  
Closed-loop with digital PID. This migration uses a continuous-time approximation of the plant + continuous PID.

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Plant TF 140/[s(s+5.5)] | Custom equations: der(pos)=vel; der(vel)=-5.5*vel + 140*control | From paper Eq. (7) |
| Digital PID D(z) | Continuous PID: Kp*e + Ki*int(e) + Kd*der(e) | Continuous approximation; gains ASSUMPTION |
| Unit step reference | parameter setpoint=1 | Normalized position |
| Position output c(t) | Real pos | |

## Assumptions
- Continuous PID gains (Kp=2.5, Ki=15, Kd=0.08) chosen as ASSUMPTION to approximate the paper's reported digital response (exact digital gains not numerically tabulated in text; derived from root-locus equations in Sec. 3).
- Solver: dassl, tolerance 1e-6, StopTime=0.3 s (paper uses automatic solver, 0.001 fixed step for tracking; time span not explicitly stated for step response).
- No sensor dynamics or discretization effects modeled.
- Derivative term pure (no filter); may differ from digital implementation.

## Reference values to reproduce
1. Settling time ≈ 0.057 s (57 ms, 1% criterion) — paper Sec. 4.1 / Fig. 9 text.
2. Peak overshoot ≈ 0.55% — paper Sec. 4.1 / Fig. 9 text.
3. Steady-state value = 1.0 (zero error) — paper text.

## Solver settings (paper)
Automatic solver with 0.001 fixed step-size for square-wave tracking (Sec. 4.1). Continuous simulation time span not specified; model uses 0–0.3 s.

## Hand calculation notes
Steady-state: with integral action, pos(∞) = setpoint = 1 exactly (reproduced).  
Time constant / settling: open-loop pole at -5.5; closed-loop expected faster. The continuous approximation may not exactly match the 57 ms / 0.55% digital result; discrepancy flagged. Overshoot depends on tuned gains.

## Run instructions
From day folder:  
`omc simulate.mos`  
Then `python3 verify.py`  
(CI will do this.)
