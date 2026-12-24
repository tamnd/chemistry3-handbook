"""O2, Chapter 6, fig:alp-difference. The share of enolate at equal amounts against the difference of the acid numbers."""

import numpy as np
from _o2 import CENTRE, page, tint
from _o2_01 import say
from _o2_06 import PKA, axis, share

from chb.figlib import FULL, figure

H = 2.7
BASE = PKA["ethanol"][0]


@figure("o2-06-share-by-difference", size=(FULL, H), aspect="auto", kind="graph",
        alt="A curve in the form of an S. Across, the number of the acid of the base minus the number of the C-H acid, from -8 to 8. Upward, the share of enolate from 0 to 100 percent. It is 50 percent at 0, near 1 percent at -4 and near 99 percent at 4. "
            "Marks for ethoxide: acetone 2 percent, ethanal 28 percent, ethyl 3-oxobutanoate almost 100 percent.")
def curve(c):
    page(c, FULL, H)
    x = lambda d: 7.1 + 0.69 * d
    y = lambda s: 1.25 + 4.7 * s
    c.rounded_rect(x(-4), y(0), x(4), y(1), 0.02, color=None, fill=tint(CENTRE, 0.9))
    axis(c, x(-8), x(8), y(0), range(-8, 9, 2), x, lambda v: f"{v:+d}".replace("-", "−") if v else "0")
    c.segment((x(-8), y(0)), (x(-8), y(1)), color="ink", width=0.8)
    for k in range(5):
        c.segment((x(-8), y(k / 4)), (x(-8) - 0.11, y(k / 4)), color="ink", width=0.7)
        say(c, x(-8) - 0.2, y(k / 4), f"{25 * k} \\%", "mutedtext", "left")
    c.segment((x(-8), y(1)), (x(8), y(1)), color="light", width=0.6)
    c.path([(x(d), y(share(d))) for d in np.linspace(-8, 8, 200)], color=CENTRE, width=1.6)
    for name, dx, dy, pos in (("acetone", -0.25, 0.55, "left"), ("ethanal", -0.3, 0.2, "left"), ("ethyl 3-oxobutanoate", 0.0, -0.5, "center")):
        d = BASE - PKA[name][0]
        c.circle((x(d), y(share(d))), 0.11, color="ink", width=0.7, fill="#1D4ED8")
        say(c, x(d) + dx, y(share(d)) + dy, name, "#1D4ED8", pos)
    say(c, x(0), 0.3, "number of the acid of the base, minus number of the C−H acid", "mutedtext")
    say(c, x(-8), 6.45, "share of enolate", "mutedtext")
