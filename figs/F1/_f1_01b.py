"""Shared by the figures of the two labs of F1, Chapter 1: the length k_B T/(viscosity D) of water, and the strip in a cup."""

import math

from _f1_01 import KB, viscosity


def hidden_length(t, d):
    """k_B T / (viscosity times D) in nm, for t in °C and D in 1e-9 m²/s."""
    return KB * (t + 273.15) / (viscosity(t) * d * 1e-9) * 1e9


# Self-diffusion of water that stays liquid below 0 °C, and three points above it: K and 1e-9 m²/s, with 5 percent (Gillen 1972,
# Table 6 of [dietrich2018]).
COLD = {254.0: 0.438, 255.8: 0.477, 258.7: 0.553, 261.5: 0.633, 263.7: 0.700, 273.5: 1.05, 285.3: 1.58, 298.2: 2.23}

# The strip of coffee filter. dx/dt = (A/2)(1/x - 1/TOP): the pull of the surface over the brake of the wet paper, less the weight. A is
# the value that three filter papers of [murthy2025] would have with water (7, 15 and 28 mm²/s), the middle one; TOP is the height at
# which the weight of the water stops the front in pores of 64 µm. RUN is one simulated run: mm and s, with an error of up to 1 s.
A, TOP = 15.0, 230.0
RUN = {10: 6, 20: 29, 30: 67, 40: 120, 50: 196, 60: 293}


def climb_time(x):
    """The time in s at which the front is at x mm."""
    return -2 / A * (TOP * x + TOP * TOP * math.log(1 - x / TOP))


def front(t):
    """The height of the front in mm at the time t in s, by halving."""
    low, high = 0.0, TOP * 0.999
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if climb_time(mid) < t else (low, mid)
    return low
