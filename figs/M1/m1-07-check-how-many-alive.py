"""M1, Chapter 7: check how many alive."""

import math

from _m1_07 import ONE, THREE, TWO, graph, page, words

from chb.figlib import FULL, figure


H = 2.0


@figure("m1-07-check-how-many-alive", size=(0.8 * FULL, H), aspect="auto", kind="graph",
        alt="Level of the living chains against time. A climbs fast to the level 2. B climbs slowly and comes to the same level. C climbs to half of it.")
def alive(c):
    page(c, 0.8 * FULL, H)
    f = graph(c, (0, 10), (0, 2.3), (1.0, 1.1, 9.8, 4.4), (0, 2, 4, 6, 8, 10), (0, 1, 2), "time", "level of the living chains")
    for name, top, tau, ink, dash, at in (("A", 2, 0.9, ONE, "solid", 0.75), ("B", 2, 3.6, TWO, "dashed", 3.3), ("C", 1, 1.8, THREE, "dotted", 5.0)):
        f.curve(lambda t, top=top, tau=tau: top * math.tanh(t / tau), 0, 10, color=ink, width=1.8, dash=dash, n=120)
        x, y = f(at, top * math.tanh(at / tau))
        dx, dy = {"A": (-0.28, 0.2), "B": (0.25, -0.25), "C": (0.2, 0.3)}[name]
        words(c, x + dx, y + dy, name, ink)
