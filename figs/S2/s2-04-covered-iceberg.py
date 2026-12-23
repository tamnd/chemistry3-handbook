"""S2, Chapter 4, fig:boa-covered-iceberg. The tip of the iceberg, and a sheet of paper over the water."""

from _s2 import CM, SKY, Art, box, ground, page
from _s2_04 import BERG, DEEP, berg

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-04-covered-iceberg", size=(FULL, 3.0), kind="drawing",
        alt="The sky, and in the middle the small white tip of a mountain of ice. A white sheet of paper with four strips of tape covers all "
            "that is under the water.")
def covered_iceberg(c):
    page(c, FULL, 3.0)
    a, h = Art(c), CM * 3.0 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=5.5, wall=SKY, under=DEEP)
    berg(Art(c, (6.73, 5.5), 0.95), BERG, low=False)
    a.made(box(0.45, 0.35, 13.01, 5.5, 0.05), "paper")
    for x, y, t in ((0.75, 5.35, 45), (12.7, 5.35, -45), (0.75, 0.5, -45), (12.7, 0.5, 45)):
        a.sub((x, y), turn=t).shape(box(-0.6, -0.2, 0.6, 0.2, 0.02), "#F6D465", "#8A6A1E", 1.0)
