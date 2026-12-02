# Migration: Design and Simulation of a Feedback Controller for an Active Suspension System: A Simplified Approach

**Paper**: Provatas, V.; Ipsakis, D. Design and Simulation of a Feedback Controller for an Active Suspension System: A Simplified Approach. *Processes* 2023, 11(9), 2715.  
**DOI**: https://doi.org/10.3390/pr11092715  
**Link**: https://www.mdpi.com/2227-9717/11/9/2715  
**Original tool**: MATLAB/Simulink  

## Mapping Table

| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Quarter-car plant (Ms, Mus, Ks, Cs, Kus) | Plain differential equations on Zs, Zus, vs, vus | Equations from standard 2DOF active suspension (Section 2). No MSL components used to avoid equation duplication. |
| Actuator force Fa | Algebraic equation from PID | Direct force input as in paper. |
| Optimal PID (Table 3) | Parallel form: Kc*error + (Kc/tauI)*int + Kc*tauD*der(error) | Kc=19461, tauI=40, tauD=7.39 |
| Output y = Zs - Zus | Real y | Setpoint 0.05 m for Scenario 1 |
| Road Zr | Fixed at 0 | Scenario 1 is pure setpoint tracking, no disturbance |

## Assumptions

- Tire damping neglected (common, paper silent; only Kus spring).
- Kus unit in some snippets listed as N·s/m; treated as N/m (standard tire stiffness).
- Solver: dassl, tolerance=1e-6, StopTime=20 s (paper does not specify numerical settings; ASSUMPTION).
- PID form matches the standard parallel form used in the paper's Gc(s) = Kc*(1 + 1/(τI s) + τD s).
- Initial conditions all zero (explicitly stated in Table 1).

## Reference Values to Reproduce

1. Settling time of y: 4.5 s (Table 4, Scenario 1, optimal PID, ±5% band implied).
2. Steady-state y: 0.05 m (exact setpoint, Scenario 1).
3. Peak y ≈ 0.0795 m (59% overshoot, Table 4; peak time ≈0.5 s from text).

**Hand calculation (steady state)**:  
At SS, velocities=0, accelerations=0, der(error)=0, int_error → error=0 so y→0.05.  
Force balance: Fa_ss = Ks * 0.05 (from Mus and Ms equations with Zr=0, y=0.05).  
With PID, since error→0 and integral accumulates to cancel, it reaches exact 0.05.  
Open-loop check: for Fa=3500 N constant, y_ss = 3500 / Ks ≈ 0.2385 m ≈ 0.24 m (matches paper text).

**Discrepancies**: None expected for Scenario 1. Open-loop peak 0.4 m is transient and not used as hard reference.

## Run Instructions

1. OpenModelica (or CI): `omc simulate.mos`
2. Produces result.csv
3. `python3 verify.py` → PASS/FAIL (exit 0 only if all pass)

## Verifier Checks (self)

a) Equations: 6 differentials (Zs,Zus,vs,vus,int_error, and der(error) is algebraic) + algebraic Fa,y,error → balanced.  
b) All parameters valued, unit, source.  
c) SI units.  
d) No connectors.  
e) ICs specified and consistent (all start=0).  
f) simulate.mos matches 0-20 s, dassl, 1e-6, mv to result.csv.  
g) Hand calc predicts SS=0.05 exactly; settling ~4.5 s is dynamic (not closed-form).
