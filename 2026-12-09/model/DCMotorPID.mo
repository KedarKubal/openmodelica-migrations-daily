model DCMotorPID
  // Closed-loop speed control of DC motor with PID, migrated from MATLAB/Simulink
  // Paper: Auto-Regression Model-Based Off-Line PID Controller Tuning (2022)
  // Simplified first-order plant from paper; full params ASSUMPTION

  parameter Real Ks(unit="rad/(s.V)") = 26.6667 "Steady-state gain, ASSUMPTION from 240 rad/s at 9V";
  parameter Real tau(unit="s") = 0.025 "Time constant, ASSUMPTION from 63% at 0.025s";
  parameter Real Kp = 2.0 "Proportional gain, paper text";
  parameter Real Ki = 65.0 "Integral gain, paper text";
  parameter Real Kd = 0.0175 "Derivative gain, paper text";
  parameter Real omega_ref(unit="rad/s") = 240.0 "Speed setpoint for 9V equivalent, paper Fig.8 approx.";

  Real omega(unit="rad/s", start=0.0) "Angular speed";
  Real e(unit="rad/s") "Speed error";
  Real integral_e(unit="rad", start=0.0) "Integral of error";
  Real Va(unit="V") "Armature voltage (PID output)";

equation
  // Plant: first-order simplified model from paper
  tau * der(omega) = Ks * Va - omega;

  // Error
  e = omega_ref - omega;

  // PID controller (parallel form)
  der(integral_e) = e;
  Va = Kp * e + Ki * integral_e + Kd * der(e);

  // Note: no anti-windup or saturation modeled (ASSUMPTION, paper silent)
end DCMotorPID;
