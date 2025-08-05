# simulator/casimir_effect.py

import numpy as np
from .constants import casimir_prefactor


def casimir_energy_density(a: float) -> float:
    """
    Compute the Casimir energy density per unit area between two parallel plates.

    Parameters:
    a (float): Distance between the plates (in meters)

    Returns:
    float: Energy per unit area (Joules per square meter)
    """
    if a <= 0:
        raise ValueError("Plate separation 'a' must be positive and non-zero.")
    return casimir_prefactor / (a**3)


def casimir_pressure(a: float) -> float:
    """
    Compute the Casimir pressure (force per unit area) between two parallel plates.

    Parameters:
    a (float): Distance between the plates (in meters)

    Returns:
    float: Pressure in Pascals (N/m²)
    """
    return -3 * casimir_energy_density(a)  # dE/da = -3E/a


def generate_pressure_curve(start=1e-9, end=1e-7, num_points=100):
    """
    Generate an array of distances and corresponding Casimir pressures.

    Parameters:
    min_distance (float): Minimum separation (in meters)
    max_distance (float): Maximum separation (in meters)
    points (int): Number of data points

    Returns:
    tuple: (distances, pressures)
    """
    distances = np.linspace(start, end, num_points)
    pressures = [casimir_pressure(d) for d in distances]
    return distances, pressures
