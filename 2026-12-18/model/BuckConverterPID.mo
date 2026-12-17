model BuckConverterPID
  // Averaged continuous model of DC-DC buck converter with formula-based PID
  // Migrated from Samosir et al., IJPEDS 2023, MATLAB/Simulink
  // ASSUMPTION: continuous averaged model instead of switched (f_sw=22kHz); no parasitics

  parameter Real Vin(unit="V") = 12 "Input voltage, Table 1";
  parameter Real Vref(unit="V") = 5 "Reference voltage, Table 1";
  parameter Real L(unit="H") = 50e-6 "Inductance, Table 1";
  parameter Real C(unit="F") = 220e-6 "Capacitance, Table 1";
  parameter Real R(unit="Ohm") = 10 "Load resistance, Table 1";
  parameter Real Kp = 2.5e-4 "Proportional gain, paper text";
  parameter Real Ki = 50 "Integral gain, paper text";
  parameter Real Kd = 5e-7 "Derivative gain, paper text";

  Real iL(start=0, unit="A") "Inductor current";
  Real vC(start=0, unit="V") "Capacitor/output voltage";
  Real d(start=0) "Duty cycle";
  Real error(start=0);
  Real integral(start=0);
  Real der_error;

equation
  // Plant averaged equations (state-space average, section 2)
  L * der(iL) = d * Vin - vC;
  C * der(vC) = iL - vC / R;

  // PID controller (section 3)
  error = Vref - vC;
  der(integral) = error;
  der_error = der(error);
  d = max(0, min(1, Kp * error + Ki * integral + Kd * der_error));

  annotation(experiment(StartTime=0, StopTime=0.05, Tolerance=1e-6));
end BuckConverterPID;
