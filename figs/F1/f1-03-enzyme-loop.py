"""F1, Chapter 3, fig:bal-enzyme-loop. The enzyme goes round between E and ES, and the molecule goes through."""

import math

from _f1_03 import BLUE, RED

from chb.figlib import FULL, figure, tint

N = {"E": (-1, 1), "S": (-1, 0), "ES": (1, -1), "P": (0, 1)}
assert [a + b for a, b in zip(N["E"], N["ES"], strict=True)] == [0, 0]
assert [sum(t) for t in zip(N["S"], N["ES"], N["P"], strict=True)] == [0, 0]


def arc(cx, cy, r, a0, a1, n=30):
    return [(cx + 1.6 * r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


@figure("f1-03-enzyme-loop", size=(FULL, 2.4), kind="drawing",
        alt="A loop with two stations. At the left the free enzyme E, at the right ES. The upper arrow goes from E to ES, and the molecule S comes in "
            "from above. The lower arrow goes from ES back to E, and the molecule P leaves to below.")
def enzyme_loop(c):
    for a0, a1 in ((155, 25), (-25, -155)):
        p = arc(0, 0, 2.1, a0, a1)
        c.path(p[:-1], color=BLUE, width=1.8)
        c.arrow(p[-2], p[-1], color=BLUE, width=1.8)
    for x, word in ((-3.4, r"\mathrm{E}"), (3.4, r"\mathrm{ES}")):
        c.circle((x, 0), 0.75, fill=tint(BLUE, 0.7), color=BLUE, width=1.3)
        c.label((x, 0), word, pos="center")
    c.arrow((-2.6, 3.3), (0.0, 2.2), color=RED, width=1.6)
    c.arrow((0.0, -2.2), (2.6, -3.3), color=RED, width=1.6)
    c.label((-2.7, 3.3), r"\mathrm{S}", pos="left", gap=3, color=RED)
    c.label((2.7, -3.3), r"\mathrm{P}", pos="right", gap=3, color=RED)
    c.text((4.7, 0.6), "blue: the enzyme goes round,", pos="right", gap=0, color=BLUE)
    c.text((4.7, -0.1), "E + ES stays", pos="right", gap=0, color=BLUE)
    c.text((-4.7, 0.6), "red: the molecule goes through,", pos="left", gap=0, color=RED)
    c.text((-4.7, -0.1), "S + ES + P stays", pos="left", gap=0, color=RED)
    c.view(-10.3, 10.3, -3.7, 3.7)
