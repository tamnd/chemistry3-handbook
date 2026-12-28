"""T3, Chapter 12, fig:gwr-tonnes-open-the-door. The steps of Articles 6, 12 and 14 of the European regulation on chemicals: 1, 10, 100 and 1000 tonnes a year for one maker or importer."""

from _t3 import FILL, MASS, WRONG, page, says, tint, words
from _t3_03 import Paper

from chb.figlib import FULL, figure


@figure("t3-12-tonnes-open-the-door", size=(FULL, 3.2), kind="graph",
        alt="A stair on a scale of tonnes a year from 0.1 to 10,000. Below 1 tonne there is no registration. From 1 tonne on one "
            "set of data is asked for, from 10 tonnes two sets and a report on safe use, from 100 tonnes three sets, from 1000 "
            "tonnes four.")
def views(c):
    page(c, FULL, 3.2)
    f = Paper(c, (1.3, 12.9), (1.65, 6.9), (0.1, 10000), (0, 4.6), xlog=True)
    f.bottom([0.1, 1, 10, 100, 1000, 10000], "tonnes a year for one maker or importer", names=["0.1", "1", "10", "100", "1000", "10{,}000"])
    f.left([0, 1, 2, 3, 4], "sets of data")
    steps = [(0.1, 0), (1, 1), (10, 2), (100, 3), (1000, 4), (10000, 4)]
    for (a, n), (b, _) in zip(steps, steps[1:]):
        p, q = f.at(a, n), f.at(b, n)
        if n:
            c.polygon([(p[0], 1.65), (q[0], 1.65), q, p], fill=tint(MASS, 0.9 - 0.13 * n), color=MASS, width=1.2, layer=FILL)
    words(c, f.at(0.316, 0)[0], 2.5, ["no", "registration"], colour=WRONG)
    for a, t in ((3.16, ["first set"]), (31.6, ["a second set", "and a report on", "safe use"]), (316, ["a third set"]), (3160, ["a fourth set"])):
        n = {3.16: 1, 31.6: 2, 316: 3, 3160: 4}[a]
        words(c, f.at(a, 0)[0], f.at(a, n)[1] - (0.5 if len(t) == 1 else 0.8), t)
    says(c, 13.2, 0.35, "our short words for the law")
