# MIGRATION.md

## Paper
**Title:** Modeling and simulation of non-linear and hysteresis behavior of magneto-rheological dampers in the example of quarter-car model  
**Authors:** Sulaymon Eshkabilov  
**Year:** 2016  
**DOI/Link:** arXiv:1609.07588 https://arxiv.org/abs/1609.07588  
**Proprietary tool:** MATLAB/Simulink  

Full text read from arXiv PDF. Open access.

## Mapping Table
| Source element | Modelica equivalent | Notes |
|---|---|---|
| Passive quarter-car EOM (eqs 1) | Custom equations in QuarterCarMRDamper | ms, mu, ks, kt, cs, cu from Table 1 |
| Bingham MR force (eq 3) | U = Fc*sign(rel_vel) + c_b*rel_vel + F0 | Params from Table 2; useBingham flag |
| Road step 0.075 m | r = if time<0.1 then 0 else 0.075 | ASSUMPTION timing; magnitude from text |
| Semi-active force application | -U on sprung, +U on unsprung | As described |

## Assumptions
- Solver: dassl, tolerance 1e-6, stopTime=5 s (paper silent on solver settings)
- Step applied at t=0.1 s (paper silent on exact timing)
- Only passive and Bingham implemented; other models (Dahl etc.) not migrated (complex hysteresis)
- Initial conditions all zero (paper silent)
- der(r) treated as 0 after step

## Reference values
- SS zs = 0.075 m at t=5 s (hand calc: velocities 0 => zs = zu = r)
- SS zu = 0.075 m at t=5 s
- Source: text "Road excitation signals are set to have maximum (absolute) magnitude of 0.075 m"; SS follows from EOM

Paper's solver settings: not stated. ASSUMPTION used.

Hand calculation reproduces SS values exactly. Transient peaks not quantified in text (figures only); discrepancy for dynamics flagged if any.

## Run instructions
omc simulate.mos
python3 verify.py
