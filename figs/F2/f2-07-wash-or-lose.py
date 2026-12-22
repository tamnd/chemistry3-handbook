"""F2, Chapter 7, fig:cry-wash-or-lose. Dirt and product after 0 to 6 washes with 10 g of water. The moving figure is interactive/wash-or-lose."""

from _f2_07_clean import DIRT
from _f2_07_curves import BENZOIC, BENZOIC_COLOUR, at

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

PRODUCT, FILM, WASH, N = 1.915, 3.0, 10.0, range(7)


def dirt(n, wash=WASH):
    """The share of the dirt that is left after n washes, in percent."""
    return 100 * (FILM / (FILM + wash)) ** n


def product(n, t, wash=WASH):
    """The share of the product that is left, in percent, when each wash takes what it can hold."""
    return max(0.0, 100 * (1 - n * wash * at(BENZOIC, t) / 100 / PRODUCT))


assert round(dirt(1)) == 23 and round(dirt(2), 1) == 5.3 and round(product(1, 0), 1) == 99.1
assert product(6, 60) < 100 * 2 / 3


@figure("f2-07-wash-or-lose", size=(FULL, 2.5), panels=2, kind="graph",
        alt="Two graphs against the number of washes from 0 to 6. Left: the dirt that is left falls from 100 to 23, then 5 and 1 percent, and stays near zero. Right: the product that is left falls "
            "in straight lines, to 95 percent after six washes at 0 degrees, to 89 percent at 25 degrees and to 64 percent at 60 degrees.")
def lose(a, b):
    for c in (a, b):
        c.view(-1.4, 11.4, -1.5, 7.6)
    f = ph.Frame(a, (0, 6), (0, 100), box=(0, 0, 9.0, 6.2))
    f.axes("", "", xticks=N, yticks=range(0, 101, 20), grid=True, over=(0.3, 0.3))
    a.path([f(n, dirt(n)) for n in N], color=DIRT, width=1.0, dash="dashed")
    for n in N:
        a.circle(f(n, dirt(n)), 0.15, fill=DIRT, color=None)
    for n in (1, 2):
        a.text(f(n, dirt(n)), f"{dirt(n):.0f} \\%", pos="above right", gap=3, size="small")
    a.text((0.15, 6.9), "\\% of the dirt that is left", pos="right", gap=0, size="small")
    a.text((9.0, -1.15), "washes", pos="left", gap=0, size="small")
    g = ph.Frame(b, (0, 6), (60, 100), box=(0, 0, 9.0, 6.2))
    g.axes("", "", xticks=N, yticks=range(60, 101, 10), grid=True, over=(0.3, 0.3))
    for t, colour in ((0, "#3B78A8"), (25, BENZOIC_COLOUR), (60, "#6B4E8E")):
        b.path([g(n, product(n, t)) for n in N], color=colour, width=1.0, dash="dashed")
        for n in N:
            b.circle(g(n, product(n, t)), 0.15, fill=colour, color=None)
        b.text(g(6, product(6, t)), f"{t} °C", pos="right", gap=5, color=colour, size="small")
    b.text((0.15, 6.9), "\\% of the product that is left", pos="right", gap=0, size="small")
    b.text((9.0, -1.15), "washes", pos="left", gap=0, size="small")
