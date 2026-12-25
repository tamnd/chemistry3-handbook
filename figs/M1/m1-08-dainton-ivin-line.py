"""M1, Chapter 8, fig:cei-line. The logarithm of the free monomer against 1/T, with the slope and the two crossings."""

from _m1_08 import FULL, ONE, R, STYRENE, TWO, W, dot, drops, figure, graph, page, words

SLOPE, START = STYRENE[0] / R, -STYRENE[1] / R             # for 1000/T, and at 1/T = 0
assert round(SLOPE, 2) == -8.42 and round(START, 1) == 12.5


def y(x):
    return START + SLOPE * x


@figure("m1-08-dainton-ivin-line", size=(FULL, 2.95), kind="graph",
        alt="A straight line that falls from 12.5 at the side axis to minus 15.7 at 3.35 on the lower scale, which is 1000 divided by the temperature. It crosses zero at 1.49, which is 673 kelvin. A small triangle shows the slope.")
def f(c):
    page(c, FULL, 2.95)
    box = (1.5, 1.15, W - 0.5, 6.85)
    g = graph(c, (0, 3.6), (-17, 14), box, [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5], [-15, -10, -5, 0, 5, 10], "$1000/T$ (T in kelvin)",
              r"$\ln([\mathrm{M}]_\mathrm{eq}/c_\mathrm{pure})$")
    hit = -START / SLOPE
    c.segment(g(0, 0), g(3.6, 0), color="ink", width=0.8)
    c.segment(g(0, START), g(hit, 0), color=ONE, width=1.4, dash="dashed")
    c.segment(g(hit, 0), g(3.35, y(3.35)), color=ONE, width=2.0)
    dot(c, g(hit, 0))
    words(c, *(g(hit, 0) + (0.2, 0.62)), "673 K, the ceiling of the pure liquid", "ink", "right")
    words(c, *(g(0, START) + (0.35, 0.08)), r"$-\Delta S/R = 12.5$", TWO, "right")
    a, b = 2.2, 2.8
    c.path([g(a, y(a)), g(a, y(b)), g(b, y(b))], color=TWO, width=1.1)
    words(c, *(g(a, y(b)) + (-0.15, 0.25)), r"slope $\Delta H/R$", TWO, "left")
    for t, name in ((25, "25 °C"), (100, "100 °C"), (200, "200 °C")):
        x = 1000 / (t + 273.15)
        dot(c, g(x, y(x)), "open", ONE, 0.08)
        words(c, *(g(x, y(x)) + (0.2, 0.15)), name, "ink", "right")
    drops(c, g(0, START), g(0.02, START))
