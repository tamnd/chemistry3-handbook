"""B1, Chapter 11, fig:lip-opening. The skins of some cells laid out flat, and the film of their lipids with twice the area."""

import numpy as np
from _b1 import page
from _b1_11 import EDGE, GREY, SEA, TAIL, arrow, heading, lipid, say, tint
from chb.figlib import FULL, figure

H = 2.95
CELL = "#B91C1C"


@figure("b1-11-opening-twice-the-area", size=(FULL, H), kind="drawing",
        alt="Three steps from left to right. Four red blood cells. Then their skins laid out flat: a square of 16 tiles, marked area 1. Then the film that their fat-like molecules make on water: a rectangle of 32 tiles, marked area 2. Below the square is a box with a question mark: how many layers has the skin? Below the rectangle the film is seen from the side: one row of molecules with their heads in the water and their tails in the air.")
def f(c):
    page(c, FULL, H)
    for x, y, w in ((0.95, 5.75, 0.0), (2.0, 5.2, 0.2), (0.85, 4.45, -0.2), (1.95, 3.95, 0.1)):
        t = np.linspace(0, 2 * np.pi, 49)[:-1]
        for a, b, fill in ((0.52, 0.4, tint(CELL, 0.55)), (0.25, 0.16, tint(CELL, 0.75))):
            q = np.column_stack([a * np.cos(t), b * np.sin(t)])
            m = np.array([[np.cos(w), -np.sin(w)], [np.sin(w), np.cos(w)]])
            c.polygon(q @ m.T + (x, y), color=CELL if a > 0.4 else None, width=1.0, fill=fill)
    heading(c, 1.45, 7.05, "red cells")
    arrow(c, (2.85, 4.9), (3.45, 4.9))
    s = 0.6
    for x0, n, name in ((3.75, 4, "their skins, laid flat"), (8.1, 8, "their lipids as a film on water")):
        for i in range(n):
            for j in range(4):
                c.polygon([(x0 + i * s, 3.65 + j * s), (x0 + (i + 1) * s, 3.65 + j * s), (x0 + (i + 1) * s, 3.65 + (j + 1) * s), (x0 + i * s, 3.65 + (j + 1) * s)],
                          color="white", width=1.0, fill=tint(CELL, 0.72) if n == 4 else tint(TAIL, 0.68))
        heading(c, x0 + n * s / 2, 7.05, name)
        say(c, x0 + n * s / 2, 6.42, "area 1" if n == 4 else "area 2", GREY)
    arrow(c, (6.75, 4.9), (7.65, 4.9))
    c.rounded_rect(3.75, 1.05, 6.15, 2.65, 0.15, color=EDGE, width=1.2, fill="white", dash="dashed")
    heading(c, 4.95, 1.85, "?", EDGE)
    say(c, 4.95, 0.5, "the skin from the side", GREY)
    c.polygon([(8.1, 1.05), (12.9, 1.05), (12.9, 1.72), (8.1, 1.72)], color=None, fill=SEA)
    for k in range(12):
        lipid(c, (8.32 + 0.396 * k, 1.68), 90, length=0.95, r=0.16, seed=k + 3)
    say(c, 10.5, 1.3, "water", GREY)
    say(c, 10.5, 0.5, "the film from the side: one layer", GREY)
