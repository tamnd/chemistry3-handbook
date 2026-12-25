"""T2, Chapter 1, fig:stw-flow-against-diffusion. The time for a way with a flow of 1 mm/s and with diffusion alone, on axes in powers of ten."""

from _t2 import GREY, MOLECULES, SUGAR, WATER, says, tint, words
from _t2_01 import BACK, D_SUGAR, MARK, clock, graph, math, page, ten

from chb.figlib import FULL, figure

U = 1e-3                                                           # m/s
CROSS = 2 * D_SUGAR / U
assert round(CROSS * 1e6, 1) == 1.0 and round(clock(0.01) / 3600) == 27


@figure("t2-01-flow-against-diffusion", size=(FULL, 3.0), kind="graph",
        alt="Two rising lines on axes in powers of ten. The line of diffusion is twice as steep. They cross at a way of 1 micrometre "
            "and a time of 1 millisecond. At 1 centimetre the flow needs 10 seconds and diffusion 27 hours.")
def views(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.6, 1.5, 9.2, 6.4), (-7, -1), (-5, 7), [], [], "way", "time in seconds")
    for k, name in ((-7, "0.1 µm"), (-6, "1 µm"), (-5, ""), (-4, "0.1 mm"), (-3, ""), (-2, "1 cm"), (-1, "")):
        c.segment(g(k, -5), g(k, 7), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, g(k, 0)[0], 1.2, name)
    for k in range(-4, 7, 2):
        c.segment(g(-7, k), g(-1, k), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, 1.5, g(0, k)[1], ten(k), pos="left")
    c.path([g(-7, math.log10(1e-7 / U)), g(-1, math.log10(0.1 / U))], color=WATER, width=1.9)
    c.path([g(-7, math.log10(clock(1e-7))), g(-1, math.log10(clock(0.1)))], color=MOLECULES, width=1.9)
    x = math.log10(CROSS)
    c.circle(g(x, x - math.log10(U)), 0.13, color=SUGAR, width=1.6, layer=MARK)
    words(c, *g(-3.75, 3.6), "the coin", pos="left", colour=MOLECULES)
    words(c, *g(-3.0, -0.9), "a flow of 1 mm/s", pos="right", colour=WATER)
    words(c, *g(-5.75, -3.6), "both 1 ms", pos="right", colour=SUGAR)
    words(c, 9.7, 5.9, "a way of 1 cm:", pos="right")
    words(c, 9.7, 5.35, "flow 10 s", pos="right", colour=WATER)
    words(c, 9.7, 4.8, "coin 27 h", pos="right", colour=MOLECULES)
    words(c, 9.7, 3.5, "a way of 0.1 µm:", pos="right")
    words(c, 9.7, 2.95, "flow 0.1 ms", pos="right", colour=WATER)
    words(c, 9.7, 2.4, "coin 0.01 ms", pos="right", colour=MOLECULES)
    says(c, 13.2, 0.3, "computed")
