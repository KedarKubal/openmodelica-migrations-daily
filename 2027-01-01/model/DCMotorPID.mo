model DCMotorPID
  // Armature-controlled DC motor + ideal PID speed control
  // Migrated from: Analisis Perbandingan Kontrol P, PI, dan PID ... (Gaol et al., 2025)
  // Plant parameters from paper Table 1 (exact). PID gains ASSUMPTION (auto-tuned, unpublished).

  parameter Real Ra(unit="Ohm") = 2.0 "Armature resistance, Table 1";
  parameter Real La(unit="H") = 0.5 "Armature inductance, Table 1";
  parameter Real J(unit="kg.m2") = 0.02 "Rotor inertia, Table 1";
  parameter Real B(unit="N.m.s/rad") = 0.001 "Viscous friction, Table 1";
  parameter Real K(unit="N.m/A") = 0.1 "Torque constant, Table 1";
  parameter Real Kb(unit="V.s/rad") = 0.1 "Back-EMF constant, Table 1";

  // ASSUMPTION: auto-tuned gains not reported in paper
  parameter Real Kp = 2.5 "Proportional gain, ASSUMPTION";
  parameter Real Ki = 5.0 "Integral gain, ASSUMPTION";
  parameter Real Kd = 0.15 "Derivative gain, ASSUMPTION";

  parameter Real ref(unit="rad/s") = 100.0 "Speed set-point, text";
  parameter Real Va_max(unit="V") = 24.0 "Voltage saturation limit, ASSUMPTION";

  Real Va(unit="V") "Armature voltage";
  Real Ia(start=0, unit="A") "Armature current";
  Real omega(start=0, unit="rad/s") "Angular velocity";
  Real error(unit="rad/s") "Tracking error";
  Real integral(start=0) "Integral of error";

  equation
    // Electrical
    La * der(Ia) = Va - Ra * Ia - Kb * omega;

    // Mechanical (no load)
    J * der(omega) = K * Ia - B * omega;

    // PID (ideal)
    error = ref - omega;
    der(integral) = error;
    Va = max(-Va_max, min(Va_max, Kp * error + Ki * integral + Kd * der(error)));

  annotation(experiment(StartTime=0, StopTime=10));
end DCMotorPID;
