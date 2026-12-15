# Migration: Detailed modelling and simulation of different DC motor types (Sami et al. 2021)

**Paper:** Sami, Obaid, Muhssin, Hussain. International Journal of Power Electronics and Drive Systems 12(2):703-714. DOI:10.11591/ijpeds.v12.i2.pp703-714
**Original tool:** MATLAB/Simulink 2018a (block diagram, Simscape, built-in DC machine)
**Focus case:** Permanent-magnet DC motor start-up (Table 1, Fig. 11)

## Mapping table
See analysis in commit message / LOG. Plain DAE equations used (no MSL duplication).

## Assumptions
- ICs = 0 (paper Laplace derivation assumes zero IC).
- Solver dassl, tol=1e-6, stopTime=2 s (figure axes; MATLAB defaults not stated).
- Kt = Kv.

## Reference values
SS speed/current from analytical solution of paper equations. Peak from Fig. 11(a) approx.

## Run instructions
cd 2026-12-16 && omc simulate.mos && python3 verify.py
