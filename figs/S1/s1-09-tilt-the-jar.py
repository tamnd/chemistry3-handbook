"""S1, Chapter 9, fig:grn-tilt-the-jar. Two closed jars, tilted to the left, upright, and tilted to the right."""

from _s1 import CM, Art, ground, page
from _s1_09 import jar

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-tilt-the-jar", size=(FULL, 2.5), kind="drawing",
        alt="Three pictures of two closed jars, one with water and one with sand. In the middle both jars stand upright, and both tops are flat. On the "
            "left and on the right both jars are tilted. The top of the water is still flat. The top of the sand has tilted with its jar.")
def tilt_the_jar(c):
    page(c, FULL, 2.5)
    w = 4.3
    for k, turn in enumerate((24, 0, -24)):
        x = 0.05 + k * (w + 0.23)
        ground(c, x, 0.05, x + w, CM * 2.5 - 0.05)
        for j, what in enumerate(("water", "sand")):
            q = Art(c, (x + 1.12 + 2.06 * j, 3.7), 0.87, turn=turn)
            jar(q.sub((0, -1.2), 1.0), what)
            Art(c).word((x + 1.12 + 2.06 * j, 0.75), what)
