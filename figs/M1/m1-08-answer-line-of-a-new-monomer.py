"""M1, Chapter 8, fig:cei-answer-line. The line through the five points, drawn on to the pure liquid."""

from _m1_08 import FULL, HOT, ONE, dot, drops, figure, graph, math, page, words

POINTS = [(1000 / (t + 273.15), math.log(m)) for t, m in ((40, 0.063), (60, 0.19), (80, 0.51), (100, 1.22), (120, 2.67))]
WIDE = 0.9 * FULL


@figure("m1-08-answer-line-of-a-new-monomer", size=(WIDE, 2.7), kind="graph",
        alt="The five points with a straight line through them. The line goes on, dashed, to the left and up to the height of the pure liquid, 2.2, and meets it at 2.34, which is 155 degrees Celsius.")
def f(c):
    page(c, WIDE, 2.7)
    mx, my = (sum(p[k] for p in POINTS) / 5 for k in (0, 1))
    slope = sum((x - mx) * (y - my) for x, y in POINTS) / sum((x - mx) ** 2 for x, _ in POINTS)
    end = math.log(9.0)
    hit = mx + (end - my) / slope
    assert abs(1000 / hit - 273.15 - 155) < 1.5, 1000 / hit - 273.15
    g = graph(c, (2.2, 3.3), (-3.5, 3), (1.4, 1.15, 2.54 * WIDE - 0.4, 6.15), [round(2.2 + 0.2 * k, 1) for k in range(6)], [-3, -2, -1, 0, 1, 2],
              "$1000/T$ (T in kelvin)", r"$\ln\,[\mathrm{M}]_\mathrm{eq}$ (mol/L)")
    drops(c, g(2.2, end), g(3.3, end), "ink")
    words(c, *(g(2.75, end) + (0, 0.27)), "the pure liquid, 9.0 mol/L")
    a, b = POINTS[-1][0], 3.25
    c.segment(g(hit, end), g(a, my + slope * (a - mx)), color=ONE, width=1.4, dash="dashed")
    c.segment(g(a, my + slope * (a - mx)), g(b, my + slope * (b - mx)), color=ONE, width=1.8)
    for p in POINTS:
        dot(c, g(*p), "full", ONE, 0.1)
    dot(c, g(hit, end), "open", HOT, 0.1)
    words(c, *(g(hit, end) + (0.05, -0.42)), "155 °C", HOT, "left")
