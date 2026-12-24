"""F7, Chapter 13, fig:wlp-five. The five plane lattices with their two shortest steps."""

import math

import numpy as np
from _f7_13 import STEP, dots, page

from chb.figlib import FULL, figure


@figure("f7-13-five-plane-lattices", size=(FULL, 1.75), kind="drawing",
        alt="Five frames with points and two shortest steps each: oblique, rectangular, centred, square and hexagonal.")
def f(c):
    page(c, FULL, 1.75)
    kinds = (("oblique", 0.62, 0.8, 75), ("rectangular", 0.62, 0.88, 90), ("centred", 0.62, None, None), ("square", 0.72, 0.72, 90), ("hexagonal", 0.72, 0.72, 60))
    for k, (name, a, b, angle) in enumerate(kinds):
        x = 0.1 + 2.68 * k
        box, o = (x, 0.65, x + 2.5, 4.3), (x + 0.72, 1.55)
        w = (a / 2, 0.76) if b is None else (b * math.cos(math.radians(angle)), b * math.sin(math.radians(angle)))
        B = np.array([(a, 0.0), w]).T
        dots(c, B, (x + 0.08, 0.75, x + 2.42, 4.2), o)
        if b is None:
            c.path([o, (o[0] + a, o[1]), (o[0] + a, o[1] + 1.52), (o[0], o[1] + 1.52)], closed=True, color="muted", width=0.9, dash="dashed")
        for s in B.T:
            c.arrow(o, (o[0] + s[0], o[1] + s[1]), color=STEP, width=2.0)
        c.path([(x, 0.65), (box[2], 0.65), (box[2], 4.3), (x, 4.3)], closed=True, color="ink", width=0.9)
        c.text((x + 1.25, 0.3), name, size="small")
