"""T6, Chapter 12, Section 12.3. The enhancement factor against the Hatta number."""

# names
import math

from _t6 import A, GREY, LINE, page, plot, rect, says, tint, words
from _t6_12 import REACT, factor

from chb.figlib import BACK, FULL, MARK, figure
# end

H = 3.0


@figure("t6-12-enhancement", size=(FULL, H), kind="graph",
        alt="The enhancement factor against the Hatta number, both on scales of factors of ten. The curve lies flat at 1 up to a Hatta number of about 0.3, bends between 0.3 and 3, and from there on follows the straight line where the factor equals the Hatta number.")
def way(c):
    page(c, FULL, H)
    ten = {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100"}
    at = plot(c, (1.4, 1.35, 12.6, 6.3), (-2, 2), (-0.4, 2), (-2, -1, 0, 1, 2), (0, 1, 2), xlabel="Hatta number", ylabel="enhancement factor", grid=True, tick=ten.get, ytick=ten.get)
    lo, hi = math.log10(0.3), math.log10(3)
    y0, y1 = at(0, -0.4)[1], at(0, 2)[1]
    for u0, u1, share in ((-2, lo, 0.95), (lo, hi, 0.85), (hi, 2, 0.95)):
        rect(c, at(u0, 0)[0], y0, at(u1, 0)[0], y1, colour=None, width=0, fill=tint(REACT, share), layer=BACK)
    c.path([at(-0.4, -0.4), at(2, 2)], color=GREY, width=1.0, dash="dashed")
    c.path([at(-2 + i / 50, math.log10(factor(10 ** (-2 + i / 50)))) for i in range(201)], color=REACT, width=2.6)
    for ha in (0.3, 1, 3, 10):
        u, v = at(math.log10(ha), math.log10(factor(ha)))
        c.polygon([(u - 0.08, v - 0.08), (u + 0.08, v - 0.08), (u + 0.08, v + 0.08), (u - 0.08, v + 0.08)], fill="ink", color="ink", width=0.6, layer=MARK)
    words(c, at(-1.26, 0)[0], 5.7, ["The bulk", "does the work."])
    words(c, at(0, 0)[0], 5.7, ["both"])
    words(c, at(0.85, 0)[0], 5.7, ["The film", "does the work."])
    words(c, *at(-0.02, 0.23), "1.31", pos="left")
    words(c, *at(0.55, 0.40), "3.01", pos="right")
    words(c, *at(1.08, 0.92), "10", pos="right")
    words(c, *at(1.42, 1.17), ["$f_\\mathrm{en} = \\mathrm{Ha}$"], pos="right", colour="mutedtext")
    words(c, at(lo, 0)[0], 1.65, "0.3")
    words(c, at(hi, 0)[0], 1.65, "3")
    says(c, 13.35, 0.2, "computed for a first order reaction and an empty bulk")
