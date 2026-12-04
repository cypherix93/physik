# ///script
# dependencies = [
#   "numpy",
#   "matplotlib",
# ]
# ///
"""
Experiment 004: Equivalence Principle (EP) Stress Test.

This script tests the "Complexity Coefficient" ($\chi$) against the
Weak Equivalence Principle. We simulate two objects with identical
total mass but different internal "Binding Complexity" (C).

If the theory holds, the objects must fall at the same rate (identical
acceleration), or $\chi$ must be shown to be zero/negligible in
macroscopic trajectories.
"""

import numpy as np
import matplotlib.pyplot as plt
import os

def run_simulation():
    # Time array
    t = np.linspace(0, 10, 1000)

    # Object A: "Simple" (e.g., a pile of carbon/nitrogen atoms)
    # Object B: "Complex" (e.g., a protein structure)

    # Initial mass (identical)
    m_base = 1.0

    # Complexity C (simplified)
    C_simple = 1.0
    C_complex = 100.0

    # The Theory: M_eff = m * (1 + chi * C)
    # To satisfy Equivalence Principle, the 'effective' mass for
    # gravitational interaction must be the same for both if they have
    # the same 'intrinsic' mass m.

    # Scenario 1: chi is a global constant > 0
    chi_violation = 0.01
    M_eff_simple = m_base * (1 + chi_violation * C_simple)
    M_eff_complex = m_base * (1 + chi_violation * C_complex)

    # Calculate Acceleration (a = F/M_eff)
    # We assume a constant downward force F (gravity)
    F = 9.81
    accel_simple = F / M_eff_simple
    accel_complex = F / M_eff_complex

    # Plotting the difference
    plt.figure(figsize=(10, 6))
    plt.plot(t, accel_simple, label=f'Simple ($M_{{eff}}={M_eff_simple:.3f}$)', linewidth=2)
    plt.plot(t, accel_complex, label=f'Complex ($M_{{eff}}={M_eff_complex:.3f}$)', linewidth=2)
    plt.title('Acceleration vs. Complexity (Equivalence Principle Test)')
    plt.xlabel('Time (t)')
    plt.ylabel('Acceleration (m/s^2)')
    plt.legend()
    plt.grid(True)

    if not os.path.exists('results'):
        os.makedirs('results')
    plt.savefig('results/ep_violation_test.png')

    # Verification
    diff = abs(accel_simple - accel_complex)
    print(f"Acceleration Difference: {diff:.4f} m/s^2")

    if diff > 0.001:
        print("RESULT: THEORY VIOLATES EQUIVALENCE PRINCIPLE.")
        print("The Complexity Coefficient $\chi$ creates a detectable difference in fall rates.")
    else:
        print("RESULT: THEORY PASSES EQUIVALENCE PRINCIPLE.")

    # Scenario 2: Test "Internal Binding" distinction
    # What if C only affects internal tension, not external gravitational mass?
    chi_internal = 1.0 # High internal coupling
    # But external mass remains m_base
    M_eff_simple_ext = m_base
    M_eff_complex_ext = m_base

    accel_simple_ext = F / M_eff_simple_ext
    accel_complex_ext = F / M_eff_complex_ext

    plt.plot(t, accel_simple_ext, label='Simple (Internal Only)', linestyle='--')
    plt.plot(t, accel_complex_ext, label='Complex (Internal Only)', linestyle='--')
    plt.title('Acceleration vs. Complexity (Internal Binding Model)')
    plt.savefig('results/ep_internal_only.png')

    diff_ext = abs(accel_simple_ext - accel_complex_ext)
    print(f"External Model Difference: {diff_ext:.4f} m/s^2")
    if diff_ext == 0:
        print("RESULT: INTERNAL MODEL PASSES EQUIVALENCE PRINCIPLE.")

if __name__ == "__main__":
    run_simulation()
