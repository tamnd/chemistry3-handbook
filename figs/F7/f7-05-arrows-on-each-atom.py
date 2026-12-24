"""F7, Chapter 5, fig:mtx-nine-arrows. Water with three arrows on each atom, before and after the half turn."""

import numpy as np
from _f7 import TURN, page
from _f7_05 import DARK, WATER, X, Y, Z, arrows3, mark, spot3

from chb.figlib import FULL, elements, figure

SPOTS = {"O": (0, 0, 0.42), "H1": (0, -1.05, -0.4), "H2": (0, 1.05, -0.4)}
WAY = (28, 20, 1.45)


@figure("f7-05-arrows-on-each-atom", size=(FULL, 2.4), kind="molecule-3d",
        alt="Water twice, with three small arrows x, y and z on each atom. Before the half turn, x points at the reader, y to the right and z up on all three atoms, and the hydrogen atoms have the marks 1 on the left and 2 on the right. After it the marks have changed sides. The arrows x point away from the reader and y to the left, and z still points up. A blue axis goes through the oxygen atom.")
def nine(c):
    page(c, FULL, 2.4)
    for k, name in enumerate(("E", "C2")):
        m = WATER[name]
        at = (3.1 + 7.2 * k, 2.55)
        v = (*WAY, at)
        parts = []
        low, high = spot3((0, 0, -1.3), v)[0], spot3((0, 0, 1.75), v)[0]
        if k:
            c.segment(low, high, color=TURN, width=1.2)
            mark(c, (high[0], high[1] + 0.15), 2)
        o = spot3(SPOTS["O"], v)[0]
        for atom, p in SPOTS.items():
            q = m @ np.array(p)
            place, depth = spot3(q, v)
            if atom != "O":
                c.segment(o, place, width=1.4)
                c.text((place[0] - 0.02, place[1] - 0.52), atom[1], size="small", color="mutedtext")
            parts.append((depth, lambda place=place, atom=atom: elements.atom(c, place, atom[0], 0.29 if atom == "O" else 0.23)))
            parts += arrows3(c, v, m, 0.78, start=q, width=1.7, names=("x", "y", "z") if atom == "O" else ("", "", ""), gap=0.18)
        for _, draw in sorted(parts, key=lambda part: part[0]):
            draw()
        c.text((at[0], 0.3), ("before", "after")[k], tick=True)
    c.arrow((5.9, 2.7), (7.3, 2.7), color=TURN, width=1.5)
    c.label((6.6, 3.1), "C_2", pos="center", color=TURN)
    assert np.allclose(WATER["C2"] @ np.array(SPOTS["H1"]), SPOTS["H2"]) and len({X, Y, Z, DARK}) == 4
