# MIGRATION.md

## Paper
**Title:** Design and Performance Analysis of an Adaptive PID Controller for Brushless DC Motor Systems in Electric Vehicles  
**Authors:** Phillip M. Drayer et al.  
**Year:** 2026  
**DOI:** https://doi.org/10.3390/wevj17080422  
**Link:** https://www.mdpi.com/2032-6653/17/8/422  
**Proprietary tool:** MATLAB/Simulink  

Full text accessible via open_page; some numerical plant parameters not fully tabulated in the extracted sections, hence ASSUMPTIONs.

## Mapping Table
| Source element | Modelica equivalent | Notes |
|---|---|---|
| BLDC plant G(s) = Kt / [(J s + B)(L s + Rs) + Kt Ke] | Custom equations in DCMotorBLDC.mo | Linearised single-phase equivalent as per paper eq. |
| Cascaded speed PID | Explicit PID equations (P+I+D) | Fixed-gain approximation of conventional case |
| Hall sensor feedback | Direct omega feedback | Idealised |
| Load torque TL | Omitted (set 0) | ASSUMPTION for no-load step |

## Assumptions
- All plant parameters (J, B, L, Rs, Kt, Ke) are ASSUMPTION typical values for small BLDC; paper derives the form but numerical table not fully extracted in accessible text.
- PID gains ASSUMPTION to achieve similar transient; paper focuses on adaptive auto-tuner.
- No commutation, inverter, or Hall nonlinearities modeled.
- Solver: dassl, tol 1e-6, 0-1 s ASSUMPTION (paper does not specify exact solver settings).

## Reference values
- SS speed ~104.72 rad/s (1000 rpm), source: paper step references 1000-1800 rpm, near-zero SS error.
- Overshoot ~0.45%, source: paper text "peak of 1004.5 rpm (0.452% overshoot)" for adaptive at 1000 rpm; flagged approx for fixed.
- Settling time ~0.15 s, source: approx from reported rise time 0.036 s; paper Sec. 3.1.

Hand calc: steady state omega_ss = omega_ref (integral action eliminates error). Time constant roughly J/B ~2 s open-loop, closed-loop faster with PID. Does NOT exactly reproduce the 0.036 s rise without exact gains/params.

## Run instructions
omc simulate.mos
python3 verify.py
