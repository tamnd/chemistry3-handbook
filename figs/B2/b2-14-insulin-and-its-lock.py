"""B2, Chapter 14, insulin and its lock."""

import numpy as np

from _b2_14 import page, tint, words
from _b2_14_space import bridges, runs

from chb.figlib import FULL, figure

H = 3.4


@figure("b2-14-insulin-and-its-lock", size=(FULL, H), kind="molecule-3d",
        alt="A long grey line folds into a large body, the piece of the receptor, with one more short grey line beside insulin. Insulin sits at one end: a short blue chain and a short orange chain, tied by three yellow bonds between sulfur atoms.")
def f(c):
    page(c, FULL, H)
    k, x0, y0 = 0.118, 7.2, 3.5
    turn = np.radians(-20)
    m = np.array([[np.cos(turn), 0, np.sin(turn)], [0, 1, 0], [-np.sin(turn), 0, np.cos(turn)]])
    inks = {"A": "#1D4ED8", "B": "#C2410C", "E": "#64748B", "F": "#334155"}
    parts = []
    for _, ch, row in runs():
        q = [m @ p for _, p in row]
        parts += [((a[2] + b[2]) / 2, a, b, inks[ch], 3.4 if ch in "AB" else 1.7) for a, b in zip(q, q[1:], strict=False)]
    parts += [((m @ a)[2] + 0.5, m @ a, m @ b, "#EAB308", 3.0) for a, b in bridges()]
    low = min(p[0] for p in parts)
    high = max(p[0] for p in parts)
    for z, a, b, ink, w in sorted(parts, key=lambda t: t[0]):
        far = 0.6 * (high - z) / (high - low)
        c.segment((x0 + k * a[0], y0 + k * a[1]), (x0 + k * b[0], y0 + k * b[1]), color=tint(ink, far if w < 2 else 0.3 * far), width=w)
    for y, ink, t in ((7.7, "#1D4ED8", "insulin, chain A"), (7.2, "#C2410C", "insulin, chain B"), (6.7, "#EAB308", "bond S–S".replace("–", "-")), (6.2, "#64748B", "receptor, two pieces")):
        c.segment((9.3, y), (9.8, y), color=ink, width=3.0)
        words(c, 9.95, y, t, pos="right")
    c.segment((10.2, 0.7), (10.2 + 20 * k, 0.7), color="ink", width=1.6)
    words(c, 10.1, 0.7, "20 Å", pos="left")
