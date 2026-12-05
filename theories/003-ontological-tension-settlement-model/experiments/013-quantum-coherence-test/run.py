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
    # a1=7.197, b1=1.000, a2=0.019, b2=1.000, tc=10.0
    a1, b1, a2, b2, tc = 7.197, 1.000, 0.019, 1.000, 10.0

    # Settlement Rate sigma(t)
    sigma = np.where(t < tc, a1 * (t**b1), a2 * (t**b2))

    # Decoherence Rate Gamma(t) proportional to sigma(t)
    # We'll use a proportionality constant k_dec.
    # To prevent instantaneous decoherence, we need to scale k_dec.
    # Let's set k_dec such that coherence at tc is approximately 0.5.
    # Coherence C(t) = C0 * exp(-integral(gamma dt))
    # Integral of sigma(t) from 0 to 10 is roughly (a1 * tc^2 / 2) = 7.197 * 100 / 2 = 359.85
    # To get C(10) = 0.5, we need k_dec * 359.85 = ln(2) = 0.693
    # k_dec = 0.693 / 359.85 \approx 0.0019
    k_dec = 0.0019
    gamma = k_dec * sigma

    # Coherence C(t) = C0 * exp(-integral(gamma dt))
    current_coherence = 1.0
    coherence = np.zeros_like(t)
    coherence[0] = 1.0
    dt = t[1] - t[0]

    for i in range(1, len(t)):
        current_coherence *= np.exp(-gamma[i-1] * dt)
        coherence[i] = current_coherence

    # Coherence Length xi(t) = c / sigma(t)
    # For this simulation, c = 1.0
    xi = 1.0 / sigma

    # Plotting
    plt.figure(figsize=(10, 10))

    plt.subplot(3, 1, 1)
    plt.plot(t, sigma, label='Settlement Rate $\sigma(t)$', color='blue')
    plt.title('Universal Settlement Rate (Phase Transition)')
    plt.ylabel('Rate')
    plt.legend()
    plt.grid(True)

    plt.subplot(3, 1, 2)
    plt.plot(t, coherence, label='Coherence $\mathcal{C}(t)$', color='red')
    plt.axvline(x=tc, color='black', linestyle='--', label='Switch Point ($t_c$)')
    plt.title('Quantum Coherence Decay')
    plt.ylabel('Coherence')
    plt.legend()
    plt.grid(True)

    plt.subplot(3, 1, 3)
    plt.plot(t, xi, label='Coherence Length $\xi(t)$', color='green')
    plt.title('Coherence Length (Causal Horizon)')
    plt.xlabel('Time (Gyr)')
    plt.ylabel('Length')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/quantum_coherence_test.png')

    print(f"Simulation complete. Results saved to results/quantum_coherence_test.png")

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
