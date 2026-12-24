"""B1, Chapter 10, fig:swe-error. The wrong idea, sugar and starch as two things, and the right one, a chain that falls into glucose."""

from itertools import pairwise

from _b1 import page
from _b1_10 import ALPHA, GREY, OTHER, arrow, heading, panel, say, tile
from chb.figlib import FULL, figure

H = 2.7
WATER = "#0E7490"


@figure("b1-10-error-starch-is-not-sugar", size=(FULL, H), kind="drawing",
        alt="Above, the wrong idea: two boxes with a gap between them. One says sugar: sweet, dissolves. The other says starch: not sweet, a powder. Below, the right idea: a chain of six hexagons with an oxygen atom between each two. Five drops of water, one for each link, stand above. An arrow leads to six separate hexagons with the word glucose.")
def f(c):
    page(c, FULL, H)
    heading(c, 0.2, 6.35, "the wrong idea", GREY, "right")
    for x, a, b in ((4.0, "sugar", "sweet, dissolves"), (9.0, "starch", "not sweet, a powder")):
        panel(c, x, 5.0, x + 4.1, 6.6, GREY)
        heading(c, x + 2.05, 6.15, a)
        say(c, x + 2.05, 5.5, b)
    say(c, 8.55, 5.8, "?", OTHER)
    c.segment((0.2, 4.55), (13.26, 4.55), color="light", width=0.8)
    heading(c, 0.2, 4.1, "the right one", "ink", "right")
    y, xs = 2.05, [0.75 + 1.12 * k for k in range(6)]
    for a, b in pairwise(xs):
        c.segment((a + 0.36, y), (b - 0.36, y), color=ALPHA, width=1.6)
        c.circle(((a + b) / 2, y), 0.1, color="white", width=0.5, fill=ALPHA)
        m = (a + b) / 2
        c.text((m, y + 1.15), r"\footnotesize H$_2$O", color=WATER)
        arrow(c, (m, y + 0.9), (m, y + 0.25), WATER, 0.7)
    for x in xs:
        tile(c, (x, y), 0.4, 0, fill="white")
    arrow(c, (7.35, y), (8.35, y))
    for k in range(6):
        tile(c, (9.3 + 1.5 * (k % 3) + (0.1 if k > 2 else 0), y + 0.62 - 1.15 * (k // 3)), 0.4, 0 if k % 2 else 12, fill="white")
    say(c, 3.55, 0.5, "starch: a chain of sugar")
    say(c, 10.8, 0.35, "glucose")
