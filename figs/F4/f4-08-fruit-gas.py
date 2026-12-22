"""F4, Chapter 8, fig:chn-fruit-gas. A bag with an apple and green bananas, and the gas that goes from one to the other."""

import numpy as np
from _f4_chain import CHAIN, page

from chb.figlib import FULL, figure, molecules

COLOURS = "real"
ETHENE = molecules.structure("structures/ethene.yaml")
assert ETHENE.formula == "C2H4"


def banana(c, p, r, turn, colour):
    """A crescent: the outer arc and a flatter inner arc."""
    t = np.radians(np.linspace(200, 340, 30) + turn)
    a = np.column_stack([np.cos(t), np.sin(t)]) * r + p
    s = np.linspace(0, 1, 30)[:, None]
    chord = a[-1] + (a[0] - a[-1]) * s
    down = np.array([np.cos(np.radians(270 + turn)), np.sin(np.radians(270 + turn))])
    b = chord + down * (0.42 * r * np.sin(np.pi * s))
    c.polygon([tuple(q) for q in np.vstack([a, b])], fill=colour, color="#3F4B1D", width=0.8)


def ethene(c, p, turn, length=0.42):
    """A small molecule of ethene as a double line."""
    u = np.array([np.cos(np.radians(turn)), np.sin(np.radians(turn))])
    v = np.array([-u[1], u[0]])
    for s in (-0.045, 0.045):
        c.segment(tuple(p - u * length / 2 + s * v), tuple(p + u * length / 2 + s * v), color=CHAIN, width=1.2)


@figure("f4-08-fruit-gas", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="On the left an open paper bag with a red apple and three green bananas. Small double lines, the molecules of ethene, float "
            "from the apple to the bananas. On the right the formula of ethene with all its atoms.")
def fruit_gas(c):
    page(c, FULL, 2.2)
    c.polygon([(1.0, 0.4), (7.0, 0.4), (7.35, 4.6), (0.65, 4.6)], fill="#E9DCC3", color="#8A7650", width=1.0)
    c.polygon([(0.65, 4.6), (7.35, 4.6), (7.05, 5.05), (0.95, 5.05)], fill="#D8C7A4", color="#8A7650", width=1.0)
    c.circle((2.3, 1.45), 0.85, n=60, fill="#C93A32", color="#6E1D19", width=0.9)
    c.path([(2.3, 2.2), (2.35, 2.45), (2.5, 2.7)], color="#5B3A1E", width=1.8)
    for k in range(3):
        banana(c, np.array([5.1 + 0.12 * k, 2.75 - 0.42 * k + 0.6]), 1.35, 8 - 6 * k, "#8DB548")
    for p, t in (((3.35, 2.6), 20), ((2.95, 3.5), -35), ((3.9, 3.6), 60), ((4.75, 4.05), 10), ((3.65, 1.5), -20), ((1.55, 3.3), 75), ((5.9, 3.75), -50)):
        ethene(c, np.array(p), t)
    full = ETHENE.with_hydrogens()
    molecules.skeletal(c, full, (9.6, 3.0), 0.85, letters="all")
    c.text((10.1, 1.2), r"\strut ethene, $\mathrm{C_2H_4}$", color=CHAIN)
    c.text((10.1, 0.7), r"\strut older name: ethylene", color="mutedtext")
