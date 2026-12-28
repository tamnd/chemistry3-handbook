"""T2, Chapter 11, fig:scd-three-ways-to-cool. The temperature against the time for the cooling of ex:scd-cooling, for an even cooling and
for a pot in a cold room."""

import math

from _t2 import GREY, MOLECULES, WRONG, page, says, tint, words
from _t2_01 import graph
from _t2_11 import dot
from chb.figlib import FULL, figure


@figure("t2-11-three-ways-to-cool", size=(FULL, 3.0), kind="graph",
        alt="Three lines from hot to cold in the same time. The upper one stays high and falls steeply at the end. The middle one "
            "is straight. The lowest one falls steeply at first and then gets flat.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.4, 9.3, 6.4), (0, 1), (0, 1.05), [0, 0.25, 0.5, 0.75, 1], [], "share of the time", "temperature")
    hot = lambda f, k, w, d="solid": c.path([g(i / 100, f(i / 100)) for i in range(101)], color=k, width=w, dash=d)
    slow, room = (lambda s: 1 - s**3), (lambda s: (math.exp(-3.5 * s) - math.exp(-3.5)) / (1 - math.exp(-3.5)))
    hot(slow, MOLECULES, 2.1)
    hot(lambda s: 1 - s, GREY, 1.2, "dashed")
    hot(room, WRONG, 1.9)
    for s in (0.25, 0.5, 0.75):
        dot(c, g(s, slow(s)), MOLECULES)
    assert [round(100 * (1 - slow(s)), 1) for s in (0.25, 0.5, 0.75)] == [1.6, 12.5, 42.2]
    words(c, 1.5, g(0, 1)[1], "hot", pos="left")
    words(c, 1.5, g(0, 0)[1], "cold", pos="left")
    words(c, *g(0.8, 0.86), "slow at first", pos="right", colour=MOLECULES)
    words(c, *g(0.17, 0.53), "", pos="right")
    words(c, 9.7, 3.9, ["always the same speed"], pos="right", colour="mutedtext")
    c.segment((9.65, 3.9), g(0.52, 0.48), color=tint(GREY, 0.4), width=0.6)
    words(c, *g(0.05, 0.2), ["a pot in a", "cold room"], pos="right", colour=WRONG)
    says(c, 13.2, 0.3, "computed")
