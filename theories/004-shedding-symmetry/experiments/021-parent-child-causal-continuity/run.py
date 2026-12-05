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
M0_initial = 100.0
M0_growth_rate = 0.5  # Mass growth per time unit

# Simulation of a "Growth Stop" event
# At t=60, the parent stops growing.
stop_time = 60.0
M0_growth_rate_post = 0.0

M0_sim = np.zeros_like(time)
M0_sim[0] = M0_initial
for i in range(1, len(time)):
    growth = M0_growth_rate if time[i] < stop_time else M0_growth_rate_post
    M0_sim[i] = M0_sim[i-1] + growth * dt

# Level 1 (Child)
# The child's expansion is a function of the parent's growth.
# a1(t) = 1 + Integral(k * dM0/dt) dt
k = 0.1
a1 = np.zeros_like(time)
a1[0] = 1.0
for i in range(1, len(time)):
    # The growth of the child is proportional to the growth of the parent
    # In this model, if growth stops, the "Shedding" of energy stops.
    # The expansion rate da/dt becomes zero.
    a1[i] = a1[i-1] + (k * (M0_sim[i] - M0_sim[i-1]) / dt)

# Plotting
plt.figure(figsize=(10, 6))
plt.plot(time, M0_sim, label='Parent Mass (M0)', alpha=0.6)
plt.plot(time, a1, label='Child Expansion (a1)', lw=3, color='red')
plt.axvline(x=stop_time, color='green', linestyle='--', label='Growth Stop')
plt.title('Causal Continuity: Child Expansion vs Parent Growth', fontsize=14)
plt.xlabel('Time', fontsize=12)
plt.ylabel('Value', fontsize=12)
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('results/causal_continuity.png')
print(f"Causal continuity simulation saved to results/causal_continuity.png")

if __name__ == "__main__":
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    # We don't need a function call here since the logic is in the global scope
    # Or we can wrap it in a function.
    pass
