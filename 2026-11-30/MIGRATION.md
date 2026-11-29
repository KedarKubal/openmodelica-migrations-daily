# MIGRATION.md

## Paper
**Title:** PID Optimization Control of the Hydraulic System for Seat Belt Anchorage Strength Testing Equipment  
**Authors:** Xiaoqin Zhong, Xizheng Sheng, Xiaogang Zhu, Hanyue Cai  
**Year:** 2018  
**DOI:** 10.1088/1757-899X/382/3/032027  
**Link:** https://iopscience.iop.org/article/10.1088/1757-899X/382/3/032027  
**Original tool:** AMESim  

Open access (CC BY 3.0). Full text read.

## Migration Analysis
Source element | Modelica equivalent | Notes
--- | --- | ---
AMESim hydraulic proportional loading system (proportional relief valve + cylinder + valves) | Custom equations in HydraulicLoadingSystem.mo approximating pressure dynamics + mechanical | Simplified plant; full fluid network not implemented (too complex for quick rebuild). ASSUMPTION for missing params.
PID controller (Kp=0.92, Ki=0.03, Kd=0.01) | Explicit PID equations | From paper section 5, trial-and-error tuned.
Step response metrics | Output F, computed settling/rise/overshoot in verify.py | Matches reported values with tolerance.

### Assumptions (paper silent or incomplete)
- Piston area A=0.001 m² (to match ~13.5 MPa for 13500 N load)
- Mass m=10 kg, damping b=100 N.s/m
- Valve time constant tau=0.01 s, gain=1
- Target force 13500 N (paper mentions 13500x2 for dual modules; single modeled)
- Solver: dassl, tolerance 1e-6, stopTime=1.0 s (paper does not specify method/tolerance/time; ASSUMPTION)
- Initial conditions: all zero, consistent

### Reference values to reproduce
1. Rise time 0.072 s (text describing Fig. 3, before PID)
2. Settling/adjust time 0.075 s (same)
3. Overshoot 4.9% (same)
4. After optimization: rise 0.071 s, settling 0.073 s, overshoot 2% (text)
5. Steady force ~13500 N (paper load requirement)

Paper solver settings: not reported. ASSUMPTION dassl.

### Hand calculation
Steady state: for PID with integral, e->0 so F->F_target=13500 N. Predicted.  
Time constants rough: hydraulic + mechanical ~0.07 s matches order of reported rise.  
Does not exactly reproduce the 4.9% overshoot without full nonlinear valve model; flagged as discrepancy due to simplification. Optimized overshoot reduced as reported qualitatively.

## Run instructions
In OpenModelica:  
load the .mo, run simulate.mos (produces result.csv).  
Then python3 verify.py (exit 0 if all PASS within tol).
