"""B1, Chapter 6, fig:hbn-pocket. The haem of myoglobin with its two histidines and its guest, from 1MBO, seen from the side.
The moving figure is interactive/pocket-of-the-guest."""

import numpy as np
from _b1 import page
from _b1_06 import BRIGHT, IRON, atoms, haem_frame, spot, words
from _b1_06_space import sticks
from chb.figlib import FULL, figure

COLOURS = "real"
H = 3.1
K = 0.55                        # cm for 1 Å
TILT = np.radians(14)
MID, A, B, UP = haem_frame("1MBO", "A")
SIDE = ("CB", "CG", "ND1", "CD2", "CE1", "NE2")
FE, O1, O2 = (spot("near-iron", "1MBO", "A", a, r) for a, r in (("FE", "HEM"), ("O1", "OXY"), ("O2", "OXY")))
FAR = spot("near-iron", "1MBO", "A", "NE2", "HIS", 64)
HOLD = spot("near-iron", "1MBO", "A", "NE2", "HIS", 93)
X = FAR - FE                                                    # the second histidine lies to the right
X = X - np.dot(X, UP) * UP
X /= np.linalg.norm(X)
SPIN = np.radians(35)                                           # so that the lean of the oxygen shows
X = np.cos(SPIN) * X + np.sin(SPIN) * np.cross(UP, X)
Y = np.cross(UP, X)
for _p, _q, _d in ((FE, HOLD, 2.07), (FE, O1, 1.83), (O1, O2, 1.22), (O2, FAR, 2.77)):
    assert abs(np.linalg.norm(_p - _q) - _d) < 0.01


def at(p):
    """Across, up and towards the reader, in cm. The eye stands a little above the ring."""
    x, y, z = (np.dot(p - FE, v) for v in (X, Y, UP))
    return np.array([5.6 + K * x, 3.6 + K * (z * np.cos(TILT) + y * np.sin(TILT)), K * (z * np.sin(TILT) - y * np.cos(TILT))])


@figure("b1-06-myoglobin-pocket", size=(FULL, H), kind="molecule-3d",
        alt="The haem of myoglobin from the side, a nearly flat ring with an iron atom in its middle. Below the ring a histidine is bound to the iron, 2.07 angstrom away. Above it a leaning oxygen molecule, 1.83 angstrom from the iron and 1.22 long. To the right above, a second histidine points at the far oxygen atom, 2.8 angstrom away, with a dashed line.")
def f(c):
    page(c, FULL, H)
    haem = [(a, p) for _, _, a, p in atoms("near-iron", "1MBO", "A", "HEM")]
    back = [(a, p) for a, p in haem if at(p)[2] < 0]
    front = [(a, p) for a, p in haem if at(p)[2] >= -0.9]
    under = [(a, p) for _, _, a, p in atoms("near-iron", "1MBO", "A", "HIS", 93) if a in SIDE]
    over = [(a, p) for _, _, a, p in atoms("near-iron", "1MBO", "A", "HIS", 64) if a in SIDE]
    sticks(c, back, at, "#9F1239", 1.6, 0.13)
    c.segment(at(FE)[:2], at(HOLD)[:2], color="ink", width=1.6)
    sticks(c, under, at, "#374151", 2.0, 0.15)
    c.segment(at(FE)[:2], at(O1)[:2], color="ink", width=1.6)
    sticks(c, front, at, "#9F1239", 2.0, 0.14)
    c.circle(at(FE)[:2], 0.27, fill=IRON, color="white", width=0.7)
    c.segment(at(O2)[:2], at(FAR)[:2], color="ink", width=1.0, dash="dashed")
    sticks(c, over, at, "#374151", 2.0, 0.15)
    sticks(c, [("O1", O1), ("O2", O2)], at, BRIGHT, 3.0, 0.24)
    words(c, (0.22 * at(FE) + 0.78 * at(HOLD))[:2], "2.07 Å", "left", "ink", gap=5)
    words(c, (0.33 * at(FE) + 0.67 * at(O1))[:2], "1.83 Å", "right", "ink", gap=9)
    words(c, (at(O1) + at(O2))[:2] / 2, "1.22 Å", "above left", "ink", gap=9)
    words(c, (at(O2) + at(FAR))[:2] / 2, "2.8 Å", "above", "ink", gap=5)
    words(c, at(under[0][1])[:2], "histidine, holds the iron", "right", gap=14)
    words(c, at(over[1][1])[:2], "second histidine", "right", gap=16)
    words(c, (0.3, 4.4), "ring", "right", "#9F1239")
    words(c, (0.3, 7.3), "from 1MBO", "right")
