# Migration: DC Motor P/PI/PID Speed Control (Gaol et al. 2025)

## Paper
- **Title**: Analisis Perbandingan Kontrol P, PI, dan PID pada Pengaturan Kecepatan Motor DC Berbasis Simulasi MATLAB
- **Authors**: Deswen Lumban Gaol, Erianto Rezeki Siregar, Desman Jonto Sinaga, Arwadi Sinuraya
- **Year**: 2025
- **Link**: https://ejurnal.kampusakademik.co.id/index.php/jinu/article/view/7558
- **Tool**: MATLAB R2021a / Simulink (PID Tuner / Auto Tuning)

## Mapping table
See analysis in commit message / LOG. Plant equations custom (no duplicated MSL). PID custom equations.

## Assumptions
- PID gains unpublished (auto-tuned) → ASSUMPTION Kp=2.5, Ki=5.0, Kd=0.15 chosen to target Table 2 PID metrics.
- Voltage saturation ±24 V (ASSUMPTION).
- Solver: dassl, tolerance 1e-6, 0–10 s (paper silent).
- Settling defined as last exit from 2 % band of final value.
- No load, ideal sensors/actuators.

## Reference values (Table 2, PID)
- SS speed 100 rad/s
- Settling time ≈ 0.843 s
- Overshoot ≈ 12.5 %

## Hand calculation
SS: ideal integral action → ω_ss = ref = 100 rad/s (reproduces Table 2 SS). Transient metrics depend on unpublished gains; ASSUMPTION gains will not exactly match reported rise/OS/Ts. Discrepancy expected and flagged.

## Run instructions
1. `omc simulate.mos` (or CI) → produces result.csv
2. `python3 verify.py` → PASS/FAIL vs reference_values.csv
