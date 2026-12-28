"""T2, Chapter 9, fig:dst-box-round-the-top. The balance round the upper part: vapour in, liquid and top product out."""

from _t2_09 import FEED, FULL, GREY, LIQUID, VAPOUR, feeds, foot, head, page, tower, words

from chb.figlib import figure


@figure("t2-09-box-round-the-top", size=(FULL, 3.4), kind="drawing",
        alt="A tower with a dashed box round its upper part and the condenser. Vapour enters the box from below, liquid leaves it "
            "downwards, and the top product leaves to the right. The feed comes in under the box.")
def views(c):
    page(c, FULL, 3.4)
    x, y, w, h = 3.4, 1.85, 1.9, 4.5
    v = tower(c, x, y, w, h, 7, vapours=False, drop=False)
    t = head(c, x, y, w, h, high=0.65, out=2.0)
    foot(c, x, y, w, out=2.0)
    m = v[3] + 0.35
    feeds(c, x, m, 1.3)
    words(c, x - 1.4, m, ["feed", "$x_\\mathrm{F}$"], pos="left", colour=FEED)
    cut = v[1] - 0.16
    c.polygon([(2.7, cut), (8.7, cut), (8.7, 8.35), (2.7, 8.35)], fill=None, color="ink", width=1.3, dash="dashed")
    c.arrow((x + 0.75, cut - 0.30), (x + 0.75, cut + 0.36), color=VAPOUR, width=2.0)
    c.arrow((x + 1.25, cut + 0.30), (x + 1.25, cut - 0.36), color=LIQUID, width=2.0)
    words(c, *t["product"], ["top product", r"$\dot n_\mathrm{D},\ x_\mathrm{D}$"], pos="right", colour=LIQUID)
    words(c, 9.45, 5.2, "in, from below:", pos="right")
    words(c, 9.45, 4.75, r"$\dot n_\mathrm{V},\ y$", pos="right", colour=VAPOUR)
    words(c, 9.45, 3.95, "out, downwards:", pos="right")
    words(c, 9.45, 3.5, r"$\dot n_\mathrm{L},\ x$", pos="right", colour=LIQUID)
    c.segment((9.3, 4.95), (x + 0.86, cut - 0.05), color=GREY, width=0.6)
    c.segment((9.3, 3.7), (x + 1.36, cut - 0.2), color=GREY, width=0.6)
