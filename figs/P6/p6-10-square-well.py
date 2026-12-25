"""P6, Chapter 10, fig:vir-square-well. The valley with straight walls and its three numbers."""

from _p6_10 import BACK, ENERGY, FULL, GREY, SMALL, arrow, page, rect, words

from chb.figlib import figure


@figure("p6-10-square-well", size=(FULL, 2.6), kind="drawing",
        alt="A line of the energy against the distance. It comes down from the top as an upright wall at the distance d, runs "
            "flat at the depth epsilon under zero until lambda times d, jumps up to zero and stays there. Arrows show d, "
            "lambda d and epsilon.")
def fig(c):
    page(c, FULL, 2.6)
    x0, y0, d = 1.6, 2.9, 3.0
    e, end = 1.5, 1.7 * d
    arrow(c, (x0, y0), (13.0, y0), width=1.0)
    arrow(c, (x0, 0.7), (x0, 6.1), width=1.0)
    words(c, 12.2, y0 + 0.35, "distance $r$")
    words(c, x0 + 0.15, 6.15, "energy $u(r)$", pos="right")
    words(c, x0 - 0.3, y0, "0")
    rect(c, x0, y0, x0 + d, 5.7, color=None, fill=GREY, k=0.8, layer=BACK)
    words(c, x0 + d / 2, 4.6, "no centre")
    words(c, x0 + d / 2, 4.15, "comes here")
    rect(c, x0 + d, y0 - e, x0 + end, y0, color=None, fill=ENERGY, k=0.85, layer=BACK)
    c.path([(x0 + d, 5.7), (x0 + d, y0 - e), (x0 + end, y0 - e), (x0 + end, y0), (12.4, y0)], color=ENERGY, width=2.2)
    c.arrow((x0 + d + 1.05, y0), (x0 + d + 1.05, y0 - e), width=1.0, both=True)
    words(c, x0 + d + 1.35, y0 - e / 2, "$\\varepsilon$")
    for k, v, s in ((0.95, d, "$d$"), (0.45, end, "$\\lambda d$")):
        c.arrow((x0, k), (x0 + v, k), width=1.0, both=True)
        words(c, x0 + d / 2, k + 0.25, s)
    c.segment((x0 + d, y0 - e), (x0 + d, 0.85), color=GREY, width=0.7, dash="dotted")
    c.segment((x0 + end, y0 - e), (x0 + end, 0.35), color=GREY, width=0.7, dash="dotted")
    words(c, 8.0, 4.6, "drawn for argon: $d$ = 0.307 nm, $\\lambda$ = 1.70", pos="right", size=SMALL, color=GREY)
