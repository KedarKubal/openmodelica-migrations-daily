model BuckFilteredPID
  // Averaged continuous-time buck converter with filtered PID voltage control
  // Migrated from: Ngo Thanh Dong, 2026, DOI 10.37550/tdmu.EJS/2026.04.765
  // ASSUMPTION: continuous averaged model (paper used switched Simulink model)
  parameter Real L(unit="H") = 330e-6 "Inductance, abstract";
  parameter Real C(unit="F") = 100e-6 "Capacitance, abstract";
  parameter Real R(unit="Ohm") = 10 "Load resistance, abstract";
  parameter Real Vin(unit="V") = 24 "Input voltage, abstract";
  parameter Real Vref(unit="V") = 12 "Reference voltage, abstract";
  parameter Real Kp = 0.007569 "Proportional gain, abstract";
  parameter Real Ki(unit="1/s") = 50 "Integral gain, abstract";
  parameter Real Kd(unit="s") = 2.98e-6 "Derivative gain, abstract";
  parameter Real N(unit="rad/s") = 9534 "Filter coefficient, abstract";
  parameter Real Dmin = 0 "Duty lower limit ASSUMPTION";
  parameter Real Dmax = 1 "Duty upper limit ASSUMPTION";

  Real i(start=0, unit="A") "Inductor current";
  Real v(start=0, unit="V") "Output voltage";
  Real e(unit="V") "Voltage error";
  Real integ(start=0, unit="V.s") "Integral state";
  Real filt(start=0, unit="V") "Filtered derivative state";
  Real u(unit="1") "Unsaturated duty";
  Real D(unit="1") "Duty cycle";

equation
  // Plant (averaged)
  L * der(i) = D * Vin - v;
  C * der(v) = i - v / R;

  // Error
  e = Vref - v;

  // Filtered PID (parallel form)
  der(integ) = e;
  der(filt) = N * (e - filt);
  u = Kp * e + Ki * integ + Kd * N * filt;

  // Saturation
  D = max(Dmin, min(Dmax, u));
end BuckFilteredPID;
