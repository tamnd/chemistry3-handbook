"""M2, Chapter 8, fig:mse-gaps. Ten gaps as bars over the belt of visible light, each with its computed colour."""

from _m2_08 import (
    BACK,
    FULL,
    GAP,
    card,
    edge,
    figure,
    look,
    page,
    passes,
    pl,
    say,
    visible,
)

ROW = ("Ge", "Si", "CdSe", "GaP", "ZnTe", "CdS", "ZnSe", "GaN", "ZnS", "C")
NAMES = {"C": "diamond"}


@figure("m2-08-row-of-gaps", size=(FULL, 3.1), kind="graph",
        alt="Ten bars for the gaps of germanium, silicon, cadmium selenide, gallium phosphide, zinc telluride, cadmium sulfide, zinc selenide, gallium nitride, zinc sulfide and "
            "diamond, from 0.67 to 5.47 electronvolts. A belt from 1.8 to 3.1 electronvolts shows the visible light, red below and violet above. Squares under the bars go from black over "
            "orange and yellow to white.")
def row(c):
    page(c, FULL, 3.1)
    f = pl.Frame(c, (0, 10), (0, 6), box=(1.3, 1.9, 11.5, 7.1))
    for nm in range(400, 700, 5):
        lo, hi = f(0, 1240 / (nm + 5))[1], f(0, 1240 / nm)[1]
        c.polygon([(1.3, lo), (11.5, lo), (11.5, hi + 0.01), (1.3, hi + 0.01)], color=None, fill=visible(nm + 2.5), layer=BACK)
    f.axes(x="", y="", xticks=[], yticks=[0, 1, 2, 3, 4, 5, 6])
    say(c, 0.4, 7.5, "gap in eV", pos="right")
    say(c, 11.65, f(0, 1.77)[1], "700 nm", pos="right")
    say(c, 11.65, f(0, 3.1)[1], "400 nm", pos="right")
    for i, s in enumerate(ROW):
        x = f(i + 0.5, 0)[0]
        g = GAP[s]
        c.polygon([(x - 0.27, 1.9), (x + 0.27, 1.9), (x + 0.27, f(0, g)[1]), (x - 0.27, f(0, g)[1])], color="ink", width=0.8, fill="#E5E7EB")
        say(c, x, 1.45, NAMES.get(s, s))
        card(c, x - 0.3, 0.45, x + 0.3, 1.05, color="ink", fill=look(passes(edge(g))), r=0.05)
    say(c, 11.65, 0.75, "what is left", pos="right")
