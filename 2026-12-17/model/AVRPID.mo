model AVRPID
  // Migrated from MATLAB/Simulink AVR system with NO-tuned PID
  // Plant parameters from Table 2 of the paper
  // Controller gains from Table 3 NO-PID

  parameter Real Ka(unit="1") = 10 "Amplifier gain, paper Table 2";
  parameter Real Ta(unit="s") = 0.1 "Amplifier time constant, paper Table 2";
  parameter Real Ke(unit="1") = 1 "Exciter gain, paper Table 2";
  parameter Real Te(unit="s") = 0.4 "Exciter time constant, paper Table 2";
  parameter Real Kg(unit="1") = 1 "Generator gain, paper Table 2";
  parameter Real Tg(unit="s") = 1 "Generator time constant, paper Table 2";
  parameter Real Ks(unit="1") = 1 "Sensor gain, paper Table 2";
  parameter Real Ts(unit="s") = 0.01 "Sensor time constant, paper Table 2";

  parameter Real Kp(unit="1") = 0.84449 "Proportional gain, paper Table 3 NO-PID";
  parameter Real Ki(unit="1/s") = 0.61533 "Integral gain, paper Table 3 NO-PID";
  parameter Real Kd(unit="s") = 0.37661 "Derivative gain, paper Table 3 NO-PID";

  parameter Real Vref(unit="1") = 1.0 "Reference voltage (p.u. step)";

  Real err(unit="1");
  Real u(unit="1") "Controller output";
  Real Va(unit="1", start=0) "Amplifier output";
  Real Ve(unit="1", start=0) "Exciter output";
  Real Vg(unit="1", start=0) "Generator terminal voltage";
  Real Vs(unit="1", start=0) "Sensor output";
  Real int_err(unit="1", start=0) "Integral of error";

equation
  err = Vref - Vs;
  der(int_err) = err;
  // Ideal PID as used in the paper (der(err) may raise index; OpenModelica handles via differentiation)
  u = Kp * err + Ki * int_err + Kd * der(err);

  // First-order lags for each AVR component (equations from TF: K/(Ts+1))
  Ta * der(Va) = Ka * u - Va;
  Te * der(Ve) = Ke * Va - Ve;
  Tg * der(Vg) = Kg * Ve - Vg;
  Ts * der(Vs) = Ks * Vg - Vs;
end AVRPID;
