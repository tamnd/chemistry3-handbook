"""M1, Chapter 12, fig:rop-answer-line. The line through the five invented points, drawn on to 1 mol/L."""

from _m1_12 import FULL, HOT, INVENTED, ONE, W, dot, drops, figure, graph, line_of, page, words


@figure("m1-12-answer-line-of-a-ring", size=(FULL, 2.2), kind="graph",
        alt="The five points with a straight line through them. The line goes on, dashed, to the left and meets the height 0, which is 1 mole for each litre, at 2.50, and this is 127 degrees Celsius.")
def f(c):
    page(c, FULL, 2.2)
    slope, high = line_of(INVENTED)
    hit = -high / slope
    assert abs(1000 / hit - 273.15 - 127) < 1.0, 1000 / hit - 273.15
    g = graph(c, (2.4, 3.3), (-2, 0.5), (1.4, 1.15, W - 0.5, 4.85), [round(2.4 + 0.1 * k, 1) for k in range(10)], [-2, -1.5, -1, -0.5, 0, 0.5],
              "$1000/T$ (T in kelvin)", r"$\ln\,[\mathrm{M}]_\mathrm{eq}$ (mol/L)")
    drops(c, g(2.4, 0), g(3.3, 0), "ink")
    words(c, *(g(2.95, 0) + (0, 0.27)), "1 mol/L")
    a, b = INVENTED[-1][0], 3.25
    c.segment(g(hit, 0), g(a, high + slope * a), color=ONE, width=1.4, dash="dashed")
    c.segment(g(a, high + slope * a), g(b, high + slope * b), color=ONE, width=1.8)
    for p in INVENTED:
        dot(c, g(*p), "full", ONE, 0.1)
    dot(c, g(hit, 0), "open", HOT, 0.1)
    words(c, *(g(hit, 0) + (0.1, 0.33)), "127 °C", HOT)
