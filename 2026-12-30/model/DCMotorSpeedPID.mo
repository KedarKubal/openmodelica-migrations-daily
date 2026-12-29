model DCMotorSpeedPID
  // Migrated from Motorcu & Kuşçu 2026 MATLAB/Simulink DC motor speed control
  // Parameters from Table 1
  parameter Real J(unit="kg.m2") = 0.02 "Rotor inertia, Table 1";
  parameter Real B(unit="N.m.s/rad") = 0.05 "Viscous friction, Table 1";
  parameter Real Kt(unit="N.m/A") = 0.20 "Torque constant, Table 1";
  parameter Real Ke(unit="V.s/rad") = 0.10 "Back-EMF constant, Table 1";
  parameter Real R(unit="Ohm") = 3.0 "Armature resistance, Table 1";
  parameter Real L(unit="H") = 0.50 "Armature inductance, Table 1";
  // PID gains from Eq. (12)
  parameter Real Kp = 18.9632 "Proportional gain, Eq. (12)";
  parameter Real Ki = 55.0564 "Integral gain, Eq. (12)";
  parameter Real Kd = 1.3186 "Derivative gain, Eq. (12)";
  // Reference: unit step ASSUMPTION for unit-step response
  parameter Real omega_ref(unit="rad/s") = 1.0 "Reference speed, ASSUMPTION unit step";
  // States
  Real i(unit="A", start=0) "Armature current";
  Real omega(unit="rad/s", start=0) "Angular velocity";
  Real integ_e(start=0) "Integral of error";
  Real e "Speed error";
  Real u "Control voltage";
  Real de "Derivative of error approx";
equation
  // Error
  e = omega_ref - omega;
  der(integ_e) = e;
  // Filtered derivative ASSUMPTION N large ~3183 as in paper, but ideal for simplicity or simple filter
  // Using ideal for hand calc match; paper notes filtered but ideal for analysis
  de = der(e); // ASSUMPTION ideal derivative
  u = Kp * e + Ki * integ_e + Kd * de;
  // Electrical: V = L di/dt + R i + Ke omega
  L * der(i) = u - R * i - Ke * omega;
  // Mechanical: J domega/dt + B omega = Kt i
  J * der(omega) = Kt * i - B * omega;
end DCMotorSpeedPID;
