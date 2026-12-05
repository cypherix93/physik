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
    H0_target = 0.07

    # Time array
    t = np.linspace(0.1, 13.8, 1000)

    def get_physics(t_arr, a1, b1, a2, b2, tc, model_type):
        if model_type == 'logistic':
            sigma = a1 / (1 + np.exp(-b1 * (t_arr - tc)))
        elif model_type == 'bounded':
            sigma = a1 * (1 - np.exp(-b1 * t_arr))
        elif model_type == 'exponential':
            sigma = a1 * np.exp(-b1 * t_arr)
        elif model_type == 'weibull':
            # Weibull: sigma(t) = alpha * (t/lambda)^k * exp(-(t/lambda)^k)
            # Let's use k (shape) and lambda (scale)
            # params are [alpha, k, lambda]
            alpha, k, lmbda = a1, b1, b2
            sigma = alpha * (t_arr/lmbda)**k * np.exp(-(t_arr/lmbda)**k)
        else:
            sigma = 0

        dh = 1.0 / sigma
        r_pocket = 1.0 * t_arr
        sigma_eff = sigma * np.exp(-r_pocket / dh)

        growth = np.zeros_like(t_arr)
        current_growth = 0
        dt = t_arr[1] - t_arr[0]
        for i in range(1, len(t_arr)):
            current_growth += sigma_eff[i-1] * dt
            growth[i] = current_growth

        dot_a_local = 0.9 * growth
        a_local = np.zeros_like(dot_a_local)
        a_local[0] = 1.0
        for i in range(1, len(dot_a_local)):
            a_local[i] = a_local[i-1] + dot_a_local[i] * dt

        h_local = dot_a_local / a_local
        return dot_a_local, a_local, h_local, sigma_eff

    models = ['logistic', 'bounded', 'exponential', 'weibull']
    results = {}

    # Optimization
    for m_type in models:
        best_error = float('inf')
        best_p = None

        if m_type == 'logistic':
            # tc = 10.0
            for L in np.logspace(-1, 1, 10):
                for k in np.linspace(0.5, 10.0, 10):
                    dot_a, a_l, h_l, _ = get_physics(t, L, k, 10.0)
                    error = abs(h_l[-1] - H0_target)
                    if error < best_error:
                        best_error = error
                        best_p = (L, k, 10.0)
        elif m_type == 'bounded':
            for alpha in np.logspace(-2, 1, 10):
                for gamma in np.linspace(0.1, 10.0, 10):
                    dot_a, a_l, h_l, _ = get_physics(t, alpha, gamma)
                    error = abs(h_l[-1] - H0_target)
                    if error < best_error:
                        best_error = error
                        best_p = (alpha, gamma)
        elif m_type == 'exponential':
            for alpha in np.logspace(-2, 1, 10):
                for lmbda in np.linspace(0.1, 10.0, 10):
                    dot_a, a_l, h_l, _ = get_physics(t, alpha, lmbda)
                    error = abs(h_l[-1] - H0_target)
                    if error < best_error:
                        best_error = error
                        best_p = (alpha, lmbda)
        elif m_type == 'weibull':
            # k is shape, lambda is scale
            for k in np.linspace(0.5, 10.0, 10):
                for lmbda in np.linspace(0.1, 20.0, 10):
                    for alpha in np.logspace(-1, 1, 10):
                        dot_a, a_l, h_l, _ = get_physics(t, alpha, k, lmbda)
                        error = abs(h_l[-1] - H0_target)
                        if error < best_error:
                            best_error = error
                            best_p = (alpha, k, lmbda)

        results[m_type] = (best_p, best_error)

    plt.figure(figsize=(12, 10))
    for i, m_type in enumerate(models):
        p = results[m_type][0]
        dot_a, a_l, h_l, _ = get_physics(t, *p)
        plt.subplot(4, 1, i+1)
        plt.plot(t, h_l, label=f'{m_type.capitalize()} (Error: {results[m_type][1]:.4f})', color='blue')
        plt.axhline(y=H0_target, color='red', linestyle='--', label='Target $H_0$')
        plt.title(f'{m_type.capitalize()} Settlement Model')
        plt.ylabel('$H$')
        plt.legend()
        plt.grid(True)

    plt.xlabel('Time (Gyr)')
    plt.tight_layout()

    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/non_power_law_refinement_comparison.png')

    print(f"Simulation complete. Results saved to results/non_power_law_refinement_comparison.png")
    for m_type in models:
        print(f"{m_type.capitalize()} Best Params: {results[m_type][0]}, Error: {results[m_type][1]:.4f}")

    best_overall = min(results, key=lambda x: results[x][1])
    print(f"Winner: {best_overall.capitalize()}")

    if results[best_overall][1] < 0.05:
        print(f"RESULT: The {best_overall.capitalize()} model successfully matches the $H_0$ target.")
    else:
        print("RESULT: No model provided a sufficiently accurate fit for $H_0$.")

if __name__ == "__main__":
    run_simulation()
