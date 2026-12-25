"""P6, Chapter 10, fig:vir-problem-helium. B of helium between 4 and 100 K."""

from _p6_10 import FULL, GASES, GREY, graph, measured, page, words

from chb.figlib import figure


@figure("p6-10-problem-helium", size=(FULL, 2.6), kind="graph",
        alt="Dots of helium against the temperature. They begin at minus 84 cubic centimetres per mole at 4 kelvin, rise "
            "steeply, cross zero between 20 and 30 kelvin and go up slowly to 12 at 100 kelvin.")
def fig(c):
    page(c, FULL, 2.6)
    f = graph(c, (1.6, 1.3, 12.7, 5.6), (0, 104), (-90, 20), range(0, 101, 10), (-80, -60, -40, -20, 0, 20), "temperature / K", "$B(T)$ / (cm³/mol)")
    for t in range(10, 101, 10):
        c.segment(f(t, -90), f(t, 20), color=GREY, width=0.3)
    c.segment(f(0, 0), f(104, 0), color=GREY, width=0.9, dash="dashed")
    measured(c, [f(t, b) for t, b in GASES["He"]], r=0.075)
    words(c, *f(60, -40), "helium")
