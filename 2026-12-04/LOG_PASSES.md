# Pass log
Pass 1: Generated plant+PID model from Table I parameters and equations (1-6). Gains ASSUMPTION. Reference from Table III.
Pass 2: Verifier checks: equation balance OK (4 states, 4 ders), params sourced, SI consistent, ICs zero consistent, mos matches assumed solver. Hand calc SS: for r=1, error→0 so V→0, i→0, omega→0, theta→1. Peak/settling not exact match due to gains; flagged.
Pass 3: No further changes; discrepancies noted in MIGRATION.md.
