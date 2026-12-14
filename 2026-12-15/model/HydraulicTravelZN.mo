model HydraulicTravelZN
  // Z-N frequency-response PID closed-loop of the published front-motor plant TF
  // Paper: Ye et al., Processes 2022, 10, 944 (https://doi.org/10.3390/pr10050944)
  // Plant: G(s) = 62.19 / (1.29e-4*s^3 + 4.9e-3*s^2 + s)
  // PID gains (front): Kp=0.0925, Ki=0.0800, Kd=0.0800 (paper text after Fig. 9)

  parameter Real Kp = 0.0925 "Z-N proportional gain, front motor (paper text)";
  parameter Real Ki = 0.0800 "Z-N integral gain, front motor (paper text)";
  parameter Real Kd = 0.0800 "Z-N derivative gain, front motor (paper text)";
  parameter Real a3 = 1.29e-4 "s^3 coefficient (paper TF)";
  parameter Real a2 = 4.9e-3 "s^2 coefficient (paper TF)";
  parameter Real b0 = 62.19 "numerator gain (paper TF)";

  Real y "motor speed (normalized)";
  Real e "tracking error";
  Real u "control effort";
  Real x1, x2, x3 "plant states (canonical)";
  Real int_e "integral of error";

equation
  // Reference = unit step (ASSUMPTION; paper tracks an unspecified target speed)
  e = 1 - y;
  der(int_e) = e;
  // Ideal parallel PID; der(e) replaced by -x2 to avoid algebraic loop
  u = Kp * e + Ki * int_e - Kd * x2;

  // Plant realization: a3*y''' + a2*y'' + y' = b0*u
  der(x1) = x2;
  der(x2) = x3;
  a3 * der(x3) + a2 * x3 + x2 = b0 * u;
  y = x1;

initial equation
  x1 = 0;
  x2 = 0;
  x3 = 0;
  int_e = 0;
end HydraulicTravelZN;
