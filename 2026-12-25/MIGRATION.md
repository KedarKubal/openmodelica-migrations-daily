# Migration: Thermal–Hydraulic Modeling and H∞ Control for Aero-Engine Fuel Metering Units

**Paper:** Thermal–Hydraulic Modeling and H∞ Control for Aero-Engine Fuel Metering Units  
**Authors:** Ke Wang, Yu Wang, Pengyuan Li, Di Wu, Lifeng Cui, Bin-Bin Hao  
**Year:** 2025  
**DOI:** https://doi.org/10.3390/aerospace12121040  
**Original tool:** AMESim  

## Mapping
| Source element | Modelica equivalent | Notes |
|---|---|---|
| Spool dynamics eq. | plain equations der(x), der(v) | from paper section 2.2 |
| PI controller | equations for u | ASSUMPTION gains |
| Pressures p1, p2 | parameters | from Table 1 supply, others ASSUMPTION |
| Thermal effects | omitted | simplified to isothermal for migration feasibility |

## Assumptions
- Most spool geometric parameters (ms, As1, As2, k, mu, F0) are ASSUMPTION; full Table 1 values not completely parsed from PDF text.
- PI gains ASSUMPTION; paper compares to conventional PI but does not list gains.
- Thermal-hydraulic coupling simplified; temperature effects on viscosity not modeled.
- Reference overshoot 13.67% from Table 2 at 20°C for PI.
- Settling time approx. from figure description.

## Reference values
- Overshoot ~13.67% (Table 2)
- SS error 0% (Table 2)
- Settling ~2 s (approx.)

## Solver
Paper uses AMESim (implicit). Migration uses dassl, tol 1e-6, stopTime=5 s (ASSUMPTION).

Hand calculation: steady-state x ≈ xref = 0.01 m with integral action. Overshoot depends on gains; may not match exactly due to ASSUMPTIONs. Flagged.
