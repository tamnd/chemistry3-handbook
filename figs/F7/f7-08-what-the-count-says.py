"""F7, Chapter 8, fig:wig-what-it-says. Questions that the count answers, and questions that it leaves open."""

from _f7 import RIGHT, WRONG, page, tint
from _f7_08 import cross, hook, square

from chb.figlib import FULL, figure

GOOD = ("how many vibrations", "in which rows", "which ones share a place", "how many are stretches")
OPEN = ("where a band lies", "how strong it is", "how much bend is in a stretch", "how many lines you will see")


@figure("f7-08-what-the-count-says", size=(FULL, 2.0), kind="drawing",
        alt="Two boxes with words. The count tells you, with hooks: how many vibrations, in which rows, which ones share a place, how many are stretches. The count does not tell you, with crosses: where a band lies, how strong it is, how much bend is in a stretch, how many lines you will see.")
def says(c):
    page(c, FULL, 2.0)
    for x, color, head, words, sign in ((0.35, RIGHT, "The count tells you", GOOD, hook), (6.95, WRONG, "The count does not tell you", OPEN, cross)):
        square(c, (x, 0.3), (x + 6.2, 4.8), color=color, fill=tint(color, 0.93), width=1.1)
        c.text((x + 0.35, 4.3), head, pos="right", gap=0, color=color)
        for k, line in enumerate(words):
            y = 3.45 - 0.82 * k
            sign(c, (x + 0.6, y), 0.15)
            c.text((x + 1.1, y), line, pos="right", gap=0)
