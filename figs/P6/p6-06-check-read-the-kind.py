"""P6, Chapter 6, fig:oph-check-kind. Check question: three samples and their heats."""

from _p6_06 import FULL, GREY, STORE, curve, graph, mixed, page, words

from chb.figlib import figure


@figure("p6-06-check-read-the-kind", size=(FULL, 2.9), kind="graph",
        alt="Three lines from 0 to 350 kelvin without names of the gases. At 150 kelvin they are at 1.42, 0.84 and 0.54 R. Above 300 "
            "kelvin all three come close to 1.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.35, 12.9, 6.5), (0, 350), (0, 1.6), [0, 50, 100, 150, 200, 250, 300, 350], [0, 0.5, 1, 1.5], "$T$ / K",
              r"$C_\mathrm{rot}\,/\,R$")
    c.segment(g(0, 1), g(350, 1), color=GREY, width=0.7, dash="dotted")
    for name, p, at in (("a", 0.25, (150, 0.42)), ("b", 0.998, (150, 1.54)), ("c", 0.504, (131, 0.86))):
        curve(c, g, lambda t, p=p: mixed(t, p), 6, 350, STORE, width=1.8)
        words(c, *g(*at), name)
    assert [round(mixed(150, p), 2) for p in (0.998, 0.504, 0.25)] == [1.42, 0.84, 0.54]
