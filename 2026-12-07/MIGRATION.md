# Migration: PID Controller Design for Two Tanks Liquid Level Control System Using Matlab

**Paper:** Fellani, M.A. & Gabaj, A.M. (2015). IJECE Vol.5 No.3 pp.436-442. DOI: 10.11591/ijece.v5i3.pp436-442. Open access.  
**Original tool:** MATLAB/Simulink  
**System:** Interacting two-tank liquid level plant under PID control.

## Mapping table
| Source | Modelica | Notes |
|--------|----------|-------|
| Plant TF from Table 1 params | 6.25*der(dh)+7.5*dh+h = 0.01*u | Exact numerical coefficients |
| PID Kp=12, Ki=4, Kd=7 | Ideal PID equations | From simulation text |
| Setpoint = 1 | parameter | Paper figures/text |
| Zero initial conditions | start=0 on states | ASSUMPTION |

## Assumptions
- Solver: dassl, tolerance=1e-6, stopTime=50 s (paper silent on MATLAB solver settings).
- Units of TF coefficients treated as consistent; paper uses cm but supplies numerical TF.
- Ideal PID (no derivative filter).
- No pump/actuator dynamics beyond the given plant TF.
- Reference times are approximate from text description of figures.

## Reference values
- Steady-state level = 1 (integral action eliminates error).
- Settling time ≈ 20 s (text).
- Time to reach setpoint ≈ 12 s (text).

## Run instructions
1. omc simulate.mos
2. python3 verify.py
CI will execute the same.
