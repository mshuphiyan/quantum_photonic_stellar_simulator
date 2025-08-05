import numpy as np
import matplotlib.pyplot as plt

def visualize_entanglement_drift(save_path="output/entanglement_drift.png"):
    """
    Simulates entangled particle drift across warped spacetime (e.g., wormhole).
    Shows how fidelity drops with distance and warp factor.
    """

    # Simulate 2D space (x = separation, y = fidelity)
    separation = np.linspace(0, 100, 300)
    warp_factor = 1.5 + 0.5 * np.sin(separation / 10)  # mimic warped space fluctuations

    # Fidelity drops due to decoherence + spacetime distortion
    fidelity = np.exp(-separation / 30) * (1 - 0.2 * np.sin(warp_factor))

    plt.figure(figsize=(10, 5))
    plt.plot(separation, fidelity, color="purple", label="Entanglement Fidelity Drift")
    plt.title("Quantum Entanglement Drift in Warped Spacetime")
    plt.xlabel("Separation Distance (arbitrary units)")
    plt.ylabel("Entanglement Fidelity")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print("✅ Quantum entanglement drift visualization complete.")
