"""T6, Chapter 12, Section 12.3. When the partner runs out."""

import math

from _t6 import A, B, GREY, LINE, page, plot, rect, says, tint, words
from _t6_12 import REACT, SKIN, limited, liquid

from chb.figlib import BACK, FULL, figure

H = 3.0


@figure("t6-12-partner-runs-out", size=(FULL, H), kind="graph",
        alt="Left, the film for an infinitely fast reaction: the line of A falls from the skin to zero at a plane at a third of the film, and the line of R rises from there to the bulk. Right, the enhancement factor against the Hatta number for the limits 5 and 20: each curve leaves the straight line and flattens at its limit.")
def way(c):
    page(c, FULL, H)
    x0, x1, y0, y1 = 0.7, 4.7, 1.35, 5.7
    rect(c, x0, y0, x1, y1, colour=None, width=0, fill=tint(A, 0.92), layer=BACK)
    liquid(c, x1, y0, x1 + 0.9, y1)
    c.segment((x0, y0), (x1 + 0.9, y0), color=LINE, width=1.0)
    c.segment((x0, y0), (x0, y1), color=SKIN, width=2.2)
    c.segment((x1, y0), (x1, y1), color=GREY, width=1.0, dash="dashed")
    xm = x0 + (x1 - x0) / 3
    c.path([(x0, 3.4), (xm, y0)], color=A, width=2.6)
    c.path([(xm, y0), (x1, 5.45), (x1 + 0.9, 5.45)], color=B, width=2.6, dash="dashed")
    c.segment((xm, y0), (xm, 4.3), color=REACT, width=1.6)
    words(c, xm - 0.05, 4.95, ["Here they", "meet."], colour=REACT)
    words(c, x0 + 0.65, 3.35, "A", colour=A)
    words(c, x1 - 1.0, 4.75, "R", colour=B)
    words(c, (x0 + x1) / 2, 0.95, "film", colour="mutedtext")
    words(c, x1 + 0.45, 0.95, "bulk", colour="mutedtext")
    words(c, x0 - 0.1, 6.28, "concentration", pos="right", colour="mutedtext")
    ten = {0: "1", 1: "10", 2: "100"}
    at = plot(c, (7.4, y0, 12.9, y1), (-0.5, 2), (0, 2), (0, 1, 2), (0, 1, 2), xlabel="Hatta number", ylabel="enhancement factor", grid=True, tick=ten.get, ytick=ten.get)
    c.path([at(0, 0), at(2, 2)], color=GREY, width=1.0, dash="dashed")
    for most, name in ((5, "limit 5"), (20, "limit 20")):
        c.path([at(-0.5 + i / 40, math.log10(limited(10 ** (-0.5 + i / 40), most))) for i in range(101)], color=REACT, width=2.4)
        words(c, at(2, 0)[0] - 0.05, at(0, math.log10(most))[1] - (0.27 if most == 5 else 0.5), name, pos="left", gap=0)
    words(c, at(1.62, 0)[0], at(0, 1.75)[1], r"$f_\mathrm{en} = \mathrm{Ha}$", pos="left", colour="mutedtext")
    says(c, 13.35, 0.2, "model, computed with an approximation")
