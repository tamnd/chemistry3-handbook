"""P7, Chapter 10, fig:duk-no-peak-when-stirred. A slow scan in still liquid and at a disc that turns."""

import math

from _p7 import STRUT, page
from _p7_09 import disc_layer, disc_limit
from _p7_10 import draw, duck, names, zero

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

CURVE, N = duck(v=0.01)
LIMIT = disc_limit(900)
assert round(LIMIT, 3) == 0.467 and round(1e6 * disc_layer(900)) == 14 and round(max(p[1] for p in CURVE), 3) == 0.071


@figure("p7-10-no-peak-when-stirred", size=(FULL, 3.0), kind="graph",
        alt="The current density against the potential from minus 200 to 200 millivolts. Solid: a step from 0 to 0.47 milliamperes for each square centimetre, with its middle at zero; two arrow heads show that the way back "
            "lies on the way there. Dashed: a small duck in still liquid with a peak of 0.07.")
def stirred(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-200, 200), (-0.1, 0.55), box=(1.5, 1.25, 12.4, 6.3))
    f.axes("", "", "", "", xticks=(-200, -100, 0, 100, 200), yticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), over=0.12)
    names(c, f, "potential past the middle, mV", r"current density, mA/cm$^2$", down=0.85, up=0.2)
    zero(c, f)
    step = [(2 * k - 200, LIMIT / (1 + math.exp(-(2 * k - 200) / 25.693))) for k in range(201)]
    draw(c, f, step + step[::-1], 200, width=2.4, heads=(0.47, 0.42))
    draw(c, f, CURVE, N, colour="ink", width=1.6, dash="dashed", heads=(0, 0))
    c.segment(f(0, 0), f(0, LIMIT / 2), color="muted", width=0.8, dash="dotted")
    c.text(f(110, 0.455), STRUT + "turning disc", pos="below", gap=4, color="accent")
    c.text(f(75, 0.052), STRUT + "still liquid", pos="above", gap=4)
