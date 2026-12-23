"""P3, Chapter 5, fig:low-two-tins. The entropy of grey and of white tin. The ends are measured, the curves are those of the model of Debye."""

import math

import numpy as np
from _p3_05 import ENTROPY, GREY, MATTER, R, dot, draw, page, physics, top, words

from chb.figlib import FULL, figure

GREY_END, WHITE_END, ROOM = 38.6, 46.7, 298.15


def heat(u):
    """The heat capacity of the model of Debye over 3 R, with u = T/theta."""
    if u <= 0:
        return 0.0
    x = np.linspace(1e-6, min(1 / u, 60), 400)
    y = x ** 4 * np.exp(-x) / (1 - np.exp(-x)) ** 2
    return 3 * u ** 3 * float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(x)))


U = np.concatenate([[0], np.geomspace(0.005, 6, 500)])
CAP = np.array([3 * R * heat(u) for u in U])
ENT = np.zeros(len(U))
ENT[1] = CAP[1] / 3
ENT[2:] = CAP[1] / 3 + np.cumsum((CAP[1:-1] + CAP[2:]) / 2 * np.diff(np.log(U[1:])))


def theta(end):
    """The temperature of Debye that gives the measured entropy at 25 degrees."""
    return ROOM / float(np.interp(end, ENT, U))


@figure("p3-05-two-crystals-one-element", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Entropy against temperature for the two crystals of tin. Both curves start at zero. The one of white tin climbs faster and ends at 46.7 at 298 K, the one of grey tin ends at 38.6.")
def tins(c):
    page(c, FULL, 2.9)
    f = physics.Frame(c, (0, 310), (0, 52), box=(1.0, 1.1, 12.9, 6.5))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150, 200, 250, 298.15), xticklabels=("0", "50", "100", "150", "200", "250", "298"), yticks=(0, 10, 20, 30, 40, 50))
    for end, col, dash, name, d in ((WHITE_END, MATTER, "solid", "white tin", 0.35), (GREY_END, GREY, "dashed", "grey tin", -0.4)):
        q = theta(end)
        pts = [(T, float(np.interp(T / q, U, ENT))) for T in np.linspace(0, ROOM, 200)]
        assert abs(pts[-1][1] - end) < 0.05 and 120 < q < 260, (end, q)
        draw(c, f, pts, col, 2.0, dash)
        dot(c, f(*pts[-1]), col, 0.1)
        x = 185
        words(c, *(f(x, float(np.interp(x / q, U, ENT))) + (0, d + (0.1 if d > 0 else -0.05))), name, col)
        words(c, *(f(*pts[-1]) + (-0.05, 0.35 if d > 0 else -0.4)), f"{end:.1f}", col)
    assert math.isfinite(ENT[-1])
    dot(c, f(0, 0), ENTROPY, 0.1)
    c.arrow(tuple(f(9, 13.5)), tuple(f(1, 1.8)), color=ENTROPY, width=1.2)
    words(c, *f(17, 15.5), "one start", ENTROPY)
    top(c, 7.0, r"$S_\mathrm{m}$ \strut in J/(mol K)")
    words(c, 7.0, 0.35, "temperature in K")
