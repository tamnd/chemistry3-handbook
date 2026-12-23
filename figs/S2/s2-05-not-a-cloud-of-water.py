"""S2, Chapter 5, fig:stm-not-a-cloud-of-water. Dark smoke of a wood fire, dust behind a cart, and a cloud: only the cloud is water."""

from _s2 import GRASS, SKY, YARD, Art, box, cloud, ground, number, page, strip
from _s2_05 import dust, fire

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"


@figure("s2-05-not-a-cloud-of-water", size=(FULL, 2.5), kind="drawing",
        alt="Three pictures. One: dark grey smoke goes up from a fire of wood. Two: brown dust is behind a small cart on a dry road. Three: a white cloud is in the blue "
            "sky over a green hill.")
def not_a_cloud_of_water(c):
    page(c, FULL, 2.5)
    for k, b in enumerate(strip(c, 3, FULL, 2.5)):
        ground(c, *b, floor=b[1] + 1.4, wall=SKY, under=(GRASS, YARD, GRASS)[k])
        c.path(box(*b, 0.3), closed=True, color="#C9B99C", width=1.0, layer=MAIN)
        x, y = (b[0] + b[2]) / 2, b[1]
        if k == 0:
            fire(Art(c, (x, y + 0.8), 1.45))
        elif k == 1:
            dust(Art(c, (x + 0.15, y + 0.75), 1.25))
        else:
            cloud(Art(c, (x, y + 2.7), 1.5))
        number(c, (b[0] + 0.5, b[3] - 0.5), k + 1)
