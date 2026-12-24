model FMUSpoolPI
  // Simplified migration of aero-engine Fuel Metering Unit spool dynamics with PI control
  // from AMESim model in Wang et al., Aerospace 2025
  // Many parameters ASSUMPTION as full Table 1 values not fully extracted in text
  parameter Real ms(unit="kg") = 0.05 "spool mass, ASSUMPTION";
  parameter Real As1(unit="m2") = 1e-4 "CV1-side area, ASSUMPTION";
  parameter Real As2(unit="m2") = 0.8e-4 "CV2-side area, ASSUMPTION";
  parameter Real k(unit="N/m") = 5000 "spring stiffness, ASSUMPTION";
  parameter Real mu(unit="N.s/m") = 10 "viscous damping, ASSUMPTION";
  parameter Real F0(unit="N") = 20 "spring preload, ASSUMPTION";
  parameter Real p1(unit="Pa") = 2.113e5 "supply-related pressure, from Table 1 approx";
  parameter Real p2(unit="Pa") = 1.5e5 "control chamber pressure, ASSUMPTION";
  parameter Real Kp = 50 "PI proportional gain, ASSUMPTION";
  parameter Real Ki = 20 "PI integral gain, ASSUMPTION";
  parameter Real xref(unit="m") = 0.01 "reference spool position";
  Real x(unit="m", start=0) "spool displacement";
  Real v(unit="m/s", start=0) "spool velocity";
  Real integral_error(start=0);
  Real u "control force or effective pressure difference";
equation
  der(x) = v;
  der(v) = (p1*As1 - p2*As2 - k*x - mu*v - F0 + u)/ms;
  der(integral_error) = xref - x;
  u = Kp*(xref - x) + Ki*integral_error;
end FMUSpoolPI;
