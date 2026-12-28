from _p8_04 import EDGE, FULL, GREY, REPEL, curve, figure, math, page, plot, words

COLOURS = "real"


@figure("p8-04-problem-other-soap", size=(0.95 * FULL, 2.85), kind="graph",
        alt="The tension of an invented soap against its concentration on a logarithmic scale. Seven points: about 56 at 5 micromoles per litre, "
            "51 at 10, 45 at 20, 40 at 40, 34 at 80, and 34 at 160 and 320. A straight line falls to 80, and a flat one follows.")
def other(c):
    page(c, 0.95 * FULL, 2.85)
    at = plot(c, (1.2, 1.2, 11.9, 6.2), (2, 500), (30, 60), [2, 5, 10, 20, 50, 100, 200, 500], [30, 35, 40, 45, 50, 55, 60],
              xlabel="concentration, µmol/L", ylabel="tension, mN/m", logx=True)

    def g(x):
        return 34 + 8 * math.log(80 / x) if x < 80 else 34

    for v in (5, 10, 20, 50, 100, 200):
        c.segment(at(v, 30), at(v, 60), color=GREY, width=0.4, dash="dotted")
    for v in (35, 40, 45, 50, 55, 60):
        c.segment(at(2, v), at(500, v), color=GREY, width=0.4, dash="dotted")
    curve(c, at, g, 3.4, 80, REPEL, 1.4, log=True)
    curve(c, at, g, 80, 450, REPEL, 1.4, log=True)
    for x in (5, 10, 20, 40, 80, 160, 320):
        c.point(at(x, g(x)), color=EDGE, r=2.8, hollow=True)
    words(c, 9.4, 5.6, "invented numbers", colour=GREY)
