"""T3, Chapter 9, fig:dlt-known-and-not-known. Of a large set of environmental chemicals, only about a quarter had high-quality
studies of their harm, about a third had none at all in any public source, and the rest had something in between. Counted by Judson
and others 2009 for 9912 substances. This is why "nothing found" is so often "nobody looked"."""

from _t3 import GREY, RIGHT, page, says, tint, words
from chb.figlib import FILL, figure


@figure("t3-09-known-and-not-known", size=(5.3, 2.6), kind="drawing",
        alt="A single wide bar standing for 9912 environmental chemicals. About a quarter on the left has high-quality studies of its "
            "harm, a middle part has some information, and about a third on the right has little or none in any public source. Most "
            "substances have no full account of their harm.")
def known(c):
    page(c, 5.3, 2.6)
    x0, x1, y0, y1 = 1.5, 12.4, 2.6, 3.8
    w = x1 - x0
    cuts = [x0, x0 + 0.279 * w, x0 + 0.660 * w, x1]              # high-quality, some, little or none
    fills = [RIGHT, tint(RIGHT, 0.55), tint(GREY, 0.7)]
    labs = [["high-quality", "studies"], ["some", "information"], ["little or none"]]
    cols = [RIGHT, GREY, GREY]
    words(c, (x0 + x1) / 2, y1 + 0.5, "of 9912 chemicals in the environment", colour="ink")
    for a, b, f in zip(cuts[:-1], cuts[1:], fills):
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=f, color="ink", width=0.8, layer=FILL)
    for a, b, lab, col in zip(cuts[:-1], cuts[1:], labs, cols):
        words(c, (a + b) / 2, y0 - 0.55, lab, colour=col, size="small")
    says(c, 13.2, 0.4, "counted over 200 public sources, Judson and others 2009")
