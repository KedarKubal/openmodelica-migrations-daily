# Migration: Filtered PID Buck Converter

**Paper:** Ngo Thanh Dong, "DESIGN AND SIMULATION OF A FILTERED PID CONTROLLER FOR A DC-DC BUCK CONVERTER USING THE LOOP-SHAPING METHOD", Thu Dau Mot University Journal of Science, 2026, DOI: 10.37550/tdmu.EJS/2026.04.765  
**Original tool:** MATLAB/Simulink (switched model)

## Mapping
- Plant L/C/R/Vin → averaged ODEs  
- Filtered PID gains from abstract → custom equations + saturation  
- Results from abstract text  

## Assumptions
- Continuous averaged model used (full switched + parasitics not reconstructed from incomplete full text).  
- Ideal components. Duty limited to [0,1].  
- Solver DASSL / 1e-6 (not stated in paper).  
- Zero initial conditions.  

## Discrepancy flag
Averaged model steady-state matches (Dss=0.5 → 12 V). Transient (settling/OS) may differ from paper's switched simulation; expected and documented.

## Run
From day folder:  
`omc simulate.mos`  
`python3 verify.py`  
(CI does this after push.)
