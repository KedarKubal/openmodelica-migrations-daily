model PropellerPendulumPID
  // Migration of propeller-pendulum system from MATLAB/Simulink
  // Paper: Design of an Optimal Controller for a Propeller-Pendulum System using the PSO Technique
  // Authors: Waleed Al-Ashtari, 2024, Journal of Engineering
  // DOI: 10.31026/j.eng.2024.10.10
  // Full text not fully accessible; parameters and results from abstract and available data. Assumptions flagged.

  parameter Real J(unit="kg.m2") = 0.0106 "Moment of inertia, paper Table";
  parameter Real C(unit="N.m.s/rad") = 0.0076 "Damping, paper";
  parameter Real m_r(unit="kg") = 0.1 "Rod mass";
  parameter Real m_p(unit="kg") = 0.19 "Propeller mass";
  parameter Real l_c(unit="m") = 0.15 "Center of mass";
  parameter Real l_p(unit="m") = 0.3 "Length";
  parameter Real k_m(unit="N.m/V") = 0.0296 "Motor constant";
  parameter Real g(unit="m/s2") = 9.81 "Gravity ASSUMPTION";

  // PID gains from paper for first system (Simulink tuned)
  parameter Real Kp = 57.75 "Proportional gain";
  parameter Real Ki = 12.62 "Integral gain";
  parameter Real Kd = 14.15 "Derivative gain";

  Real theta(start=0, unit="rad") "Angle";
  Real omega(start=0, unit="rad/s") "Angular velocity";
  Real error(unit="rad") "Tracking error";
  Real integral_error(start=0, unit="rad.s") "Integral of error";
  Real u(unit="V") "Control voltage";
  Real setpoint(unit="rad") = 0.1 "Step setpoint ASSUMPTION for unit step disturbance context";

equation
  // Nonlinear pendulum dynamics ASSUMPTION based on typical model
  // J*der(omega) + C*omega + (m_r*l_c + m_p*l_p)*g*sin(theta) = k_m * u
  der(theta) = omega;
  J*der(omega) + C*omega + (m_r*l_c + m_p*l_p)*g*sin(theta) = k_m * u;

  error = setpoint - theta;
  der(integral_error) = error;
  u = Kp*error + Ki*integral_error + Kd*(-omega);  // derivative on output to avoid kick

  annotation(experiment(StartTime=0, StopTime=20, Tolerance=1e-6));
end PropellerPendulumPID;
