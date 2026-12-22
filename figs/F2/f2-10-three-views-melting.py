"""F2, Chapter 10, fig:mel-three-views. The melting of benzoic acid: the tube, the molecules, the symbols."""

import math
import random

from _f2_10 import CRYSTAL, MELT, tint, tube

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


def oval(c, p, turn, fill, edge, r=0.52):
    a = math.radians(turn)
    pts = [(p[0] + r * math.cos(t) * math.cos(a) - 0.6 * r * math.sin(t) * math.sin(a), p[1] + r * math.cos(t) * math.sin(a) + 0.6 * r * math.sin(t) * math.cos(a))
           for t in [2 * math.pi * i / 28 for i in range(28)]]
    c.path(pts, closed=True, fill=fill, color=edge, width=0.6)


@figure("f2-10-three-views-melting", size=(FULL, 2.3), panels=3, kind="three-views",
        alt="Three views of melting. What you see: a thin tube with powder and a tube with clear liquid, with an arrow between them. What the particles do: on the left the "
            "molecules stand in rows, on the right the same molecules are close together without order. What the symbols say: benzoic acid solid gives benzoic acid liquid at "
            "122.4 degrees Celsius, and one mole takes 18.0 kilojoules. No bond breaks.")
def three_views_melting(see, do, symbols):
    ch.three_views(see, do, symbols, 8.4)
    for x, what in ((2.6, "dry"), (7.4, "clear")):
        tube(see, x, 0.9, what, r=0.95, long=6.6, wall=0.3, seed=5, size=0.17)
    see.arrow((4.2, 3.4), (5.9, 3.4), width=1.2)
    rnd = random.Random(4)
    for k in range(7):
        for i in range(4 if k % 2 == 0 else 3):
            oval(do, (0.85 + 1.2 * i + (0.6 if k % 2 else 0), 0.95 + 1.08 * k), 35, tint(CRYSTAL, 0.72), CRYSTAL)
    for k in range(7):
        for i in range(4 if k % 2 == 0 else 3):
            oval(do, (5.75 + 1.18 * i + (0.55 if k % 2 else 0) + rnd.uniform(-0.12, 0.12), 0.95 + 1.08 * k + rnd.uniform(-0.12, 0.12)), rnd.uniform(0, 180), tint(MELT, 0.6), MELT)
    do.segment((5.05, 0.4), (5.05, 8.0), color="light", width=0.8, dash="dashed")
    lines = ((7.2, "C₇H₆O₂(s)", "ink"), (6.1, "→ C₇H₆O₂(l)", "ink"), (4.5, "at 122.4 °C", "ink"), (3.2, "takes 18.0 kJ/mol", MELT), (1.4, "no bond breaks", "ink"))
    for y, line, colour in lines:
        symbols.text((5, y), line, gap=0, size="small", color=colour)
