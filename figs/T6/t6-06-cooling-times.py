"""T6, Chapter 6, fig:rwy-cooling-times. The warmth that is left against the time, for a cup, a bucket-sized cube and a tank."""

import math

from _t6 import GREY, MADE, REMOVED, curve, mark, page, plot, says, words
from _t6_06 import THROUGH, same

from chb.figlib import FULL, figure


@figure("t6-06-cooling-times", size=(FULL, 3.0), kind="graph",
        alt="A graph of the share of warmth that is left against the time from 0 to 48 hours. The curve of a cube of 7 centimetres "
            "falls to almost nothing in 5 hours. The curve of a cube of 55 centimetres is at one half after 7 hours and near zero "
            "after 40. The curve of a cube of 3 metres is still at 44 percent after 48 hours.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.5, 1.6, 9.4, 6.2), (0, 48), (0, 1), (0, 8, 16, 24, 32, 40, 48), (0, 0.5, 1), "time, hours", "share of the warmth that is left", ytick=lambda v: f"{v:g}")
    tau = lambda edge: 4186 * 1000 * edge / (6 * THROUGH) / 3600
    for edge, ink, x, y, t in ((0.07, GREY, 1.4, 0.13, "cup"), (0.55, REMOVED, 13.2, 0.36, "bath"), (3, MADE, 31, 0.68, "tank")):
        curve(c, at, lambda s: math.exp(-s / tau(edge)), 0, 48, colour=ink, width=2.2, n=400)
    words(c, at(5.6, 0)[0], at(0, 0.09)[1], "cup", colour=GREY, pos="center")
    words(c, at(17, 0)[0], at(0, 0.32)[1], "bath", colour=REMOVED)
    words(c, at(32, 0)[0], at(0, 0.8)[1], "tank as large as a room", colour=MADE)
    c.path([at(0, 0.5), at(48, 0.5)], color="light", width=0.8, dash="dashed")
    for edge in (0.07, 0.55, 3):
        x, y = at(tau(edge) * math.log(2), 0.5)
        mark(c, x, y)
    same(tau(0.07), 1.36, 2)
    same(tau(3), 58, 0)
    words(c, 9.8, 4.6, ["Same water, same", "air. Squares: half", "is gone."], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, a model of cubes in still air")
