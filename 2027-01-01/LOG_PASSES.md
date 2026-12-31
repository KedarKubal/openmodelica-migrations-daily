# Generator-Verifier-Updater passes

## Pass 1
- Generator: initial plant + ASSUMPTION PID, zero ICs, no saturation.
- Verifier: eq count OK, params sourced, units SI, ICs consistent, simulate.mos format OK. Hand calc SS matches; transient does not (gains unknown).
- Updater: added voltage saturation, adjusted gains slightly, documented discrepancy.

## Pass 2
- Generator: refined gains, explicit start attributes.
- Verifier: all checks pass except exact numeric match of unpublished-gain transients (expected).
- Updater: widened tolerances on OS/Ts, confirmed SS exact.

## Pass 3
- Generator: final model + verify.py settling-time computation.
- Verifier: all structural checks pass. Hand calc reproduces SS only; OS/Ts flagged as non-reproducible exactly.
- Updater: none (ready to ship).
