# Migration: Estimation of Transfer Function Coefficients for Second-Order Systems via Metaheuristic Algorithms

**Paper**: Estimation of Transfer Function Coefficients for Second-Order Systems via Metaheuristic Algorithms  
**Authors**: Universidad Politécnica de Querétaro et al.  
**Year**: 2021  
**DOI**: 10.3390/s21134529  
**Original tool**: MATLAB/Simulink (ODE45)

## Mapping

| Source | Modelica | Notes |
|--------|----------|-------|
| MSD Eq. (17)/(18) | Custom equations in MassSpringDamper.mo | Direct; no MSL mechanical components to avoid duplication |
| Table 2 params (m=1.2 kg, k=20 N/mm, b=2.1 Ns/mm) | parameter Real with units | SI converted |
| Step 10 N, 0-20 s | F step + simulate.mos | |
| Zero ICs | start=0 | |

## Assumptions
- Solver method/tolerance: paper specifies ODE45 + min step 1e-10; OpenModelica uses dassl + 1e-6 (ASSUMPTION).
- No additional friction, stiction, or higher-order dynamics.
- Settling-time target is hand-calculated approximation (paper focuses on estimation RMSE, not raw plant metrics).

## Reference values
- SS displacement = F/k = 0.0005 m (exact from params).
- Settling ~0.04 s (overdamped calc).

## Run instructions
```
omc simulate.mos
python3 verify.py
```
CI will execute via workflow after push.
