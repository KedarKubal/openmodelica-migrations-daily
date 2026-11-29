model HydraulicLoadingSystem "Simplified model of hydraulic proportional loading system for seat belt anchorage, migrated from AMESim paper"
  // No within clause
  parameter Real A(unit="m2") = 0.001 "Piston area ASSUMPTION based on typical for load ~13500N at ~13.5 MPa";
  parameter Real m(unit="kg") = 10.0 "Equivalent mass ASSUMPTION";
  parameter Real b(unit="N.s/m") = 100.0 "Viscous damping ASSUMPTION";
  parameter Real K_valve(unit="1") = 1.0 "Valve gain ASSUMPTION";
  parameter Real tau_valve(unit="s") = 0.01 "Valve time constant ASSUMPTION";
  parameter Real Kp = 0.92 "PID proportional gain, paper section 5";
  parameter Real Ki = 0.03 "PID integral gain, paper section 5";
  parameter Real Kd = 0.01 "PID derivative gain, paper section 5";
  parameter Real F_target(unit="N") = 13500.0 "Target load, paper text 13500x2 N for dual";
  parameter Real P_ss(unit="Pa") = 1.35e7 "Steady pressure corresponding, ASSUMPTION";
  Real x(unit="m", start=0.0) "Piston position";
  Real v(unit="m/s", start=0.0) "Piston velocity";
  Real P(unit="Pa", start=0.0) "Cylinder pressure";
  Real F(unit="N") "Output tension/force";
  Real e(unit="N") "Error";
  Real integ_e(unit="N.s", start=0.0) "Integral of error";
  Real u(unit="1") "Control signal";
  equation
    // Plant: simplified dynamics approximating hydraulic
    // Pressure dynamics approx first order
    tau_valve * der(P) = K_valve * u * P_ss - P;
    // Force
    F = P * A;
    // Mechanical
    m * der(v) = F - b * v;
    der(x) = v;
    // PID control on force error
    e = F_target - F;
    der(integ_e) = e;
    u = Kp * e + Ki * integ_e + Kd * der(e);
    // Limit u conceptually, but open
end HydraulicLoadingSystem;
