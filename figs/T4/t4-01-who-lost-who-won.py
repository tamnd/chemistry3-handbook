"""T4, Chapter 1, Section 4. The end of the crop for six groups of people."""

from _t4_01 import BACK, FULL, GONE, GREY, MASS, RIGHT, WRONG, figure, page, tint, words

H = 2.95
ROWS = [("farmers in India", -1, "lost a crop, which many had not chosen", True),
        ("workers at the steeping vats", -1, "lost their wage", False),
        ("planters", -1, "lost their trade", False),
        ("shareholders of the dye firm", 1, r"got 24 percent a year", True),
        ("buyers of cloth", 1, "paid a little less for blue", False),
        ("people at the river of the works", 0, "got a waste that nobody measured", False)]


@figure("t4-01-who-lost-who-won", size=(FULL, H), kind="drawing",
        alt="A table of six groups. Farmers in India lost a crop which many had not chosen; there are numbers. Workers at the steeping vats lost their wage; no numbers. Planters lost their trade; no numbers. Shareholders got 24 percent a year; there are numbers. Buyers of cloth paid a little less for blue; no numbers. People at the river of the works got a waste that nobody measured; no numbers.")
def way(c):
    page(c, FULL, H)
    words(c, 0.3, 7.1, "who", pos="right", colour="mutedtext")
    words(c, 6.1, 7.1, "what happened", pos="right", colour="mutedtext")
    words(c, 12.55, 7.1, "numbers", colour="mutedtext")
    for k, (who, sign, what, known) in enumerate(ROWS):
        y = 6.35 - 1.05 * k
        if k % 2 == 0:
            c.rounded_rect(0.1, y - 0.5, 13.35, y + 0.5, 0.1, color=None, width=0, fill=tint(GREY, 0.92), layer=BACK)
        words(c, 0.3, y, who, pos="right")
        if sign:
            c.path([(5.65, y - 0.3 * sign), (5.65, y + 0.3 * sign)], color=RIGHT if sign > 0 else WRONG, width=2.2, arrow="->")
        else:
            words(c, 5.65, y, "?", colour=GONE)
        words(c, 6.1, y, what, pos="right")
        c.circle((12.55, y), 0.17, color=MASS, width=1.3, fill=MASS if known else "#ffffff")
