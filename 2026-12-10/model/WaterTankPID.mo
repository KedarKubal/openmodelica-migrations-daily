model WaterTankPID
  "Nonlinear PCT40 water tank + PID1 from Vojtesek & Spacek 2019 (MATLAB/Simulink)."
  // No within clause. Parameters use unit attributes; no unverified Modelica.Units.SI types.
  parameter Real F(unit="m2") = 0.0136 "Cross-section, paper eq. (4)";
  parameter Real k(unit="m2.5/s") = 1.93e-3 / 60 "Valve const from paper eq. (8), converted min->s";
  parameter Real hv(unit="m") = 0.076 "Valve offset height, paper (OCR-corrected 7.6 cm)";
  parameter Real Kp = 0.00097 "PID1 P, paper text";
  parameter Real Ki = 5.79e-6 "PID1 I, paper text";
  parameter Real Kd = 0.0026 "PID1 D, paper text";
  parameter Real N = 0.017 "PID1 filter coeff, paper text";
  parameter Real setpoint(unit="m") = 0.2 "ASSUMPTION: closed-loop reference (figures not transcribed)";
  Real h(start=0.14, unit="m") "Water height";
  Real qin(unit="m3/s") "Inflow";
  Real error;
  Real integral_error(start=0);
  Real filtered_deriv(start=0);
  Real u_m3_per_min;
equation
  error = setpoint - h;
  der(integral_error) = error;
  // Filtered derivative approximation of Simulink PID filter
  der(filtered_deriv) = N * (der(error) - filtered_deriv);
  u_m3_per_min = Kp * error + Ki * integral_error + Kd * filtered_deriv;
  qin = u_m3_per_min / 60; // paper gains act on m3/min
  // Nonlinear balance; max guards physical domain
  der(h) = (qin - k * sqrt(max(h - hv, 0))) / F;
end WaterTankPID;
