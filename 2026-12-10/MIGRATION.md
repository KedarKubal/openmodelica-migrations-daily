# Migration: Water Tank PID (Vojtesek & Spacek 2019)

## Paper
- Title: Modeling, Simulation and PID Control of Water Tank Model Using MATLAB and Simulink
- Authors: Jiri Vojtesek, Lubos Spacek
- Year: 2019
- DOI: 10.7148/2019-0177
- Full text: http://www.scs-europe.net/dlib/2019/ecms2019acceptedpapers/0177_mct_ecms2019_0069.pdf
- Original tool: MATLAB/Simulink

## Mapping
See table in commit message / analysis. Plant is pure equations (no MSL sources/grounds that would duplicate the balance).

## Assumptions & discrepancies
- hv = 0.076 m (paper text has OCR variants).
- k taken from paper eq. (8) as 1.93e-3 m2.5/min; **hand calculation with this k and the stated working-point qin=0.903e-3 m3/min does not recover the paper's claimed hs=0.14 m**. Paper internal numerical inconsistency (likely OCR or rounding). Flagged; not silently adjusted.
- Closed-loop setpoint = 0.2 m (ASSUMPTION; figures not given numeric values).
- Solver method/tolerance/start-stop: paper silent (Simulink default). Used dassl / 1e-6 / 0-3000 s (50 min mentioned for open-loop dynamic analysis).

## Reference values
- SS height under PID (zero error expected): 0.2 m (ASSUMPTION setpoint)
- Peak height corresponding to reported 26% overshoot of PID1: 0.252 m

## Run instructions
OpenModelica: omc simulate.mos
Then: python3 verify.py
CI will produce result.csv and run verify.py.
