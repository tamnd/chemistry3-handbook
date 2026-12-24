"""P6, Chapter 2, fig:bol-move-two. One exchange: 10, 12 and 8 molecules become 11, 10 and 9."""

from _p6_02 import ENERGY, FULL, MANY, WAY, arrow, levels, page, ways, words

from chb.figlib import figure


@figure("p6-02-move-two-molecules", size=(FULL, 2.5), kind="drawing",
        alt="Two ladders with thirty molecules. Before the exchange the levels have 10, 12 and 8 molecules, after "
            "it 11, 10 and 9. One arrow goes up from the middle level and one goes down. The ways change by the "
            "factor 12 times 11 divided by 11 times 9.")
def f(c):
    page(c, FULL, 2.5)
    assert ways(11, 10, 9) * 11 * 9 == ways(10, 12, 8) * 12 * 11
    for x, counts, s in ((0.9, (10, 12, 8), "before"), (7.9, (11, 10, 9), "after")):
        levels(c, x, x + 3.6, 1.4, 1.6, (0, 1, 2), counts, r=0.12)
        for e, n in enumerate(counts):
            words(c, x + 3.8, 1.4 + 1.6 * e, str(n), pos="right", color=WAY)
        words(c, x + 1.8, 5.6, s)
    arrow(c, (1.25, 3.15), (1.25, 4.5), color=ENERGY)
    arrow(c, (1.25, 2.9), (1.25, 1.5), color=ENERGY)
    arrow(c, (5.6, 3.0), (7.2, 3.0))
    words(c, 6.7, 0.5, "$12\\times11/(11\\times9) = 1.33$ times as many ways", color=MANY)
