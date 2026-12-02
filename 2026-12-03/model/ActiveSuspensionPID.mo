model ActiveSuspensionPID
  "Quarter-car active suspension with optimal PID controller
   Migrated from Provatas & Ipsakis, Processes 2023, 11(9), 2715
   Original tool: MATLAB/Simulink"

  // Plant parameters (Table 1, paper)
  parameter Real Ms(unit="kg") = 243 "Sprung mass, Table 1";
  parameter Real Mus(unit="kg") = 40 "Unsprung mass, Table 1";
  parameter Real Ks(unit="N/m") = 14671 "Suspension stiffness, Table 1";
  parameter Real Cs(unit="N.s/m") = 370 "Suspension damping, Table 1";
  parameter Real Kus(unit="N/m") = 124660 "Tire stiffness, Table 1 (units corrected from N.s/m typo in snippet)";

  // PID parameters (Table 3, PID (OPT))
  // Form: Gc(s) = Kc*(1 + 1/(tauI*s) + tauD*s)
  parameter Real Kc(unit="N/m") = 19461 "Proportional gain, Table 3";
  parameter Real tauI(unit="s") = 40 "Integral time, Table 3";
  parameter Real tauD(unit="s") = 7.39 "Derivative time, Table 3";

  // Setpoint for Scenario 1
  parameter Real y_sp(unit="m") = 0.05 "Setpoint for relative displacement, Scenario 1";

  // States
  Real Zs(start=0, unit="m") "Sprung mass position";
  Real Zus(start=0, unit="m") "Unsprung mass position";
  Real vs(start=0, unit="m/s") "Sprung mass velocity";
  Real vus(start=0, unit="m/s") "Unsprung mass velocity";
  Real int_error(start=0, unit="m.s") "Integral of error";
  Real Fa(unit="N") "Actuator force";

  // Outputs of interest
  Real y(unit="m") "Relative displacement Zs - Zus";
  Real error(unit="m") "Tracking error";

equation
    // Kinematics
    der(Zs) = vs;
    der(Zus) = vus;
    y = Zs - Zus;
    error = y_sp - y;

    // Forces (Zr = 0, no road disturbance for Scenario 1)
    // Ms * der(vs) = -Ks*(Zs - Zus) - Cs*(vs - vus) + Fa
    // Mus * der(vus) = Ks*(Zs - Zus) + Cs*(vs - vus) - Kus*Zus - Fa
    Ms * der(vs) = -Ks * y - Cs * (vs - vus) + Fa;
    Mus * der(vus) = Ks * y + Cs * (vs - vus) - Kus * Zus - Fa;

    // PID controller
    // Kp = Kc, Ki = Kc/tauI, Kd = Kc*tauD
    der(int_error) = error;
    Fa = Kc * error + (Kc / tauI) * int_error + Kc * tauD * der(error);

  annotation(
    experiment(StartTime=0, StopTime=20, Tolerance=1e-6, Interval=0.01)
  );
end ActiveSuspensionPID;
