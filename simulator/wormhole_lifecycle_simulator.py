# simulator/wormhole_lifecycle_simulator.py

import numpy as np
import matplotlib.pyplot as plt
import os

output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# --- Stage 1: Wormhole Creation (Negative Energy Shell) ---
def simulate_wormhole_creation():
    r = np.linspace(0.1, 2, 400)
    negative_energy_density = -1 / (r**4)

    plt.figure(figsize=(6, 4))
    plt.plot(r, negative_energy_density, color="purple", lw=2)
    plt.title("Negative Energy Shell (Casimir Collapse)")
    plt.xlabel("Radius (Planck units)")
    plt.ylabel("Energy Density")
    plt.grid(True)
    plt.tight_layout()
    path = os.path.join(output_dir, "wormhole_geometry_distortion.png")
    plt.savefig(path)
    plt.close()

# --- Stage 2: Earth Push with Shkadov Thrust ---
def simulate_earth_push():
    time = np.linspace(0, 10, 300)
    mass_earth = 5.97e24  # kg
    thrust = 1e9  # Newtons
    acc = thrust / mass_earth
    dist = 0.5 * acc * time**2
    energy_used = 0.5 * mass_earth * (acc * time)**2

    plt.figure(figsize=(6, 4))
    plt.plot(time, energy_used / 1e18, color="orange")
    plt.title("Energy Used to Push Earth with Shkadov Thrust")
    plt.xlabel("Time (s)")
    plt.ylabel("Energy (10^18 J)")
    plt.grid(True)
    plt.tight_layout()
    path = os.path.join(output_dir, "earth_wormhole_transit_energy_chart.png")
    plt.savefig(path)
    plt.close()

# --- Stage 3: Collapse and Quantum Time Echo ---
def simulate_time_echo():
    time = np.linspace(0, 10, 300)
    collapse_intensity = np.exp(-((time - 5)**2) / 0.5)
    echo_signal = np.sin(10 * time) * np.exp(-0.5 * (time - 5)**2)

    plt.figure(figsize=(6, 4))
    plt.plot(time, collapse_intensity, label="Collapse Event", color="black")
    plt.plot(time, echo_signal, label="Quantum Echo", color="cyan")
    plt.title("Collapse vs. Time Echo Signal")
    plt.xlabel("Time (arbitrary units)")
    plt.ylabel("Signal Strength")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    path = os.path.join(output_dir, "collapse_vs_signal_echo.png")
    plt.savefig(path)
    plt.close()

# --- Final Timeline Plot ---
def simulate_lifecycle_timeline():
    events = ["Casimir Collapse", "Wormhole Formation", "Shkadov Push", "Time Echo", "Collapse"]
    times = [1, 2, 4, 6, 8]

    plt.figure(figsize=(8, 1.5))
    for t, label in zip(times, events):
        plt.axvline(t, color="gray", linestyle="--")
        plt.text(t, 0.5, label, rotation=45, ha="right", va="bottom")

    plt.title("Wormhole Lifecycle Timeline")
    plt.yticks([])
    plt.xticks(range(11))
    plt.tight_layout()
    path = os.path.join(output_dir, "wormhole_lifecycle_timeline.png")
    plt.savefig(path)
    plt.close()

# --- Main Simulation Runner ---
def run_all():
    print("Running: Wormhole Lifecycle Simulation")
    simulate_wormhole_creation()
    simulate_earth_push()
    simulate_time_echo()
    simulate_lifecycle_timeline()
    print("✅ Lifecycle simulation complete. Plots saved to 'output/'")

# if __name__ == "__main__":
#     run_all()
