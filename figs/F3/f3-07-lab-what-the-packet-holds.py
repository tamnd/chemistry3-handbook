"""F3, Chapter 7, fig:rep-lab-what-the-packet-holds. The one weighing of twenty simulated bags, cut into tea and paper, over the mass on the packet."""

from _f3_07 import RANGE, READ, tint
from _f3_07_lab import ALL, FIVE

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

PACKET, PAPER = 40, 4 * FIVE
TEA = ALL - PAPER
assert (f"{PAPER:.2f}", f"{TEA:.2f}", f"{TEA:.1f}") == ("6.16", "41.10", "41.1")


@figure("f3-07-lab-what-the-packet-holds", size=(WIDE, 1.8), aspect="auto", kind="graph",
        alt="Two bars on one axis from 0 to 50 grams. The upper one, all twenty bags with 47.26 grams, has 41.1 grams of tea and 6.16 grams of paper. "
            "The lower one, the 40 grams on the packet, ends a little before the end of the tea.")
def what_the_packet_holds(c):
    f = ph.Frame(c, (0, 50), (0, 3.4))
    f.axes("", "", xticks=(0, 10, 20, 30, 40, 50), yticks=[], over=(0, 0), grid=False)

    def bar(a, b, y, colour, words, light=0.6):
        c.polygon([f(a, y), f(b, y), f(b, y + 0.8), f(a, y + 0.8)], fill=tint(colour, light), color=colour, width=0.9)
        c.text(f((a + b) / 2, y + 0.4), words, gap=0)

    bar(0, TEA, 1.9, RANGE, f"tea, {TEA:.1f} g")
    bar(TEA, ALL, 1.9, READ, "paper")
    bar(0, PACKET, 0.45, "#666666", "on the packet: 40 g of tea", 0.85)
    c.text(f(0.3, 3.05), "twenty bags on the pan together, 47.26 g", pos="right", gap=0)
    c.segment(f(PACKET, 0.45), f(PACKET, 2.7), width=0.8, dash="dashed")
    c.text(f(25, -1.0), "mass, g", gap=0)
