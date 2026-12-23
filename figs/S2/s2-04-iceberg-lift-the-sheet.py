"""S2, Chapter 4, fig:boa-iceberg-lift-the-sheet. The whole iceberg."""

from _s2 import CM, SKY, Art, box, ground, page
from _s2_04 import SEA, berg

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-04-iceberg-lift-the-sheet", size=(FULL, 3.0), kind="drawing",
        alt="The same white tip in the sky. The sheet is gone. Under the water line hides a part of the mountain that is nine times as large "
            "as the tip, and there is deep water under it.")
def iceberg_lift_the_sheet(c):
    page(c, FULL, 3.0)
    a, h = Art(c), CM * 3.0 - 0.05
    ground(c, 0.05, 0.05, 13.41, h, floor=5.5, wall=SKY, under=SEA)
    a.stroke([(0.05, 5.5), (13.41, 5.5)], "#4A9CC7", 2.2, soft=False)
    berg(Art(c, (6.73, 5.5), 0.95))
    c.path(box(0.05, 0.05, 13.41, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
