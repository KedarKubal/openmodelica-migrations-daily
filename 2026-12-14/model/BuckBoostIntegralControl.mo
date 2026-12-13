model BuckBoostIntegralControl
  "Migration of inverting DC-DC buck-boost converter with state-feedback + integral control from Al-Baidhani et al. 2023 (MATLAB/Simulink + Simscape)"

  // Parameters from paper Table 2 (idealized; R nominal ASSUMPTION for ~4 A load)
  parameter Real L(unit="H") = 30e-6 "Inductance, Table 2";
  parameter Real C(unit="F") = 2.2e-3 "Capacitance, Table 2";
  parameter Real R(unit="Ohm") = 3 "Load resistance, ASSUMPTION (nominal ~4 A at |VO|=12 V)";
  parameter Real VI_nom(unit="V") = 28 "Nominal input voltage, Table 2";
  parameter Real VO_ref(unit="V") = -12 "Reference output voltage (inverting), Table 2 / abstract";
  parameter Real Dss = abs(VO_ref) / (VI_nom + abs(VO_ref)) "Steady-state duty, derived";
  // Controller gains from paper (acker result): K = [0.011, -0.170, 600]
  parameter Real K1 = 0.011 "Current gain, paper Section 3";
  parameter Real K2 = -0.170 "Voltage gain, paper Section 3";
  parameter Real K3 = 600 "Integral gain, paper Section 3";
  parameter Real beta = 2/12 "Sensor gain, ASSUMPTION from Vr=2 V example in design steps";

  // States
  Real iL(start=abs(VO_ref)/R * (1-Dss)/Dss, unit="A") "Inductor current";
  Real vC(start=VO_ref, unit="V") "Capacitor voltage";
  Real xi(start=0) "Integral of voltage error";
  Real d(start=Dss) "Duty cycle";
  Real vO(unit="V") "Output voltage";
  Real VI(unit="V") "Input voltage (stepped)";

  // Equations: ideal averaged model of inverting buck-boost (parasitics neglected, ASSUMPTION)
  // diL/dt = [(1-d)*vC + d*VI]/L
  // dvC/dt = -[(1-d)*iL + vO/R]/C
  // vO = vC
  // d = Dss - K1*(iL - iL_ss) - K2*(vC - VO_ref) - K3*xi   (small-signal approx, linearised around SS)
  // der(xi) = beta*(VO_ref - vO)   or error on scaled

equation
  VI = if time < 0.01 then VI_nom else 23 "Step at t=0.01 s from 28 V to 23 V, Table 3 case";
  vO = vC;
  der(iL) = ((1 - d)*vC + d*VI) / L;
  der(vC) = -((1 - d)*iL + vO / R) / C;
  der(xi) = beta * (VO_ref - vO);
  d = Dss - K1*(iL - iL.start) - K2*(vC - VO_ref) - K3*xi;
  // Note: duty saturation not modelled (ASSUMPTION); gains applied to deviations

  annotation(experiment(StartTime=0, StopTime=0.05, Tolerance=1e-6));
end BuckBoostIntegralControl;
