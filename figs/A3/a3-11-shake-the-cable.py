"""A3, Chapter 11: shake the cable."""

import math
import random

from _a3_11 import ANALYTE, DISTURB, GREY, Graph, model, page, words
from chb.figlib import FULL, figure


@figure("a3-11-shake-the-cable", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two traces of voltage against time. The upper one, with a bare wire, trembles and has three large jumps where a hand "
            "moves. The lower one, with a net of metal around the wire, trembles a little at the same mean value.")
def shake_the_cable(c):
    page(c, FULL, 2.7)
    rnd = random.Random(7)
    for y0, t, noise, jump, ink in ((4.0, "a bare wire", 1.6, 16, DISTURB), (1.25, "a wire in a net of metal", 0.35, 0.5, ANALYTE)):
        g = Graph(c, (0, 30), (80, 120), (1.5, y0, 11.2, 1.95), [0, 10, 20, 30] if y0 < 2 else [], [80, 100, 120], "seconds" if y0 < 2 else "", "")
        c.segment(g(0, 100), g(30, 100), color=GREY, width=0.7, dash="dashed")
        points = []
        for k in range(301):
            s = k / 10
            points.append(g(s, 100 + rnd.gauss(0, noise) + jump * sum(q * math.exp(-(((s - m) / 0.5) ** 2)) for m, q in ((6, 1), (14, -1), (23, 0.9)))))
        c.path(points, color=ink, width=1.1)
        words(c, 1.6, y0 + 2.2, "mV", pos="right")
        words(c, 12.7, y0 + 2.2, t, ink, "left")
    model(c, 12.7, 0.5)
    for s in (6, 14, 23):
        words(c, 1.5 + 11.2 * s / 30, 3.75, "a hand", "mutedtext")
