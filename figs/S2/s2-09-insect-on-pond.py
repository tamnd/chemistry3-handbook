"""S2, Chapter 9, fig:drp-insect-on-pond. The opening: a water strider on a pond; Mai looks and holds the hand of the grandfather."""

from _s2 import GRASS, SKY, Art, box, ground, page, person, spline
from _s2_09 import POND, POND_LINE, strider

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-09-insect-on-pond", size=(FULL, 3.3), kind="story",
        alt="Mai and Grandfather stand hand in hand on the grass beside a pond. On the water stands an insect with a thin body and long legs, drawn much larger than it is. "
            "Under each foot the water has a small dent.")
def insect_on_pond(c):
    page(c, FULL, 3.3)
    b = (0.05, 0.05, 13.41, 8.33)
    ground(c, *b, floor=5.3, wall=SKY, under=GRASS)
    a = Art(c)
    a.shape(spline([(13.4, 4.75), (10.6, 4.75), (8.1, 4.3), (6.7, 3.2), (6.6, 1.9), (7.5, 0.8), (9.6, 0.35), (13.4, 0.45)], closed=False), POND, POND_LINE, 2.0)
    for x, y in ((8.3, 3.75), (12.4, 4.2), (9.9, 0.75), (12.8, 1.9)):
        a.stroke([(x - 0.4, y), (x - 0.1, y + 0.08), (x + 0.35, y)], "#FFFFFF", 1.8)
    for x, h in ((6.05, 2.0), (6.35, 2.6), (6.65, 2.2)):
        a.stroke([(x, 3.6), (x + 0.05, 3.6 + 0.6 * h), (x + 0.25, 3.6 + h)], "#4E8A45", 3.0)
    strider(Art(c, (10.2, 1.9), 1.12))
    person(c, "grandfather", (1.9, 1.3), 0.68, left=(-1.15, 2.0), right=(1.4, 2.05), look=(1.0, -0.4))
    person(c, "mai", (4.6, 1.3), 0.74, left=(-1.55, 2.5), right=(1.1, 2.1), mood="o", look=(1.0, -0.6))
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
