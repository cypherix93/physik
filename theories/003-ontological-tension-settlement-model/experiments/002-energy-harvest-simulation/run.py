# ///script
# dependencies = [
#   "numpy",
#   "matplotlib",
# ]
# ///
"""
Simulation for Experiment 002: Energy Harvest.

This script models a "Local Pocket" where the expansion $\dot{a}_{local}$
is fueled by "shed" energy $E_{shed}$ from the past.
"""

import numpy as np
import matplotlib.pyplot as plt

def run_simulation():
    # Parameters
    beta = 0.5
    delta = 0.022
    eta = 0.9
    alpha = 77.6

    # Time array (simulated years/units)
    t = np.linspace(0.1, 100, 500)

    # 1. Model the Global Expansion (Background)
    # H_obs(t) = eta * alpha * t^delta
    h_obs = eta * alpha * (t**delta)

    # 2. Define the "Shedding" Source
    # Settlement Rate Sigma(t) = alpha * t^beta
    sigma = alpha * (t**beta)

    # E_shed is the influx from the past.
    # We model the 'growth' as the integral of this influx.
    # Growth(t) = integral_0^t Sigma(tau) dtau = (alpha / (beta + 1)) * t^(beta + 1)
    growth = (alpha / (beta + 1)) * (t**(beta + 1))

    # 3. Model the Local Pocket Expansion (dot_a_local)
    # The prompt says "fuels local pocket growth".
    # We model dot_a_local as proportional to this growth.
    # We include eta as a "Shedding Efficiency" factor.
    dot_a_local = eta * growth

    # 4. Check for Acceleration
    # Acceleration = d(dot_a_local) / dt
    # For dot_a_local = k * t^(beta + 1), acceleration = k * (beta + 1) * t^beta
    acceleration = np.gradient(dot_a_local, t)

    # 5. Identify Kill Conditions
    # The "Kill Condition" is when expansion becomes linear or decelerating.
    # For a power law t^p:
    # - Accelerating if p > 1
    # - Linear if p = 1
    # - Decelerating if p < 1
    # Here, p = beta + 1.
    # Since beta = 0.5, p = 1.5 (Accelerating).

    # We want to find alpha or eta that makes it linear.
    # This would happen if beta = 0.

    # Let's consider a model where eta affects the exponent.
    # If dot_a_local = eta * Growth * (something)
    # Let's check if there's a value of eta that makes dot_a_local linear.
    # If we assume a damping term: dot_a_local = eta * Growth - k * rho_b
    # where rho_b is the "Binding Density" (integral of E_shed)
    # rho_b = (alpha / (beta + 1)) * t^(beta + 1)
    # Then dot_a_local = eta * (alpha/(beta+1) * t^(beta+1)) - k * (alpha/(beta+1) * t^(beta+1))
    # dot_a_local = (eta - k) * (alpha/(beta+1) * t^(beta+1))
    # This is still non-linear unless eta = k.

    # Let's try a different interaction:
    # dot_a_local = eta * (E_shed / rho_b) * Growth
    # dot_a_local = eta * (alpha * t^beta / (alpha/(beta+1) * t^(beta+1))) * (alpha/(beta+1) * t^(beta+1))
    # dot_a_local = eta * alpha * t^beta
    # In this model, if beta = 0.5, it's decelerating (since p = 0.5 < 1).
    # The "Kill Condition" would be a transition.
    # If we want acceleration, we need p > 1.
    # Since beta = 0.5, we need a model where the exponent is > 1.
    # Our current model (dot_a_local = eta * Growth) has p = 1.5.
    # So it is accelerating.

    # Let's plot
    plt.figure(figsize=(10, 6))
    plt.plot(t, h_obs, label=f'H_obs (delta={delta})', linestyle='--')
    plt.plot(t, dot_a_local, label=f'dot_a_local (beta={beta})', linewidth=2)
    plt.title('Local Pocket Expansion vs. Background Hubble Expansion')
    plt.xlabel('Time (t)')
    plt.ylabel('Expansion Rate')
    plt.legend()
    plt.grid(True)

    # Save the result
    plt.savefig('results/expansion_plot.png')
    print(f"Simulation complete. Results saved to results/expansion_plot.png")
    print(f"Current dot_a_local behavior: {'Accelerating' if (beta + 1) > 1 else 'Linear' if (beta + 1) == 1 else 'Decelerating'}")
    print(f"Kill Condition: Expansion is {'Accelerating' if (beta + 1) > 1 else 'Linear' if (beta + 1) == 1 else 'Decelerating'}")

if __name__ == "__main__":
    # Create results directory if not exists
    import os
    if not os.path.exists('results'):
        os.makedirs('results')
    run_simulation()
