# ///script
# dependencies = [
#   "numpy",
#   "matplotlib",
# ]
# ///
r"""
Simulation for Experiment 003: H0 Switch Test.

This script tests if a "Phase Transition Settlement" model can replicate
the transition from a decelerating to an accelerating expansion phase
without a Dark Energy fluid.

We test a settlement rate $\sigma(t)$ that is non-linear and "activates"
based on a critical threshold of "past weight".
"""

import numpy as np
import matplotlib.pyplot as plt
import os

def run_simulation():
    # Time array (simulated years/units)
    t = np.linspace(0.1, 100, 1000)

    # Parameters
    # We want a transition from a decelerating expansion to an accelerating one.
    # Decelerating expansion: a(t) ~ t^0.5  =>  dot_a(t) ~ t^-0.5
    # Accelerating expansion: a(t) ~ t^2     =>  dot_a(t) ~ t^1

    # We use a logistic activation to switch between these two behaviors.
    k = 40.0         # Activation threshold (the "switch" point)
    scale = 10.0     # Smoothness of the transition

    # Activation function
    activation = 1 / (1 + np.exp(-(t - k) / scale))

    # Growth terms (dot_a)
    # We normalize the magnitudes so the transition is smooth at t=k.
    # At t=k, we want growth_dec == growth_acc.
    # growth_dec = A * t^-0.5
    # growth_acc = B * t^1
    # A * k^-0.5 = B * k^1  =>  A = B * k^1.5

    B = 1.0
    A = B * (k**1.5)

    growth_dec = A * (t**(-0.5))
    growth_acc = B * (t**1.0)

    # Blended Expansion Rate
    growth = (1 - activation) * growth_dec + activation * growth_acc

    # Local Pocket Expansion
    eta = 0.9
    dot_a_local = eta * growth

    # Acceleration = d(dot_a_local) / dt
    acceleration = np.gradient(dot_a_local, t)

    # Calculate H_obs for comparison (H_obs = dot_a / a)
    # a_local = integral of dot_a_local
    a_local = np.cumsum(dot_a_local)
    a_local = a_local / (a_local[0] if a_local[0] != 0 else 1)

    h_local = dot_a_local / a_local

    # Plotting
    plt.figure(figsize=(12, 12))

    # Plot 1: Expansion Rate
    plt.subplot(3, 1, 1)
    plt.plot(t, dot_a_local, label='$\dot{a}_{local}$ (Phase Transition)', color='blue', linewidth=2)
    plt.title('Local Pocket Expansion Rate (Phase Transition Model)')
    plt.ylabel('Expansion Rate')
    plt.legend()
    plt.grid(True)

    # Plot 2: Acceleration
    plt.subplot(3, 1, 2)
    plt.plot(t, acceleration, label='Acceleration', color='red', linewidth=2)
    plt.title('Acceleration ($\ddot{a}_{local}$)')
    plt.ylabel('Acceleration')
    plt.legend()
    plt.grid(True)

    # Plot 3: Hubble Parameter H_local
    plt.subplot(3, 1, 3)
    plt.plot(t, h_local, label='$H_{local}$', color='green', linewidth=2)
    plt.title('Local Hubble Parameter ($H_{local}$)')
    plt.xlabel('Time (t)')
    plt.ylabel('Hubble Constant')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    if not os.path.exists('results'):
        os.makedirs('results')

    plt.savefig('results/h0_switch_test.png')
    print(f"Simulation complete. Results saved to results/h0_switch_test.png")

    # Find the point where acceleration switches from negative to positive.
    acc_pos = np.where(acceleration > 0)[0]
    if len(acc_pos) > 0:
        switch_point = t[acc_pos[0]]
        print(f"Acceleration becomes positive at t = {switch_point:.2f}")
    else:
        print("Acceleration never became positive in this parameter set.")

if __name__ == "__main__":
    run_simulation()
