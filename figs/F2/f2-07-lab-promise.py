"""F2, Chapter 7, fig:cry-lab-promise. The crystals that the curve promises at 20 degrees, against the water that has left through the air, with two invented results."""

from _f2_07 import PUSH, STEEL
from _f2_07_curves import EPSOM, EPSOM_COLOUR, SUGAR, SUGAR_COLOUR, at

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SHARE = 120.37 / 246.48                                    # the mass of MgSO4 in one gram of Epsom salt


def sugar(gone, t=20):
    """Crystals from 100 g of sugar and 40 g of water, in grams."""
    return 100 - at(SUGAR, t) / 100 * (40 - gone)


def epsom(gone, t=20):
    """Crystals from 100 g of Epsom salt and 50 g of water: what is left is a full solution."""
    s = at(EPSOM, t) / 100
    return (SHARE * 100 - s * (50 - gone + (1 - SHARE) * 100)) / (SHARE - s * (1 - SHARE))


GONE = {"sugar": 0.6 + 0.9 + 2.1, "Epsom": 0.5 + 0.3 + 6.0}
FOUND = {"sugar": 22.9, "Epsom": 49.1}
assert abs(sugar(GONE["sugar"]) - 25.6) < 0.25 and abs(epsom(GONE["Epsom"]) - 50.2) < 0.25    # the page rounds the steps
assert abs(sugar(1) - sugar(0) - 2.0) < 0.05 and abs(epsom(1) - epsom(0) - 1.2) < 0.05
assert [round(sugar(0, t), 1) for t in (18, 20, 22, 25)] == [19.5, 18.4, 17.2, 15.4]
assert all(abs(epsom(0, t) - x) < 0.3 for t, x in ((18, 44.5), (20, 42), (22, 41), (25, 39)))


@figure("f2-07-lab-promise", size=(WIDE, 2.5), kind="graph",
        alt="Grams of crystals against grams of water that has left, from 0 to 10. Two straight lines: Epsom salt climbs from 42 to 54, sugar from 18 to 39. A dot for Epsom salt lies just under "
            "its line at 6.8 and 49.1. A dot for sugar lies farther under its line at 3.6 and 22.9.")
def promise(c):
    c.view(-1.6, 14.6, -1.6, 8.6)
    f = ph.Frame(c, (0, 10), (0, 60), box=(0, 0, 10.5, 7.2))
    f.axes("", "", xticks=range(0, 11, 2), yticks=range(0, 61, 10), grid=True, over=(0.3, 0.3))
    for name, line, colour, words in (("Epsom", epsom, EPSOM_COLOUR, "Epsom salt"), ("sugar", sugar, SUGAR_COLOUR, "sugar")):
        c.segment(f(0, line(0)), f(10, line(10)), color=colour, width=1.8)
        c.text(f(10, line(10)), words, pos="right", gap=8, color=colour, size="small")
        x, y = GONE[name], FOUND[name]
        c.segment(f(x, y), f(x, line(x)), color=PUSH, width=1.4)
        c.circle(f(x, y), 0.17, fill=colour, color=None)
    c.text((0.15, 8.0), "grams of crystals", pos="right", gap=0, size="small")
    c.text((10.5, -1.2), "grams of water that left", pos="left", gap=0, size="small", color=STEEL)
