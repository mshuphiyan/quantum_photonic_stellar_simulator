# simulator/squeezed_vacuum.py

import numpy as np
import matplotlib.pyplot as plt
from qutip import basis, squeeze, wigner, Qobj

def generate_squeezed_vacuum_state(r: float, theta: float, dim: int = 30) -> Qobj:
    """
    Generate a squeezed vacuum state.

    Args:
        r (float): Squeezing parameter.
        theta (float): Squeezing angle.
        dim (int): Hilbert space dimension.

    Returns:
        Qobj: Squeezed vacuum state.
    """
    vacuum = basis(dim, 0)
    squeezed_state = squeeze(dim, r * np.exp(1j * theta)) * vacuum
    return squeezed_state

def plot_wigner_distribution(state: Qobj, x_range=(-5, 5), y_range=(-5, 5), resolution=200):
    """
    Plot the Wigner distribution of the given quantum state.

    Args:
        state (Qobj): A quantum state (density matrix or ket).
        x_range (tuple): Range of x-axis for Wigner plot.
        y_range (tuple): Range of y-axis for Wigner plot.
        resolution (int): Grid resolution.
    """
    x = np.linspace(*x_range, resolution)
    y = np.linspace(*y_range, resolution)
    W = wigner(state, x, y)

    plt.figure(figsize=(6, 5))
    plt.contourf(x, y, W, 100, cmap='RdBu_r')
    plt.xlabel('q')
    plt.ylabel('p')
    plt.title('Wigner Distribution of Squeezed Vacuum State')
    plt.colorbar(label='Wigner Function')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("output/squeezed_vacuum_wigner.png")
    plt.show()
