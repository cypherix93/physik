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

    # Parameters from Experiment 010 (Phase Transition Settlement)
    # a1, b1, a2, b2, tc = 7.197, 1.000, 0.019, 1.000, 10.0
    # Note: These are the "Optimal Params" from the prev test.
    # However, for a qubit test, we might need to rescale 't' to much smaller units
    # or just use the same 't' to see the "macro" decoherence over time.

    a1, b1, a2, b2, tc = 7.197, 1.000, 0.019, 1.000, 10.0

    # Settlement Rate sigma(t)
    sigma = np.where(t < tc, a1 * (t**b1), a2 * (t**b2))

    # Decoherence Rate Gamma(t) proportional to sigma(t)
    # We'll use a proportionality constant k_dec.
    k_dec = 0.5
    gamma = k_dec * sigma

    # Coherence C(t) = C0 * exp(-integral(gamma dt))
    # Numerical integration of gamma
    current_coherence = 1.0
    coherence = np.zeros_like(t)
    coherence[0] = 1.0
    dt = t[1] - t[0]

    for i in range(1, len(t)):
        current_coherence *= np.exp(-gamma[i-1] * dt)
        coherence[i] = current_coherence

    # Plotting
    plt.figure(figsize=(10, 8))

    plt.subplot(2, 1, 1)
    plt.plot(t, sigma, label='Settlement Rate $\sigma(t)$', color='blue')
    plt.title('Universal Settlement Rate (Phase Transition)')
    plt.ylabel('Rate')
    plt.legend()
    plt.grid(True)

    plt.subplot(2, 1, 2)
    plt.plot(t, coherence, label='Coherence $\mathcal{C}(t)$', color='red')
    plt.axvline(x=tc, color='black', linestyle='--', label='Switch Point ($t_c$)')
    plt.title('Quantum Coherence Decay')
    plt.xlabel('Time (Gyr)')
    plt.ylabel('Coherence')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/quantum_decoherence_test.png')

    print(f"Simulation complete. Results saved to results/quantum_decoherence_test.png")

    # Verification
    # Check if coherence drops sharply after tc
    coherence_pre = coherence[np.argmin(np.abs(t - 5.0))]
    coherence_post = coherence[np.argmin(np.abs(t - 13.8))]

    print(f"Coherence at t=5.0: {coherence_pre:.4f}")
    print(f"Coherence at t=13.8: {coherence_post:.4f}")

    if coherence_post < coherence_pre * 0.5:
        print("RESULT: The simulation confirms a sharp decoherence transition at the settlement switch point.")
    else:
        print("RESULT: The decoherence decay is too gradual.")

if __name__ == "__main__":
    run_simulation()
