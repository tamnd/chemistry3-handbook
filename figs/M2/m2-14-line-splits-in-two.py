"""M2, Chapter 14, fig:flp-splits. The line (200) of barium titanate above and below 120 degrees, computed from the cells in wikipediabariumtitanate2026."""

import numpy as np
from _m2_14 import COLD, FULL, HOT, figure, math, page, pl, say, tint

RAY = 154.06
CUBE, SHORT, LONG = 400.97, 399.25, 403.73                               # pm: 413 K, and 298 K


def angle(d):
    return 2 * math.degrees(math.asin(RAY / (2 * d)))


AT = [angle(e / 2) for e in (CUBE, SHORT, LONG)]
assert [round(v, 2) for v in AT] == [45.19, 45.4, 44.86], AT


@figure("m2-14-line-splits-in-two", size=(FULL, 2.7), kind="graph",
        alt="A piece of a powder pattern between 44.4 and 46 degrees, above and below. Above, the cube at 140 degrees Celsius has one line at 45.19 degrees. Below, at 25 degrees Celsius, there are "
            "two lines, a small one at 44.86 for the long edge and one of twice the height at 45.40 for the two short edges. At the right a cube and a box that is a little higher.")
def splits(c):
    page(c, FULL, 2.7)
    x = np.linspace(44.3, 46.0, 500)

    def bell(m, h):
        return h * np.exp(-4 * math.log(2) * ((x - m) / 0.13) ** 2)

    for y, ink, peaks, words in ((3.95, HOT, ((AT[0], 1.0),), "140 °C, a cube"), (1.2, COLD, ((AT[1], 2 / 3), (AT[2], 1 / 3)), "25 °C, one edge longer")):
        f = pl.Frame(c, (44.3, 46.0), (0, 1.1), box=(0.6, y, 9.0, y + 2.1))
        v = sum(bell(m, h) for m, h in peaks)
        c.path([f(44.3, 0), *f.pts(x, v), f(46.0, 0)], color=None, closed=True, fill=tint(ink, 0.8))
        c.path(f.pts(x, v), color=ink, width=1.6)
        c.segment(f(44.3, 0), f(46.0, 0), color="ink", width=0.8)
        say(c, 0.6, y + 1.85, words, pos="right", color=ink)
        for m, _ in peaks:
            c.segment(f(m, -0.05), f(m, 0), color="ink", width=0.8)
        if y > 3:
            say(c, f(AT[0], 0)[0] + 0.6, y + 1.8, "(200)", pos="right")
        else:
            say(c, f(AT[1], 0)[0] + 0.55, y + 1.1, "(200) and (020)", pos="right")
            say(c, f(AT[2], 0)[0] - 0.4, y + 0.6, "(002)", pos="left")
    f = pl.Frame(c, (44.3, 46.0), (0, 1), box=(0.6, 1.2, 9.0, 2.2))
    for t in (44.5, 45.0, 45.5, 46.0):
        c.segment(f(t, 0), (f(t, 0)[0], 1.08), color="ink", width=0.8)
        say(c, f(t, 0)[0], 0.82, f"{t:.1f}")
    say(c, 4.8, 0.32, r"angle $2\theta$ in degrees")
    for y, h, ink in ((4.35, 1.3, HOT), (1.55, 1.55, COLD)):
        a, u, v = 1.3, 0.45, 0.3
        p = [(10.6, y), (10.6 + a, y), (10.6 + a, y + h), (10.6, y + h)]
        c.polygon(p, color="ink", width=0.9, fill=tint(ink, 0.8))
        c.polygon([p[3], p[2], (p[2][0] + u, p[2][1] + v), (p[3][0] + u, p[3][1] + v)], color="ink", width=0.9, fill=tint(ink, 0.9))
        c.polygon([p[1], (p[1][0] + u, p[1][1] + v), (p[2][0] + u, p[2][1] + v), p[2]], color="ink", width=0.9, fill=tint(ink, 0.6))
        say(c, 11.25, y - 0.35, "$a$")
        say(c, 10.45, y + h / 2, "$a$" if ink == HOT else "$c$", pos="left")
