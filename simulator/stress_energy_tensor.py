import numpy as np
import matplotlib.pyplot as plt

def simulate_stress_energy_tensor(grid_size=100, throat_radius=10):
    x = np.linspace(-20, 20, grid_size)
    y = np.linspace(-20, 20, grid_size)
    X, Y = np.meshgrid(x, y)
    R = np.sqrt(X**2 + Y**2)

    # Simulated exotic matter distribution (negative energy density near the throat)
    rho = -np.exp(-((R / throat_radius)**2))  # negative near center

    # Radial pressure: opposite in sign to rho
    pr = np.exp(-((R / throat_radius)**2)) * 0.5

    # Tangential pressure: stress in orthogonal directions
    pt = -0.5 * pr

    return X, Y, rho, pr, pt

def plot_stress_energy_tensor(X, Y, rho, pr, pt, save_path="output/stress_energy_tensor.png"):
    fig, axs = plt.subplots(1, 3, figsize=(18, 5))

    axs[0].set_title("Energy Density (ρ)")
    im0 = axs[0].imshow(rho, extent=[-20, 20, -20, 20], origin='lower', cmap='coolwarm')
    fig.colorbar(im0, ax=axs[0])

    axs[1].set_title("Radial Pressure (pᵣ)")
    im1 = axs[1].imshow(pr, extent=[-20, 20, -20, 20], origin='lower', cmap='viridis')
    fig.colorbar(im1, ax=axs[1])

    axs[2].set_title("Tangential Pressure (pₜ)")
    im2 = axs[2].imshow(pt, extent=[-20, 20, -20, 20], origin='lower', cmap='plasma')
    fig.colorbar(im2, ax=axs[2])

    for ax in axs:
        ax.set_xlabel("x")
        ax.set_ylabel("y")

    plt.suptitle("🧪 Stress-Energy Tensor Components (Exotic Matter Distribution)", fontsize=16)
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
