import numpy as np
import matplotlib.pyplot as plt

def simulate_entanglement_collapse(save_path="output/entanglement_collapse.png"):
    """
    Simulate when and how entangled particle collapses are observed on Earth vs. wormhole side.
    Models signal drift, fidelity loss, and detection offset.
    """

    time = np.linspace(0, 1, 500)

    # Earth measurement: smooth detection pulses
    earth_collapse_signal = np.exp(-((time - 0.4) ** 2) / (2 * 0.01)) + \
                            np.exp(-((time - 0.8) ** 2) / (2 * 0.005))

    # Wormhole side collapse: delayed and noisy
    wormhole_collapse_signal = np.exp(-((time - 0.42) ** 2) / (2 * 0.015)) + \
                               np.exp(-((time - 0.83) ** 2) / (2 * 0.008)) + \
                               np.random.normal(0, 0.02, size=time.shape)

    plt.figure(figsize=(10, 5))
    plt.plot(time, earth_collapse_signal, label="Earth Detector", linewidth=2, color="blue")
    plt.plot(time, wormhole_collapse_signal, label="Wormhole Side", linewidth=2, color="crimson")
    plt.fill_between(time, earth_collapse_signal, wormhole_collapse_signal, color="purple", alpha=0.2)

    plt.title("Entanglement Collapse Detection: Earth vs Wormhole")
    plt.xlabel("Normalized Time")
    plt.ylabel("Collapse Signal Amplitude")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print("📉 Entanglement collapse visualization complete.")
