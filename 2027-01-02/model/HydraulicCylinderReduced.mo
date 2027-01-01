model HydraulicCylinderReduced "Reduced-order linearized model of hydraulic cylinder from Ruderman 2017"
  // Parameters from Table I and hand calculation of linearized dynamics (Eqs. 18-20)
  // A_bar ASSUMPTION as (A_A + A_B)/2
  parameter Real A_bar(unit="m2") = 0.00485 "effective piston area, ASSUMPTION avg of A_A A_B from Table I";
  parameter Real omega_c(unit="rad/s") = 447 "eigenfrequency from Eq. (19), hand calc";
  parameter Real zeta(unit="1") = 0.112 "damping from Eq. (20), hand calc";
  parameter Real Q_step(unit="m3/s") = 1e-4 "step load flow, ASSUMPTION for simulation";
  parameter Real K(unit="1/m2") = 1 / A_bar "steady-state gain v/Q";

  // States
  Real v(start=0, unit="m/s") "rod velocity";
  Real a(start=0, unit="m/s2") "rod acceleration";

  // Output
  Real y = v "velocity output";

equation
  // Second-order dynamics equivalent to G(s) = K / (s^2/omega_c^2 + 2*zeta*s/omega_c + 1)
  // for constant step input Q_step after t=0
  der(v) = a;
  der(a) = -2 * zeta * omega_c * a - omega_c^2 * v + omega_c^2 * K * (if time > 0 then Q_step else 0);

end HydraulicCylinderReduced;
