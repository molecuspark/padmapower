"""
PADMA-POWER preliminary hydrokinetic calculator.

Educational screening model only. This is not CFD and is not a validated
performance prediction. The velocity values below are modelled values,
not field measurements from the Padma River.
"""

import numpy as np

rho = 1000.0  # kg/m^3, assumed freshwater density
velocities = np.array([0.4974, 0.5185, 1.1850])  # modelled values, m/s
power_density = 0.5 * rho * velocities**3

for velocity, power in zip(velocities, power_density):
    print(
        f"v={velocity:.4f} m/s -> "
        f"available kinetic power density={power:.2f} W/m^2"
    )

print(
    "Turbine output cannot be calculated without swept area, "
    "power coefficient (Cp), and conversion efficiency."
)
