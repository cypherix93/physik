# /// script
# dependencies = [
#   "numpy",
#   "matplotlib",
#   "scipy",
# ]
# ///

import numpy as np
import matplotlib.pyplot as plt

# Parameters
t_max = 100
dt = 0.1
time = np.arange(0, t_max, dt)

# Level 0 (Parent)
M0_init = 100.0
M0_growth = 0.8  # Base mass growth rate

# Inheritance Constants
k1 = 0.15  # Parent -> Child
k2 = 0.15  # Child -> Grandchild

# Simulation
# Level 0 Growth
M0 = M0_init + M0_growth * time

# Level 1 Inheritance
# M1(t) = Integral(k1 * M0(t)) dt
M1 = np.cumsum(k1 * M0[:, np.newaxis], axis=0).flatten() * dt
M1 = M1 - M1[0]

# Level 2 Inheritance
# M2(t) = Integral(k2 * M1(t)) dt
M2 = np.cumsum(k2 * M1, axis=0).flatten() * dt
M2 = M2 - M2[0]

# Level 2 Expansion
# a2(t) = 1 + Integral(k3 * M2(t)) dt
# Here we assume a final expansion mapping k3 = 0.1
k3 = 0.1
a2 = np.cumsum(k3 * M2, axis=0).flatten() * dt
a2 = a2 - a2[0] + 1.0

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(time, M0, label='L0 Mass (Parent)', alpha=0.5, lw=1.5)
plt.plot(time, M1, label='L1 Mass (Child)', alpha=0.7, lw=1.5)
plt.plot(time, M2, label='L2 Mass (Grandchild)', lw=2)
plt.plot(time, a2, label='L2 Expansion (a2)', lw=3, color='red')

plt.title('Fractal Pulse Scaling: Nesting Inheritance', fontsize=14)
plt.xlabel('Time', fontsize=12)
plt.ylabel('Mass / Expansion', fontsize=12)
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('results/fractal_pulse_scaling.png')
print(f"Fractal Pulse Scaling simulation saved to results/fractal_pulse_scaling.png")

if __name__ == "__main__":
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    # The logic is already executed in the script body.
