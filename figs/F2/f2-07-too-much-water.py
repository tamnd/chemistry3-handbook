"""F2, Chapter 7, fig:cry-too-much-water. The best yield of 2.00 g of benzoic acid against the water, for two cold ends."""

from _f2_07 import PUSH
from _f2_07_curves import BENZOIC, BENZOIC_COLOUR, at

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

M = 2.00
ICE, ROOM = at(BENZOIC, 0), at(BENZOIC, 20)
LEAST = 100 * M / at(BENZOIC, 100)


def percent(w):
    """The share that comes back from ice, rounded, with a half going up."""
    return int(100 * (M - ICE * w / 100) / M + 0.5 + 1e-9)


assert (ICE, ROOM, round(LEAST)) == (0.17, 0.29, 34)
assert [percent(w) for w in (50, 100, 200)] == [96, 92, 83]
END = 100 * M / ROOM
assert round(END) == 690


@figure("f2-07-too-much-water", size=(WIDE, 2.7), kind="graph",
        alt="Grams that can come back against grams of water from 0 to 800. Two straight lines go down from almost 2 grams at 34 grams of water. The line for ice at 0 degrees is at 0.6 grams "
            "for 800 grams of water. The line for 20 degrees reaches zero at 690 grams. Points on the upper line at 50, 100 and 200 grams of water carry 96, 92 and 83 percent.")
def water(c):
    c.view(-1.2, 13.4, -1.35, 7.6)
    f = ph.Frame(c, (0, 800), (0, 2.2), box=(0, 0, 12.0, 6.6))
    f.axes("", "", xticks=range(0, 801, 100), yticks=(0, 0.5, 1.0, 1.5, 2.0), grid=True, over=(0.3, 0.3))
    c.segment(f(LEAST, M - ICE * LEAST / 100), f(800, M - ICE * 8), color="#3B78A8", width=2.0)
    c.segment(f(LEAST, M - ROOM * LEAST / 100), f(END, 0), color=BENZOIC_COLOUR, width=2.0)
    for w in (50, 100, 200):
        g = M - ICE * w / 100
        c.circle(f(w, g), 0.13, fill="#3B78A8", color=None)
        c.text(f(w, g), f"{percent(w)} \\%", pos="above" if w == 50 else "above right", gap=4 if w == 50 else 2, size="small")
    c.circle(f(END, 0), 0.16, fill="white", color=PUSH, width=1.6)
    c.text(f(END, 0.02), "no crystal", pos="above right", gap=5, color=PUSH, size="small")
    c.text(f(560, M - ICE * 5.6), "ends in ice, 0 °C", pos="above right", gap=3, color="#3B78A8")
    c.text(f(330, M - ROOM * 3.3), "ends at 20 °C", pos="below left", gap=4, color=BENZOIC_COLOUR)
    c.text((0.15, 7.15), "g that come back, at best", pos="right", gap=0, size="small")
    c.text((12.0, -1.05), "g of water", pos="left", gap=0, size="small")
