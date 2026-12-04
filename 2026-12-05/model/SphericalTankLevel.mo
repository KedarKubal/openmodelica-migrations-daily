model SphericalTankLevel
  // Migration of nonlinear spherical tank level control from MATLAB/Simulink
  // Paper: Design and Performance Analysis of Level Control Strategies in a Nonlinear Spherical Tank
  // Authors: (from MDPI Processes 2023), DOI: 10.3390/pr11030720
  // Plant equation from paper eq. (7); controller gains ASSUMPTION to target reported dynamics

  parameter Real R = 0.25 "Tank radius [m] (paper Table 1: 25 cm)";
  parameter Real beta = 0.001969 "Valve coefficient [m^{2.5}/s] (paper Table 1: 19.69 cm^2/s)";
  parameter Real h_set = 0.05 "Setpoint level [m] (5 cm target from abstract/results)";
  parameter Real Kp = 0.5 "Proportional gain [ASSUMPTION, tuned for ~5s settling]";
  parameter Real Ki = 0.1 "Integral gain [ASSUMPTION]";
  parameter Real Fin_max = 0.0004 "Max input flow [m3/s] (paper: 400 cm3/s)";

  Real h(start=0.01, fixed=true) "Liquid level [m]";
  Real Fin "Input flow [m3/s]";
  Real error "Level error [m]";
  Real integral_error(start=0, fixed=true) "Integral of error";

equation
  // Nonlinear plant dynamics from paper eq. (7), SI units
  // A(h) = pi * (2*R*h - h^2)
  // Fout = beta * sqrt(h)
  der(h) = (Fin - beta * sqrt(h)) / (Modelica.Constants.pi * (2*R*h - h^2));

  // Simple PI controller (paper uses advanced controllers; gains ASSUMPTION)
  error = h_set - h;
  der(integral_error) = error;
  Fin = max(0, min(Fin_max, Kp*error + Ki*integral_error));

  annotation(experiment(StartTime=0, StopTime=20, Tolerance=1e-6));
end SphericalTankLevel;
