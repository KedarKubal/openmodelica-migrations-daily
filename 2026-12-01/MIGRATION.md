# Migration: Loop Configuration Analysis of BLM57050-Type DC Motor

**Paper:** Nugraha et al., 2025. DOI: https://doi.org/10.2991/978-94-6463-926-1_30  
**Full text:** https://www.atlantis-press.com/article/126020506.pdf  
**Original tool:** MATLAB/Simulink  
**Modelica target:** OpenModelica (MSL not required; plain equations)

## Mapping table
| Source | Modelica | Notes |
|--------|----------|-------|
| Plant eqs (1)-(3) / TF (4)-(5) | L*der(i)=u-R*i-Kb*omega; J*der(omega)=Kt*i-B*omega | Exact |
| Unity feedback closed-loop (Fig. 3) | error=ref-omega; u=error | Gain=1 confirmed by DC-gain arithmetic |
| Table 1 parameters | parameter Real ... (unit=...) | J=0.0075 kg.m² (TF coefficients confirm; table unit label wrong) |
| Unit step ref=1 | constant ref=1 | Produces reported SS |
| Table 2 metrics | reference_values.csv + verify.py | Settling = last exit from ±2% band |

## Assumptions (paper silent)
- stopTime=5 s, method=dassl, tolerance=1e-4 (OpenModelica defaults; MATLAB solver unspecified).
- Input magnitude=1 (matches G(0)≈7.754 and T(0)≈0.8858).
- No extra proportional gain.
- Zero initial conditions.
- SI units consistent with TF derivation.

## Reference values (closed-loop)
- SS ω = 0.8858 rad/s (Table 2 / Fig. 4)
- Settling time = 0.868 s (Table 2, 2% band)
- Rise time = 0.797 s (Table 2)

## Hand calculation
G(0) = 0.053 / (0.00319*0.88 + 0.053*0.076) ≈ 7.754.  
T(0) = 7.754/(1+7.754) ≈ 0.8858. Matches paper exactly. Dynamic metrics expected from the same plant.

## Run instructions
1. `omc simulate.mos` (or CI) → produces result.csv
2. `python3 verify.py` → PASS/FAIL (exit 0 only if all within tolerance)

Discrepancies: none expected for SS; settling/rise depend on solver details (flagged if CI fails).
