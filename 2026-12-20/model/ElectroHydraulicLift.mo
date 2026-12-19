model ElectroHydraulicLift
  // Simplified migration of electro-hydraulic lifting system position control
  // Based on PID parameters from paper text. Full AMESim model not fully extracted.
  // Plant parameters are ASSUMPTION as full Table 1 not extracted in available text.

  parameter Real Kp(unit="1") = 4000 "Proportional gain from paper (optimized position PID)";
  parameter Real Ki(unit="1/s") = 20 "Integral gain from paper";
  parameter Real Kd(unit="s") = 0 "Derivative gain from paper";
  parameter Real setpoint(unit="m") = 0.05 "Target position, ASSUMPTION (typical tillage)";
  parameter Real m(unit="kg") = 50 "Equivalent mass, ASSUMPTION";
  parameter Real b(unit="N.s/m") = 200 "Damping, ASSUMPTION";
  parameter Real k(unit="N/m") = 5000 "Stiffness, ASSUMPTION";

  Real pos(unit="m", start=0);
  Real vel(unit="m/s", start=0);
  Real integ(unit="m.s", start=0);
  Real error(unit="m");

equation
  error = setpoint - pos;
  der(integ) = error;
  der(pos) = vel;
  // Simplified second-order plant with PID force input
  m * der(vel) = -b * vel - k * pos + Kp * error + Ki * integ - Kd * vel;
end ElectroHydraulicLift;
