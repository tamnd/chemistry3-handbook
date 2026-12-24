"""I2, Chapter 2, fig:lig-pair-meets-metal. The lone pair of ammonia before and in the bond to a metal, as clouds of dots. Left the pair is one
hybrid of the 2s and 2p orbitals of nitrogen (Slater orbitals, exponent 1.95). Right it is mixed with an empty round orbital of the metal
(exponent 1.0), 80 to 20 by the squares of the numbers. The dots are drawn from the square of the function in a thin slice."""

import math
import random

from _i2_02 import METAL, bond, letter, page, panel, tint

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

CLOUD = "#2563EB"
SCALE = 0.62                                            # centimetres for one Bohr radius
FAR = 4.0                                               # nitrogen to metal in Bohr radii: 212 pm


def pair(x, y):
    """The hybrid of the lone pair at nitrogen, which stands at (0, 0) and looks to +x. One part 2s, three parts 2p."""
    r = math.hypot(x, y)
    return (0.5 * r + math.sqrt(3) / 2 * math.sqrt(3) * x) * math.exp(-1.95 * r) * 1.95 ** 2.5 / math.sqrt(3 * math.pi)


def empty(x, y):
    """The round empty orbital of the metal at (FAR, 0)."""
    return math.exp(-math.hypot(x - FAR, y)) / math.sqrt(math.pi)


def held(x, y):
    return math.sqrt(0.8) * pair(x, y) + math.sqrt(0.2) * empty(x, y)


def cloud(psi, count, seed=3):
    rnd, out = random.Random(seed), []
    top = max(psi(0.1 * i, 0.1 * j) ** 2 for i in range(-20, 60) for j in range(-20, 20))
    while len(out) < count:
        x, y = rnd.uniform(-3, FAR + 3), rnd.uniform(-3, 3)
        if rnd.random() * top < psi(x, y) ** 2:
            out.append((x, y))
    return out


def ammonia(c, o):
    for a in (125, 180, 235):
        q = (o[0] + 0.85 * math.cos(math.radians(a)), o[1] + 0.85 * math.sin(math.radians(a)))
        bond(c, o, q, 0.17, 0.17)
        letter(c, q, "H", "H")


def ion(c, p, word=True):
    c.circle(p, 0.42, fill=tint("#475569", 0.72), color=METAL, width=1.3)
    c.label(p, r"\mathrm{M}", pos="center", tick=True, gap=0)


@figure("i2-02-free-pair-meets-metal", size=(FULL, 2.2), aspect="auto", kind="mechanism",
        alt="Two pictures. Left an ammonia molecule with its three hydrogen atoms on the left side and a cloud of dots, the lone pair, on the "
            "right side. The cloud looks to an empty place at a metal ion M. Right the two have met, and the cloud lies between nitrogen and metal, "
            "most of it still near the nitrogen.")
def free_pair_meets_metal(c):
    page(c, FULL, 2.2)
    panel(c, 0.1, 0.15, 7.0, 5.45, "before")
    panel(c, 7.2, 0.15, 13.35, 5.45, "after")
    n, m = (1.75, 2.75), (5.9, 2.75)
    for x, y in cloud(pair, 420):
        c.circle((n[0] + SCALE * x, n[1] + SCALE * y), 0.022, n=8, fill=CLOUD, color=None)
    ammonia(c, n)
    letter(c, n, "N", "N")
    c.circle((4.95, 2.75), 0.36, color="muted", width=1.0, dash="dashed", layer=FILL)
    ion(c, m)
    c.arrow((3.35, 2.75), (4.4, 2.75), width=1.2)
    c.text((2.45, 0.7), r"\strut the lone pair", gap=0, color=CLOUD)
    c.text((5.35, 1.7), r"\strut an empty place", gap=0)
    n = (8.95, 2.75)
    m = (n[0] + SCALE * FAR, 2.75)
    for x, y in cloud(held, 420):
        c.circle((n[0] + SCALE * x, n[1] + SCALE * y), 0.022, n=8, fill=CLOUD, color=None)
    ammonia(c, n)
    letter(c, n, "N", "N")
    ion(c, m)
    c.text((10.3, 0.7), r"\strut one pair between two, brought by nitrogen", gap=0, color=CLOUD)
