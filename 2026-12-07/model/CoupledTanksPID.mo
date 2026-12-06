model CoupledTanksPID
  // Migrated from Fellani & Gabaj 2015, IJECE, DOI 10.11591/ijece.v5i3.pp436-442
  // Plant TF: h2(s)/qin(s) = 0.01 / (6.25 s^2 + 7.5 s + 1) from Table 1 parameters
  // PID gains from text: Kp=12, Ki=4, Kd=7; setpoint=1

  parameter Real Kp = 12 "Proportional gain, paper text";
  parameter Real Ki = 4 "Integral gain, paper text";
  parameter Real Kd = 7 "Derivative gain, paper text";
  parameter Real setpoint = 1 "Reference level, paper simulation section";
  parameter Real a2 = 6.25 "TF den coeff s^2, derived from Table 1";
  parameter Real a1 = 7.5 "TF den coeff s, derived from Table 1";
  parameter Real a0 = 1 "TF den constant, derived from Table 1";
  parameter Real b0 = 0.01 "TF num, derived from Table 1";

  Real h(start=0, unit="1") "Level output (normalized)";
  Real dh(start=0, unit="1/s") "Derivative of level";
  Real int_e(start=0, unit="s") "Integral of error";
  Real e "Error";
  Real u "Control input (flow-related)";

equation
  der(h) = dh;
  a2 * der(dh) + a1 * dh + a0 * h = b0 * u;
  e = setpoint - h;
  der(int_e) = e;
  u = Kp * e + Ki * int_e + Kd * (-dh);
end CoupledTanksPID;
