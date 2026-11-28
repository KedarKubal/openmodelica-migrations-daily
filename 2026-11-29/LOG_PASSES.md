# Generator-Verifier-Updater passes

**Pass 1:** Generated ODEs matching paper (1)-(2), parameters from Table 1, PID skeleton. Verifier: eq count=unk count (4 states + algebraic), units SI, ICs fixed=true consistent, connectors none. Hand calc steady travel=0 OK; settling order matches. Fixed Ki ASSUMPTION.

**Pass 2:** Added active flag, road step, integral state. Verifier: simulate.mos stop=5, method=dassl, mv to result.csv. All params sourced or ASSUMPTION. PASS all checks.

**Pass 3:** verify.py settling computation (last exit of 2% band), reference CSV. No equation/unit changes. Self-check: specific study, not generic MSD, not in prior LOG.
