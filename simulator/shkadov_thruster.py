# simulator/shkadov_thruster.py

import numpy as np
import matplotlib.pyplot as plt
from simulator.constants import C, SOLAR_LUMINOSITY, SOLAR_MASS

def simulate_shkadov_thruster(
    star_mass=SOLAR_MASS,              # in kg
    mirror_radius_km=100000,           # 100,000 km radius
    reflectivity=1.0,
    years=1000
):
    # Convert radius to meters
    R = mirror_radius_km * 1e3

    # Area of semi-circle (assuming hemispherical mirror for Shkadov Thruster)
    A = 0.5 * np.pi * R**2

    # Photon momentum flux = Power / c
    F = 2 * reflectivity * (SOLAR_LUMINOSITY * A / (4 * np.pi * (1.5e11)**2)) / C  # 1.5e11m ≈ 1 AU

    # Acceleration = F / M
    a = F / star_mass  # in m/s²

    # Time array in seconds
    t = np.linspace(0, years * 365.25 * 24 * 3600, 1000)
    displacement = 0.5 * a * t**2  # d = ½at²

    return t / (365.25 * 24 * 3600), displacement / 1e3  # return time in years, displacement in km


def plot_shkadov_displacement():
    t, displacement = simulate_shkadov_thruster()

    plt.figure(figsize=(10, 6))
    plt.plot(t, displacement, color='orange', linewidth=2)
    plt.title("🌞 Shkadov Thruster: Stellar Displacement Over Time")
    plt.xlabel("Time (years)")
    plt.ylabel("Displacement (km)")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("output/shkadov_thruster_trajectory.png")
    plt.show()
