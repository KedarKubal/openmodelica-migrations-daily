model DCMotorBLDC
  "Simplified BLDC speed control with fixed PID approximating the conventional case from the paper.
   Plant from eq. (9) in paper: G(s) = Kt / [(J*s + B)*(L*s + Rs) + Kt*Ke]
   Many parameters ASSUMPTION as full numerical values not extracted from accessible text."
  parameter Real J(unit="kg.m2") = 0.001 "Rotor inertia ASSUMPTION";
  parameter Real B(unit="N.m.s/rad") = 0.0005 "Viscous friction ASSUMPTION";
  parameter Real L(unit="H") = 0.0008 "Phase inductance ASSUMPTION";
  parameter Real Rs(unit="Ohm") = 0.4 "Phase resistance ASSUMPTION";
  parameter Real Kt(unit="N.m/A") = 0.06 "Torque constant ASSUMPTION";
  parameter Real Ke(unit="V.s/rad") = 0.06 "Back-EMF constant ASSUMPTION";
  parameter Real Kp = 5.0 "Proportional gain ASSUMPTION for fixed PID";
  parameter Real Ki = 20.0 "Integral gain ASSUMPTION";
  parameter Real Kd = 0.01 "Derivative gain ASSUMPTION";
  parameter Real omega_ref(unit="rad/s") = 104.72 "1000 rpm reference";
  Real omega(unit="rad/s") "Speed";
  Real i(unit="A") "Current";
  Real e(unit="V") "Error";
  Real u(unit="V") "Control voltage";
  Real int_e "Integral of error";
  Real der_e "Derivative of error";
equation
  e = omega_ref - omega;
  der(int_e) = e;
  der_e = der(e);
  u = Kp*e + Ki*int_e + Kd*der_e;
  // Electrical: V = Rs*i + L*di/dt + Ke*omega
  L*der(i) = u - Rs*i - Ke*omega;
  // Mechanical: J*domega/dt + B*omega = Kt*i
  J*der(omega) = Kt*i - B*omega;
  initial equation
    omega = 0;
    i = 0;
    int_e = 0;
end DCMotorBLDC;
