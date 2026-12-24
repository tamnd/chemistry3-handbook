"""F7, Chapter 3, fig:fbd-three-views. Quartz: a group of crystals, the structure along the main axis, and the six moves."""

import numpy as np
from _f7_03 import INVERSION, TURN, page, quartz

from chb.figlib import FULL, elements, figure, photo


@figure("f7-03-three-views-quartz", size=(FULL, 2.4), kind="three-views",
        alt="Three views of quartz. What you see: a photograph of a group of clear pointed crystals. What the particles do: rings of silicon and oxygen atoms, seen along the main axis. What the symbols say: the moves are E, two turns C3 and three half turns C2, together six, the class is D3, and there is no inversion.")
def views(c):
    page(c, FULL, 2.4)
    for x, words in ((2.05, "what you see"), (6.75, "what the particles do"), (11.4, "what the symbols say")):
        c.text((x, 5.75), words)
    p = photo.read("photos/quartz-crystals")
    photo.show(c, p, width=3.9, at=(0.1, 5.25), bar=False, credit=False)
    atoms, bonds = quartz(2, (-1, 0, 1))
    k, at, r = 0.385, (6.75, 3.0), 5.5
    keep = {n for n, (s, q) in enumerate(atoms) if np.hypot(q[0], q[1]) < r and -0.5 < q[2] < 5.0}
    put = lambda q: (at[0] + k * q[0], at[1] + k * q[1])
    drawn = [(a, b) for a, b in bonds if a in keep and b in keep]
    keep = {n for pair in drawn for n in pair}
    for a, b in drawn:
        c.segment(put(atoms[a][1]), put(atoms[b][1]), color="muted", width=1.2)
    for n in sorted(keep, key=lambda n: atoms[n][1][2]):
        s, q = atoms[n]
        elements.atom(c, put(q), s, 0.24 if s == "Si" else 0.15, show="symbol" if s == "Si" else "none")
    c.text((6.75, 0.35), "Si, and small and red: O", size="footnotesize")
    for x, name in ((9.95, "E"), (11.25, r"2C_{3}"), (12.6, r"3C_{2}'")):
        c.label((x, 4.4), name, pos="center", color="muted" if name == "E" else TURN)
    c.segment((9.6, 3.75), (13.1, 3.75), color="muted", width=0.9)
    c.label((11.35, 3.15), r"6\;\text{moves:}\;\;\mathrm{D_{3}}", pos="center")
    c.label((11.35, 1.9), r"\text{no}\;\; i", pos="center", color=INVERSION)
