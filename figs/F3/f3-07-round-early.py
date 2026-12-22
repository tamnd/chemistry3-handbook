"""F3, Chapter 7, fig:rep-round-early. The density of a cube on two roads, one with all digits and one with two after each step."""

from _f3_07 import GOOD, MEAN, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

VOLUME = 1.24 ** 3
assert round(VOLUME, 6) == 1.906624 and round(5.15 / VOLUME, 4) == 2.7011
assert round(1.2 * 1.2, 1) == 1.4 and round(1.4 * 1.2, 1) == 1.7 and round(5.2 / 1.7, 1) == 3.1

HEADS = ["edge, cm", "face, cm²", "volume, cm³", "mass, g", "density, g/cm³"]
KEEP = ["1.24", "1.5376", "1.906624", "5.15", "2.7011"]
TIDY = ["1.2", "1.4", "1.7", "5.2", "3.1"]


@figure("f3-07-round-early", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="Two rows of boxes for edge, face, volume, mass and density of a cube. The upper row has 1.24, 1.5376, 1.906624, 5.15 and "
            "2.7011, and ends at 2.70. The lower row has 1.2, 1.4, 1.7, 5.2 and 3.1.")
def round_early(c):
    f = ph.Frame(c, (0, 11.4), (0, 5))
    for i, head in enumerate(HEADS):
        x = 1.0 + 2.0 * i
        c.text(f(x, 4.65), head, pos="center", size="footnotesize")
        for y, row, colour in ((3.3, KEEP, GOOD), (1.1, TIDY, MEAN)):
            c.polygon([f(x - 0.78, y - 0.55), f(x + 0.78, y - 0.55), f(x + 0.78, y + 0.55), f(x - 0.78, y + 0.55)],
                      fill=tint(colour, 0.85), color=colour, width=0.9)
            c.text(f(x, y), row[i], pos="center", color=colour)
            if i < 4:
                c.arrow(f(x + 0.8, y), f(x + 1.2, y), color=colour, width=0.9)
    c.arrow(f(9.8, 3.3), f(10.2, 3.3), color=GOOD, width=0.9)
    c.text(f(10.75, 3.3), "2.70", pos="center", size="large", color=GOOD)
    c.text(f(0.2, 2.2), "rounded to two digits after every step:", pos="right", gap=0, size="footnotesize", color=MEAN)
