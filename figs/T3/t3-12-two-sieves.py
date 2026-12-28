"""T3, Chapter 12, fig:gwr-two-sieves. Two rules as sieves. The list holds back the known harm. The duty to show data holds back what nobody has tested."""

from _t3 import GREY, MASS, page, words
from _t3_12 import SULFUR, sieve, substance

from chb.figlib import FULL, figure

S = [(True, True), (True, False), (False, True), (False, False), (False, True), (False, False)]


@figure("t3-12-two-sieves", size=(FULL, 3.4), kind="drawing",
        alt="Two sieves with the same six substances. On the left sieve lies one cross, the one on the list, and five fall through, "
            "among them a cross with a dashed ring. On the right sieve lie three marks with a dashed ring, and three tested ones "
            "fall through, among them the cross.")
def views(c):
    page(c, FULL, 3.4)
    for x, name, under, ink, stops in ((3.45, "a rule with a list", "no name on the list, no stop", MASS, (0,)), (10.0, "a duty to show data", "no data, no market", SULFUR, (1, 3, 5))):
        words(c, x, 8.2, name, colour=ink)
        words(c, x, 7.7, "from the factory", colour="mutedtext")
        for i, s in enumerate(S):
            u = x - 2.0 + 0.8 * i
            substance(c, u, 7.0, *s)
            c.segment((u, 6.7), (u, 5.05 if i in stops else 4.35), color=GREY, width=0.7, dash="dotted")
            if i in stops:
                substance(c, u, 4.72, *s)
            else:
                c.arrow((u, 4.0), (u, 3.2), color=GREY, width=0.9)
                substance(c, u, 2.85, *s)
        sieve(c, x, 4.3, 5.4, ink, 14)
        c.segment((x - 2.7, 2.5), (x + 2.7, 2.5), color=GREY, width=1.6)
        words(c, x, 2.1, "in the shop", colour="mutedtext")
        words(c, x, 1.5, under, colour=ink)
    c.segment((6.73, 1.3), (6.73, 8.3), color="light", width=0.8)
    for x, s, t in ((0.6, (True, True), "does harm"), (4.2, (False, True), "does no harm"), (8.3, (False, False), "with a ring: not tested")):
        substance(c, x, 0.55, *s)
        words(c, x + 0.35, 0.55, t, pos="right", colour="mutedtext")
