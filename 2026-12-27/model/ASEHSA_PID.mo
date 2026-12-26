model ASEHSA_PID
  "Simplified electro-hydraulic servo actuator for active suspension with PID control.
   Migrated from AMESim + MATLAB/Simulink co-simulation.
   Many parameters are ASSUMPTION as not fully specified in the paper."

  // Paper parameters
  parameter Real ms(unit="kg") = 500 "sprung mass, paper text";
  parameter Real FL(unit="N") = 2000 "external load force, paper text";
  parameter Real D_piston(unit="m") = 0.040 "piston diameter, Table 1";
  parameter Real D_rod(unit="m") = 0.022 "rod diameter, Table 1";
  parameter Real omega_v(unit="rad/s") = 2*3.1415926535*100 "valve natural freq, Table 1 Frequency 100 Hz";
  parameter Real xi(unit="1") = 0.8 "valve damping ratio, Table 1";
  parameter Real kv(unit="m/A") = 0.001 "valve gain ASSUMPTION, typical";
  parameter Real Kp = 31.032 "PID proportional gain, Table 2";
  parameter Real Ki = 68.112 "PID integral gain, Table 2";
  parameter Real Kd = 0.021 "PID derivative gain, Table 2";

  // ASSUMPTION parameters (typical hydraulic values, not in paper)
  parameter Real beta_e(unit="Pa") = 1.5e9 "effective bulk modulus ASSUMPTION";
  parameter Real Cd(unit="1") = 0.6 "discharge coefficient ASSUMPTION";
  parameter Real w(unit="m") = 0.02 "valve area gradient ASSUMPTION";
  parameter Real rho(unit="kg/m3") = 870 "oil density ASSUMPTION";
  parameter Real V01(unit="m3") = 5e-5 "initial volume chamber 1 ASSUMPTION";
  parameter Real V02(unit="m3") = 3e-5 "initial volume chamber 2 ASSUMPTION";
  parameter Real Bp(unit="N.s/m") = 1000 "viscous damping ASSUMPTION";
  parameter Real Ff(unit="N") = 100 "friction force ASSUMPTION";
  parameter Real Ps(unit="Pa") = 20e6 "supply pressure ASSUMPTION from relief ~20 MPa";
  parameter Real Pr(unit="Pa") = 0 "return pressure ASSUMPTION";
  parameter Real Ci(unit="m3/(s.Pa)") = 1e-12 "internal leakage coeff ASSUMPTION";
  parameter Real Ce(unit="m3/(s.Pa)") = 1e-12 "external leakage coeff ASSUMPTION";

  // Derived
  parameter Real A1(unit="m2") = 3.1415926535*(D_piston/2)^2;
  parameter Real A2(unit="m2") = 3.1415926535*((D_piston/2)^2 - (D_rod/2)^2);
  parameter Real g(unit="m/s2") = 9.81;

  // States
  Real x1(start=0.1, unit="m") "piston position";
  Real x2(start=0.0, unit="m/s") "piston velocity";
  Real x3(start=Ps/2, unit="Pa") "pressure chamber 1";
  Real x4(start=Ps/2, unit="Pa") "pressure chamber 2";
  Real x5(start=0.0, unit="m") "valve spool position";
  Real x6(start=0.0, unit="m/s") "valve spool velocity";
  Real e_int(start=0.0) "integral of error";

  // Inputs/outputs
  input Real y_ref(unit="m") = 0.2 "reference position for step (3-5s interval equivalent)";
  output Real Y(unit="m") = x1 "position output";
  Real u "control signal";
  Real e "tracking error";
  Real q1 "flow to chamber 1";
  Real q2 "flow to chamber 2";
  Real sign_xv "sign of valve spool";
  Real V1 "volume chamber 1";
  Real V2 "volume chamber 2";
  Real beta1 "beta/V1";
  Real beta2 "beta/V2";

  equation
    // Error and PID
    e = y_ref - x1;
    der(e_int) = e;
    u = Kp*e + Ki*e_int + Kd*der(e);

    // Valve dynamics (eq 1)
    der(x5) = x6;
    der(x6) = kv*omega_v^2 * u - 2*xi*omega_v*x6 - omega_v^2*x5;

    // Flow rates simplified
    sign_xv = if x5 >= 0 then 1 else -1;
    q1 = Cd*w*x5 * sqrt(2/rho * max(0.1, (1+sign_xv)/2*Ps - (1-sign_xv)/2*Pr - sign_xv*x3));
    q2 = Cd*w*x5 * sqrt(2/rho * max(0.1, (1-sign_xv)/2*Ps + (1+sign_xv)/2*Pr + sign_xv*x4));

    // Volume dynamics
    V1 = V01 + A1*x1;
    V2 = V02 - A2*x1;
    beta1 = beta_e / max(V1, 1e-6);
    beta2 = beta_e / max(V2, 1e-6);

    der(x1) = x2;
    der(x2) = (A1*x3 - A2*x4 - Bp*x2 - ms*g - Ff - FL)/ms;
    der(x3) = beta1 * (q1 - A1*x2 - (Ci+Ce)*x3 + Ci*x4);
    der(x4) = beta2 * (-q2 + A2*x2 + Ci*x3 - (Ci+Ce)*x4);

  annotation(experiment(StartTime=0, StopTime=5, Tolerance=1e-6, Interval=0.001));
end ASEHSA_PID;
