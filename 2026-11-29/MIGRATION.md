# Migration: Karahan 2025 Active/Passive Quarter-Car Suspension

**Paper:** Modeling and Simulation of an Active Car Suspension with a Robust LQR Controller under Road Disturbance, Parameter Uncertainty and White Noise  
**Authors:** Mehmet Karahan  
**Year:** 2025  
**Link:** https://arxiv.org/abs/2508.02906  
**Original tool:** MATLAB/Simulink

## Mapping
| Source | Modelica | Notes |
|--------|----------|-------|
| m_s, m_us, k_s, k_us, b_s | parameters | Table 1 exact |
| eqs (1)-(2) | der() equations | Fa sign preserved |
| Road step 0.08 m @ 1 s | if time | Fig. 9 / text |
| PID on travel | Kp*e + Ki*ie | Table 2 partial; Ki ASSUMPTION |
| Passive Fa=0 | active=false | |

## Assumptions
- Ki = 1270 (ASSUMPTION, paper Table 2 "1.27 x 10")
- Kd = 0 for travel PID (paper)
- Solver: dassl, tol=1e-6, 0-5 s (paper silent)
- Single PID on travel (paper uses two; LQR omitted for scope)
- Overshoot/settling read from reported tables (approx where OCR)

## Reference values
- Passive suspension travel settling ~1.451 s, overshoot ~0.0387 m (paper tables)
- Steady travel → 0 after disturbance

## Run
```bash
omc simulate.mos
python3 verify.py
```
