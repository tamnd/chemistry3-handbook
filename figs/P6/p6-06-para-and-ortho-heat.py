"""P6, Chapter 6, fig:oph-two-heats. The heats of para, of ortho and of the mixture of one to three."""

from _p6_06 import EVEN, FULL, GREY, ODD, SMALL, STORE, curve, even, graph, mixed, odd, page, words

from chb.figlib import figure


@figure("p6-06-para-and-ortho-heat", size=(FULL, 3.0), kind="graph",
        alt="Heat of the turning from 0 to 1.6 R against 0 to 350 kelvin. Para, solid: 0.74 at 100, a top of 1.47 at 168, 1.09 at 298. "
            "Ortho, dashed: 0.03 at 100, 0.56 at 200, 0.91 at 298. The mixture, thick: 0.21 at 100, 0.77 at 200, 0.96 at 298.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.35, 12.9, 6.75), (0, 350), (0, 1.7), [0, 50, 100, 150, 200, 250, 300, 350], [0, 0.5, 1, 1.5], "$T$ / K",
              r"$C_\mathrm{rot}\,/\,R$")
    c.segment(g(0, 1), g(350, 1), color=GREY, width=0.7, dash="dotted")
    curve(c, g, lambda t: even(t)[2], 6, 350, EVEN, "para", (112, 1.32), pos="left")
    curve(c, g, lambda t: odd(t)[2], 6, 350, ODD, "ortho", (215, 0.52), dash="dashed")
    curve(c, g, mixed, 6, 350, STORE, "one to three", (127, 0.84), width=2.6)
    top = max((even(t / 10)[2], t / 10) for t in range(1500, 1900))
    assert round(top[1]) == 168
    words(c, *g(168, 1.6), "1.47 at 168 K", size=SMALL, color=EVEN)
