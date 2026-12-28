"""T6, Chapter 3, fig:sel-problem-which-row. Three rows with six chances in all: 2 and 4, 4 and 2, 3 and 3."""

from _t6 import FILL, TANK, page, rect, says, tint, words

from chb.figlib import FULL, figure


@figure("t6-03-problem-which-row", size=(FULL, 2.9), kind="drawing",
        alt="Three rows of two boxes with liquid. In row P the first box is small with 2 and the second large with 4. In row Q the "
            "large one with 4 comes first and the small one with 2 second. In row R both have 3.")
def views(c):
    page(c, FULL, 2.9)
    for k, (name, a, b) in enumerate((("P", 2, 4), ("Q", 4, 2), ("R", 3, 3))):
        y = 5.0 - 2.25 * k
        words(c, 0.9, y + 0.75, name)
        c.arrow((1.6, y + 0.75), (3.0, y + 0.75), width=1.4)
        for x, v in ((4.4, a), (8.6, b)):
            w = 0.62 * v
            rect(c, x - w / 2, y, x + w / 2, y + 1.2, colour=None, width=0, fill=tint(TANK, 0.82), layer=FILL)
            c.path([(x - w / 2, y + 1.6), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + 1.6)], color=TANK, width=2.0)
            c.segment((x - w / 2, y + 1.2), (x + w / 2, y + 1.2), color=TANK, width=0.8)
            words(c, x, y + 0.6, str(v))
        c.arrow((5.8, y + 0.75), (7.2, y + 0.75), width=1.4)
        c.arrow((10.0, y + 0.75), (11.4, y + 0.75), width=1.4)
        words(c, 12.1, y + 0.75, "?")
    says(c, 13.2, 7.1, "invented")
