model SingleTankLevel
  "Linearized single tank FOPDT from Dlabač et al. 2023 with continuous PI approximation of Dahlin"
  // Source: Nonlinear Tank-Level Control Using Dahlin Algorithm Design and PID Control
  // G(s) = 51.6 / (9.9*s + 1) * exp(-4.3*s) from text after Fig.6
  parameter Real K(unit="1") = 51.6 "static gain, text after Fig.6";
  parameter Real Tl(unit="s") = 9.9 "time constant, text after Fig.6";
  parameter Real tau(unit="s") = 4.3 "dead time, text after Fig.6";
  parameter Real setpoint(unit="1") = 1.0 "normalized level ASSUMPTION (paper uses height response)";
  parameter Real Kp(unit="1") = 0.05 "PI proportional ASSUMPTION (approx modified Dahlin for aperiodic)";
  parameter Real Ki(unit="1/s") = 0.008 "PI integral ASSUMPTION (tuned for ~20s settling)";
  Real h(start=0, unit="1") "liquid height (normalized)";
  Real u(start=0) "control input";
  Real e;
  Real delayed_input;
  Real integ_e(start=0) "integrator state for PI";
equation
  // Plant: first-order with delay
  delayed_input = delay(u, tau);
  Tl * der(h) = K * delayed_input - h;
  // PI controller (continuous approximation of digital Dahlin/PID)
  e = setpoint - h;
  der(integ_e) = e;
  u = Kp * e + Ki * integ_e;
end SingleTankLevel;
