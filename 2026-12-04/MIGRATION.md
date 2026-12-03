# MIGRATION: Comparative Analysis of Control Strategies for Position Regulation in DC Servo Motors

**Paper**: Raihan Khan Akash, 2025. arXiv:2501.11820. https://arxiv.org/abs/2501.11820  
**Proprietary tool**: MATLAB (simulations of controllers on DC servo motor plant)

## Mapping
| Source element | Modelica equivalent | Notes |
|---|---|---|
| Armature circuit (eq 1-2) | L*der(i)=V-R*i-Ke*omega | SI units |
| Mechanical (eq 3-4) | J*der(omega)=Kt*i-b*omega; der(theta)=omega | |
| PID controller (ZN) | V = Kp*err + Ki*int + Kd*der(err) | Gains ASSUMPTION; paper gives rules only |
| Position feedback | error = r - theta | |

## Assumptions
- Exact Kp/Ki/Kd not published (only ZN rules requiring Kcr/Pcr); used plausible values for demo.
- Unit step reference r=1 rad.
- Solver: dassl, tol=1e-6, stop=2s (paper silent on solver settings).
- Overshoot/settling from Table III for PID case.

## Reference values
- Settling time 0.32 s (Table III, PID)
- Overshoot 56.13% → peak ~1.5613 (Table III)
- SS error 0 → theta→1 (Table III)

## Run
omc simulate.mos
python3 verify.py
