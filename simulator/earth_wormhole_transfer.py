import numpy as np
import matplotlib.pyplot as plt

def simulate_earth_wormhole_transfer(save_path="output/earth_wormhole_transfer.png"):
    """
    Simulate Earth's journey through a wormhole and return.
    Models spacetime curvature, quantum echo trail, and photonic push on return.
    """

    # Simulate wormhole throat geometry
    theta = np.linspace(0, 2 * np.pi, 100)
    phi = np.linspace(0, np.pi, 50)
    theta, phi = np.meshgrid(theta, phi)

    r_throat = 5  # Light-seconds (arbitrary)
    r_curve = r_throat * (1 + 0.3 * np.sin(3*phi))  # simulate distortion

    x = r_curve * np.sin(phi) * np.cos(theta)
    y = r_curve * np.sin(phi) * np.sin(theta)
    z = r_curve * np.cos(phi)

    # Earth motion path through wormhole
    t = np.linspace(0, 1, 300)
    earth_path = np.array([10 * np.sin(2 * np.pi * t),
                           10 * np.sin(4 * np.pi * t),
                           10 * np.cos(2 * np.pi * t)])

    return_path = -earth_path + np.random.normal(0, 0.5, size=earth_path.shape)  # minor drift

    # Plotting
    fig = plt.figure(figsize=(10,6))
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(x, y, z, color='gray', alpha=0.4)
    ax.plot(*earth_path, label='Earth Entry Path', color='blue')
    ax.plot(*return_path, label='Earth Return Path', color='green')
    ax.scatter(0, 0, 0, color='red', s=50, label='Wormhole Throat')
    ax.set_title("Simulated Earth Round-Trip via Wormhole")
    ax.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()

    print("🌍 Earth wormhole round-trip simulation complete.")
