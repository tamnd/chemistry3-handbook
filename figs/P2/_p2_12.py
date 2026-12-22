"""Shared by the figures of P2, Chapter 12: the colours, the drop on iron, and the numbers of sections 1 and 2.

The oxygen in the drop is an exact solution. A long drop has a round section with the contact angle ANGLE and the half
width A. All oxygen that reaches the metal reacts there, and the surface to the air stays full. Then the concentration at
a point is c = c_s (pi - s) / ANGLE, where s is the angle under which the point sees the two rims. On the metal s is pi and
c is 0; on the arc s is pi - ANGLE and c is c_s. The flow into the metal at the place x is the one through a flat layer of
the thickness h = ANGLE (A^2 - x^2) / (2 A). Each number that the text gives is checked here with an `assert`.
"""

import math

from _p2_11 import ELECTRON, electron, glass, liquid, plate  # noqa: F401

from chb.figlib import BACK, tint
from chb.figlib import elements as el

IRON = "#8A9097"          # iron and steel as a plate
RUST = "#B4561F"
WATER = "#7DB4DC"
OXYGEN = el.colour("O")
ZINC, COPPER, TIN = "#6F8FAF", el.colour("Cu"), "#C9C2AE"

F, GAS, T = 96485.33212, 8.314462618, 298.15
M_FE, M_O, M_H = 55.845, 15.999, 1.008

# ---------------------------------------------------------------------------- potentials, from thermo/nbs270.yaml (kJ/mol)
DFG = {"Mg": (-454.8, 2), "Al": (-485.0, 3), "Zn": (-147.03, 2), "Fe": (-78.90, 2), "Sn": (-27.2, 2), "Cu": (65.49, 2)}
E0 = {m: 1000 * g / (z * F) for m, (g, z) in DFG.items()}
assert [round(E0[m], 2) for m in ("Mg", "Al", "Zn", "Fe", "Sn", "Cu")] == [-2.36, -1.68, -0.76, -0.41, -0.14, 0.34]
assert round(E0["Fe"] - E0["Zn"], 3) == 0.353 and round(E0["Fe"], 3) == -0.409 and round(E0["Zn"], 3) == -0.762
PH = 2.302585093 * GAS * T / F
O2_7, H_7 = 1.229 - 7 * PH, -7 * PH
assert round(O2_7, 3) == 0.815 and round(H_7, 3) == -0.414 and round(O2_7 - E0["Fe"], 2) == 1.22

# ---------------------------------------------------------------------------- oxygen in water
D_O2 = 2.0e-9                                                                # m2/s, at 25 C (Han and Bartels 1996)
C_S = math.exp(-16400 / (GAS * T)) * 0.2095 * (1.01325 - 0.0317)             # mol/L, NBS and air that is moist
assert round(C_S * 1000, 2) == 0.28


def through(h):
    """The oxygen that crosses a layer of the thickness h (m), in mol/(m2 s), and its current in A/m2."""
    j = D_O2 * 0.28 / h
    return j, 4 * F * j


assert round(through(1e-3)[0] * 1e7, 1) == 5.6 and round(through(1e-3)[1], 2) == 0.22
LOSS = through(1e-3)[1] / (2 * F) * M_FE / 7.874e6 * 365.25 * 86400 * 1e6    # micrometres of iron in a year
assert round(LOSS, -1) == 250
assert round((1e-3) ** 2 / (2 * D_O2)) == 250 and round((1e-4) ** 2 / (2 * D_O2), 1) == 2.5                  # s

# ---------------------------------------------------------------------------- rust
assert round(1.5 * M_O / M_FE, 2) == 0.43 and round((M_FE + 2 * M_O + M_H) / M_FE, 2) == 1.59

# ---------------------------------------------------------------------------- the drop
A, ANGLE = 4.0, math.radians(45)                                             # mm; a drop of about 44 microlitres
TALL = A * math.tan(ANGLE / 2)
assert round(TALL, 2) == 1.66
assert round(math.pi * TALL * (3 * A * A + TALL * TALL) / 6) == 44


def oxygen(x, y):
    """The concentration at (x, y), as a part of the one at the surface."""
    s = math.atan2(A - x, y) + math.atan2(A + x, y)
    return (math.pi - s) / ANGLE


def layer(x):
    """The flat layer (mm) that lets as much oxygen through as the drop does at the place x."""
    return ANGLE * (A * A - x * x) / (2 * A)


def _test():
    r = A / math.sin(ANGLE)
    for k in range(1, 8):                                                    # on the arc c is 1, on the metal 0
        a = ANGLE * (k / 4 - 1)
        assert abs(oxygen(r * math.sin(a), r * math.cos(a) - r * math.cos(ANGLE)) - 1) < 1e-9
    d = 1e-3
    for x, y in ((0, 0.6), (1.5, 0.8), (-3.0, 0.3)):                         # Laplace: nothing piles up inside
        lap = oxygen(x + d, y) + oxygen(x - d, y) + oxygen(x, y + d) + oxygen(x, y - d) - 4 * oxygen(x, y)
        assert abs(lap) < 1e-9
        assert abs(oxygen(x, 1e-6) / 1e-6 * layer(x) - 1) < 1e-4             # the slope at the metal is 1/h
    assert round(layer(0), 2) == 1.57 and round(layer(0) / layer(0.9 * A), 1) == 5.3


_test()


def arc(a=A, angle=ANGLE, n=80, x0=0.0, y0=0.0, k=1.0):
    """The surface of a drop with the half width a, from the left rim to the right rim, k times as large."""
    r = a / math.sin(angle)
    return [(x0 + k * r * math.sin(t), y0 + k * (r * math.cos(t) - r * math.cos(angle)))
            for t in (angle * (2 * i / n - 1) for i in range(n + 1))]


def drop(c, x0=0.0, y0=0.0, k=1.0, fill=None, **kw):
    """The drop from the side, on the metal at y0."""
    c.path(arc(x0=x0, y0=y0, k=k, **kw), closed=True, color=None, fill=fill or tint(WATER, 0.72), layer=BACK)
    c.path(arc(x0=x0, y0=y0, k=k, **kw), color=WATER, width=1.2)


def disc(c, p, r, colour, k=0.0):
    c.circle(p, r, color=None, fill=tint(colour, k) if k else colour, layer=BACK)


def ring(c, p, r0, r1, colour, seed=3, n=230, size=(0.05, 0.13)):
    """A ring of crumbs between the radii r0 and r1, always the same for one seed."""
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        r, a = rnd.triangular(r0, r1), rnd.uniform(0, 2 * math.pi)
        c.circle((p[0] + r * math.cos(a), p[1] + r * math.sin(a)), rnd.uniform(*size), n=10, color=None,
                 fill=tint(colour, rnd.choice((0, 0.12, 0.25, 0.4))), layer=BACK)


def crumbs(c, x0, x1, y0, height, colour=RUST, seed=5, n=60, size=(0.05, 0.1)):
    """A heap of crumbs on the line y0 between x0 and x1, highest in the middle."""
    import random
    rnd = random.Random(seed)
    for _ in range(n):
        u = rnd.uniform(-1, 1)
        r = rnd.uniform(*size)
        y = y0 + r + rnd.random() * height * (1 - u * u)
        c.circle(((x0 + x1) / 2 + u * (x1 - x0) / 2, y), r, n=10, color=None,
                 fill=tint(colour, rnd.choice((0, 0.12, 0.25, 0.4))))
