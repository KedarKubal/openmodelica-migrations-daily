# Migration: Propeller-Pendulum PID Control

**Paper**: Design of an Optimal Controller for a Propeller-Pendulum System using the PSO Technique  
**Authors**: Waleed Al-Ashtari  
**Year**: 2024  
**DOI**: 10.31026/j.eng.2024.10.10  
**Original tool**: MATLAB/Simulink  

**Note**: Full text not fully readable via available tools. Parameters and quantitative results taken from abstract and available data snippets. All unverified details marked ASSUMPTION.

## Mapping

| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Nonlinear pendulum dynamics | Custom equations in PropellerPendulumPID | ASSUMPTION on exact form; typical aero-pendulum |
| PID controller | Explicit equations | Gains from paper |
| Step input | Constant setpoint | ASSUMPTION 0.1 rad |

## Assumptions
- Exact nonlinear equation form not confirmed from full text.
- Gravity 9.81 m/s².
- Setpoint 0.1 rad for disturbance case.
- Solver: dassl, tolerance 1e-6, 0-20 s (ASSUMPTION; paper uses Runge-Kutta for script).

## Reference values
- Settling time 13.16 s (abstract, unit step disturbance, first system)
- Peak overshoot 11.6% (abstract)

Hand calculation: steady-state from balance of gravity torque and motor torque predicts nonzero angle for constant u; closed-loop with PID should reach setpoint. Discrepancy possible due to unmodeled terms.

## Run instructions
omc simulate.mos
python3 verify.py
