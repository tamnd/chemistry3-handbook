"""S2, Chapter 11, fig:jrn-nine-days. Three drops go up on the same day and come down on day 1, day 9 and day 14."""

import numpy as np

from _s2 import INK, SKY, Art, box, cloud, drop, page
from _s2_11 import way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-nine-days", size=(FULL, 2.7), kind="drawing",
        alt="A row of fourteen boxes with the numbers of the days. Three arrows go up from day 1. The first one is low and comes down on day 1. The second "
            "one goes higher and comes down on day 9. The third one goes highest and comes down on day 14. Each arrow ends in a drop.")
def nine_days(c):
    page(c, FULL, 2.7)
    h = 2.54 * 2.7 - 0.05
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.4, h, 0.3), SKY, "#C9B99C", 1.0)
    cloud(Art(c, (4.6, 3.05), 0.9))
    cloud(Art(c, (9.6, 3.5), 0.8))
    w, x0 = 0.92, 0.28
    for k in range(14):
        a.shape(box(x0 + k * w + 0.04, 0.3, x0 + (k + 1) * w - 0.04, 1.15, 0.1), "#F6C34C" if k in (0, 8, 13) else "#FFFFFF", INK, 1.2)
        c.text((x0 + (k + 0.5) * w, 0.73), rf"\textbf{{{k + 1}}}", size="Large", color=INK)
    for p0, p1, top, colour in ((0.5, 0.9, 2.7, "#3E9B5B"), (0.36, 8.5, 4.55, "#C2562E"), (0.22, 13.5, 6.2, "#3D66A8")):
        s = np.linspace(0, 1, 9)
        x = x0 + w * (p0 + (p1 - p0) * s)
        y = 1.3 + (top - 1.3) * (1 - np.abs(2 * s - 1) ** 2.6)
        y[-1] = 1.95
        way(c, list(zip(x, y)), colour, 3.4, head=0.2)
        drop(a, (x[-1], 1.5), 0.2)
