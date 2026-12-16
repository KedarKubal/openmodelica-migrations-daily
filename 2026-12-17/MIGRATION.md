# Migration: Enhancing AVR System Stability Using Non-Monopolize Optimization for PID and PIDA Controllers

**Paper**: Ahmed M. Mosaad, Mahmoud A. Attia, Nourhan M. Elbehairy, Mohammed Alruwaili, Amr Yousef, Nabil M. Hamed. Processes 2025, 13(10), 3072. DOI: https://doi.org/10.3390/pr13103072  
**Open access**: Yes (MDPI CC BY). Full text read.  
**Proprietary tool**: MATLAB/Simulink R2025a (step response, Bode, root locus).  
**System**: Classic AVR (amplifier + exciter + generator + sensor) under closed-loop PID control tuned by Non-Monopolize Optimization (NO). Linear transfer-function model.  

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Amplifier TF Ka/(1+Ta s) | equation Ta*der(Va)=Ka*u-Va | Ka=10, Ta=0.1 from Table 2 |
| Exciter TF Ke/(1+Te s) | equation Te*der(Ve)=Ke*Va-Ve | Ke=1, Te=0.4 from Table 2 |
| Generator TF Kg/(1+Tg s) | equation Tg*der(Vg)=Kg*Ve-Vg | Kg=1, Tg=1 from Table 2 |
| Sensor TF Ks/(1+Ts s) | equation Ts*der(Vs)=Ks*Vg-Vs | Ks=1, Ts=0.01 from Table 2 |
| Ideal PID controller | u = Kp*err + Ki*int_err + Kd*der(err) | Gains from Table 3 NO-PID: Kp=0.84449, Ki=0.61533, Kd=0.37661 |
| Unity feedback / error | err = Vref - Vs | Vref=1 p.u. step |
| Simulink step response | simulate() + CSV output | Solver ASSUMPTION |

## Assumptions (paper silent or not fully specified)
- Solver method, tolerance, and exact stop time not stated in paper → ASSUMPTION: dassl, tolerance=1e-6, stopTime=2 s (sufficient for 0.612 s settling).  
- Ideal (unfiltered) derivative term used; paper does not specify filter.  
- Initial conditions all zero (standard for step-response from rest).  
- Units are per-unit for voltages; time in seconds.  
- Overshoot column in Table 3 reports peak value in p.u. (text confirms "1.0622 p.u.").  

## Reference values to reproduce
1. Steady-state terminal voltage Vg(∞) = 1.0 (hand calculation: integral action of PID guarantees zero steady-state error for step reference; source: control theory + Table 3 context).  
2. Settling time ≈ 0.612 s (Table 3, NO-PID; 2% band assumed).  
3. Peak voltage ≈ 1.0622 p.u. (Table 3 overshoot column / text).  

## Solver settings (paper)
Not explicitly stated. MATLAB/Simulink default or auto solver assumed. Migration uses dassl / 1e-6 (ASSUMPTION). Start time 0, stop time 2 s.

## Hand-calculation checks
- Steady-state: open-loop plant DC gain = Ka*Ke*Kg*Ks = 10; with integral control the closed-loop DC gain is exactly 1 → Vg_ss = 1.0. **Reproduces** the expected SS value.  
- Peak and settling time: require full simulation of the 4th-order closed-loop system; no simple closed-form without computing the characteristic polynomial roots. Flagged for CI verification; no hidden discrepancy identified in the linear model.  

## Run instructions
1. Place files under OpenModelica working directory.  
2. Run `omc simulate.mos` (or the CI workflow).  
3. Run `python verify.py`. Exit code 0 = all references within tolerance.  
