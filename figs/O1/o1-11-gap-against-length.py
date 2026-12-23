"""O1, Chapter 11, fig:cjg-gap. The wavelength of the strongest uptake against the number of double bonds in the row."""

import numpy as np
from _o1_11 import CAROTENE, ENDS, FAR, FIRST, NEAR, PLAIN, light, page, wave, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 3.1


@figure("o1-11-gap-against-length", size=(FULL, H), aspect="auto", kind="graph",
        alt="Wavelength in nanometres from 200 to 500 against the number of double bonds from 1 to 12. Three points at 217, 258 and 290 for two to four, four "
            "points from 310 to 397 for four to seven, and beta-carotene at 451 for eleven. A line through the four points comes to 457 at eleven.")
def gap(c):
    page(c, FULL, H)
    f = ph.Frame(c, (1, 12), (200, 500), box=(1.5, 1.35, 12.9, 7.35))
    for nm in range(400, 500, 5):
        a, b = f(1, nm), f(12, nm + 5)
        c.polygon([tuple(a), (b[0], a[1]), tuple(b), (a[0], b[1])], fill=light(nm + 2.5), color=None, opacity=0.35)
    c.path([(1.5, 7.45), (1.5, 1.35), (13.0, 1.35)], color="ink", width=0.9)
    for v in range(200, 501, 50):
        c.segment(f(1, v), f(1, v) - np.array([0.1, 0]), color="ink", width=0.9)
        words(c, 1.28, f(1, v)[1], str(v), pos="left")
    for n in range(1, 13):
        c.segment(f(n, 200), f(n, 200) - np.array([0, 0.1]), color="ink", width=0.9)
        words(c, f(n, 200)[0], 1.0, str(n))
    words(c, 7.2, 0.4, "number of double bonds in the row", "mutedtext")
    words(c, 1.75, 7.1, "wavelength in nm", "ink", "right")
    xs = np.linspace(2, 12, 90)
    c.path([tuple(f(x, wave(x))) for x in xs], color="ink", width=0.9, dash="dashed")
    for points, colour in ((PLAIN, NEAR), (ENDS, FIRST), (CAROTENE, FAR)):
        for n, nm in points.items():
            c.circle(f(n, nm), 0.12, fill=colour, color="ink", width=0.5)
    words(c, f(4.35, 288)[0], f(4, 285)[1], "plain chains", NEAR, "right")
    words(c, f(7.2, 385)[0], f(4, 380)[1], "with a methyl group at each end", FIRST, "right")
    words(c, f(11, 0)[0], f(11, 428)[1], "β-carotene", "ink")
