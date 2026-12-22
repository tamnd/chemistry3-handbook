"""Shared by the figures of the home lab of P1, Chapter 14: the shape of a dome of liquid on a coin, and simulated readings.

No person has done the lab yet. The dome is the solution of the law of Laplace for a round drop that holds on to the rim.
The two liquids A and B of the readings do not exist, and their scatter is random numbers with a fixed seed.
"""

import math
import random

G = 9.81
WATER = (0.07197, 997.0)                                # N/m and kg/m^3, at 25 °C
RIM = 12.0                                              # mm, the radius of the coin


def _dome(apex, stop, liquid, step=0.01):
    """The curve from the top down, in mm, until its slope is `stop`. `apex` is the curvature at the top."""
    c = liquid[1] * G / liquid[0] * 1e-6                # 1/mm^2
    r, z, phi, line = 1e-6, 0.0, 0.0, [(0.0, 0.0)]

    def bend(r, z, phi):
        return 2 * apex + c * z - (math.sin(phi) / r if r > 1e-3 else apex)

    while phi < stop and r < 60:
        mid = phi + bend(r, z, phi) * step / 2
        k = bend(r + math.cos(phi) * step / 2, z + math.sin(phi) * step / 2, mid)
        r, z, phi = r + math.cos(mid) * step, z + math.sin(mid) * step, phi + k * step
        line.append((r, z))
    return line


def dome(degrees, liquid=WATER, rim=RIM):
    """The half profile [(radius, height above the coin)] of the dome that meets the rim at this angle."""
    low, high = 1e-9, 2.0
    for _ in range(48):
        mid = math.sqrt(low * high)
        low, high = (mid, high) if _dome(mid, math.radians(degrees), liquid, 0.02)[-1][0] > rim else (low, mid)
    line = _dome(high, math.radians(degrees), liquid)
    top = line[-1][1]
    return [(r, top - z) for r, z in line]


def volume(line):
    """The volume under a profile, in mL."""
    return sum(math.pi * ((r0 + r1) / 2) ** 2 * (z0 - z1) for (r0, z0), (r1, z1) in zip(line, line[1:])) / 1000


DROP = {"A": 0.050, "B": 0.020}                         # g, one drop
BREAK = {"A": 1.25, "B": 0.70}                          # g, the mass at which the dome runs over
_chance = random.Random(14)
TWENTY = {k: round(20 * m * (1 + _chance.gauss(0, 0.02)), 2) for k, m in DROP.items()}
RUNS = {k: [int(BREAK[k] * (1 + _chance.gauss(0, 0.08)) / DROP[k]) for _ in range(5)] for k in DROP}
MEAN = {k: sum(v) / 5 for k, v in RUNS.items()}
MASS = {k: MEAN[k] * TWENTY[k] / 20 for k in DROP}
