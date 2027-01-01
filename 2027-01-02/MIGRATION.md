# MIGRATION: Full- and Reduced-order Model of Hydraulic Cylinder for Motion Control

**Paper**: Full- and Reduced-order Model of Hydraulic Cylinder for Motion Control  
**Authors**: Michael Ruderman  
**Year**: 2017 (IECON preprint)  
**Link**: https://ar5iv.labs.arxiv.org/html/1705.00916 (arXiv:1705.00916)  
**Original tool**: MATLAB/Simulink (Forward-Euler fixed step 0.0001)

## Mapping table

| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Reduced-order linearized dynamics Eq. (18) G(s) = \dot x / Q_L | Second-order ODE on velocity v and accel a | Linearized about viscous friction only; full nonlinear orifice/friction not implemented |
| Parameters Table I | parameter Real ... | A_bar ASSUMPTION as average of A_A, A_B |
| Eigenfrequency ω_c Eq. (19) | parameter omega_c = 447 | Hand calculation shown below |
| Damping ζ Eq. (20) | parameter zeta = 0.112 | Hand calculation |
| Solver: Forward-Euler fixed 0.0001 | simulate() method="dassl" tolerance=1e-6 | ASSUMPTION; paper uses fixed-step Euler |

## Assumptions
- A_bar = (A_A + A_B)/2 = 0.00485 m² (paper uses \bar A but exact definition not explicit in text)
- Step load flow Q_step = 1e-4 m³/s for time-domain response (not specified in paper; paper focuses on frequency response and phase-plane)
- Linearized model only (neglects dead-zone, saturation, Stribeck friction, leakage=0 as in paper for linearization)
- Solver method and tolerance not matching paper's fixed-step Euler (flagged)

## Hand calculations (reproduce linearized quantities)
From Table I: A_A=5e-3, A_B=4.7e-3, V_A0=1.2e-3, V_B0=1.15e-3, E=1e8, m=20, σ=2000

Ā ≈ 0.00485  
V_t ≈ 0.00235  
sqrt(E/(V_t m)) = sqrt(1e8 / 0.047) ≈ 46120  
ω_c = 2*Ā*46120 ≈ 447 rad/s  
ζ = σ/(4*Ā) * sqrt(V_t/(E m)) ≈ 0.112  

For step Q=1e-4: v_ss = Q / Ā ≈ 0.0206 m/s  
Approx 2% settling time ≈ 4/(ζ ω_c) ≈ 0.08 s  

These are the reference values. Paper does not report explicit numerical time-domain metrics in text (mostly figures for freq response and trajectories); discrepancy on exact input/output not hidden.

## Run instructions
From directory containing model/ and simulate.mos:  
omc simulate.mos  
Then python3 verify.py  
(CI runs this after push)
