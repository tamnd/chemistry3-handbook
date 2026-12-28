"""T3, Chapter 12, fig:gwr-error-free-of-means-better. Two packs with a true label. In one a cousin does the job. In the other there never was such a job."""

from _t3 import GREY, MASS, RIGHT, page, words
from _t3_12 import bisphenol, pack

from chb.figlib import FULL, figure


@figure("t3-12-error-free-of-means-better", size=(FULL, 2.6), kind="drawing",
        alt="Two packs. On the first stands Bottle, free of BPA, and beside it a molecule with the words the job is done by a "
            "cousin. On the second stands Table salt, free of CFCs, and beside it the words there never was such a job.")
def views(c):
    page(c, FULL, 2.6)
    pack(c, 1.7, 2.2, 2.6, 2.3, ["Bottle", "Free of BPA"], "bottle", MASS)
    bisphenol(c, 4.95, 3.9, "S", 0.3)
    words(c, 4.95, 2.45, ["a cousin does", "the same job"], colour="ink")
    c.segment((6.95, 1.6), (6.95, 5.6), color="light", width=0.8)
    pack(c, 8.7, 2.2, 2.6, 2.3, ["Table salt", "Free of CFCs"], "box", GREY)
    words(c, 11.75, 3.3, ["In salt there", "never was a job", "for CFCs"], colour="ink")
    c.segment((0.2, 2.16), (3.3, 2.16), color=GREY, width=2)
    c.segment((7.2, 2.16), (10.2, 2.16), color=GREY, width=2)
    words(c, 3.4, 1.1, "Ask: who does the job now?", colour=RIGHT)
    words(c, 10.1, 1.1, "Ask: was it ever there?", colour=RIGHT)
