"""B1, Chapter 1, fig:cel-problem-red-cell. A red cell, cut through its middle, and a square of 30 nm of its inside with haemoglobin as balls
of 5.3 nm. The figure has no number of the solution."""

import math

import numpy as np
from _b1 import page
from _b1_01 import bar, crowd, frame, scatter

from chb.figlib import FULL, figure

W, H = 0.95 * FULL, 2.2
R, SIDE, WIDE = 3.75, 30.0, 5.3                       # µm, nm, nm
CELL, INSIDE = 0.72, 4.4 / SIDE                       # cm for 1 µm and for 1 nm
r = np.linspace(-1, 1, 161)
half = 0.5 * np.sqrt(1 - r ** 2) * (0.81 + 7.83 * r ** 2 - 4.39 * r ** 4)            # half the thickness in µm: a smooth form with a dent
fl = float(np.sum(2 * math.pi * R * R * np.abs(r) * half) * (r[1] - r[0]))
assert 80 < fl < 95                                   # its volume fits the 90 fL of the problem
assert round(270e6 / 90e9 * SIDE ** 2 * WIDE) == 14


@figure("b1-01-problem-red-cell", size=(W, H), kind="particles",
        alt="Left, a red blood cell, cut through its middle: a flat body with a dent above and below, thick at the rim. A bar shows 2 micrometres. Lines lead from a tiny square in it to a large square of 30 nm. It holds 14 round proteins of one size, and dots of water fill the narrow gaps. A bar shows 10 nm.")
def f(c):
    page(c, W, H)
    x, y = 3.0, 3.1
    pts = [(x + CELL * R * a, y + CELL * b) for a, b in zip(r, half)] + [(x + CELL * R * a, y - CELL * b) for a, b in zip(r[::-1], half[::-1])]
    c.polygon(pts, fill="#F2D5D3", color="#9F2A22", width=1.3)
    x1, y1, side = 7.9, 0.95, SIDE * INSIDE
    m, q = (x + 1.7, y + 0.1), 0.08
    frame(c, m[0] - q, m[1] - q, 2 * q, 2 * q, fill="#FFFFFF", color="ink", width=1.0)
    for s in (-1, 1):
        c.segment((m[0] + q, m[1] + s * q), (x1, y1 + side / 2 + s * side / 2), color="muted", width=0.7, dash="dashed")
    crowd(c, x1, y1, INSIDE, SIDE, scatter(14, SIDE, SIDE, WIDE, 6, inside=True), across=WIDE)
    bar(c, x - 0.72, 0.45, 2 * CELL, "2 µm")
    bar(c, x1, 0.45, 10 * INSIDE, "10 nm")
