"""P7, Chapter 12, fig:pou-glasses-on-the-map. A pH is a line on the map and no point."""

from _p7 import page
from _p7_12 import IRON, O2, S, countries, draw, paper, say, segments, water

from chb.figlib import FULL, MARK, figure

GLASSES = (("vinegar", 2.4), ("rain", 5.6), ("sea water", 8.1), ("soda", 11.6), ("lime water", 12.6))


def floor(x):
    """The border of the metal at pH x."""
    return IRON["fe"] if x < IRON["p1"] else IRON["magfe"] - S * x


assert round(floor(11.6), 2) == -0.77 and segments(IRON)["magfe"][0][0] == IRON["p1"]


@figure("p7-12-glasses-on-the-map", size=(FULL, 3.4), kind="graph",
        alt="The map of iron with five upright bars from the border of the metal to the line of oxygen: vinegar at pH 2.4, rain at 5.6, sea water at 8.1, washing soda at 11.6 and lime "
            "water at 12.6. The bars of soda and lime water pass only through the fields of the solids.")
def glasses(c):
    page(c, FULL, 3.4)
    f = paper(c, (1.5, 1.2, 12.9, 7.4))
    countries(c, f)
    draw(c, f, width=0.9)
    water(c, f)
    for k, (name, x) in enumerate(GLASSES):
        c.segment(f(x, floor(x)), f(x, O2 - S * x), width=3.2, color="accent", layer=MARK)
        y = O2 - S * x + 0.02
        if name == "soda":
            say(c, f(x - 0.1, y), "washing soda", pos="above", gap=16)
            c.segment(f(x, y), f(x - 0.05, y + 0.2), width=0.6, color="muted")
        else:
            say(c, f(x, y), name, pos="above", gap=3)
    for words, at in ((r"$\mathrm{Fe}$", (4, -0.8)), (r"$\mathrm{Fe^{2+}}$", (4, 0)), (r"$\mathrm{Fe_2O_3}$", (9.9, 0.2)), (r"$\mathrm{Fe_3O_4}$", (10.1, -0.495))):
        c.text(f(*at), words)
