# Migration: State Feedback with Integral Control of Inverting DC-DC Buck-Boost Converter

**Paper**: State Feedback with Integral Control Circuit Design of DC-DC Buck-Boost Converter  
**Authors**: Humam Al-Baidhani, Abdullah Sahib, Marian K. Kazimierczuk  
**Year**: 2023  
**DOI**: https://doi.org/10.3390/math11092139  
**Original tool**: MATLAB/Simulink and Simscape Electrical

## Mapping table
| Source element | Modelica equivalent | Notes |
|----------------|---------------------|-------|
| Averaged nonlinear plant eqs. (1)-(2) | der(iL), der(vC) plain equations | Idealised (parasitics neglected) |
| Linearised SS model + acker gains | Parameter K1,K2,K3 + d equation | Applied to deviations |
| Integral action | der(xi) = beta*(VO_ref - vO) | Sensor gain ASSUMPTION |
| Input voltage step | if time < 0.01 then ... | Matches Table 3 case |
| Output voltage regulation | vO = vC | |

## Assumptions (paper silent or incomplete)
- Nominal R = 3 Ω (inferred from ~4 A load examples in Table 3; range given as 1.2–12 Ω)
- Parasitics rL, rC, rDS, rF, VF neglected (ideal model; paper tested both)
- Duty cycle not saturated
- beta = 2/12 from design example (Vr=2 V for |VO|=12 V)
- Solver: dassl, tol=1e-6, stop=0.05 s (paper uses MATLAB default, unspecified)
- Small-signal gains applied around nominal SS (linear controller on nonlinear plant)

## Reference values to reproduce
1. Steady-state vO = -12 V (Table 3 / abstract, after regulation)
2. Settling time ≈ 5.5 ms for VI step 28→23 V (Table 3)
3. Overshoot ≈ 3.5% for same step (Table 3)

Hand calculation: for ideal converter, SS duty D = |VO|/(VI+|VO|)=0.3, power balance holds. Closed-loop poles designed at -3089±j3258, -12000 predict ~1–2 ms natural response; paper reports 5.5 ms with parasitics/nonlinearity, so discrepancy expected and flagged.

## Run instructions
OpenModelica: omc simulate.mos  (produces result.csv)  
Then: python3 verify.py
