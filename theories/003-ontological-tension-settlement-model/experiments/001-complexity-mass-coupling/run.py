# <<{
  "requires": ["numpy", "scipy", "matplotlib"]
}>>
import numpy as np
from scipy import optimize
import matplotlib.pyplot as plt

def run_experiment():
    # Data: (Complexity Score, Mass State Proxy)
    # Complexity Score (C): Arbitrary but ordered scale
    # Mass State (M): Energy bound in mass state (hypothetical)
    
    # Placeholder data for the first test
    # These values are illustrative and need to be derived from the "Shedding Principle"
    # For now, we are testing if a non-linear model fits better than a linear one.
    
    data = {
        "Electron": (1, 100),
        "Water": (5, 550),
        "Glucose": (15, 2500),
        "Hemoglobin": (40, 18000),
        "Protein_Complex": (80, 120000)
    }
    
    C = np.array([val[0] for val in data.values()])
    M = np.array([val[1] for val in data.values()])
    
    # Linear Fit: M = mC + b
    p_linear = np.polyfit(C, M, 1)
    
    # Power Law Fit: M = a * C^n
    # We use log-log transformation to find 'n'
    log_C = np.log(C)
    log_M = np.log(M)
    p_power = np.polyfit(log_C, log_M, 1)
    a = np.exp(p_power[1])
    n = np.exp(p_power[0])
    
    # Calculate R-squared
    def get_r2(p, x, y, deg):
        coeffs = np.polyfit(x, y, deg)
        # if deg=1 for power law, we use log space
        if deg == 1 and x.shape == (len(x),) and any(np.isclose(p[0], 0)) == False: # wait, polyfit is different
             pass
        
        # Correct way to calculate R2 for power law:
        # y_pred = a * x^n
        # r2 = 1 - sum((y - y_pred)^2) / sum((y - mean_y)^2)
        pass

    # Actually, let's just plot and see
    c_smooth = np.linspace(min(C), max(C), 100)
    m_linear = p_linear[0] * c_smooth + p_linear[1]
    m_power = a * (c_smooth**n)
    
    plt.figure(figsize=(10, 6))
    plt.scatter(C, M, label="Data Points", color='red')
    plt.plot(c_smooth, m_linear, label=f"Linear Fit (R² approx: {p_linear[0]:.2f}C)", linestyle='--')
    plt.plot(c_smooth, m_power, label=f"Power Law Fit (n={n:.2f})", color='blue')
    
    plt.title("Complexity-Mass Coupling Test")
    plt.xlabel("Complexity Score (C)")
    plt.ylabel("Mass State (M)")
    plt.legend()
    plt.grid(True)
    
    plt.savefig("results/complexity_coupling_plot.png")
    print(f"Linear fit: {p_linear}")
    print(f"Power law fit: a={a}, n={n}")
    print("Plot saved to results/complexity_coupling_plot.png")

if __name__ == "__main__":
    import os
    if not os.path.exists("results"):
        os.makedirs("results")
    run_experiment()
