"""P4, Chapter 14, fig:osc-where. A brake that comes late in a living cell, and three periods on one axis."""

import math

from _p4_14 import BRAKE, FORWARD, FULL, HIDDEN, MEAN, card, frame, page, stops, tint

from chb.figlib import figure


@figure("p4-14-where-it-lives", size=(FULL, 2.7), kind="drawing",
        alt="Three boxes in a row: a gene, its protein, and the protein that piles up in the night. A line with a bar leads from the last box back to the "
            "gene: the protein blocks its own gene. An axis of periods in powers of ten has three marks: the cell of our record near 6 seconds, a "
            "dish with dozens of seconds, and the clock of living cells with one day.")
def where(c):
    page(c, FULL, 2.7)
    for x, words, colour in ((0.3, "a gene", FORWARD), (4.75, "its protein", HIDDEN), (9.2, "much protein", BRAKE)):
        card(c, x, 4.2, x + 3.6, 5.1, colour, tint(colour, 0.9))
        c.text((x + 1.8, 4.65), words, pos="center", color=colour)
    c.path([(4.0, 4.65), (4.65, 4.65)], width=1.4, color="muted", arrow="->")
    c.path([(8.45, 4.65), (9.1, 4.65)], width=1.4, color="muted", arrow="->")
    c.path([(11.0, 5.15), (11.0, 5.75), (2.1, 5.75)], color=BRAKE, width=1.2)
    stops(c, [(2.1, 5.75), (2.1, 5.2)], color=BRAKE)
    c.text((6.55, 6.1), "stops its own gene, hours later", pos="center", color=BRAKE)
    f = frame(c, (0, 6), (0, 1), (0.9, 1.15, 12.3, 2.0))
    f.axes("\\text{period}", "", "s", "", xticks=range(7), yticks=(), xticklabels=["1", "10", "10^2", "10^3", "10^4", "10^5", "10^6"], over=0.2)
    c.point(f(math.log10(MEAN), 0), color=HIDDEN, r=3.0)
    c.text(f(math.log10(MEAN), 0.75), "our record", pos="center", color=HIDDEN)
    c.segment(f(1.3, 0.12), f(1.9, 0.12), color=HIDDEN, width=3.0)
    c.text(f(1.95, 1.45), "dozens of seconds: a dish", pos="center", color=HIDDEN)
    c.point(f(math.log10(86400), 0), color=BRAKE, r=3.0)
    c.text(f(math.log10(86400), 0.75), "one day: living cells", pos="center", color=BRAKE)
