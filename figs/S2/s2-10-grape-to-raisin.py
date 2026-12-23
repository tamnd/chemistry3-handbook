"""S2, Chapter 10, fig:wtr-grape-to-raisin. A grape on the first day, a week later, two more weeks later."""

from _s2 import Art, away, oval, page, strip
from _s2_10 import GRAPE, RAISIN, fruit, mix

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-grape-to-raisin", size=(FULL, 2.3), kind="drawing",
        alt="Three pictures of the same plate on a table. One: a large, smooth, green grape. Two: the grape is smaller and has folds. Three: a small, "
            "brown raisin with many folds. In the first two pictures a dashed arrow goes up from the grape.")
def grape_to_raisin(c):
    page(c, FULL, 2.3)
    for k, b in enumerate(strip(c, 3, FULL, 2.3, top=2.7)):
        a = Art(c, ((b[0] + b[2]) / 2, b[1]))
        a.shape(oval((0, 1.15), 1.8, 0.62), "#FFFFFF", "#8C96A3", 1.4)
        a.shape(oval((0, 1.18), 1.3, 0.4), "#F3F6F9", "#C3CAD3", 1.0)
        r, dry = ((1.0, 0.0), (0.76, 0.6), (0.48, 1.0))[k]
        if k < 2:
            away(a, (0.15, 1.1 + 1.85 * r), 1.35 if k == 0 else 1.15)
        fruit(a, (0, 1.1 + 0.8 * r), r, (mix(GRAPE[0], RAISIN[0], (0, 0.5, 1)[k]), mix(GRAPE[1], RAISIN[1], (0, 0.5, 1)[k])), dry)
