"""Shared by the figures of the data lab of F1, Chapter 1: the length k_B T/(viscosity D) of water."""

from _f1_01 import KB, viscosity


def hidden_length(t, d):
    """k_B T / (viscosity times D) in nm, for t in °C and D in 1e-9 m²/s."""
    return KB * (t + 273.15) / (viscosity(t) * d * 1e-9) * 1e9


# Self-diffusion of water that stays liquid below 0 °C, and three points above it: K and 1e-9 m²/s, with 5 percent (Gillen 1972,
# Table 6 of [dietrich2018]).
COLD = {254.0: 0.438, 255.8: 0.477, 258.7: 0.553, 261.5: 0.633, 263.7: 0.700, 273.5: 1.05, 285.3: 1.58, 298.2: 2.23}
