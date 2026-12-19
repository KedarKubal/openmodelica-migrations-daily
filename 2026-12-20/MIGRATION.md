# Migration: Research on Control Strategy of Electro-Hydraulic Lifting System Based on AMESim and MATLAB

**Paper**: Zhang et al., Symmetry 2023, 15(2), 435. DOI: 10.3390/sym15020435
**Original tool**: AMESim + MATLAB/Simulink co-simulation
**System**: Tractor electro-hydraulic lifting system (pump-controlled hydraulic cylinder with servo motor)

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| AMESim hydraulic plant (cylinder, pump, valves) | Custom equations (second-order plant) | Simplified; full component library not used |
| MATLAB PID controller | Inline equations for PID | Gains from paper text |
| Position sensor / feedback | error = setpoint - pos | Direct |

## Assumptions
- Full Table 1 hydraulic component parameters not fully extracted from available text; plant m, b, k are ASSUMPTION to produce similar dynamics.
- Setpoint 0.05 m ASSUMPTION (typical depth).
- Solver settings ASSUMPTION (dassl, 1e-6, 0-5s) as paper does not specify numerical solver details.
- Optimized PID gains Kp=4000, Ki=20, Kd=0 taken from paper text for position controller.
- Reach time 2.35 s from paper text description of Fig. 6 (optimized case).

## Reference values to reproduce
1. Reach/settling time ~2.35 s after optimization (text, Fig. 6 description).
2. Steady-state position = setpoint (0.05 m, ASSUMPTION).

## Solver settings
Paper does not explicitly state method/tolerance/start-stop; used dassl, 1e-6, 0 to 5 s as ASSUMPTION.

## Hand calculation notes
Simplified second-order + PID. Steady-state: for Kd=0, position approaches setpoint if integral action present. Reach time depends on assumed plant parameters; may not exactly match paper due to simplification. Discrepancy flagged.

## Run instructions
1. Place files in OpenModelica.
2. Run simulate.mos
3. python3 verify.py
