"""
PADMA-POWER preliminary hydrokinetic calculator
Educational screening model only. Not CFD, not validated performance prediction.
"""
import numpy as np
rho = 1000.0  # kg/m^3, assumed freshwater density
velocities = np.array([0.4974, 0.5185, 1.1850])  # previously modelled values, m/s
power_density = 0.5 * rho * velocities**3
for v, p in zip(velocities, power_density):
    print(f"v={v:.4f} m/s -> available kinetic power density={p:.2f} W/m^2")
print("Turbine output cannot be calculated without swept area, Cp and conversion efficiency.")
