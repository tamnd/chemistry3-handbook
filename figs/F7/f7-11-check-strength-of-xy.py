"""F7, Chapter 11, fig:oct-check-xy. The orbital xy from above, with ligands on the axes and between them."""

import math

from _f7_11 import FLAT4, axes, balls, d_cloud, page, paint

from chb.figlib import WIDE, figure

H = math.sqrt(0.5)


@figure("f7-11-check-strength-of-xy", size=(WIDE, 2.1), kind="orbital",
        alt="The clover leaf xy seen from above, two times. In the first picture four balls stand on the axes x and y, between the lobes. In the second picture four balls stand on the lines between the axes, at the ends of the lobes.")
def two(c):
    page(c, WIDE, 2.1)
    for k, places in enumerate((FLAT4, ((H, H, 0), (-H, H, 0), (-H, -H, 0), (H, -H, 0)))):
        v = (90, 90, 1.7, (2.9 + 5.2 * k, 2.6))
        paint(axes(c, v, 1.3, names="xy", off=0.18) + balls(c, v, places, r=0.15) + d_cloud(c, v, "xy", 0.82))
        c.text((v[3][0] - 2.3, 4.75), str(k + 1), size="small")
