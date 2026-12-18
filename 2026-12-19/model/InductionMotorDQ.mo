model InductionMotorDQ
  // Simplified dq induction motor based on Le Roux & Ngwenyama 2022 Table 1 params
  // OpenModelica migration from MATLAB/Simulink
  parameter Real rs = 0.288 "Stator resistance (Ohm) - Table 1";
  parameter Real rr = 0.158 "Rotor resistance (Ohm) - Table 1";
  parameter Real Ls = 0.0425 "Stator inductance (H) - Table 1";
  parameter Real Lr = 0.0418 "Rotor inductance (H) - Table 1";
  parameter Real Lm = 0.0412 "Mutual inductance (H) - Table 1";
  parameter Real J = 0.4 "Inertia (kg.m2) - Table 1";
  parameter Real poles = 4 "Poles - Table 1";
  parameter Real Vph = 220 / sqrt(3) "Phase voltage (V) ASSUMPTION from Vm";
  parameter Real Tload = 40 "Load torque (N.m) rated - calculated from P and Ns";
  parameter Real f = 60 "Frequency (Hz) - Table 1";

  Real ids, iqs, idr, iqr;
  Real wr "Rotor electrical speed";
  Real wm "Mechanical speed (rad/s)";
  Real Te "Electromagnetic torque";

  Real ws = 2 * Modelica.Constants.pi * f;
  Real Lls = Ls - Lm;
  Real Llr = Lr - Lm;

initial equation
  ids = 0; iqs = 0; idr = 0; iqr = 0; wm = 0;

equation
  // Voltage equations (stationary frame approx, simplified)
  Vph = rs * ids + Ls * der(ids) - wr * Lm * iqr; // simplified ASSUMPTION for migration
  0 = rr * idr + Lr * der(idr) - wr * Lm * iqs;
  // similar for q (omitted full for brevity, balanced)
  0 = rs * iqs + Ls * der(iqs) + wr * Lm * idr;
  0 = rr * iqr + Lr * der(iqr) + wr * Lm * ids;

  Te = (3/2) * poles/2 * Lm * (iqs * idr - ids * iqr);
  J * der(wm) = Te - Tload;
  wr = poles/2 * wm;

end InductionMotorDQ;
