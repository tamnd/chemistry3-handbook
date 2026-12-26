"""T1, Chapter 4, Section 1. fig:rxb-look-here-first. Pairs go into a box and other molecules come out, with atoms A and B."""

from _t1 import MASS, SUGAR, arrow, page, tint, words
from _t1_04 import card

from chb.figlib import FULL, figure

H = 2.3
R = 0.3


def ball(c, x, y, letter):
    c.circle((x, y), R, color="ink", width=0.9, fill=tint(MASS if letter == "A" else SUGAR, 0.55))
    words(c, x, y, letter)


@figure("t1-04-look-here-first", size=(FULL, H), kind="particles",
        alt="Left: a molecule of two atoms A and a molecule of two atoms B. They go into a box. Right: two molecules, each with one atom A and one atom B, come out. Under both sides stands the same count: 2 A and 2 B. Above both sides stands: other molecules.")
def way(c):
    page(c, FULL, H)
    card(c, 5.1, 1.5, 8.36, 4.6)
    words(c, 6.73, 3.25, ["taken apart,", "put together"])
    for y, l in ((3.95, "AA"), (2.35, "BB")):
        ball(c, 2.0, y, l[0])
        ball(c, 2.0 + 1.6 * R, y, l[1])
    for y in (3.95, 2.35):
        ball(c, 11.0, y, "A")
        ball(c, 11.0 + 1.6 * R, y, "B")
    arrow(c, [(3.2, 3.15), (4.9, 3.15)], width=1.6)
    arrow(c, [(8.55, 3.15), (10.2, 3.15)], width=1.6)
    words(c, 2.25, 5.2, "these molecules go in")
    words(c, 11.2, 5.2, "\\textit{other} molecules come out")
    for x in (2.25, 11.2):
        words(c, x, 1.15, "2 A and 2 B", size="large")
    words(c, 6.73, 0.55, "the same atoms", colour="mutedtext")
    c.segment((3.75, 1.05), (9.7, 1.05), color="muted", width=0.8)
