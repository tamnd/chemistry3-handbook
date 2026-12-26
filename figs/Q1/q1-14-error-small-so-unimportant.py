"""Q1, Chapter 14, fig:mis-error-small-so-unimportant. The same missing energy of N2 beside the whole energy and beside the bond."""

from _q1_14 import INK, KINETIC, TRUE, WALL, bar, cross, page, text

from chb.figlib import figure

W, H = 5.0, 2.75
WHOLE, REST, BOND = 2981, 15.0, 9.9


@figure("q1-14-error-small-so-unimportant", size=(W, H), kind="graph",
        alt="Left, crossed out: a tall bar for the whole energy of nitrogen and beside it the rest as a line at the bottom. Right: the bar of the bond and beside it the bar of the rest, which is half as high again.")
def small(c):
    page(c, W, H)
    y, h = 1.45, 4.7
    bar(c, 1.6, y, 1.2, h, WALL, 0.6)
    bar(c, 3.6, y, 1.2, h * REST / WHOLE, KINETIC, 0.3)
    c.segment((0.7, y), (4.5, y), color=INK, width=0.8)
    text(c, 1.6, y, "whole energy", INK, "below", gap=5)
    text(c, 3.9, y, "the rest", INK, "below", gap=5)
    text(c, 2.6, 0.4, "``one half percent''", INK)
    cross(c, 0.8, y + 0.25, 4.6, y + h - 0.2)
    bar(c, 8.3, y, 1.2, h * BOND / REST, TRUE, 0.4)
    bar(c, 10.3, y, 1.2, h, KINETIC, 0.6)
    c.segment((7.4, y), (11.2, y), color=INK, width=0.8)
    text(c, 8.3, y, "the bond", INK, "below", gap=5)
    text(c, 10.3, y, "the rest", INK, "below", gap=5)
    text(c, 9.3, 0.4, "one and a half bonds", INK)
    text(c, 8.3, y + h * BOND / REST, "9.9 eV", INK, "above", gap=3)
    text(c, 10.3, y + h, "15 eV", INK, "above", gap=3)
