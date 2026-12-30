model ThermalControlVolume
  // Simplified lumped thermal control volume based on Eq. (2) from the paper.
  // Many parameters are ASSUMPTION as full numerical values not extracted from all figures.
  parameter Real rho = 850 "oil density kg/m3 (ASSUMPTION, typical hydraulic oil)";
  parameter Real c_ph = 2000 "specific heat J/kg.K (ASSUMPTION)";
  parameter Real V = 0.01 "volume m3 (ASSUMPTION)";
  parameter Real Q_s = 100 "heat transfer rate W (ASSUMPTION)";
  parameter Real DeltaP_cv = 50 "power loss W (ASSUMPTION)";
  parameter Real q_in = 0.001 "inlet flow m3/s (ASSUMPTION)";
  parameter Real q_out = 0.001 "outlet flow m3/s (ASSUMPTION)";
  parameter Real T_in = 300 "inlet temperature K (ASSUMPTION)";
  Real T_out(start=300) "outlet temperature K";
equation
  rho * c_ph * (V * der(T_out) + T_out * (q_in - q_out)) = rho * c_ph * (q_in * T_in - q_out * T_out) + Q_s + DeltaP_cv;
end ThermalControlVolume;
