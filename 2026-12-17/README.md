# 2026-12-17 – AVR System with NO-tuned PID

Migration of the classic Automatic Voltage Regulator (amplifier-exciter-generator-sensor) under PID control from the open-access paper:

**Enhancing AVR System Stability Using Non-Monopolize Optimization for PID and PIDA Controllers**  
Mosaad et al., Processes 2025, 13(10), 3072.  
https://doi.org/10.3390/pr13103072

Original tool: MATLAB/Simulink.  
Target: OpenModelica (MSL not required; plain equations).

See MIGRATION.md for mapping, assumptions and reference values.  
CI runs simulate.mos then verify.py.
