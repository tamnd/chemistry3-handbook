"""T2, Chapter 10, fig:abx-two-sides-three-gases. The share of the film of water in the whole resistance against the solubility ratio."""

from _t2 import GREY, MARK, MOLECULES, WATER, page, words
from _t2_10 import graph, henry, math

from chb.figlib import FULL, figure

KG, KW = 0.02, 1e-4
water = lambda s: 100 / (s * KW) / (1 / KG + 1 / (s * KW))
RT = 8.314 * 298.15
H = henry()
GASES = {"oxygen": H["oxygen"] * RT, "carbon dioxide": H["carbon dioxide"] * RT, "ammonia": H["ammonia"] * RT}
assert round(GASES["ammonia"], -1) == 1460 and round(water(GASES["ammonia"])) == 12 and round(water(GASES["carbon dioxide"]), 1) == 99.6


@figure("t2-10-two-sides-three-gases", size=(FULL, 3.2), kind="graph",
        alt="A graph with a scale in steps of ten for the solubility ratio. The share of the water film falls from 100 percent on "
            "the left to 0 on the right, and is 50 percent at a ratio of 200. Oxygen and carbon dioxide sit on the left at nearly "
            "100 percent, ammonia on the right at 12 percent.")
def views(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.7, 1.5, 12.2, 6.8), (-2, 5), (0, 105), list(range(-2, 6)), [0, 25, 50, 75, 100], "solubility ratio $s$", "share of the water film in percent", xticklabels=["0.01", "0.1", "1", "10", "100", "1000", r"$10^4$", r"$10^5$"])
    c.path([g(-2 + 7 * i / 200, water(10 ** (-2 + 7 * i / 200))) for i in range(201)], color=WATER, width=2.0)
    border = g(math.log10(200), 50)
    c.path([(border[0], g(0, 0)[1]), tuple(border), (g(-2, 0)[0], border[1])], color=GREY, width=0.9, dash="dashed")
    words(c, border[0] + 0.2, border[1] + 0.15, "equal at 200", pos="right", colour=GREY)
    for n, dx, dy, pos in (("oxygen", 0, -0.42, "center"), ("carbon dioxide", 0, -0.42, "center"), ("ammonia", 0.2, 0.35, "right")):
        p = g(math.log10(GASES[n]), water(GASES[n]))
        c.circle(p, 0.11, fill=MOLECULES, color=MOLECULES, layer=MARK)
        words(c, p[0] + dx, p[1] + dy, n, pos=pos, colour=MOLECULES)
    words(c, *g(-1.0, 25), ["the water", "holds back"], colour=WATER)
    words(c, *g(4.35, 62), ["the gas", "holds back"], colour=GREY)
