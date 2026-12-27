model RotaryInvertedPendulum
  // Migrated from MATLAB/Simulink Simscape model of rotary inverted pendulum (RIP/Furuta)
  // Based on: Modeling, Simulation, and Control of a Rotary Inverted Pendulum... (2024)
  // Parameters partially from paper text or ASSUMPTION where silent.
  // Nonlinear dynamics using Euler-Lagrange style equations (simplified, friction neglected for base case)

  parameter Real m_arm(unit="kg") = 0.5 "Arm mass; ASSUMPTION (typical)";
  parameter Real m_pend(unit="kg") = 0.2 "Pendulum mass; ASSUMPTION";
  parameter Real l_arm(unit="m") = 0.3 "Arm length; ASSUMPTION";
  parameter Real l_pend(unit="m") = 0.2 "Pendulum length to CoM; ASSUMPTION";
  parameter Real J_arm(unit="kg.m2") = 0.02 "Arm inertia; ASSUMPTION";
  parameter Real J_pend(unit="kg.m2") = 0.005 "Pendulum inertia; ASSUMPTION";
  parameter Real g(unit="m/s2") = 9.81 "Gravity";
  parameter Real b_arm(unit="N.m.s/rad") = 0.01 "Arm viscous friction; ASSUMPTION";
  parameter Real b_pend(unit="N.m.s/rad") = 0.001 "Pendulum viscous friction; ASSUMPTION";

  Real q1(start=0, unit="rad") "Arm angle";
  Real q2(start=0.1, unit="rad") "Pendulum angle from upright; small initial";
  Real w1(start=0, unit="rad/s") "Arm angular velocity";
  Real w2(start=0, unit="rad/s") "Pendulum angular velocity";
  Real tau(unit="N.m") "Control torque input; ASSUMPTION constant or zero for open-loop check";

  // For open-loop or simple stabilization demo; full RL/PID not included as gains not fully tabulated
  parameter Real Kp = 50 "Proportional gain; ASSUMPTION";
  parameter Real Kd = 10 "Derivative gain; ASSUMPTION";

equation
  der(q1) = w1;
  der(q2) = w2;

  // Simplified nonlinear equations (derived from standard RIP model; see MIGRATION.md)
  // Inertia matrix terms
  J_arm*der(w1) + m_pend*l_arm*l_pend*cos(q2)*der(w2) - m_pend*l_arm*l_pend*sin(q2)*w2^2 + b_arm*w1 = tau;
  m_pend*l_arm*l_pend*cos(q2)*der(w1) + (J_pend + m_pend*l_pend^2)*der(w2) - m_pend*g*l_pend*sin(q2) + b_pend*w2 = 0;

  // Simple PD for upright stabilization (paper uses more advanced; this is approximation)
  tau = -Kp*q2 - Kd*w2;  // Regulate pendulum angle to 0 (upright)

  annotation(experiment(StartTime=0, StopTime=10, Tolerance=1e-6));
end RotaryInvertedPendulum;
