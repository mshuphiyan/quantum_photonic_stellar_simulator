import numpy as np
import matplotlib.pyplot as plt

def simulate_quantum_beacon(total_time=100, collapse_rate=0.01, noise=0.005,
                             save_path="output/quantum_beacon_fidelity_echo.png"):

    time = np.linspace(0, total_time, 1000)
    
    # Simulate entanglement fidelity decay with occasional collapse pulses
    fidelity = np.exp(-collapse_rate * time) + np.random.normal(0, noise, size=time.shape)
    
    # Artificial recovery pulses (indicating Earth detecting collapse event)
    echo_signal = np.zeros_like(time)
    echo_points = [200, 500, 800]
    for point in echo_points:
        echo_signal[point-5:point+5] = 0.6 * np.exp(-0.1 * np.abs(np.arange(-5,5)))

    combined = fidelity + echo_signal

    # Plot
    plt.figure(figsize=(10, 5))
    plt.plot(time, combined, label="Quantum Beacon Fidelity")
    plt.axvline(x=echo_points[0]/10, color='orange', linestyle='--', label='Collapse Echo')
    plt.title("Quantum Entanglement Beacon Echo Over Time")
    plt.xlabel("Time (quantum-clock units)")
    plt.ylabel("Fidelity / Echo Signal")
    plt.grid(True)
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

    return echo_points
