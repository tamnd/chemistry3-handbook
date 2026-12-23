"""S2, Chapter 5, fig:stm-three-clouds. Three white clouds of tiny drops: over a cup, on a field, in the sky."""

import math

from _s2 import GRASS, SKY, Art, box, cloud, floor, ground, number, page, person, strip, table
from _s2_05 import cup, field
from _s2_steam import PLUME, whitecloud

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


def outside(c, b, n, y):
    ground(c, *b, floor=b[1] + y, wall=SKY, under=GRASS)
    c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
    number(c, (b[0] + 0.5, b[3] - 0.5), n)


@figure("s2-05-three-clouds", size=(FULL, 3.0), kind="drawing",
        alt="Three pictures. One: Grandfather stands behind a table with a cup of hot tea, and a white cloud is over the cup. Two: a flat white cloud of fog lies on a "
            "green field, and the top of a tree looks out of it. Three: a large white cloud and some thin white clouds high up are in the sky over the hills.")
def three_clouds(c):
    page(c, FULL, 3.0)
    one, two, three = strip(c, 3, FULL, 3.0)
    x, y = one[0], one[1]
    floor(c, one, 1.0)
    person(c, "grandfather", (x + 1.35, y + 1.0), 0.58, left=None, right=(1.2, 2.4), look=(1.0, -0.8), legs=False)
    table(c, x + 0.25, x + 4.0, y + 2.45, 0.7, leg=y + 0.4)
    k = Art(c, (x + 3.05, y + 2.05), 0.62)
    cup(k)
    whitecloud(k.sub((-0.05, 1.3), 0.85), PLUME)
    number(c, (x + 0.5, one[3] - 0.5), 1)
    x, y = two[0], two[1]
    outside(c, two, 2, 2.6)
    field(Art(c, (x + 2.12, y + 1.7), 1.0), 1.95)
    x, y = three[0], three[1]
    outside(c, three, 3, 1.2)
    a = Art(c)
    right = three[2] - x - 0.05
    hills = [(u, 1.75 + 0.28 * math.sin(1.9 * u + 0.3)) for u in (0.05 + (right - 0.05) * k / 40 for k in range(41))]
    a.shape([(x + u, y + v) for u, v in [(0.05, 1.2), *hills, (right, 1.2)]], "#7DB56C", None)
    cloud(Art(c, (x + 2.12, y + 3.1), 1.5))
    for u, v in ((1.5, 6.3), (2.3, 6.05), (2.9, 6.5)):
        a.stroke([(x + u - 0.5, y + v - 0.12), (x + u, y + v), (x + u + 0.5, y + v + 0.2), (x + u + 0.75, y + v + 0.42)], "#FFFFFF", 4.0)
