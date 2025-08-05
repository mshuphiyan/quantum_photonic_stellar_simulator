import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

def generate_cosmic_brain(num_nodes=50, connection_prob=0.08):
    np.random.seed(42)
    G = nx.Graph()

    positions = {}
    for i in range(num_nodes):
        x, y, z = np.random.uniform(-1, 1, 3)
        G.add_node(i, pos=(x, y, z))
        positions[i] = (x, y, z)

    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            if np.random.rand() < connection_prob:
                G.add_edge(i, j, weight=np.random.rand())

    return G, positions

def plot_cosmic_brain(G, positions, save_path="output/cosmic_brain_map.png"):
    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    for (i, j) in G.edges():
        x = [positions[i][0], positions[j][0]]
        y = [positions[i][1], positions[j][1]]
        z = [positions[i][2], positions[j][2]]
        ax.plot(x, y, z, c='purple', alpha=0.4)

    xs, ys, zs = zip(*positions.values())
    ax.scatter(xs, ys, zs, c='cyan', s=40, label='Galaxies/Neurons')

    ax.set_title("🧠 Cosmic Brain Map - Galaxy Neural Network")
    ax.set_axis_off()
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print("🧠 Cosmic Brain Map saved.")
