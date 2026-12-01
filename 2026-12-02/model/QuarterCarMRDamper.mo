model QuarterCarMRDamper
  "Quarter-car suspension with passive and Bingham MR damper models (Eshkabilov 2016)"
  parameter Real ms(unit="kg") = 2500 "Sprung mass, Table 1";
  parameter Real mu(unit="kg") = 320 "Unsprung mass, Table 1";
  parameter Real ks(unit="N/m") = 80000 "Suspension stiffness, Table 1";
  parameter Real kt(unit="N/m") = 500000 "Tire stiffness, Table 1";
  parameter Real cs(unit="N.s/m") = 320 "Suspension damping, Table 1";
  parameter Real cu(unit="N.s/m") = 15020 "Tire damping, Table 1";
  parameter Real Fc(unit="N") = 100 "Bingham frictional force, Table 2";
  parameter Real c_b(unit="N.s/m") = 320 "Bingham damping, Table 2";
  parameter Real F0(unit="N") = 10 "Bingham offset force, Table 2";
  parameter Real r_step(unit="m") = 0.075 "Road step amplitude, text";
  parameter Boolean useBingham = false "false=passive, true=Bingham MR";
  Real zs(start=0, fixed=true, unit="m") "Sprung displacement";
  Real zu(start=0, fixed=true, unit="m") "Unsprung displacement";
  Real zs_dot(start=0, fixed=true, unit="m/s") "Sprung velocity";
  Real zu_dot(start=0, fixed=true, unit="m/s") "Unsprung velocity";
  Real r(unit="m") "Road input";
  Real U(unit="N") "Control force";
equation
  r = if time < 0.1 then 0 else r_step; // step at 0.1 s ASSUMPTION
  der(zs) = zs_dot;
  der(zu) = zu_dot;
  if useBingham then
    U = Fc * sign(zs_dot - zu_dot) + c_b * (zs_dot - zu_dot) + F0;
  else
    U = 0;
  end if;
  ms * der(zs_dot) = -cs * (zs_dot - zu_dot) - ks * (zs - zu) - U;
  mu * der(zu_dot) = cs * (zs_dot - zu_dot) + ks * (zs - zu) - cu * (zu_dot - der(r)) - kt * (zu - r) + U;
end QuarterCarMRDamper;
