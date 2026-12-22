"""F1, Chapter 3, fig:bal-prob-loop. A catalyst K with three forms: A and B come in, and P leaves."""

import math

from _f1_03 import BLUE, RED

from chb.figlib import FULL, figure, tint

N = {"K": (-1, 0, 1), "A": (-1, 0, 0), "B": (0, -1, 0), "KA": (1, -1, 0), "KAB": (0, 1, -1), "P": (0, 0, 1)}
for total in (("K", "KA", "KAB"), ("A", "KA", "KAB", "P"), ("B", "KAB", "P")):
    assert [sum(t) for t in zip(*(N[s] for s in total), strict=True)] == [0, 0, 0]


def at(a, r=2.3):
    return (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))


@figure("f1-03-prob-loop", size=(FULL, 2.6), kind="drawing",
        alt="A circle with three stations. K stands at the top, KA at the lower right and KAB at the lower left. Between K and KA the molecule A comes in, between "
            "KA and KAB the molecule B comes in, and between KAB and K the molecule P leaves.")
def prob_loop(c):
    for a0, word in ((90, r"\mathrm{K}"), (-30, r"\mathrm{KA}"), (210, r"\mathrm{KAB}")):
        p = [at(a0 - 22 - 76 * k / 24) for k in range(25)]
        c.path(p[:-1], color=BLUE, width=1.8)
        c.arrow(p[-2], p[-1], color=BLUE, width=1.8)
        c.circle(at(a0), 0.72, fill=tint(BLUE, 0.7), color=BLUE, width=1.3)
        c.label(at(a0), word, pos="center")
    c.arrow((4.6, 2.3), at(30, 2.45), color=RED, width=1.6)
    c.label((4.7, 2.3), r"\mathrm{A}", pos="right", gap=3, color=RED)
    c.arrow((0, -4.3), at(-90, 2.45), color=RED, width=1.6)
    c.label((0, -4.4), r"\mathrm{B}", pos="below", gap=2, color=RED)
    c.arrow(at(150, 2.45), (-4.6, 2.3), color=RED, width=1.6)
    c.label((-4.7, 2.3), r"\mathrm{P}", pos="left", gap=3, color=RED)
    c.view(-8.5, 8.5, -5.2, 3.2)
