# simulator/constants.py

import numpy as np

# Universal Physical Constants (SI Units)
h = 6.62607015e-34         # Planck constant (Joule·seconds)
hbar = h / (2 * np.pi)     # Reduced Planck constant (J·s)
c = 299792458              # Speed of light in vacuum (m/s)
epsilon_0 = 8.854187817e-12  # Vacuum permittivity (F/m)
mu_0 = 4 * np.pi * 1e-7    # Vacuum permeability (N/A^2)
G = 6.67430e-11            # Gravitational constant (m^3·kg^-1·s^-2)
k_B = 1.380649e-23         # Boltzmann constant (J/K)

# Quantum Electrodynamic (QED) Constants
alpha = 1 / 137            # Fine-structure constant (dimensionless)
e_charge = 1.602176634e-19 # Elementary charge (C)

# Casimir energy formula: E = - (π² ħ c) / (720 * a³)
casimir_prefactor = - (np.pi**2 * hbar * c) / 720

# Planck Units (for deeper theoretical modules)
planck_length = np.sqrt(hbar * G / c**3)
planck_time = planck_length / c
planck_energy = np.sqrt(hbar * c**5 / G)

# Speed of light (m/s)
C = 299_792_458  

# Solar luminosity (watts)
SOLAR_LUMINOSITY = 3.828e26  

# Solar mass (kg)
SOLAR_MASS = 1.98847e30 