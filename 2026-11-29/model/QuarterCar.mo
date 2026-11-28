model QuarterCar "Quarter-car passive/active suspension migrated from Karahan 2025 (arXiv:2508.02906)"
  // Plant parameters from Table 1
  parameter Real ms(unit="kg") = 234 "sprung mass, paper Table 1";
  parameter Real mus(unit="kg") = 43 "unsprung mass, paper Table 1";
  parameter Real ks(unit="N/m") = 26000 "suspension stiffness, paper Table 1";
  parameter Real kus(unit="N/m") = 100000 "tyre stiffness, paper Table 1";
  parameter Real bs(unit="N.s/m") = 1544 "suspension damping, paper Table 1";
  parameter Real bus(unit="N.s/m") = 0 "tyre damping, paper Table 1";
  // Controller (suspension-travel PID; other gains ASSUMPTION due to incomplete OCR)
  parameter Real Kp = 160 "PID Kp suspension travel, paper Table 2";
  parameter Real Ki = 1270 "PID Ki ASSUMPTION (1.27e3)";
  parameter Real Kd = 0 "PID Kd paper Table 2";
  parameter Boolean active = false "true = PID active, false = passive";
  parameter Real road_amp = 0.08 "road step amplitude, paper Fig. 9 / text";
  parameter Real road_time = 1.0 "road step time, paper text";
  // States
  Real zs(start=0, fixed=true) "sprung displacement";
  Real zus(start=0, fixed=true) "unsprung displacement";
  Real vs(start=0, fixed=true) "sprung velocity";
  Real vus(start=0, fixed=true) "unsprung velocity";
  Real zr "road displacement";
  Real travel "suspension travel zs-zus";
  Real Fa "actuator force";
  Real e "PID error";
  Real ie(start=0, fixed=true) "integral error";
  // Equations (from paper eqs 1-2, Fa sign consistent)
  equation
    der(zs) = vs;
    der(zus) = vus;
    ms * der(vs) = bs*(vus - vs) - ks*(zs - zus) + Fa;
    mus * der(vus) = bs*(vs - vus) - ks*(zus - zs) - kus*(zus - zr) - bus*(vus - 0) - Fa;
    zr = if time < road_time then 0 else road_amp;
    travel = zs - zus;
    e = -travel; // regulate travel to 0
    der(ie) = e;
    Fa = if active then Kp*e + Ki*ie + Kd*der(e) else 0;
  end QuarterCar;
