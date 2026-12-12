model MiniatureEHA
  // Simplified migration of miniature EHA from An et al. 2024 (MDPI Machines)
  // Motor + approximate pump-cylinder dynamics
  // Proprietary: AMESim + MATLAB/Simulink

  parameter Real R = 0.1139 "Armature resistance, Ohm, Table 2";
  parameter Real Lq = 8.24e-6 "Quadrature inductance, H, Table 2";
  parameter Real psi_f = 0.00407 "Flux linkage, Wb, Table 2";
  parameter Real J = 5.64e-7 "Rotor inertia, kg.m2, Table 2 (5.64 g.cm2)";
  parameter Integer p = 7 "Pole pairs, Table 2";
  parameter Real D_pump = 0.0035e-6 "Pump displacement, m3/rev, Table 3";
  parameter Real A_piston = 12.567e-6 "Piston area, m2, Table 3";
  parameter Real m_load = 0.5 "Load mass, kg, Table 3";
  parameter Real eta_vol = 0.9 "Volumetric efficiency, Table 3";
  // ASSUMPTION: PI gains from Table 4 approximated, no full FOC
  parameter Real Kp_speed = 4.5 "Speed PI Kp, Table 4";
  parameter Real Ki_speed = 7 "Speed PI Ki, Table 4";
  // ASSUMPTION: bulk modulus, density used for rough dynamics
  parameter Real beta = 700e6 "Bulk modulus, Pa, Table 3";

  Real omega(start=0) "Motor speed, rad/s";
  Real i_q(start=0) "q-axis current, A";
  Real x(start=0) "Piston position, m";
  Real v(start=0) "Piston velocity, m/s";
  Real P(start=0) "Pressure, Pa";
  Real omega_ref = 6000 * 2 * 3.1416 / 60 "Step to 6000 r/min, rad/s";
  Real error;
  Real integ_error(start=0);
  Real u_v;

 equation
  // Simplified motor electrical (neglect Ld, Ld terms for speed control approx)
  Lq * der(i_q) = u_v - R * i_q - p * psi_f * omega;
  // Mechanical
  J * der(omega) = p * psi_f * i_q - (D_pump / (2 * 3.1416)) * P * eta_vol; // torque from pressure
  // Pump flow approx
  // Cylinder
  der(x) = v;
  m_load * der(v) = P * A_piston - 0.25 * v; // ASSUMPTION damping 0.25
  // Pressure dynamics simplified (one chamber)
  der(P) = (beta / (A_piston * 0.01)) * (eta_vol * D_pump * omega / (2 * 3.1416) - A_piston * v); // ASSUMPTION volume 0.01 m * A

  // PI speed control
  error = omega_ref - omega;
  der(integ_error) = error;
  u_v = Kp_speed * error + Ki_speed * integ_error;
  // Limit voltage ASSUMPTION
  // (no saturation in this simple model)
end MiniatureEHA;
