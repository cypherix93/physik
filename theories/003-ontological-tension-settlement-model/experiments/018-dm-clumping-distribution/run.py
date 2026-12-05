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

# Parameters from settlement-math.md and complexity-clumping-dm.md
eta = 0.8           # Shedding Efficiency
k_switch = 0.01    # Settlement exponent (from Exp 017)
t_c = 7.64          # Switch point (from Exp 017)
L = 1.0             # Settlement Magnitude

def settlement_rate(t):
    return L / (1 + np.exp(-k_switch * (t - t_c)))

def get_complexity_gradient(r):
    """
    Simulates a 'Galactic' structure where complexity C increases
    as we move toward the center (r=0).
    """
    # Normalized radius (0 to 1)
    rho = r / 10.0
    # Complexity C is high in the center, low in the outskirts
    C = 10.0 * (1.0 - rho)
    return C

def calculate_dm_density(r):
    """
    Calculates 'Dark Matter' density as a function of
    complexity and the settlement rate.
    """
    C = get_complexity_gradient(r)

    # The 'Gravity Feedback Loop' (from complexity-clumping-dm.md)
    # Density is proportional to Chi * C * Integral(sigma)
    # For this simulation, we assume Chi is proportional to C itself.
    chi = C * 0.5

    # Simplified integral of settlement rate (growth function)
    # growth = (L/k) * ln(1 + exp(k*(t-tc)))
    # Here we use a simplified time-integrated value for a static spatial slice
    growth_factor = (L / k_switch) * np.log(1 + np.exp(k_switch * (10.0 - t_c)))

    # Density = Chi * C * growth_factor
    density = chi * C * growth_factor
    return density

def solve_dm_distribution():
    # Radius array (simulated galactic region)
    r = np.linspace(0, 10.0, 200)

    # Calculate DM density
    dm_density = np.array([calculate_dm_density(x) for x in r])

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(r, dm_density, label='Simulated DM Density', color='purple', lw=2)

    # Overlay a standard NFW-like profile for comparison
    # NFW: rho(r) = rho_0 / ( (r/r_s) * (1 + r/r_s)^2 )
    r_s = 2.0
    rho_0 = 0.5
    nfw = rho_0 / ((r/r_s) * (1 + r/r_s)**2)
    plt.plot(r, nfw, label='NFW Profile (Ref)', color='orange', linestyle='--', lw=2)

    plt.title('DM Density Distribution: Complexity Clumping vs NFW', fontsize=14)
    plt.xlabel('Radius (scaled units)', fontsize=12)
    plt.ylabel('Density (arbitrary units)', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.savefig('results/dm_clumping_distribution.png')
    print(f"DM Distribution saved to results/dm_clumping_distribution.png")
    print(f"Max density: {dm_density[0]:.4f}")
    print(f"NFW density at r=0: {nfw[0]:.4f}")

if __name__ == "__main__":
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    solve_dm_distribution()
