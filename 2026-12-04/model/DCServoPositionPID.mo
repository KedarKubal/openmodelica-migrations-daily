model DCServoPositionPID
  // Migration of DC servo motor position control from MATLAB (Akash 2025, arXiv:2501.11820)
  // Plant parameters from Table I. PID gains are ASSUMPTION (ZN method cited but Kcr/Pcr not given).
  parameter Real R = 2.45 "Armature resistance, Ohm, Table I";
  parameter Real L = 0.035 "Armature inductance, H, Table I";
  parameter Real Kt = 1.2 "Torque constant, N.m/A, Table I";
  parameter Real Ke = 1.2 "Back-EMF constant, V/(rad/s), Table I";
  parameter Real J = 0.022 "Inertia, kg.m2/rad, Table I";
  parameter Real b = 0.0005 "Damping, N.m/(rad/s), Table I";
  parameter Real Kp = 50.0 "Proportional gain, ASSUMPTION";
  parameter Real Ki = 100.0 "Integral gain, ASSUMPTION";
  parameter Real Kd = 2.0 "Derivative gain, ASSUMPTION";
  parameter Real r = 1.0 "Reference position step, rad, ASSUMPTION unit step";
  Real theta(start=0) "Position, rad";
  Real omega(start=0) "Angular velocity, rad/s";
  Real i(start=0) "Armature current, A";
  Real int_error(start=0) "Integral of error";
  Real error "Position error";
  Real V "Control voltage, V";
equation
  error = r - theta;
  der(int_error) = error;
  V = Kp * error + Ki * int_error + Kd * der(error);
  L * der(i) = V - R * i - Ke * omega;
  J * der(omega) = Kt * i - b * omega;
  der(theta) = omega;
end DCServoPositionPID;
