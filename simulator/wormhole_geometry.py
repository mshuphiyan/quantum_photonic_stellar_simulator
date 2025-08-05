import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def generate_embedding_diagram(b0=1.0, r_min=1.01, r_max=10, points=500, save_path="output/wormhole_embedding_diagram.png"):
    r = np.linspace(r_min, r_max, points)
    b_r = b0**2 / r  # shape function for Morris-Thorne wormhole

    # Avoid invalid values inside the sqrt
    safe = r > b_r
    r = r[safe]
    b_r = b_r[safe]
    
    z = np.cumsum(np.sqrt(r / (r - b_r)) * (r[1] - r[0]))  # numerical integration

    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection='3d')

    theta = np.linspace(0, 2*np.pi, len(r))
    R, T = np.meshgrid(r, theta)
    Z = np.tile(z, (len(theta), 1))

    X = R * np.cos(T)
    Y = R * np.sin(T)

    ax.plot_surface(X, Y, Z, cmap='plasma', edgecolor='none', alpha=0.9)
    ax.set_title("Wormhole Embedding Diagram")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")

    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
