"""S1, Back matter, fig:s1-labels. Nine labels for the museum; two have a picture of a thing that can break."""

from _s1 import Art, thing
from _s1_00 import glazed_cup, grid, lines

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-99-labels", size=(FULL, 3.4), kind="drawing",
        alt="Nine white labels in three rows. Seven have three empty lines. The eighth has a drinking glass beside its lines, and the ninth has a pottery cup.")
def labels(c):
    for k, ((x0, y0, x1, y1), _) in enumerate(grid(c, 9, 3, 3.4, gap=0.22)):
        x = x0 + (2.2 if k > 6 else 0.4)
        lines(Art(c), x, x1 - 0.4, [y0 + q for q in (0.45, 1.15, 1.85)], "#8A8F99", 1.6)
        if k == 7:
            thing(Art(c, (x0 + 1.05, y0 + 0.55), 0.95), "glass", "glass")
        elif k == 8:
            glazed_cup(Art(c, (x0 + 0.9, y0 + 0.65), 0.75), "pottery")
