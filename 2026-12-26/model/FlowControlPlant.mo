model FlowControlPlant
  // Simplified migration of YYSCT-250-3 electro-hydraulic flow control
  // Plant is first-order approximation (ASSUMPTION: true TF from paper includes resistance torque + friction)
  // PID gains from paper Table 5 (PSO-optimized)
  parameter Real K(unit="(m3/s)/V") = 0.001 "plant gain ASSUMPTION";
  parameter Real tau(unit="s") = 0.4 "plant time constant ASSUMPTION";
  parameter Real Kp = 9.16 "proportional gain, Table 5";
  parameter Real Ki = 0.08 "integral gain, Table 5";
  parameter Real Kd = 0.5 "derivative gain, Table 5";
  parameter Real setpoint(unit="m3/s") = 40/60000 "low-flow setpoint 40 L/min, Table 8";
  Real error;
  Real u;
  Real integ;
  Real deriv;
  Real Q(unit="m3/s") "flow";
initial equation
  Q = 0;
  integ = 0;
equation
  error = if time < 0.1 then 0 else setpoint - Q;
  deriv = der(error);
  der(integ) = error;
  u = Kp*error + Ki*integ + Kd*deriv;
  tau*der(Q) = K*u - Q; // first-order plant
end FlowControlPlant;
