import numpy as np
import matplotlib.pyplot as plt

def estimate_casimir_wormhole_balance(plate_gap=1e-6, plate_area=1e-4,  # in meters
                                      echo_energy_map="output/stabilization_bubble_energy.png",
                                      save_path="output/casimir_wormhole_balance.png"):
    """
    Compare Casimir negative energy to wormhole reactivation needs
    """
    # Casimir energy per unit area between plates:
    hbar = 1.0545718e-34
    c = 3e8
    a = plate_gap
    energy_density = - (np.pi**2 * hbar * c) / (720 * a**4)  # J/m^3

    # Total Casimir energy over area
    volume = a * plate_area
    casimir_energy_total = energy_density * volume  # in joules

    # Simulate the wormhole energy requirement (arbitrary units)
    time = np.linspace(0, 100, 1000)
    required_energy = np.zeros_like(time)
    echo_points = [20, 50, 80]
    for pt in echo_points:
        required_energy += 1e5 * np.exp(-0.5 * ((time - pt) / 5)**2)

    # Normalize to arbitrary units = joules for comparison
    max_required = np.max(required_energy)
    scaling_factor = abs(casimir_energy_total) / max_required
    required_energy_joules = required_energy * scaling_factor

    plt.figure(figsize=(10,5))
    plt.plot(time, required_energy_joules, label="Required Wormhole Reopening Energy", color='purple')
    plt.hlines(abs(casimir_energy_total), 0, 100, label="Casimir Energy Available", color='green', linestyle='--')
    plt.title("Can Casimir Energy Support Wormhole Reactivation?")
    plt.xlabel("Quantum Time")
    plt.ylabel("Energy (Joules)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

    print(f"🔗 Casimir-Wormhole Energy Estimator plotted.\n📉 Total Casimir Energy Available: {casimir_energy_total:.2e} J")
