"""T1, Chapter 3, Section 1. The four terms and what they do to the store."""

from _t1 import GREY, MASS, arrow, dotted_box, page, tint, words

from chb.figlib import FULL, figure

H = 2.75
UP, DOWN = "#15803D", "#B45309"


def sign(c, x, y, plus):
    c.circle((x, y), 0.24, color=UP if plus else DOWN, width=1.3, fill="white")
    c.segment((x - 0.13, y), (x + 0.13, y), color=UP if plus else DOWN, width=1.6)
    if plus:
        c.segment((x, y - 0.13), (x, y + 0.13), color=UP, width=1.6)


@figure("t1-03-four-terms", size=(FULL, H), kind="drawing",
        alt="A tank with a level stands inside a dotted line. From the left an arrow marked in crosses the line and fills the tank, with a plus. To the right an arrow marked out leaves the tank and crosses the line, with a minus. Inside the line stand two small boxes: made, with an arrow to the tank and a plus, and used up, with an arrow from the tank and a minus. These two do not cross the line.")
def way(c):
    page(c, FULL, H)
    dotted_box(c, 2.75, 0.45, 10.75, 6.55)
    c.path([(5.55, 2.35), (7.95, 2.35), (7.95, 3.5), (5.55, 3.5)], closed=True, color=None, fill=tint(MASS, 0.62), layer=0)
    c.path([(5.55, 4.65), (5.55, 2.35), (7.95, 2.35), (7.95, 4.65)], width=1.5)
    c.segment((5.55, 3.5), (7.95, 3.5), color=MASS, width=1.2)
    words(c, 6.75, 2.9, "stored")
    arrow(c, [(0.6, 4.0), (5.45, 4.0)], width=2.0)
    arrow(c, [(8.05, 2.75), (12.9, 2.75)], width=2.0)
    words(c, 1.1, 4.4, "in", size="large")
    words(c, 12.3, 3.15, "out", size="large")
    sign(c, 4.2, 4.0, True)
    sign(c, 9.35, 2.75, False)
    for x, y, t in ((6.75, 5.85, "made"), (6.75, 1.05, "used up")):
        c.path([(x - 0.85, y - 0.32), (x + 0.85, y - 0.32), (x + 0.85, y + 0.32), (x - 0.85, y + 0.32)], closed=True, width=1.0, fill=tint(GREY, 0.88))
        words(c, x, y, t)
    c.arrow((6.75, 5.5), (6.75, 3.6), color=MASS, width=2.0)
    c.arrow((6.75, 2.3), (6.75, 1.42), color=MASS, width=2.0)
    sign(c, 7.2, 4.95, True)
    sign(c, 7.2, 1.85, False)
    words(c, 12.1, 5.6, ["These two cross", "the line."], colour="mutedtext")
    c.segment((12.1, 5.1), (12.1, 3.5), color="muted", width=0.6)
    words(c, 9.35, 1.05, ["inside", "the line"], colour="mutedtext")
