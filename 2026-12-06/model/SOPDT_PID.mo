model SOPDT_PID "SOPDT plant with ideal PID from paper Example 2, shortest settling gain"
  // Plant parameters from paper eq for G3(s), Example 2
  parameter Real K(unit="1") = 2 "plant static gain, paper Example 2";
  parameter Real T1(unit="s") = 4 "time constant 1, paper";
  parameter Real T2(unit="s") = 8 "time constant 2, paper";
  parameter Real theta(unit="s") = 2 "dead time, paper";
  // Controller parameters from paper for shortest settling time
  parameter Real Kp(unit="1") = 1.3795 "proportional gain, paper Kp2=1.3795";
  parameter Real Ti(unit="s") = 12 "integral time, paper";
  parameter Real Td(unit="s") = 2.667 "derivative time, paper";
  // States
  Real y(start=0, unit="1") "plant output";
  Real x1(start=0) "intermediate state";
  Real integ(start=0) "integral of error";
  Real u(unit="1") "control signal";
  Real e(unit="1") "error";
  Real r(unit="1") = if time < 0.1 then 0 else 1 "unit step reference at t=0.1";
  Real u_delayed;
equation
  e = r - y;
  der(integ) = e;
  // Ideal PID: u = Kp*(e + integ/Ti + Td*der(e))
  u = Kp * (e + integ / Ti + Td * der(e));
  // Delay on control to plant
  u_delayed = delay(u, theta);
  // Plant dynamics: (T1*s+1)(T2*s+1) y = K * u_delayed
  // Expand: T1*T2 * der(der(y)) + (T1+T2)*der(y) + y = K * u_delayed
  T1 * T2 * der(der(y)) + (T1 + T2) * der(y) + y = K * u_delayed;
end SOPDT_PID;
