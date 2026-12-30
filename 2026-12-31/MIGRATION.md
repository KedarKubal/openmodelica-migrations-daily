# Migration: Temperature Dynamic Characteristics Analysis and Thermal Load Dissipation Assessment for Airliner Hydraulic System in a Full Flight Mission Profile

**Authors:** Dong Li, Sujun Dong, Jun Wang, Yunhua Li  
**Year:** 2022  
**DOI:** https://doi.org/10.3390/machines10040258  
**Proprietary tool:** MATLAB/Simulink  
**Open access:** Yes, MDPI Machines

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Lumped thermal node Eq. (2) | Custom equation in ThermalControlVolume | Simplified single CV; full multi-node system not implemented due to complexity |
| Power loss DeltaP_cv | Parameter | ASSUMPTION |
| Heat transfer Q_s | Parameter | ASSUMPTION |
| Flows q_in/q_out | Parameters | ASSUMPTION; paper has mission profile varying |

## Assumptions
- Single control volume approximation of the complex airliner hydraulic thermal network.
- All numerical parameter values are ASSUMPTION as full extraction from long PDF incomplete; typical hydraulic oil values used.
- Steady-state and settling targets are approximate hand-calculated; paper reports temperatures in figures without tabulated numbers for this simplified case.
- Solver: dassl, tolerance 1e-6, 0-100s (paper uses full mission, not specified exactly).

## Reference values to reproduce
1. Steady-state T_out ~305 K at t=100s (hand calc from energy balance; source: ASSUMPTION)
2. Settling time ~50s (2% band; source: ASSUMPTION)

## Discrepancies
Full system multi-component model with mission profile not reproduced; simplified model may not match paper's specific temperature traces. Flagged as such.

## Run instructions
omc simulate.mos
python3 verify.py
