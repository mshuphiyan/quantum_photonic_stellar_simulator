# simulator/negative_energy_shell.py

import numpy as np
import matplotlib.pyplot as plt

def compute_negative_energy_potential(r_values, alpha=1e-3, beta=0.02, gamma=10):
    """
    Computes the effective energy density over a shell radius using a toy model:
    E(r) = -alpha/r^4 + beta * exp(-gamma * r^2)
    """
    E = -alpha / (r_values**4 + 1e-9) + beta * np.exp(-gamma * r_values**2)
    return E

def plot_negative_energy_shell_stabilizer():
    r = np.linspace(0.1, 2.5, 500)
    E = compute_negative_energy_potential(r)

    plt.figure(figsize=(8, 5))
    plt.plot(r, E, label='Effective Energy Density $E(r)$', color='purple')
    plt.axhline(0, color='black', linestyle='--', linewidth=1)
    plt.title("🌀 Negative Energy Shell Stabilizer")
    plt.xlabel("Shell Radius $r$")
    plt.ylabel("Energy Density $E(r)$")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig("output/negative_energy_shell_stabilizer.png")
    plt.show()

    print("✅ Negative Energy Shell Stabilizer plot complete.")
