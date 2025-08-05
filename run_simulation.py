# run_simulation.py

import os
import sys
import traceback

from simulator.negative_energy_shell import plot_negative_energy_shell_stabilizer
from simulator.wormhole_lifecycle_simulator import run_all

def run_simulation_step(name, fn):
    print(f"\n🔹 Running: {name}")
    try:
        fn()
        print(f"✅ Completed: {name}")
    except Exception as e:
        print(f"❌ Error in {name}:\n{e}")
        traceback.print_exc()

# -------------------- Step 1: Casimir Effect --------------------

def run_casimir_effect():
    from simulator.casimir_effect import generate_pressure_curve
    import matplotlib.pyplot as plt

    distances, pressures = generate_pressure_curve(start=1e-9, end=1e-7)
    
    plt.figure()
    plt.plot(distances * 1e9, pressures)
    plt.xlabel("Plate Distance (nm)")
    plt.ylabel("Casimir Pressure (N/m²)")
    plt.title("Casimir Effect Pressure vs Distance")
    plt.grid(True)
    os.makedirs("output", exist_ok=True)
    plt.tight_layout()
    plt.savefig("output/casimir_pressure_curve.png")
    plt.show()

# -------------------- Step 2: Squeezed Vacuum --------------------

def run_squeezed_vacuum():
    from simulator.squeezed_vacuum import generate_squeezed_vacuum_state, plot_wigner_distribution
    
    r = 1.0
    theta = 0.0
    state = generate_squeezed_vacuum_state(r, theta)
    plot_wigner_distribution(state)

# -------------------- Step 3: Shkadov Thruster --------------------

def run_shkadov_thruster():
    from simulator.shkadov_thruster import plot_shkadov_displacement
    print("Running: Shkadov Thruster")
    plot_shkadov_displacement()

# -------------------- Step 4: Quantum Clock Beacon --------------------

def run_quantum_clock_beacon():
    from simulator.quantum_clock_beacon import plot_quantum_beacon_fidelity
    print("Running: Quantum Clock Beacon")
    plot_quantum_beacon_fidelity()

# -------------------- Step 5: Negative Energy Shell Stabilizer --------------------

def run_negative_energy_shell():
    print("Running: Negative Energy Shell Stabilizer")
    plot_negative_energy_shell_stabilizer()

# -------------------- Step 6: Stress-Energy Tensor --------------------

def run_stress_energy_tensor():
    from simulator.stress_energy_tensor import simulate_stress_energy_tensor, plot_stress_energy_tensor
    X, Y, rho, pr, pt = simulate_stress_energy_tensor()
    plot_stress_energy_tensor(X, Y, rho, pr, pt)

# -------------------- Step 7: wormhole Geometry Embedding ---------------------

def run_wormhole_embedding():
    from simulator.wormhole_geometry import generate_embedding_diagram
    print("Running: Wormhole Geometry Embedding")
    generate_embedding_diagram()

# -------------------- Step 8: Exotic Matter Estimator ---------------------
def run_exotic_matter_estimator():
    from simulator.exotic_matter_estimator import estimate_exotic_matter
    print("Running: Exotic Matter Estimator")
    total_exotic = estimate_exotic_matter()
    print(f"💡 Estimated Exotic Negative Energy: {total_exotic:.2e} J (Joules)")

# -------------------- Step 9: Entanglement-Guided Navigator ---------------------

def run_entanglement_navigator():
    from simulator.entanglement_navigator import simulate_quantum_beacon
    print("Running: Entanglement-Guided Recovery")
    echo_points = simulate_quantum_beacon()
    print(f"🛰️ Echo pulses detected at quantum time points: {echo_points}")

# -------------------- Step 10: EWormhole Stabilization Bubble ---------------------

def run_stabilization_bubble():
    from simulator.stabilization_bubble import simulate_stabilization_bubble
    print("Running: Wormhole Re-Stabilization Bubble")
    simulate_stabilization_bubble()

# -------------------- Step 11: Casimir-Wormhole Energy Estimator ---------------------

def run_casimir_wormhole_estimator():
    from simulator.casimir_wormhole_estimator import estimate_casimir_wormhole_balance
    print("Running: Casimir-Wormhole Combined Energy Estimator")
    estimate_casimir_wormhole_balance()

# -------------------- Step 12: Earth Wormhole Round Trip ---------------------
def run_earth_wormhole_transfer():
    from simulator.earth_wormhole_transfer import simulate_earth_wormhole_transfer
    print("Earth Wormhole Round Trip")
    simulate_earth_wormhole_transfer()

# -------------------- Step 13: Quantum Entanglement Drift ---------------------
def run_entanglement_drift():
    from simulator.entanglement_drift_visualizer import visualize_entanglement_drift
    print("Running: Entanglement Drift Simulation")
    visualize_entanglement_drift()

# -------------------- Step 14: Time Echo Consistency ---------------------
def run_time_echo_consistency():
    from simulator.time_echo_consistency import simulate_time_echo_consistency
    print("Running: Time Echo Consistency Simulation")
    simulate_time_echo_consistency()

# -------------------- Step 15: Collapse Visualizer ---------------------

def run_entanglement_collapse():
    from simulator.entanglement_collapse_visualizer import simulate_entanglement_collapse
    print("Running: Entanglement Collapse Visualizer")
    simulate_entanglement_collapse()

# -------------------- Step 16: Cosmic Brain Map ---------------------
def run_cosmic_brain():
    from simulator.cosmic_brain_map import generate_cosmic_brain, plot_cosmic_brain
    print("Running: Cosmic Brain Map")
    G, pos = generate_cosmic_brain()
    plot_cosmic_brain(G, pos)

# -------------------- Main --------------------

if __name__ == "__main__":
    print("\n🚀 Quantum-Photonic Stellar Propulsion Simulator — MASTER RUNNER")

    run_simulation_step("Casimir Effect Simulation", run_casimir_effect)
    run_simulation_step("Squeezed Vacuum + Wigner Plot", run_squeezed_vacuum)
    run_simulation_step("Shkadov Thruster", run_shkadov_thruster)
    run_simulation_step("Quantum Clock Beacon", run_quantum_clock_beacon)
    run_simulation_step("Negative Energy Shell Stabilizer", run_negative_energy_shell)
    run_simulation_step("🧪 Stress-Energy Tensor", run_stress_energy_tensor)
    run_simulation_step("Wormhole Geometry Embedding", run_wormhole_embedding)
    run_simulation_step("Exotic Matter Estimator", run_exotic_matter_estimator)
    run_simulation_step("Entanglement-Guided Navigator", run_entanglement_navigator)
    run_simulation_step("Wormhole Stabilization Bubble", run_stabilization_bubble)
    run_simulation_step("Casimir-Wormhole Energy Estimator", run_casimir_wormhole_estimator)
    run_simulation_step("Earth Wormhole Round Trip", run_earth_wormhole_transfer)
    run_simulation_step("Quantum Entanglement Drift", run_entanglement_drift)
    run_simulation_step("Time Echo Consistency", run_time_echo_consistency)
    run_simulation_step("Collapse Visualizer", run_entanglement_collapse)
    run_simulation_step("Cosmic Brain Map", run_cosmic_brain)

    print("🚀 Starting Full Wormhole Lifecycle Simulation")
    run_all()

    print("\n🏁 All simulations completed.\n")
