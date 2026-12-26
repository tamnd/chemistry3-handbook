"""T2, Chapter 9, fig:dst-box-round-the-bottom. The balance round the lower part: liquid in, vapour and bottom product out."""

from _t2_09 import FEED, FULL, GREY, LIQUID, VAPOUR, feeds, foot, head, page, tower, words

from chb.figlib import figure


@figure("t2-09-box-round-the-bottom", size=(FULL, 3.4), kind="drawing",
        alt="The same tower with a dashed box round its lower part and the boiler. Liquid enters the box from above, vapour leaves it "
            "upwards, and the bottom product leaves to the right. The feed comes in over the box.")
def views(c):
    page(c, FULL, 3.4)
    x, y, w, h = 3.4, 1.85, 1.9, 4.5
    v = tower(c, x, y, w, h, 7, vapours=False, drop=False)
    head(c, x, y, w, h, high=0.65, out=2.0)
    b = foot(c, x, y, w, out=2.0)
    m = v[3] + 0.35
    feeds(c, x, m, 1.3)
    words(c, x - 1.4, m, ["feed", "$x_\\mathrm{F}$"], pos="left", colour=FEED)
    cut = v[3] - 0.13
    c.polygon([(2.7, 0.2), (8.7, 0.2), (8.7, cut), (2.7, cut)], fill=None, color="ink", width=1.3, dash="dashed")
    c.arrow((x + 0.75, cut - 0.30), (x + 0.75, cut + 0.36), color=VAPOUR, width=2.0)
    c.arrow((x + 1.25, cut + 0.30), (x + 1.25, cut - 0.36), color=LIQUID, width=2.0)
    words(c, *b["product"], ["bottom product", r"$\dot n_\mathrm{B},\ x_\mathrm{B}$"], pos="right", colour=LIQUID)
    words(c, 9.45, 6.1, "in, from above:", pos="right")
    words(c, 9.45, 5.65, r"$\dot n_\mathrm{L}',\ x$", pos="right", colour=LIQUID)
    words(c, 9.45, 4.9, "out, upwards:", pos="right")
    words(c, 9.45, 4.45, r"$\dot n_\mathrm{V}',\ y$", pos="right", colour=VAPOUR)
    c.segment((9.3, 5.85), (x + 1.36, cut + 0.2), color=GREY, width=0.6)
    c.segment((9.3, 4.65), (x + 0.86, cut + 0.28), color=GREY, width=0.6)
