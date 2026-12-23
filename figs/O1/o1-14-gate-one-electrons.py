"""O1, Chapter 14, fig:map-unknown-charges. A sketch by hand of the rich and the poor places of 4-bromobutan-1-ol."""

import math

from _o1 import POOR, RICH
from _o1_14 import page, tint, words

from chb.figlib import figure

W, H = 4.7, 2.2


@figure("o1-14-gate-one-electrons", size=(W, H), aspect="auto", kind="drawing",
        alt="The chain of 4-bromobutan-1-ol with its O-H group drawn out. Red areas with a minus lie on oxygen and bromine. Blue "
            "areas with a plus lie on the hydrogen atom of the O-H group, number 1, and on the carbon atom beside bromine, number "
            "2. A small blue area lies on a hydrogen atom one carbon farther in, number 3.")
def electrons(c):
    page(c, W, H)
    dx, dy = 1.45 * math.cos(math.radians(30)), 0.725
    at = [(1.55 + dx * k, 2.95 + (dy if k % 2 == 0 else 0)) for k in range(7)]
    br, c1, c2, _, _, o, h = at
    inner = (c2[0], c2[1] + 1.15)
    for p, r, ink, sign in ((br, 0.62, RICH, "$-$"), (o, 0.62, RICH, "$-$"), (h, 0.5, POOR, "$+$"), (c1, 0.55, POOR, "$+$"), (inner, 0.36, POOR, "$+$")):
        c.circle(p, r, fill=tint(ink, 0.8 if r > 0.4 else 0.9), color=ink, width=0.6)
        s = 1 if p[1] > 3.2 else -1
        words(c, p[0] + (0 if r > 0.4 else 0.6), p[1] + (s * (r + 0.25) if r > 0.4 else 0), sign, ink)

    def bond(p, q, a=0.0, b=0.0):
        d = math.dist(p, q)
        u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
        c.segment((p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), color="ink", width=1.0)

    bond(br, c1, a=0.3)
    for p, q in zip(at[1:4], at[2:5], strict=True):
        bond(p, q)
    bond(at[4], o, b=0.24)
    bond(o, h, 0.24, 0.24)
    bond(c2, inner, b=0.22)
    for p, t in ((br, "Br"), (o, "O"), (h, "H"), (inner, "H")):
        words(c, *p, t)
    for x, n, t in ((h[0], "1", "hydrogen on oxygen"), (c1[0], "2", "carbon beside bromine")):
        words(c, x, 1.55, n, POOR)
        words(c, x, 1.1, t, "mutedtext")
    words(c, inner[0] - 0.65, inner[1], "3", POOR)
    words(c, W * 1.27, 0.4, "red is rich, blue is poor", "mutedtext")
