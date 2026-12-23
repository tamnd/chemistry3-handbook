"""O1, Chapter 9, fig:eli-heavy. The lowest states of a C-H and of a C-D bond in one valley, and one pass. The heights are not to scale."""

import numpy as np
from _o1_09 import CENTRE, IN, RT, arrow, page, words

from chb.figlib import WIDE, figure

STEP = lambda waves: 6.02214076e23 * 6.62607015e-34 * 2.99792458e10 * waves / 2000   # half a step, kJ/mol
H, D = STEP(2900), STEP(2130)
assert round(H, 1) == 17.3 and round(D, 1) == 12.7 and round(H - D, 1) == 4.6 and round(np.exp((H - D) / RT), 1) == 6.4


@figure("o1-09-heavy-hydrogen", size=(WIDE, 2.5), kind="energy-profile",
        alt="A valley on the left and a pass on the right. In the valley two short levels are drawn: the upper one for C-H, the lower one for C-D, "
            "4.6 kJ/mol apart. Two vertical arrows go up to the height of the pass. The arrow from C-D is longer.")
def heavy(c):
    page(c, WIDE, 2.5)
    xs = np.linspace(1.1, 8.3, 160)
    valley, top = 3.0, 7.0
    ys = [0.8 + 4.7 * np.sin(np.pi * (u - valley) / (2 * (top - valley))) ** 2 for u in xs]
    c.curve(list(zip(xs, ys, strict=True)), color="ink")
    c.path([(0.6, 0.5), (0.6, 6.0)], color="ink", width=0.8, arrow="->")
    c.label((0.3, 5.8), "E", pos="center")
    levels = ((2.35, IN, "C-H", 2.55), (1.55, CENTRE, "C-D", 3.35))
    for y, colour, name, at in levels:
        half = 2 * (top - valley) / np.pi * np.arcsin(np.sqrt((y - 0.8) / 4.7))
        c.segment((valley - half, y), (valley + half, y), color=colour, width=1.8)
        arrow(c, (at, y), (at, 5.42), colour, 1.3)
        words(c, valley + half + 0.15, y, name, colour, "right")
    c.segment((2.2, 5.5), (7.0, 5.5), color="muted", width=0.7, dash="dashed")
    c.path([(5.75, 1.55), (5.75, 2.35)], color="muted", width=0.9, arrow="<->")
    for y in (1.55, 2.35):
        c.segment((5.6, y), (5.9, y), color="muted", width=0.7)
    words(c, 6.0, 1.95, "4.6 kJ/mol", "ink", "right")
    words(c, 8.5, 5.9, "the bond is half broken here", "ink", "left")
    words(c, 9.9, 0.45, "not to scale", "mutedtext", "left")
