"""T2, Chapter 9, fig:dst-look-here-first. The tower with three streams over its border and two circles."""

from _t2_09 import FEED, FULL, LIQUID, VAPOUR, feeds, foot, head, page, tower, words

from chb.figlib import figure


@figure("t2-09-look-here-first", size=(FULL, 3.45), kind="apparatus",
        alt="A tower with trays. The feed comes in at the middle from the left. At the top vapour goes to a condenser, and liquid comes "
            "back and leaves as top product. At the bottom liquid goes to a boiler, vapour comes back and the bottom product leaves.")
def views(c):
    page(c, FULL, 3.45)
    x, y, w, h = 4.4, 2.05, 1.7, 4.5
    v = tower(c, x, y, w, h, 7, vapours=False, drop=False)
    t = head(c, x, y, w, h, high=0.85, out=2.4)
    b = foot(c, x, y, w, out=2.4)
    feeds(c, x, v[3] + 0.36, 1.6)
    words(c, x - 1.7, v[3] + 0.36, "feed", pos="left", colour=FEED)
    words(c, *t["product"], "top product", pos="right", colour=LIQUID)
    words(c, *b["product"], "bottom product", pos="right", colour=LIQUID)
    for (p, q), n in (((7.35, 7.1), "1"), ((7.35, 1.93), "2")):
        c.circle((p, q), 0.24, fill="#FFFFFF", color="ink", width=1.0)
        words(c, p, q, n)
    words(c, 0.35, 7.7, ["circle 1: vapour up,", "liquid back"], pos="right")
    words(c, 0.35, 1.5, ["circle 2: liquid down,", "vapour back"], pos="right")
    words(c, 11.2, 4.1, "vapour", colour=VAPOUR)
    words(c, 11.2, 3.65, "liquid", colour=LIQUID)
    words(c, *t["heat"], "heat out", pos="right", colour="#B91C1C")
    words(c, *b["heat"], "heat in", pos="right", colour="#B91C1C")
