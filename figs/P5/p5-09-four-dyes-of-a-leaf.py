"""P5, Chapter 9, fig:cfl-four-dyes. A strip of paper on which the dyes of a leaf have come apart."""

import math

from _p5_09 import FULL, GREY, W, colour, dye, figure, page, say, says

H = 2.5


def left(name, high):
    return colour(10 ** (-high * dye(name) / dye(name).max()))


@figure("p5-09-four-dyes-of-a-leaf", size=(FULL, H), kind="drawing",
        alt="A strip of paper with a start line at its left end and four spots. From the start line on they are: chlorophyll b in a yellow-green, chlorophyll a in a pale blue-green, a yellow dye, and far away the orange-yellow carrot dye. An arrow shows the way of the liquid.")
def draw(c):
    page(c, FULL, H)
    c.rounded_rect(0.4, 2.35, W - 0.4, 4.55, 0.08, color=GREY, width=1.0, fill="#FBFAF6")
    c.segment((1.3, 2.35), (1.3, 4.55), color=GREY, width=0.8, dash="dashed")
    say(c, 1.3, 4.95, "start", pos="center", size="small", color="mutedtext")
    for x, name, fill, takes in ((3.3, "chlorophyll b", left("chlorophyll_b", 2.0), "453 and 642 nm"), (5.6, "chlorophyll a", left("chlorophyll_a", 2.0), "428 and 660 nm"),
                                 (8.2, "a yellow dye", "#F7E25A", "not computed"), (11.6, "carrot dye", left("beta_carotene", 12.0), "451 nm")):
        c.path([(x + 0.48 * _c(t), 3.45 + 0.75 * _s(t)) for t in range(0, 360, 10)], closed=True, color=GREY, width=0.6, fill=fill)
        say(c, x, 1.9, name, pos="center")
        say(c, x, 1.45, ("takes " if takes[0] == "4" else "") + takes, pos="center", size="footnotesize", color="mutedtext")
    c.arrow((3.6, 5.2), (9.8, 5.2), color="mutedtext", width=0.9)
    say(c, 6.7, 5.55, "the liquid creeps this way", pos="center", color="mutedtext")
    says(c, W - 0.3, 0.45, "drawn places, computed colours of three spots")


def _c(t):
    return math.cos(math.radians(t))


def _s(t):
    return math.sin(math.radians(t))
