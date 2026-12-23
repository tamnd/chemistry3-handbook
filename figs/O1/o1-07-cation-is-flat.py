"""O1, Chapter 7, fig:hil-cation-is-flat. The methyl cation: three bonds in one plane and an empty p orbital across it."""

import math

from _o1_07 import page

from _o1 import POOR
from chb.figlib import BACK, MAIN, WIDE, figure
from chb.figlib import physics as ph

COLOURS = "real"


@figure("o1-07-cation-is-flat", size=(WIDE, 2.4), kind="molecule-3d",
        alt="A carbon atom with three hydrogen atoms around it in one plane that is seen at a slant. The angle between two bonds is 120 degrees. Above and below the plane "
            "stands the outline of an empty orbital.")
def flat(c):
    page(c, WIDE, 2.4)
    m, flatness = (4.4, 3.05), 0.36

    def on(r, a):
        """A place in the plane, seen at a slant."""
        return m[0] + r * math.cos(math.radians(a)), m[1] + flatness * r * math.sin(math.radians(a))

    c.region([on(3.3, a) for a in range(0, 360, 4)], color=POOR, k=0.92)
    for s in (1, -1):
        out = [(m[0] + 0.62 * math.sin(math.pi * u ** 1.35), m[1] + s * (0.2 + 2.35 * u)) for u in [k / 40 for k in range(41)]]
        back = [(2 * m[0] - x, y) for x, y in out[::-1]]
        c.path(out + back, color=POOR, width=1.0, dash="dashed", closed=True, fill=None, layer=BACK if s < 0 else MAIN)
    places = [on(2.6, a) for a in (120, 240, 0)]
    for p in places:
        d = math.dist(m, p)
        a, b = (tuple(m[i] + t * (p[i] - m[i]) for i in (0, 1)) for t in (0.52 / d, 1 - 0.38 / d))   # from the edge of one ball to that of the other
        c.segment(a, b, color="#6B7280", width=3.2)
    for k in sorted(range(3), key=lambda k: -places[k][1]):
        ph.ball(c, places[k], 0.36, r"\mathrm{H}", color="ink", fill="#F3F4F6", k=0.0)
    ph.ball(c, m, 0.5, r"\mathrm{C}", color="ink", fill="#9CA3AF", k=0.2)
    c.path([on(1.05, a) for a in range(244, 357, 6)], color="ink", width=0.8)
    c.text((m[0] + 0.55, m[1] - 0.45), "120°", pos="below", gap=1)
    c.label((m[0] + 0.45, m[1] + 0.42), "+", pos="center", color=POOR)
    c.text((5.35, 5.2), "empty p orbital", pos="right", gap=0, color=POOR)
    c.text((7.9, 3.05), "the plane of the", pos="right", gap=0)
    c.text((7.9, 2.62), "three bonds", pos="right", gap=0)
