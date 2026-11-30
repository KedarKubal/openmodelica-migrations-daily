model DCMotorClosedLoop
  // BLM57050 DC motor closed-loop (unity feedback) from Nugraha et al. 2025
  // Parameters from paper Table 1 (J confirmed by TF coefficients)
  parameter Real R(unit="Ohm") = 0.88 "Resistance (Table 1)";
  parameter Real L(unit="H") = 0.0022 "Inductance (Table 1)";
  parameter Real Kt(unit="N.m/A") = 0.053 "Torque constant (Table 1)";
  parameter Real Kb(unit="V.s/rad") = 0.076 "Back-EMF constant (Table 1)";
  parameter Real J(unit="kg.m2") = 0.0075 "Inertia (Table 1 value; unit label erroneous, TF confirms)";
  parameter Real B(unit="N.m.s/rad") = 0.00319 "Damping (Table 1)";
  parameter Real ref(unit="1") = 1.0 "Unit step reference (matches reported SS)";

  // States
  Real i(start=0, unit="A") "Armature current";
  Real omega(start=0, unit="rad/s") "Angular velocity";
  Real u(unit="V") "Control voltage";
  Real error(unit="1") "Tracking error";

 equation
  // Unity-feedback closed loop (paper Fig. 3 / methodology)
  error = ref - omega;
  u = error;  // proportional gain = 1

  // Electrical (paper eq. 1)
  L * der(i) = u - R * i - Kb * omega;

  // Mechanical (paper eq. 3, Tl=0)
  J * der(omega) = Kt * i - B * omega;

 end DCMotorClosedLoop;
