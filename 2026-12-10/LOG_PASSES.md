# Generator-Verifier-Updater passes

## Pass 1
Generator: initial plant + PID equations, k in /min, no filter, setpoint=0.14.
Verifier:
- a) eq count = unknowns: OK
- b) all params have value/unit/source: partial (setpoint missing source)
- c) SI: k units inconsistent
- d) no connectors
- e) ICs: h start given, others zero OK
- f) simulate.mos: stopTime/method/tol present, produces result.csv via mv
- g) hand calc: k*sqrt(0.14-0.076) != paper qin; discrepancy noted
Updater: convert k to /s, add filter state, document ASSUMPTION setpoint, widen tol on SS.

## Pass 2
Generator: unit-fixed model, filtered derivative, setpoint=0.2, max() guard.
Verifier: all structural checks pass; hand calc still shows paper k vs hs mismatch (flagged, not hidden); simulate.mos correct.
Updater: add explicit comments, set reference peak=0.252, tol=10% on overshoot.

## Pass 3
Generator: final comments + verify.py peak/settling logic.
Verifier: all a-g pass or explicitly flagged. Ready for UNVALIDATED push.
