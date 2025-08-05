import numpy as np
import matplotlib.pyplot as plt

def simulate_stabilization_bubble(echo_points=[200, 500, 800],
                                   uncertainty=5,
                                   energy_per_unit=1e5,
                                   save_path="output/stabilization_bubble_energy.png"):
    """
    Simulate the exotic negative energy needed to reopen the wormhole
    at each detected echo point, considering quantum timing uncertainty.
    """

    time = np.linspace(0, 100, 1000)
    total_energy = np.zeros_like(time)

    for point in echo_points:
        pulse_center = point / 10  # convert to time scale
        bubble = energy_per_unit * np.exp(-0.5 * ((time - pulse_center)/uncertainty)**2)
        total_energy += bubble

    plt.figure(figsize=(10,5))
    plt.plot(time, total_energy, color='purple', linewidth=2)
    plt.title("Exotic Negative Energy Needed to Reopen Wormhole")
    plt.xlabel("Quantum Time (units)")
    plt.ylabel("Negative Energy (arbitrary units)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

    print("🧪 Wormhole Stabilization Bubble simulated and saved.")
