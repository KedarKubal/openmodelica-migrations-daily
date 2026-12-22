model MassSpringDamper
  // Migration of MSD plant from MDPI Sensors 2021 paper (DOI 10.3390/s21134529)
  // Eq. (17)/(18): m*der(der(x)) + b*der(x) + k*x = F
  // Parameters from Table 2; zero ICs; step force at t=0

  parameter Real m(unit="kg") = 1.2 "Mass, Table 2";
  parameter Real k(unit="N/m") = 20000 "Stiffness (20 N/mm), Table 2";
  parameter Real b(unit="N.s/m") = 2100 "Damping (2.1 Ns/mm), Table 2";
  parameter Real F_step(unit="N") = 10 "Step force amplitude, Table 2";

  Real x(unit="m", start=0) "Displacement";
  Real v(unit="m/s", start=0) "Velocity";
  Real F(unit="N") "Applied force";

equation
  F = if time >= 0 then F_step else 0;
  der(x) = v;
  m * der(v) + b * v + k * x = F;
end MassSpringDamper;
