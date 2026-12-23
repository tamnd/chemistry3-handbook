"""S13, Chapter 2, fig:foi-street. A learner's drawing of an atom with a nucleus of 1 cm on a poster 1 m wide: what is wrong
with the scale? With a nucleus of 1 cm the edge of a gold atom lies 90 m away."""

import math

from _s13 import ELECTRON, PROTON, page

from chb.figlib import BACK, WIDE, figure

assert round(18300 / 100 / 2, -1) == 90             # m from the middle to the edge, for a nucleus of 1 cm


@figure("s13-02-problem-scale-on-a-street", size=(WIDE, 2.2), kind="drawing",
        alt="A poster on a wall, 1 m wide, with an atom: a red ball in the middle with the words nucleus, 1 cm, and one ring of blue dots "
            "at the edge with the words electrons. Under it: gold atom, to scale.")
def street(c):
    page(c, WIDE, 2.2)
    c.polygon([(0.5, 0.75), (10.3, 0.75), (10.3, 5.35), (0.5, 5.35)], fill="#FFFDF5", color="#4B5563", width=1.4, layer=BACK)
    x, y = 3.4, 3.1
    c.circle((x, y), 1.85, color=ELECTRON, width=0.6)
    for k in range(20):
        a = math.radians(18 * k)
        c.circle((x + 1.85 * math.cos(a), y + 1.85 * math.sin(a)), 0.07, fill=ELECTRON, color=None)
    c.circle((x, y), 0.16, fill=PROTON, color="white", width=0.5)
    c.text((6.1, 4.5), "A gold atom,", pos="right", gap=0)
    c.text((6.1, 4.0), "drawn to scale", pos="right", gap=0)
    c.text((6.1, 2.8), "nucleus: 1 cm", pos="right", gap=0, color=PROTON)
    c.text((6.1, 2.2), "electrons: at the edge", pos="right", gap=0, color=ELECTRON)
    c.arrow((5.4, 0.35), (10.3, 0.35), color="muted", width=0.8)
    c.arrow((5.4, 0.35), (0.5, 0.35), color="muted", width=0.8)
    c.text((5.4, 0.35), "the poster is 1 m wide", pos="below", gap=2, color="muted")
