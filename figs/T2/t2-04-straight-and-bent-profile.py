"""T2, Chapter 4, fig:mfx-straight-and-bent-profile. The share of the vapour across the film for water of 20 and of 80 °C under dry air, with the drift."""

from _t2 import GREY, HEAT, WATER, page, says, words
from _t2_04 import graph, share

from chb.figlib import FULL, figure

hot, cool = share(80), share(20)
assert round(hot, 3) == 0.468 and round(cool, 3) == 0.023


@figure("t2-04-straight-and-bent-profile", size=(FULL, 2.8), kind="graph",
        alt="The share of the vapour against the place in the film. At 20 °C a straight line from 0.02 to zero, near the axis. At "
            "80 °C a curve that begins at 0.47, is flat near the water and steep near the rim. A dashed straight line lies below "
            "it.")
def views(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.6, 1.5, 8.8, 6.0), (0, 1), (0, 0.5), [], [0, 0.1, 0.2, 0.3, 0.4, 0.5], "", "share of the vapour in the gas")
    words(c, *g(0, -0.045), "water")
    words(c, *g(1, -0.045), "rim")
    f = lambda y, z: 1 - (1 - y) ** (1 - z)                             # noqa: E731
    c.path([g(0, hot), g(1, 0)], color=GREY, width=0.9, dash="dashed")
    c.path([g(i / 80, f(hot, i / 80)) for i in range(81)], color=HEAT, width=2.0)
    c.path([g(i / 80, f(cool, i / 80)) for i in range(81)], color=WATER, width=2.0)
    words(c, *g(0.58, 0.36), "water of 80 °C", pos="right", colour=HEAT)
    words(c, *g(0.08, 0.055), "water of 20 °C", pos="right", colour=WATER)
    words(c, *g(0.05, 0.27), ["dashed: without", "the drift"], pos="right", colour="mutedtext")
    words(c, 9.4, 5.2, ["Near the water the", "stream carries much,", "and the line is flat."], pos="right")
    words(c, 9.4, 3.1, ["Near the rim the", "vapour has to walk,", "and the line is steep."], pos="right")
    says(c, 13.2, 0.4, "computed")
