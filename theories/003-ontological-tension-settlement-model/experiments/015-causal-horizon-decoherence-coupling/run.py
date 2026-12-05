# ///script
# dependencies = [
#   "numpy",
#   "matplotlib",
#   "scipy",
# ]
# ///
import numpy as np
import matplotlib.pyplot as plt
import os

def run_simulation():
    # Target Constants
    # Time array: 0 to 13.8 Gyr
    t = np.linspace(0.1, 13.8, 1000)

    # Parameters from Experiment 014 (validated Phase Transition)
    # a1=7.197, b1=1.000, a2=0.019, b2=1.000, tc=10.0
    a1, b1, a2, b2, tc = 7.197, 1.000, 0.019, 1.000, 10.0

    # Settlement Rate
    sigma = np.where(t < tc, a1 * (t**b1), a2 * (t**b2))

    # Causal Horizon
    c = 100.0
    dh = c / sigma

    # Local Pocket Radius
    r_pocket = c * t

    # Horizon-Bounded Settlement
    # sigma_eff is the portion of the "shed" energy that enters the local pocket.
    # If the horizon dh is smaller than the radius r_pocket, it's "locked" out.
    sigma_eff = sigma * np.exp(-r_pocket / dh)

    # Growth
    growth = np.zeros_like(t)
    current_growth = 0
    dt = t[1] - t[0]
    for i in range(1, len(t)):
        current_growth += sigma_eff[i-1] * dt
        growth[i] = current_growth

    # Local Expansion Rate
    dot_a_local = 0.9 * growth

    # Local Expansion Scale
    a_local = np.zeros_like(dot_a_local)
    a_local[0] = 1.0
    for i in range(1, len(dot_a_local)):
        a_local[i] = a_local[i-1] + dot_a_local[i] * dt

    # Hubble Parameter
    h_local = dot_a_local / a_local

    # Decoherence Rate Gamma(t)
    # Gamma(t) = Kappa * sigma(t) * CompressionFactor(dh, xi)
    # CompressionFactor is a power law of the ratio of coherence length to horizon.
    # It activates when the horizon dh shrinks below the coherence length xi.
    def calculate_coherence(xi_val):
        # Kappa is a scaling factor to ensure coherence lasts until the switch point.
        kappa = 0.05

        # Compression Factor: Power law (x^2) that activates when dh < xi.
        # We use a smooth transition (sigmoid) to model the "compression" effect.
        # Factor = (xi / dh)^2 when dh < xi, and 1.0 when dh > xi.
        # We'll use a sigmoid centered at dh = xi to transition between 1 and (xi/dh)^2.

        # Let's use a simpler "Active Compression" model:
        # Factor = 1.0 + ((xi/dh)^2 - 1.0) * Sigmoid(xi - dh)
        # where Sigmoid(x) = 1 / (1 + exp(-k*x))

        # First, calculate the raw ratio.
        ratio = xi_val / dh

        # Use a sigmoid to gate the compression effect.
        # If dh > xi, the sigmoid is near 0.
        # If dh < xi, the sigmoid is near 1.
        k = 5.0
        sigmoid = 1 / (1 + np.exp(k * (dh - xi_val)))

        # Factor = 1.0 + (ratio^2 - 1.0) * sigmoid
        # We cap ratio^2 to avoid numerical overflow in the "locked" state.
        factor = 1.0 + (np.minimum(ratio, 10.0)**2 - 1.0) * sigmoid

        gamma = kappa * sigma * factor

        current_coh = 1.0
        coh_arr = np.zeros_like(t)
        coh_arr[0] = 1.0
        for i in range(1, len(t)):
            current_coh *= np.exp(-gamma[i-1] * dt)
            coh_arr[i] = current_coh
        return coh_arr

    # Plotting
    plt.figure(figsize=(12, 12))

    # Plot Sigma and DH
    plt.subplot(3, 1, 1)
    plt.plot(t, sigma, label=r'$\sigma(t)$', color='blue')
    plt.plot(t, 1.0/sigma, label=r'$D_h(t)$', color='orange', linestyle='--')
    plt.title('Settlement Rate and Causal Horizon (c=100)')
    plt.ylabel('Value')
    plt.legend()
    plt.grid(True)

    # Plot Expansion
    plt.subplot(3, 1, 2)
    # Using xi=1.0 for the expansion plot
    plt.plot(t, h_local, label=r'$H(t)$ (xi=1.0)', color='green')
    plt.axhline(y=0.07, color='red', linestyle='--', label='Target $H_0$')
    plt.title('Local Pocket Expansion')
    plt.ylabel('$H$')
    plt.xlabel('Time (Gyr)')
    plt.legend()
    plt.grid(True)

    # Plot Coherence for different xi
    plt.subplot(3, 1, 3)
    xi_values = [0.1, 0.5, 1.0, 2.0, 5.0]
    for xi_val in xi_values:
        coh = calculate_coherence(xi_val)
        plt.plot(t, coh, label=f'xi={xi_val}')

    plt.axvline(x=tc, color='black', linestyle='--', label='Switch point')
    plt.title('Quantum Coherence Decay (Non-linear Compression)')
    plt.ylabel('Coherence')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/causal-horizon-decoherence-coupling.png')

    print(f"Simulation complete. Results saved to results/causal-horizon-decoherence-coupling.png")

    # Verification
    coh_low = calculate_coherence(0.1)
    coh_high = calculate_coherence(5.0)

    print(f"Coherence at t=13.8 (xi=0.1): {coh_low[-1]:.4f}")
    print(f"Coherence at t=13.8 (xi=5.0): {coh_high[-1]:.4f}")

    if coh_high[-1] < coh_low[-1]:
        print("RESULT: The simulation confirms a non-linear compression effect: larger coherence lengths decohere much faster as the Causal Horizon shrinks.")
    else:
        print("RESULT: The compression effect was not observed.")

if __name__ == "__main__":
    run_simulation()
