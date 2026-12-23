"""S2, Chapter 3, fig:bck-star-to-heart. A star of ice, the same water in a jug, and a heart of ice."""

from _s2 import Art, page, shadow, strip
from _s2_03 import COLD, WARM, bend, ice, lean, plate
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-star-to-heart", size=(FULL, 2.2), kind="drawing",
        alt="Three pictures. One: a star of ice lies on a plate. Two: a jug with water stands on a table. Three: a heart of ice lies on a plate. Arrows go from the "
            "star to the jug and from the jug to the heart.")
def star_to_heart(c):
    page(c, FULL, 2.2)
    bs = strip(c, 3, FULL, 2.2, top=2.2)
    for k, (x0, y0, x1, _) in enumerate(bs):
        x = (x0 + x1) / 2
        if k == 1:
            shadow(Art(c, (x, y0 + 0.9), 1.4), 0.8)
            lean(Art(c, (x + 0.2, y0 + 0.9), 1.2), 0.5)
        else:
            plate(Art(c, (x, y0 + 1.35), 1.0), 1.8, 0.36)
            ice(Art(c, (x, y0 + 1.85), 1.15), "star" if k == 0 else "heart")
    for (_, _, x, _), col in zip(bs[:2], (WARM, COLD), strict=True):
        bend(c, (x - 0.75, 4.05), (x + 0.15, 4.3), (x + 1.0, 4.05), col)
