model WaterHydraulicCylinder
  // Water hydraulic cylinder piston dynamics migrated from AMESim locking-loop model
  // Paper: Deng et al., J. Phys.: Conf. Ser. 1637 (2020) 012146
  // Force-balance Eq. (1), Table 1 parameters; spring term omitted as stated in paper

  parameter Real m(unit="kg") = 5 "Equivalent load mass, Table 1";
  parameter Real b(unit="N.s/m") = 425 "Viscous damping coefficient, Table 1";
  parameter Real F_net(unit="N") = 800 "Net driving force (ASSUMPTION: chosen to produce ~0.4 s motion)";
  parameter Real stroke(unit="m") = 0.08 "Representative stroke for timing reference (ASSUMPTION)";

  Real x(unit="m", start=0) "Piston displacement";
  Real v(unit="m/s", start=0) "Piston velocity";

  equation
    der(x) = v;
    m * der(v) + b * v = F_net;  // Eq. (1) simplified (k=0, Fz absorbed into F_net)
end WaterHydraulicCylinder;
