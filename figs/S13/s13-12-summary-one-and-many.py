"""S13, Chapter 12, fig:dec-summary-one-and-many. One decay gives a name, many decays give a clock."""

from _s13 import page
from _s13_tags import INKS, box, link

from chb.figlib import FULL, figure


@figure("s13-12-summary-one-and-many", size=(FULL, 2.7), kind="map",
        alt="Two rows of boxes. Above: one nucleus decays; two sums, top and bottom; the new element. Below: one atom is pure chance; many atoms: "
            "half and half again; a clock for bones and rocks. An arrow goes down from one nucleus decays to one atom is pure chance.")
def ideas(c):
    page(c, FULL, 2.7)
    up = [box(c, x, 5.3, 3.3, 1.5, words, colour=INKS[1]) for x, words in ((2.0, ["one nucleus", "decays"]), (6.75, ["two sums:", "top and bottom"]), (11.5, ["the name of the", "new element"]))]
    low = [box(c, x, 1.6, 3.3, 1.5, words, colour=INKS[0]) for x, words in ((2.0, ["one atom:", "pure chance"]), (6.75, ["a rule: half", "and half again"]), (11.5, ["a clock for", "bones and rocks"]))]
    for row in (up, low):
        for p, q in zip(row, row[1:], strict=False):
            link(c, p, q)
    link(c, up[0], low[0], "but when?", side=1)
    c.text((4.4, 2.75), "many atoms", size="footnotesize", color="mutedtext")
    c.text((9.1, 2.75), "a known start", size="footnotesize", color="mutedtext")
