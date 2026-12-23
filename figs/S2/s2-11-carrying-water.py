"""S2, Chapter 11, fig:jrn-carrying-water. A family fetches water from a hand pump on a well with a lid."""

from _s2 import MAIN, SKY, WATER_EDGE, YARD, Art, box, cloud, ground, page, shadow, the_sun
from _s2_11 import bucket, folk, house, pump

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-carrying-water", size=(FULL, 3.1), kind="drawing",
        alt="A yard with trees. In the middle is a blue hand pump. It stands on a well that is closed by a flat stone lid. A mother with a yellow scarf "
            "moves the handle, and water runs into a bucket. A girl waits beside it. A father carries a full bucket with a lid away to a house.")
def carrying_water(c):
    page(c, FULL, 3.1)
    h = 2.54 * 3.1 - 0.05
    ground(c, 0.05, 0.05, 13.4, h, floor=3.1, wall=SKY, under=YARD)
    the_sun(Art(c, (1.3, h - 1.2), 0.8))
    cloud(Art(c, (6.9, 6.3), 0.85))
    house(Art(c, (12.0, 3.05), 1.9), "#E8C79A", "#9A6B3F")
    for x, s in ((4.2, 1.0), (5.2, 0.8)):
        t = Art(c, (x, 3.1), s)
        t.shape(box(-0.12, 0, 0.12, 0.8, 0.03), "#8A5A34", "#4A2E17", 1.0)
        t.dot((0, 1.25), 0.65, "#7FB069", "#3F6B38", 1.2)
    p = Art(c, (5.2, 1.15), 1.12)
    shadow(p, 2.1, 0.0)
    folk(c, "mother", (1.9, 1.05), 0.6, left=(0.35, 2.6), right=(1.55, 3.9), look=(1, -0.3))
    pump(p)
    p.stroke([(1.05, 1.9), (1.07, 1.3)], WATER_EDGE, 4.0)
    bucket(p.sub((1.07, 0.38), 0.85))
    folk(c, "girl", (7.7, 0.95), 0.56, left=(-0.9, 2.2), right=(0.9, 2.2), look=(-1, -0.4))
    folk(c, "father", (10.35, 0.75), 0.6, left=(-0.9, 2.1), right=(1.55, 1.95), look=(1, 0))
    bucket(Art(c, (11.62, 1.0), 0.8), "#8FB2DE", lid=True)
    c.path(box(0.05, 0.05, 13.4, h, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
