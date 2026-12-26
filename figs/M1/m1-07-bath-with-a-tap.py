"""M1, Chapter 7: bath with a tap."""

from _m1_07 import FILL, GREY, ONE, arrow, page, tint, words

from chb.figlib import FULL, figure


H = 2.35


@figure("m1-07-bath-with-a-tap", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two baths with the same drain. In the left one a tap runs, the water stands at one mark, and one arrow leaves at the drain. In the right one the "
            "tap runs four times as strong, the water stands at two marks, and four arrows leave at the drain.")
def bath(c):
    page(c, FULL, H)
    for x, level, n, a, b in ((0.5, 1, 1, "level 1", "drain 1"), (7.4, 2, 4, "level 2", "drain 4")):
        y0, w, s = 1.6, 4.6, 1.05
        c.polygon([(x, y0), (x + w, y0), (x + w, y0 + level * s), (x, y0 + level * s)], fill=tint(ONE, 0.78), color=None, layer=FILL)
        c.segment((x, y0 + level * s), (x + w, y0 + level * s), color=ONE, width=1.2)
        c.path([(x, y0 + 2.75), (x, y0), (x + 2.0, y0)], color="ink", width=2.0)
        c.path([(x + 2.8, y0), (x + w, y0), (x + w, y0 + 2.75)], color="ink", width=2.0)
        c.path([(x + 2.0, y0), (x + 2.0, y0 - 0.35)], color="ink", width=2.0)
        c.path([(x + 2.8, y0), (x + 2.8, y0 - 0.35)], color="ink", width=2.0)
        for k in range(1, 3):
            c.segment((x, y0 + k * s), (x + 0.22, y0 + k * s), color="ink", width=1.0)
        for k in range(n):
            q = x + 2.4 + 0.18 * (k - (n - 1) / 2)
            arrow(c, (q, y0 - 0.1), (q, y0 - 0.95), ONE, 1.2)
        c.path([(x - 0.15, 5.55), (x + 1.0, 5.55), (x + 1.0, 5.05)], color=GREY, width=5.0)
        for k in range(n):
            q = x + 1.0 + 0.09 * (k - (n - 1) / 2)
            c.segment((q, 5.0), (q, y0 + level * s), color=ONE, width=1.2)
        words(c, x + 1.35, 5.5, "tap: the initiator, " + ("1" if n == 1 else "4 times as open"), "mutedtext", "right")
        words(c, x + w + 0.15, y0 + level * s, a, ONE, "right")
        words(c, x + 3.05, 0.85, b, pos="right")
    words(c, 5.95, 0.3, "Twice the level: four times the deaths, for radicals leave in pairs.")
