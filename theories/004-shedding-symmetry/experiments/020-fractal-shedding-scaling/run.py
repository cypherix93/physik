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
# Level 0 (Parent)
M0_init = 100.0
M0_growth = 0.5  # Mass growth per time unit

# Scaling constants (Inheritance)
k1 = 0.1
k2 = 0.1
k3 = 0.1

def solve_fractal_nesting():
    t_max = 100
    dt = 0.1
    time = np.arange(0, t_max, dt)

    # Level 0 (Parent)
    M0 = M0_init + M0_growth * time

    # Level 1 (Child)
    # M1 = Integral(k1 * M0)
    M1 = np.cumsum(k1 * M0[:, np.newaxis], axis=0).flatten() * dt
    M1 = M1 - M1[0] # Start at 0

    # Level 2 (Grandchild)
    # M2 = Integral(k2 * M1)
    M2 = np.cumsum(k2 * M1, axis=0).flatten() * dt
    M2 = M2 - M2[0]

    # Level 2 Expansion (a2)
    # a2 = 1 + Integral(k3 * M2)
    a2 = np.cumsum(k3 * M2, axis=0).flatten() * dt
    a2 = a2 - a2[0] + 1.0

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(time, M0, label='L0 Mass (Parent)', alpha=0.5)
    plt.plot(time, M1, label='L1 Mass (Child)', alpha=0.7)
    plt.plot(time, M2, label='L2 Mass (Grandchild)', lw=2)
    plt.plot(time, a2, label='L2 Expansion (a2)', lw=3, color='red')

    plt.title('Recursive Nesting Expansion Propagation', fontsize=14)
    plt.xlabel('Time', fontsize=12)
    plt.ylabel('Mass / Expansion', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('results/fractal_nesting_expansion.png')
    print(f"Fractal Nesting simulation saved to results/fractal_nesting_expansion.png")

if __name__ == "__main__":
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    solve_fractal_nesting()
