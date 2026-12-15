model PMDCMotor
  // Permanent-magnet DC motor start-up from Sami et al. 2021, Table 1 (PM column)
  // Equations from paper eqs. (6), (7), (4)
  parameter Real ra(unit="Ohm") = 7 "Armature resistance, Table 1";
  parameter Real LAA(unit="H") = 0.12 "Armature inductance, Table 1";
  parameter Real Kv(unit="V.s/rad") = 0.0141 "Back-EMF / torque constant, Table 1";
  parameter Real J(unit="kg.m2") = 1.61e-6 "Rotor inertia, Table 1";
  parameter Real Bm(unit="N.m.s/rad") = 6.04e-6 "Viscous damping, Table 1";
  parameter Real Va(unit="V") = 6 "Armature voltage, Table 1";
  parameter Real Tl(unit="N.m") = 0.003 "Load torque, Table 1";

  Real ia(unit="A", start=0, fixed=true) "Armature current";
  Real omega(unit="rad/s", start=0, fixed=true) "Rotor speed";
  Real Te(unit="N.m") "Electromagnetic torque";

equation
  Va = ra * ia + LAA * der(ia) + Kv * omega;
  Te = Kv * ia;
  J * der(omega) = Te - Bm * omega - Tl;
end PMDCMotor;
