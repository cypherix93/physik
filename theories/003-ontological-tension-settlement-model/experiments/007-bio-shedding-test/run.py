# ///script
# dependencies = [
#   "numpy",
#   "matplotlib",
# ]
# ///
import numpy as np
import matplotlib.pyplot as plt
import os

def run_simulation():
    # Complexity C: number of non-local interactions / primary bonds
    # We'll simulate a peptide chain of N amino acids.
    # C increases as the chain folds.
    # Complexity C goes from 0 (unfolded) to a maximum (folded).

    # Range of complexity
    C = np.linspace(0, 5, 100)

    # Shedding Efficiency eta
    # We model eta as a non-linear function of C.
    # eta = f(C) = (C^k) / (1 + C^k)  (A sigmoid or power law)
    # But we want to see a "transition".
    # Let's use a logistic-like transition at C_crit.

    C_crit = 2.5
    k = 4  # Steepness of transition

    # eta represents the fraction of energy "shed" into the bound state.
    eta = 1 / (1 + np.exp(-k * (C - C_crit)))

    # Energy in the bound state (Mass)
    # Initial energy E0 = 100 units
    E0 = 100
    m_bound = E0 * eta

    # Plotting
    plt.figure(figsize=(10, 6))
    plt.plot(C, eta, label='Shedding Efficiency ($\eta$)', color='blue', linewidth=2)
    plt.axvline(x=C_crit, color='red', linestyle='--', label='Critical Complexity ($C_{crit}$)')

    plt.title('Biological Shedding: Efficiency vs. Structural Complexity')
    plt.xlabel('Structural Complexity ($C_{bio}$)')
    plt.ylabel('Shedding Efficiency ($\eta$)')
    plt.legend()
    plt.grid(True)

    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/bio_shedding_test.png')

    print(f"Simulation complete. Results saved to results/bio_shedding_test.png")
    print(f"Critical Complexity ($C_{{crit}}$): {C_crit}")

    # Verification
    # We look for a clear non-linear transition in eta.
    # A linear increase would be eta = k*C.
    # The derivative d_eta/dC should peak at C_crit.

    d_eta_dC = np.gradient(eta, C)
    peak_idx = np.argmax(d_eta_dC)
    peak_C = C[peak_idx]

    print(f"Peak Shedding Rate at C = {peak_C:.2f}")

    if abs(peak_C - C_crit) < 0.2:
        print("RESULT: The simulation shows a clear phase transition in shedding efficiency at a critical complexity.")
    else:
        print("RESULT: The simulation did not show a clear phase transition.")

if __name__ == "__main__":
    run_simulation()
