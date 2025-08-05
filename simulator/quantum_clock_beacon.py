# simulator/quantum_clock_beacon.py

import numpy as np
import matplotlib.pyplot as plt
from qutip import basis, mesolve, sigmaz, qeye, tensor

def simulate_quantum_clock_beacon(T=10, steps=200):
    # Initial entangled state |ψ⟩ = (|01⟩ - |10⟩) / √2
    psi0 = (tensor(basis(2,0), basis(2,1)) - tensor(basis(2,1), basis(2,0))).unit()

    # Time vector
    tlist = np.linspace(0, T, steps)

    # Hamiltonian with slight mismatch (one "clock" experiences timeline drift)
    omega_earth = 1.0   # base frequency
    omega_traveler = 1.02  # altered due to gravitational time dilation

    H_earth = 0.5 * omega_earth * sigmaz()
    H_traveler = 0.5 * omega_traveler * sigmaz()
    H_total = tensor(H_earth, qeye(2)) + tensor(qeye(2), H_traveler)

    # Time evolution
    result = mesolve(H_total, psi0, tlist, [], [])

    # Fidelity with original entangled state
    fidelities = [abs((psi0.dag() * state)[0,0])**2 for state in result.states]

    return tlist, fidelities


def plot_quantum_beacon_fidelity():
    t, fidelity = simulate_quantum_clock_beacon()

    plt.figure(figsize=(10,6))
    plt.plot(t, fidelity, label="Fidelity Over Time", color='cyan', linewidth=2)
    plt.title("🕰 Quantum Beacon: Timeline Drift via Entangled Clocks")
    plt.xlabel("Time")
    plt.ylabel("Fidelity (Overlap with Initial State)")
    plt.grid(True)
    plt.ylim(0, 1.05)
    plt.tight_layout()
    plt.legend()
    plt.savefig("output/quantum_clock_beacon_fidelity.png")
    plt.show()
