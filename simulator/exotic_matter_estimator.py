import numpy as np
import matplotlib.pyplot as plt

def estimate_exotic_matter(b0=1.0, throat_radius=1.0, casimir_density=-1e5, shell_thickness=1.0,
                           save_path="output/exotic_matter_density_map.png"):
    r = np.linspace(throat_radius, throat_radius + shell_thickness, 500)
    
    # Casimir-like energy density approximation (negative near throat)
    rho = casimir_density * np.exp(-(r - throat_radius)**2 / 0.01)

    # Null energy condition violation estimator: NEC ~ rho + pr (assuming pr ≈ -rho near throat)
    nec_violation = rho + (-rho)  # Near-zero in ideal case, tweak this model as needed
    total_exotic_energy = np.trapz(rho * 4 * np.pi * r**2, r)

    # Plotting
    plt.figure(figsize=(8, 6))
    plt.plot(r, rho, label="Negative Energy Density ρ(r)")
    plt.axhline(0, color='gray', linestyle='--')
    plt.fill_between(r, rho, 0, where=(rho < 0), color='purple', alpha=0.4)
    plt.title("Exotic Matter Distribution Near Wormhole Throat")
    plt.xlabel("Radial Distance from Throat (r)")
    plt.ylabel("Energy Density ρ(r)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

    return total_exotic_energy
