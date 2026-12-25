"""P6, Chapter 8, fig:qui-stop. The number of tones up to a frequency, with its stop."""

from _p6_08 import ENERGY, FACTOR, FULL, GREY, MANY, WAY, curve, graph, page, words

from chb.figlib import figure


@figure("p6-08-stop-at-3n", size=(FULL, 2.8), kind="graph",
        alt="Frequency on the lower axis, number of tones on the upright one. The line grows with the third power up to 3N at the last "
        "frequency and runs flat from there. A broken line shows that the third power would go on without an end.")
def f(c):
    page(c, FULL, 2.8)
    g = graph(c, (1.5, 1.35, 12.7, 6.15), (0, 1.5), (0, 1.35), [], [], "", "number of tones up to a frequency")
    c.segment(g(0, 1), g(1.5, 1), color=GREY, width=1.0, dash="dashed")
    c.segment(g(1, 0), g(1, 1), color=ENERGY, width=1.0, dash="dashed")
    curve(c, g, lambda x: x**3, 1, 1.1, MANY, dash="dashed", width=1.4)
    curve(c, g, lambda x: min(1, x**3), 0, 1.5, FACTOR, width=2.2)
    words(c, *g(-0.02, 1), "$3N$", pos="left")
    words(c, *g(1, -0.11), "$\\nu_\\mathrm{D}$", color=ENERGY)
    words(c, *g(1.4, -0.11), "frequency $\\nu$")
    words(c, *g(0.5, -0.11), "$\\frac12\\nu_\\mathrm{D}$", color=WAY)
    c.path([g(0.5, 0), g(0.5, 0.125), g(0, 0.125)], color=WAY, width=1.0, dash="dashed")
    words(c, *g(0.02, 0.21), "an eighth of the tones", pos="right", color=WAY)
    words(c, *g(0.76, 0.3), "$4\\pi V\\nu^3/v_\\mathrm{s}^3$", pos="right", color=FACTOR)
    words(c, *g(1.12, 1.22), "no end", pos="right", color=MANY)
