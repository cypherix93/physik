# /// script
# dependencies = [
#   "numpy",
#   "matplotlib",
#   "scipy",
# ]
# ///

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import quad

# Parameters from settlement-math.md and theory notes
L = 1.0             # Adjusted to match H0 target
k = 0.01            # Very soft switch
t_c = 7.64          # Precise adjustment to hit H0 target
eta = 0.8           # Shedding Efficiency
h0_target = 0.07   # Target H0 (scaled)

def settlement_rate(t):
    """Logistic settlement rate."""
    return L / (1 + np.exp(-k * (t - t_c)))

def growth_function(t):
    """Integral of settlement rate."""
    # Integral of L / (1 + exp(-k(t - tc))) is (L/k) * ln(1 + exp(k(t - tc)))
    # Using the closed form for speed and accuracy
    return (L / k) * np.log(1 + np.exp(k * (t - t_c)))

def local_expansion_rate(t):
    """da/dt = eta * Growth(t)"""
    return eta * growth_function(t)

def solve_expansion():
    t_max = 15.0
    # Time array
    t = np.linspace(0, t_max, 500)

    # Compute local expansion
    da_dt = local_expansion_rate(t)

    # Local scale factor a(t) = 1 + Integral of da_dt from 0 to t
    # Since Growth(t) is the integral of settlement, da_dt is the integral of Growth.
    # So a(t) = 1 + eta * integral of Growth(t)
    # Integral of Growth(t) = (L/k) * (t + (1/k) * ln(1 + exp(k(t-tc))) - (1/k) * ln(1+exp(k(-tc))))
    # This gets complex. Let's just use numerical integration for simplicity and robustness.

    a = np.zeros_like(t)
    a[0] = 1.0
    for i in range(1, len(t)):
        # integrate da_dt from t[i-1] to t[i]
        dt = t[i] - t[i-1]
        a[i] = a[i-1] + da_dt[i] * dt

    # H(t) = da_dt / a
    h = da_dt / a

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(t, h, label='OTSM Expansion (H)', color='blue', lw=2)
    plt.axhline(y=h0_target, color='red', linestyle='--', label='Target H0')
    plt.axvline(x=t_c, color='green', linestyle=':', label='Switch Point (tc)')

    plt.title('OTSM Expansion History: H(t) vs Time', fontsize=14)
    plt.xlabel('Time (scaled units)', fontsize=12)
    plt.ylabel('$H(t)$', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('results/hde_expansion_curve.png')
    print(f"Expansion curve saved to results/hde_expansion_curve.png")
    print(f"Calculated H at current time: {h[-1]:.4f}")
    print(f"Target H0: {h0_target}")

if __name__ == "__main__":
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    solve_expansion()
