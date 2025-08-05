import numpy as np
import matplotlib.pyplot as plt

def simulate_time_echo_consistency(save_path="output/time_echo_consistency.png"):
    """
    Simulate consistency of quantum time signals after traveling through a wormhole.
    Models how clock echoes deviate and what signal fidelity remains.
    """

    # Simulated time points
    sent_time = np.linspace(0, 1, 500)  # normalized time
    echo_drift = 0.01 * np.sin(40 * sent_time) + np.random.normal(0, 0.002, size=sent_time.shape)
    received_time = sent_time + echo_drift

    plt.figure(figsize=(10, 5))
    plt.plot(sent_time, received_time, label="Received vs Sent Time", color='darkgreen')
    plt.plot(sent_time, sent_time, label="Ideal Echo Line", linestyle='--', color='gray')
    plt.fill_between(sent_time, sent_time, received_time, color='lightgreen', alpha=0.3)

    plt.title("Quantum Clock Time Echo Consistency")
    plt.xlabel("Sent Time (normalized)")
    plt.ylabel("Received Time")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print("🌀 Quantum clock time echo simulation complete.")
