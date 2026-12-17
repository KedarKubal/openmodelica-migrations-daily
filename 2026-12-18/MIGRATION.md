# Migration: Simple formula for designing the PID controller of a DC-DC buck converter

**Paper**: Ahmad Saudi Samosir, Tole Sutikno, Luthfiyyatun Mardiyah (2023). Simple formula for designing the PID controller of a DC-DC buck converter. *International Journal of Power Electronics and Drive Systems (IJPEDS)*, 14(1), 327–336.  
**DOI**: 10.11591/ijpeds.v14.i1.pp327-336  
**Link**: https://ijpeds.iaescore.com/index.php/IJPEDS/article/view/22366  
**Original tool**: MATLAB/Simulink  

## Mapping

| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| State-space averaged plant (eqs 9-16) | Plain equations for L*der(iL), C*der(vC) | Continuous average; no switch |
| PID controller (eqs 23-26) | Explicit integral + derivative equations | Duty limited [0,1] |
| Table 1 parameters | parameter Real ... | Exact values |
| Simulink PID block | Custom equations | No MSL PID to avoid duplication |

## Assumptions

- Continuous averaged model used instead of switched model (paper uses Simulink, likely switched or averaged; f_sw=22 kHz not modeled).
- No parasitics (ESR, switch resistance, diode drop) — paper results show small SS error.
- Solver: dassl, tolerance=1e-6, StopTime=0.05 s (paper silent on solver settings).
- Initial conditions iL=0, vC=0, integral=0.
- Duty cycle saturation at [0,1] (ASSUMPTION, typical for buck).

## Reference values to reproduce

1. Steady-state voltage ≈ 4.971 V (Table 2, R=10 Ω)
2. Peak voltage ≈ 5.3 V (text, approx. from Fig. 7)
3. Settling time ≈ 0.010 s (text: within 10 ms)

## Hand calculation (Verifier g)

At steady state, der=0 ⇒ d = vC / Vin, vC = R * iL.  
With pure integral action, error→0 ⇒ vC→Vref=5 V.  
Paper reports ~4.971 V (0.58% error) → discrepancy due to unmodeled effects (switching, parasitics, discrete control). Flagged.  
Time constant of ideal closed-loop approx 1/Vin ≈ 0.083 s but gain 50 speeds response; settling ~10 ms plausible for high gain.

## Run instructions

1. Install OpenModelica.
2. From this folder: `omc simulate.mos`
3. `python verify.py`

Status: UNVALIDATED (CI will run).
