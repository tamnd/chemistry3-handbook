"""T6, Chapter 2, fig:rfd-thin-bed. A thin layer of grains, and the concentration along the way. The numbers are those of the example in 2.1."""

from _t6 import GREY, TUBE, mol, page, plot, says, scatter, words
from _vessels import tube

from chb.figlib import FULL, figure


@figure("t6-02-thin-bed", size=(FULL, 3.0), kind="apparatus",
        alt="A short tube filled with grains. The liquid enters with 1.000 and leaves with 0.952 mol/L. Below it the concentration "
            "along the way falls by a small step only, and a dashed line marks the mean, 0.976.")
def views(c):
    page(c, FULL, 3.0)
    x0, x1 = 5.6, 7.6
    tube(c, x0, 5.9, length=x1 - x0, h=1.5, reach=1.0, left=lambda s: 1 - 0.048 * s)
    for p in scatter(42, x0, 5.2, x1, 6.6, r=0.085, seed=11):
        c.circle(p, 0.085, fill=GREY, color=GREY, width=0.5)
    words(c, x0 - 1.25, 5.9, ["in", "1.000 mol/L"], pos="left")
    words(c, x1 + 1.25, 5.9, ["out", "0.952 mol/L"], pos="right")
    words(c, (x0 + x1) / 2, 7.1, "2.0 g of grains")
    at = plot(c, (1.6, 1.3, 11.6, 4.1), (1.6, 11.6), (0, 1.1), (), (0, 0.5, 1), "way of the liquid", "concentration, mol/L", ytick=lambda v: f"{v:g}", drop=0.4)
    c.path([at(1.6, 1), at(x0, 1), at(x1, 0.952), at(11.6, 0.952)], color=TUBE, width=1.8)
    for x in (x0, x1):
        c.segment((x, 1.3), (x, at(0, 1)[1]), color=GREY, width=0.8, dash="dotted")
    c.segment(at(x0, 0.976), at(x1, 0.976), color="ink", width=1.0, dash="dashed")
    words(c, (x0 + x1) / 2, at(0, 0.55)[1], ["mean", "0.976"])
    says(c, 13.2, 0.35, "invented numbers, not to scale")
