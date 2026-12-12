# Migration: Study of the Dynamic Properties of the Miniature Electro-Hydrostatic Actuator

**Paper**: Yiqiang An et al., Machines 2024, 12(2), 114. DOI: 10.3390/machines12020114
Open access: https://www.mdpi.com/2075-1702/12/2/114

**Original tools**: AMESim (hydraulic/mechanical) + MATLAB/Simulink (motor FOC controller)

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| BLDC motor equations | Custom equations for i_q, omega | Simplified, neglected full FOC/d-axis |
| Micro 2D pump | Flow ~ D * omega * eta | Volumetric |
| Hydraulic cylinder | Mass, area, pressure dynamics | ASSUMPTION single chamber volume |
| PI speed controller | PI on speed error | Gains from Table 4 |
| Parameters Table 2,3 | parameters | Exact where given |

## Assumptions
- Full FOC simplified to q-axis PI speed control (paper has double loop).
- Pressure dynamics volume ASSUMPTION 0.01 m stroke.
- Damping ASSUMPTION 0.25 N.s/m.
- Solver: dassl, 1e-6 (paper silent on solver).
- Rise time 0.158 s is for full EHA piston to max under 6000 r/min step (abstract).

## Reference values to reproduce
1. Rise time of piston position ~0.158 s at 6000 r/min step (abstract / Fig.13 simulation).
2. Steady-state motor speed 6000 r/min = 628.3 rad/s (input).

## Hand calculation
Steady-state: omega -> 628 rad/s, flow = eta * D * n /60 ~ small, pressure balances load (0 for free?). Time constant rough from J, L, R ~ ms for motor, overall 0.15 s plausible for hydraulic.
Discrepancy flagged: simplified model may not exactly match complex 2D pump geometry.

## Run instructions
OpenModelica: omc simulate.mos
Then python3 verify.py
