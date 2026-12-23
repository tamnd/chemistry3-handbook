"""O1, Chapter 1, fig:car-five-nine. One more carbon on each place of the five hexanes: 29 places, nine heptanes."""

import numpy as np
from _o1_01 import HEPTANES, HEXANES, STRUT, along, one_more, page, read, shape_of, skeleton

from chb.figlib import FULL, figure

TOP, LOW = [read(n) for n in HEXANES], [read(n) for n in HEPTANES]
INKS = ("#0F6868", "#B45309", "#1D4ED8", "#86198F", "#4D7C0F")


@figure("o1-01-five-becomes-nine", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Five skeletons with six carbon atoms in the upper row, nine skeletons with seven in the lower row. Lines join each hexane to the heptanes "
            "that one more carbon makes of it. The thickness stands for the number of places, 29 in all.")
def five_nine(c):
    page(c, FULL, 2.5)
    find = {shape_of(m): k for k, m in enumerate(LOW)}
    assert len(find) == 9
    xs = [1.7 + 2.5 * k for k in range(5)]
    order = [0, 1, 2, 4, 6, 3, 5, 7, 8]               # the heptanes from left to right, so that few lines cross
    x_low = {k: 0.95 + 1.445 * j for j, k in enumerate(order)}
    places = 0
    for k, mol in enumerate(TOP):
        for word, many in one_more(mol).items():
            places += many
            p, q = np.array([xs[k], 4.6]), np.array([x_low[find[word]], 1.65])
            t = np.linspace(0, 1, 24)[:, None]
            s = 3 * t**2 - 2 * t**3
            pts = np.hstack([p[0] + (q[0] - p[0]) * s, p[1] + (q[1] - p[1]) * t])
            c.path([tuple(u) for u in pts], color=INKS[k], width=0.8 + 1.0 * (many - 1))
        skeleton(c, along(mol), (xs[k], 5.15), 0.4)
        c.circle((xs[k], 4.6), 0.07, n=20, fill=INKS[k], color=None)
    assert places == 29
    for k, mol in enumerate(LOW):
        skeleton(c, along(mol), (x_low[k], 1.05), 0.25 if k else 0.24)
        c.circle((x_low[k], 1.65), 0.07, n=20, fill="ink", color=None)
    c.text((0.1, 6.05), STRUT + "five hexanes", pos="right", gap=0, color="mutedtext")
    c.text((0.1, 0.28), STRUT + "nine heptanes", pos="right", gap=0, color="mutedtext")
    c.segment((8.3, 0.28), (8.9, 0.28), color="muted", width=0.8)
    c.text((9.0, 0.28), STRUT + "1 place", pos="right", gap=0, color="mutedtext")
    c.segment((10.9, 0.28), (11.5, 0.28), color="muted", width=3.8)
    c.text((11.6, 0.28), STRUT + "4 places", pos="right", gap=0, color="mutedtext")
