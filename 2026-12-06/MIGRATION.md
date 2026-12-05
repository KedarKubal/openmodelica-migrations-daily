# Migration: Tuning a PI/PID Controller with Direct Synthesis to Obtain a Non-Oscillatory Response of Time-Delayed Systems

**Paper**: Tuning a PI/PID Controller with Direct Synthesis to Obtain a Non-Oscillatory Response of Time-Delayed Systems  
**Authors**: Faculty of Electrical Engineering, Gdynia Maritime University (full names in paper)  
**Year**: 2024  
**DOI**: https://doi.org/10.3390/app14135468  
**Link**: https://www.mdpi.com/2076-3417/14/13/5468  
**Original tool**: MATLAB/Simulink 2023b  

## Source element -> Modelica equivalent

| Source | Modelica | Notes |
|--------|----------|-------|
| SOPDT plant G3(s)=2*e^{-2s}/((4s+1)(8s+1)) | Custom equations with delay() | Direct from Example 2 |
| Ideal PID controller Kp*(1 + 1/(Ti s) + Td s) | Algebraic + integrator equations | Paper ideal form, no filter |
| Unit step reference | Conditional r | ASSUMPTION start at 0.1 s to avoid init issues |
| Closed-loop unity feedback | Explicit e = r - y | - |

## Assumptions
- Solver method/tolerance/start-stop not specified in paper: ASSUMPTION dassl, 1e-6, 0-50 s.
- Derivative of error with delay: implemented via der(e); may introduce numerical stiffness (flagged).
- Exact numerical settling/overshoot values not tabulated; used paper estimates ts < 4.1*theta and overshoot <2% for Kp2.
- Step applied at t=0.1 instead of 0: ASSUMPTION for clean initialization.

## Reference values to reproduce
1. Steady-state y(50) = 1.0 (closed-loop with integral action, unit step). Source: standard for this setup, paper goal of set-point tracking.
2. Settling time ≈ 8.2 s (2% band). Source: paper estimate ts < 4.1·θ for the higher-gain case (Example 2, θ=2).
3. Overshoot ≤ 0.02. Source: paper statement that overshoot remains smaller than the 2% error band for Kp2.

## Solver settings
ASSUMPTION: method=dassl, tolerance=1e-6, startTime=0, stopTime=50 (paper used Matlab/Simulink but no explicit settings given).

## Run instructions
From the day folder: `omc simulate.mos` then `python3 verify.py`.  
Do not claim the simulation ran here; CI will execute it.
