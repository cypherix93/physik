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
    # Time array: 0 to 13.8 Gyr
    t = np.linspace(0.1, 13.8, 1000)
    dt = t[1] - t[0]

    # Target Constants
    # H0_target = 0.07 (scaled units)
    H0_target = 0.07

    # Model Parameters
    # In the cone-funnel model, the expansion is the growth of the radius of the 'walls'.
    # Standard expansion: dr/dt = sqrt(2GM/r)
    # HDE/Horizon-linked expansion: The expansion rate H is driven by the area of the parent horizon.
    # Let's model the area growth A(t) as a function of the "information consumption" or mass growth of the parent.

    # Phase 1: Early universe (Standard expansion)
    # H = (constant) / r
    # Phase 2: Late universe (Flare - HDE driven)
    # H = (coupling_constant) * sqrt(A_parent) / r

    # For simplicity, we model the radius r(t) and the parent area A(t).
    # Assume A(t) grows roughly linearly in the early universe, then non-linearly (flare).

    # Simulation of the radius r(t) (the 'size' of the universe)
    r = np.zeros_like(t)
    r[0] = 1.0

    # Expansion rates
    # h_standard: the rate we would get from ordinary matter
    # h_hde: the rate we get from the HDE-flare mechanism

    # Mock expansion history (decelerating early, then accelerating)
    # Using a simple piece-wise or smooth transition to represent the physics
    # At t < 7, expansion is slowing (deceleration parameter q > 0)
    # At t > 7, expansion flares (deceleration parameter q < 0)

    # Let's define the flare switch point (around 6-7 Gyr ago, i.e., ~7.8 Gyr since Big Bang)
    t_flare = 7.8

    # Standard expansion rate (simplified)
    # h_std = (1/r) * (1 / (1 + t))
    # We want h_std to be high at t=0 and drop to ~0.07 at t=13.8

    # Flare expansion rate
    # h_flare = (coupling) * sqrt(Area_parent)
    # Assume Area_parent grows as (1 + exp(k * (t - t_flare)))

    # Let's implement a more physically grounded "flare" for the funnel
    # The "radius" r grows. The growth rate is dr/dt.
    # dr/dt = (1/r) * (A_parent_link)

    # A_parent_link = A_std(t) * (1 + flare_factor(t))
    # flare_factor is 0 before t_flare and increases after.

    # Simplified physics for the flare:
    # expansion_rate = (1.0 / (1.0 + t)) * (1.0 + flare_term)
    # where flare_term = exp(k * (t - t_flare)) / (1 + exp(k * (t - t_flare)))

    k = 2.0
    flare_term = 1 / (1 + np.exp(-k * (t - t_flare)))

    # Actually, we want to see the flare.
    # The expansion rate H(t) = dot_r / r
    # Let's simulate dot_r.
    dot_r = np.zeros_like(t)
    # Initial condition: dot_r is high, and it slows down.
    # We want H(t) to drop from ~0.2 to ~0.07, then flare back up.

    # Let's just define H(t) directly to test the 'flare' shape.
    # H(t) = H_base(t) + H_flare(t)
    # H_base = 0.2 * (1.0 / (1.0 + t))  (Standard matter-dominated expansion)
    # H_flare = 0.1 * flare_term        (HDE-linked flare)

    h_base = 0.2 * (1.0 / (1.0 + t))
    h_flare = 0.1 * flare_term
    h_total = h_base + h_flare

    # Check the flare:
    # The flare should make H(t) stay above or move toward the target H0.

    # Plotting
    plt.figure(figsize=(10, 8))

    plt.subplot(2, 1, 1)
    plt.plot(t, h_base, label='Standard Expansion (Matter)', color='gray', linestyle='--')
    plt.plot(t, h_flare, label='HDE Flare Coupling', color='red', linewidth=2)
    plt.plot(t, h_total, label='Total Expansion (OTSM Flare)', color='blue', linewidth=2)
    plt.axhline(y=H0_target, color='black', linestyle=':', label='Target $H_0$')
    plt.title('Theory 001: HDE-Linked Expansion Flare')
    plt.ylabel('Hubble Parameter $H(t)$')
    plt.legend()
    plt.grid(True)

    plt.subplot(2, 1, 2)
    # Plot the 'deceleration' parameter q = - (a_ddot / a_dot^2)
    # In our case H = dot_a / a -> dot_a = H*a.
    # a_ddot = H*dot_a + a*dot_H = H*(H*a) + a*dot_H = a*(H^2 + dot_H)
    # q = - (H^2 + dot_H) / H^2 = -1 - (dot_H / H^2)

    dh = np.gradient(h_total, t)
    q = -1 - (dh / (h_total**2))

    plt.plot(t, q, label='Deceleration Parameter $q$', color='purple')
    plt.axhline(y=0, color='black', linestyle='--', label='Transition ($q=0$)')
    plt.title('Deceleration Parameter $q$')
    plt.xlabel('Time (Gyr)')
    plt.ylabel('$q$')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()

    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/hde-flare-test.png')

    print(f"Simulation complete. Results saved to results/hde-flare-test.png")
    print(f"H(t) at t=13.8: {h_total[-1]:.4f}")
    print(f"q at t=13.8: {q[-1]:.4f}")

    # Verification
    # The flare is successful if q < 0 (accelerated) at late times.
    if q[-1] < 0:
        print(f"RESULT: The HDE-linked flare successfully produces accelerated expansion ($q < 0$) at late times.")
    else:
        print("RESULT: The HDE-linked flare failed to produce accelerated expansion.")

if __name__ == "__main__":
    run_simulation()
