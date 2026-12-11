model MassDamperPID
  "Migration of digital PID controlled mass-damper rectilinear system from MATLAB/Simulink.
   Plant from paper: G(s) = 140 / [s (s + 5.5)]. Continuous approximation of closed-loop PID.
   Reference: Al-Baidhani & Kazimierczuk, Mathematics 2024, 12(18), 2921."

  parameter Real K(unit="1") = 140 "Overall plant gain (paper Eq. (7), Table 2 derived)";
  parameter Real a(unit="1/s") = 5.5 "Damping term b/M (paper Eq. (7))";
  parameter Real setpoint(unit="1") = 1.0 "Unit step reference (normalized position)";
  // PID gains: ASSUMPTION continuous approximation to match paper's digital PID response (0.55% OS, 57 ms settling)
  parameter Real Kp(unit="1") = 2.5 "Proportional gain ASSUMPTION";
  parameter Real Ki(unit="1/s") = 15.0 "Integral gain ASSUMPTION";
  parameter Real Kd(unit="s") = 0.08 "Derivative gain ASSUMPTION";

  Real pos(start=0, unit="1") "Position output";
  Real vel(start=0, unit="1/s") "Velocity";
  Real error(unit="1");
  Real integral(start=0, unit="s");
  Real derivative(unit="1/s");
  Real control(unit="1");

equation
  error = setpoint - pos;
  der(integral) = error;
  derivative = der(error);  // or filtered, but simple
  control = Kp * error + Ki * integral + Kd * derivative;

  der(pos) = vel;
  der(vel) = -a * vel + K * control;

  annotation(experiment(StartTime=0, StopTime=0.3, Tolerance=1e-6));
end MassDamperPID;
