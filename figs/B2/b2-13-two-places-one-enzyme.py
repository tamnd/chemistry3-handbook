"""B2, Chapter 13, two places one enzyme."""

import numpy as np
from _b2_13 import CLOSED, PHOSPHATE, SWEET, page, tint, words
from _b2_13_space import balls, guests

from chb.figlib import FULL, figure

H = 3.2


@figure("b2-13-two-places-one-enzyme", size=(FULL, H), kind="molecule-3d",
        alt="A cloud of small balls in four shades, one ball for each amino acid of four equal chains. In front, two yellow sugars each stand beside a violet ADP in the middle of a chain. Four red ADP sit farther out, each between two chains.")
def f(c):
    page(c, FULL, H)
    k, x0, y0 = 0.105, 4.75, 4.1
    turn = np.radians(20)
    m = np.array([[1, 0, 0], [0, np.cos(turn), -np.sin(turn)], [0, np.sin(turn), np.cos(turn)]])
    shades = ("#7C9CB5", "#2F5D7C", "#5FA8A0", "#1F6F68")
    things = [((m @ p)[2], m @ p, shades[ch], 0.17) for ch, p in balls()]
    for z, p, ink, r in sorted(things, key=lambda t: t[0]):
        c.circle((x0 + k * p[0], y0 + k * p[1]), r, n=14, fill=tint(ink, min(0.85, max(0.1, 0.5 - z / 70))), color="white", width=0.3)
    inks = {"F6P": SWEET, "ADP": PHOSPHATE, "sign": CLOSED}
    for ch, kind, ps in guests():
        q = [m @ p for p in ps]
        front = np.mean([p[2] for p in q]) > 0
        for p in sorted(q, key=lambda p: p[2]):
            c.circle((x0 + k * p[0], y0 + k * p[1]), 0.15, n=14, fill=inks[kind] if front else tint(inks[kind], 0.45), color="ink" if front else "white", width=0.4)
    for y, ink, rows in ((6.6, SWEET, ("fructose 6-phosphate", "in the working place")), (5.0, PHOSPHATE, ("ADP in the working", "place")), (3.4, CLOSED, ("ADP in the second", "place, between chains"))):
        c.circle((9.5, y), 0.17, fill=ink, color="ink", width=0.5)
        for j, t in enumerate(rows):
            words(c, 9.85, y + 0.21 - 0.42 * j, t, pos="right")
    for j, ink in enumerate(shades):
        c.circle((9.5 + 0.42 * j, 2.0), 0.17, fill=ink, color="white", width=0.4)
    words(c, 11.2, 2.0, "four chains", pos="right")
    c.segment((9.5, 0.8), (9.5 + 20 * k, 0.8), color="ink", width=1.6)
    words(c, 9.7 + 20 * k, 0.8, "20 Å", pos="right")
