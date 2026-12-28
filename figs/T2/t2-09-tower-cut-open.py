"""T2, Chapter 9, fig:dst-tower-cut-open. A column cut open, with its five parts."""

from _t2_09 import FEED, FULL, GREY, HEAT, feeds, foot, head, page, tower, words

from chb.figlib import figure


@figure("t2-09-tower-cut-open", size=(FULL, 3.6), kind="apparatus",
        alt="A tower cut open with six trays. On each tray lies liquid, held by a small wall, and a channel at the side leads it down. "
            "Vapour goes up through the holes. A condenser stands above, a boiler below, and the feed comes in at the middle.")
def views(c):
    page(c, FULL, 3.6)
    x, y, w, h = 3.6, 2.0, 2.9, 5.2
    v = tower(c, x, y, w, h, 6, chan=0.36, lip=0.2)
    t = head(c, x, y, w, h, high=0.42, out=2.3, box=(1.7, 0.55))
    b = foot(c, x, y, w, out=2.3, low=0.2, up=0.42)
    m = v[3] + 0.42
    feeds(c, x, m, 1.2)
    words(c, x - 1.3, m, "feed", pos="left", colour=FEED)
    words(c, t["product"][0], t["product"][1], "top product", pos="right")
    words(c, b["product"][0], b["product"][1], ["bottom", "product"], pos="right")
    words(c, *t["heat"], "heat out", pos="right", colour=HEAT)
    words(c, *b["heat"], "heat in", pos="right", colour=HEAT)
    words(c, 7.15, 6.7, "reflux", pos="right")
    for name, p, q in (("tray with holes", (8.0, v[4]), (x + 2.2, v[4])), ("small wall", (8.0, v[3] + 0.75), (x + w - 0.42, v[3] + 0.16)),
                       ("channel", (8.0, v[3] - 0.05), (x + w - 0.2, v[3] - 0.2))):
        c.segment(p, q, color=GREY, width=0.7)
        words(c, p[0] + 0.05, p[1], name, pos="right")
    for a, bb, name in ((m + 0.35, y + h, "upper part"), (y, m - 0.35, "lower part")):
        c.path([(1.75, a), (1.6, a), (1.6, bb), (1.75, bb)], color=GREY, width=0.8)
        words(c, 1.45, (a + bb) / 2, name.split(), pos="left")
