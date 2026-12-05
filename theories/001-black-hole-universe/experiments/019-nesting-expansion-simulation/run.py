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
M0_initial = 100.0
M0_growth_rate = 0.5  # Mass added per time unit

# Level 1 (Child)
# Growth is proportional to Parent Mass
# Level 2 (Grandchild)
# Growth is proportional to Child Mass

def solve_nesting():
    t_max = 100
    dt = 0.1
    time = np.arange(0, t_max, dt)

    # Level 0 (Parent)
    # M0(t) = M0_initial + M0_growth_rate * t
    M0 = M0_initial + M0_growth_rate * time

    # Level 1 (Child)
    # Mass growth of Child is proportional to Parent's mass
    # M1(t) = Integral of (k_1 * M0(t)) dt
    k1 = 0.1
    M1 = np.cumsum(k1 * M0[:, np.newaxis], axis=0).flatten() * dt
    # Adjust to initial state
    M1 = M1 + (M1 - M1[0]) # just making sure it starts at 0
    M1 = np.cumsum(k1 * M0) * dt

    # Level 2 (Grandchild)
    # Mass growth of Grandchild is proportional to Child's mass
    # M2(t) = Integral of (k_2 * M1(t)) dt
    k2 = 0.1
    M2 = np.cumsum(k2 * M1) * dt

    # Expansion of Level 2 (the final interior)
    # a2(t) = 1 + Integral of (k_3 * M2(t)) dt
    k3 = 0.1
    a2 = np.cumsum(k3 * M2) * dt
    # Normalize so a2(0) = 1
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
    plt.savefig('results/nesting_expansion.png')
    print(f"Nesting simulation saved to results/nesting_expansion.png")

if __name__ == "__main__":
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    solve_nesting()
