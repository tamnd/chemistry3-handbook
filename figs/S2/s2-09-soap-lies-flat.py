"""S2, Chapter 9, fig:drp-soap-lies-flat. A hill of water, a small spoon with one drop of soap over it, and a flat puddle."""

from _s2 import Art, page, spoon, strip
from _s2_09 import HIGH, SOAP, SOAP_LINE, WIDE, ball, drops_hill, hill, reach, sheet

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-09-soap-lies-flat", size=(FULL, 1.85), kind="story",
        alt="Three pictures. One: a round hill of water stands on baking paper. Two: Grandfather's hand holds a small spoon over the hill, and one yellow drop of soap hangs on it. "
            "Three: the water lies flat and wide on the paper.")
def soap_lies_flat(c):
    page(c, FULL, 1.85)
    for k, b in enumerate(strip(c, 3, FULL, 1.85)):
        a = Art(c, ((b[0] + b[2]) / 2, 0.65))
        sheet(a, 3.8, 1.5)
        m = a.sub((-0.1, 0.72))
        if k < 2:
            drops_hill(m, 6, 0.17, 0.3)
        else:
            hill(m, 1.5 * WIDE[6] * 0.17, 0.3 * HIGH[6] * 0.17, 0.3)
        if k == 1:
            s = a.sub((1.2, 2.75), 0.42, turn=107)
            spoon(s, "metal")
            q = s.T([(0, 0.4)])[0]
            z = Art(c)
            reach(z, "grandfather", (b[2], q[1] + 0.1), (q[0] - 0.1, q[1]), 0.5)
            tip = s.T([(-0.35, 3.75)])[0]
            ball(z, (tip[0], tip[1] - 0.12), 0.14, SOAP, SOAP_LINE)
