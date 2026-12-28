"""T2, Chapter 3, fig:cdc-same-clock-two-names. The clock for heat and the clock for sugar, both in water."""

from _t2_numbers import D_SUGAR
from _t2_03 import BACK, DAY, FLUID, FULL, GREY, HEAT, MARK, SUGAR, YEAR, figure, graph, math, page, says, ten, tint, words

A_WATER = FLUID["lam"] / FLUID["rho"] / FLUID["cp"]


@figure("t2-03-same-clock-two-names", size=(FULL, 3.1), kind="graph",
        alt="A graph with powers of ten on both axes. Two parallel straight lines go up. The upper one is sugar in water and the lower one heat in water. For 1 "
            "centimetre sugar needs a day and heat needs 6 minutes.")
def views(c):
    page(c, FULL, 3.1)
    assert 270 < A_WATER / D_SUGAR < 285 and round(1e-4 / 2 / A_WATER / 60) == 6 and round(1e-4 / 2 / D_SUGAR / 3600) == 27
    g = graph(c, (2.2, 1.5, 12.6, 6.8), (-4, -1), (-2, 8), [], [], "way", "time that it needs")
    for k, name in ((-4, "0.1 mm"), (-3, "1 mm"), (-2, "1 cm"), (-1, "10 cm")):
        c.segment(g(k, -2), g(k, 8), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, g(k, -2)[0], 1.15, name)
    for s, name in ((1, "1 s"), (60, "1 min"), (3600, "1 h"), (DAY, "1 day"), (YEAR, "1 year")):
        y = math.log10(s)
        c.segment(g(-4, y), g(-1, y), color=tint(GREY, 0.7), width=0.5, layer=BACK)
        words(c, 2.05, g(-4, y)[1], name, pos="left")
    for a, ink, dash, name, dy in ((D_SUGAR, SUGAR, "solid", "sugar", 0.55), (A_WATER, HEAT, "solid", "heat", -0.6)):
        t = lambda k, a=a: 2 * k - math.log10(2 * a)                # noqa: E731
        c.path([g(-4, t(-4)), g(-1, t(-1))], color=ink, width=2.1, dash=dash)
        c.circle(g(-2, t(-2)), 0.1, fill=ink, color=ink, width=0.5, layer=MARK)
        words(c, *g(-2.75, t(-2.75) + (1.0 if dy > 0 else -1.0)), name + " in water", pos="left" if dy > 0 else "right", colour=ink)
    a, b = -4 - math.log10(2 * D_SUGAR), -4 - math.log10(2 * A_WATER)
    c.arrow(g(-2, a - 0.25), g(-2, b + 0.25), color="ink", width=1.0, both=True)
    words(c, *g(-1.95, (a + b) / 2), "280 times", pos="right")
    says(c, 13.2, 0.25, "computed")
