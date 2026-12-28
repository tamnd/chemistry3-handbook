"""T3, Chapter 12, fig:gwr-nearly-the-same-shape. Bisphenol A and bisphenol S drawn flat. Only the bridge differs: a carbon atom with two CH3 groups, or a sulfur atom with two oxygen atoms."""

from _t3 import MASS, page, words
from _t3_12 import SULFUR, bisphenol

from chb.figlib import FULL, figure


@figure("t3-12-nearly-the-same-shape", size=(FULL, 3.0), kind="structure",
        alt="Two flat formulas side by side. Both have a ring with an OH group on the left and on the right. In bisphenol A the "
            "bridge is a carbon atom with two CH3 groups. In bisphenol S it is a sulfur atom with two oxygen atoms.")
def views(c):
    page(c, FULL, 3.0)
    for x, b, name, inside, ink in ((3.4, "A", "bisphenol A", "the bridge: a carbon atom", MASS), (10.05, "S", "bisphenol S", "the bridge: a sulfur atom", SULFUR)):
        words(c, x, 6.95, name, colour=ink, size="normalsize")
        bisphenol(c, x, 4.25, b, 0.66)
        words(c, x, 2.35, inside, colour=ink)
    c.segment((6.73, 2.0), (6.73, 7.2), color="light", width=0.8)
    words(c, 6.73, 1.2, ["the same in both: two rings, and an OH group", "at each end"], colour="ink")
