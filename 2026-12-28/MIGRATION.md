# MIGRATION.md

## Paper
**Title:** Modeling, Simulation, and Control of a Rotary Inverted Pendulum: A Reinforcement Learning-Based Control Approach  
**Authors:** (Instituto Tecnologico de La Laguna, etc.; full list in DOI)  
**Year:** 2024  
**DOI:** https://doi.org/10.3390/modelling5040095  
**Link:** https://www.mdpi.com/2673-3951/5/4/95  
**Proprietary tool:** MATLAB/Simulink with Simscape Multibody  

Open access MDPI paper. Full text readable. Model built in Simscape environment capturing nonlinear friction etc. Mathematical model via Euler-Lagrange. Multiple controllers including RL-based. Quantitative results in Section 6 (settling times, overshoot comparisons).

## Migration Analysis
| Source element | Modelica equivalent | Notes |
|---------------|---------------------|-------|
| Simscape Multibody RIP model (arm + pendulum + actuator) | Custom equations in RotaryInvertedPendulum.mo | Simplified nonlinear ODEs from Euler-Lagrange; friction terms included as viscous |
| Control strategies (LQR, PID, FL, SMC, RL variants) | Simple PD on pendulum angle | Full RL/FL not migrated (gains/networks not fully tabulated); approximation for base plant |
| Gravity, inertias, lengths | Parameters with units | Many exact values from CAD/Simscape not extracted in text; marked ASSUMPTION |
| Solver | dassl, tol 1e-6 | Paper uses fixed-step backward Euler 0.01s; ASSUMPTION for continuous |

### Assumptions (paper silent or incomplete extraction)
- Exact numerical values for m_arm, m_pend, lengths, inertias (used typical/ASSUMPTION; paper has Table 1 for support base dimensions/density but full inertia calc not copied here).
- Friction parameters (paper has Table 4 for rotational friction; values partially available but simplified to viscous).
- Full controller gains and RL policy not implemented; PD approximation used.
- Reference settling 6.09 s is for FL-RL controller on the Simscape model; our simplified plant + PD may not match exactly — discrepancy flagged.
- Initial conditions: small angle perturbation on q2.

### Reference values to reproduce
1. Settling time of pendulum angle ~6.09 s (Section 6.2: "The FL-RL controller shows the best settling time with 6.09 s") — source text, flagged as for advanced controller.
2. Final upright regulation to 0 rad (steady-state target).
3. Arm angle regulation near 0.

### Solver settings from paper
Fixed-step backward Euler, sampling 0.01 s (Section 6.1). Stop time not explicitly stated but simulations of order 10s+. Method/tol ASSUMPTION for OM.

Hand calculation: For small-angle linearized upright, natural frequency from gravity term m*g*l / J predicts oscillatory or unstable without control; with PD, settling depends on gains. Does NOT exactly reproduce 6.09 s without matching paper's exact params and FL-RL law. Discrepancy flagged in notes.

## Run instructions
Place files under 2026-12-28/. Run OpenModelica via simulate.mos (CI does this). Then python verify.py. Spot-check reference_values.csv against paper Section 6.
