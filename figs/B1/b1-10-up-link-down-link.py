"""B1, Chapter 10, fig:swe-up-down. Three units of the band and three of the coil, with arrows from one link oxygen atom to the next."""

import numpy as np
from _b1 import page
from _b1_10 import (
    ALPHA,
    BETA,
    GREY,
    SHEET,
    chain_in_space,
    heading,
    ruler,
    say,
    sticks,
    view,
)
from chb.figlib import FULL, figure

H, S = 3.5, 0.42


def steps(c, chain, at, colour, off):
    """An arrow beside each unit, from the oxygen atom O4 to that of the next unit."""
    n = max(k for k, *_ in chain) + 1
    o = [next(p for k, a, p in chain if k == m and a == "O4") for m in range(n)] + [next(p for k, a, p in chain if a == "O1")]
    for m in range(n):
        p, q = (np.array(at(x)[:2]) for x in o[m:m + 2])
        u = (q - p) / np.linalg.norm(q - p)
        w = off * np.array([-u[1], u[0]])
        c.path([p + 0.22 * u + w, q - 0.22 * u + w], color=colour, width=1.8, arrow="->")


@figure("b1-10-up-link-down-link", size=(FULL, H), kind="molecule-3d",
        alt="Above, three glucose rings with beta links in a straight line, as sticks. The middle ring is turned over: its CH2OH group is on the other side. Three blue arrows from link to link point nearly the same way. Below, three glucose rings with alpha links, seen along the axis of the coil. They stand on a part of a circle, and each of the three brown arrows is turned by 60 degrees against the one before.")
def f(c):
    page(c, FULL, H)
    band = chain_in_space("beta", 3)
    at = view(S, (6.0, 6.75), SHEET[0])
    sticks(c, band, at, r=0.1, width=1.6, link=BETA)
    steps(c, band, at, BETA, 1.55)
    coil = chain_in_space("alpha", 3)
    at = view(S, (6.0, 1.0), -120, end=True)
    sticks(c, coil, at, r=0.1, width=1.6, link=ALPHA)
    steps(c, coil, at, ALPHA, 0.9)
    heading(c, 13.2, 7.3, r"$\beta$ link", BETA, "left")
    say(c, 13.2, 6.75, "straight on", pos="left")
    heading(c, 13.2, 3.6, r"$\alpha$ link", ALPHA, "left")
    say(c, 13.2, 3.05, r"60\textdegree{} at each step", pos="left")
    ruler(c, 10.9, 0.55, S, 5, "5 Å")
    say(c, 0.2, 0.55, "42 million times larger", GREY, "right")
