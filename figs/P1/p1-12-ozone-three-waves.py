"""P1, Chapter 12, fig:mag-ozone-three-waves. Three p waves in a row make three orbitals: ozone."""

import math

from _p1_12 import DOWN, UP, level

from chb.figlib import FULL, figure, tint

R = math.sqrt(2)
ROWS = (("lowest", -R, (0.5, R / 2, 0.5), "ud"), ("nonbonding", 0.0, (R / 2, 0.0, -R / 2), "ud"), ("highest", R, (0.5, -R / 2, 0.5), ""))
for _, e, (a, b, d), _w in ROWS:            # with alpha 0 and beta -1: the rule of three waves in a row, and the size 1
    assert abs(-b - e * a) < 1e-12 and abs(-a - d - e * b) < 1e-12 and abs(-b - e * d) < 1e-12
    assert abs(a * a + b * b + d * d - 1) < 1e-12


def lobe(c, x, y, a):
    """A p wave across the plane as two lobes; the size follows its height a, the colour its sign."""
    for s in (-1, 1):
        k = 0.88 * abs(a)
        pts = [(x + 0.75 * k * math.sin(t) * math.sin(t / 2), y + s * 1.05 * k * (1 - math.cos(t)) / 1.25) for t in
               [math.pi * 2 * i / 60 for i in range(61)]]
        color = DOWN if s * a > 0 else UP
        c.path(pts, closed=True, fill=tint(color, 0.45), color=color, width=0.8)


@figure("p1-12-ozone-three-waves", size=(FULL, 3.3), kind="orbital",
        alt="Three rows, one above the other, by energy. The lowest orbital has all three p waves with the same sign and the "
            "largest one in the middle; two electrons. The next has a wave at each end with opposite signs and nothing in "
            "the middle; two electrons. The highest has a large wave in the middle and two with the other sign at the ends; "
            "it is empty.")
def three_waves(c):
    c.fixed = 1.0
    step = 2.55
    c.arrow((-5.6, -step - 0.9), (-5.6, step + 0.9), width=0.9)
    c.text((-5.6, step + 0.9), "energy", pos="above", gap=2)
    for i, (name, e, amounts, arrows) in enumerate(ROWS):
        y = (i - 1) * step
        color = DOWN if e < 0 else UP if e > 0 else "ink"
        level(c, -4.5, y, 0.5, color, arrows, 0.55)
        c.segment((-2.6, y), (2.6, y), color="muted", width=0.6)
        for x, a in zip((-2.0, 0, 2.0), amounts, strict=True):
            if abs(a) > 1e-9:
                lobe(c, x, y, a)
            c.point((x, y), r=2.0)
        words = {"lowest": "binds both sides", "nonbonding": "nothing in the middle", "highest": "two nodes, empty"}[name]
        c.text((3.1, y), words, pos="right", gap=2, color=color)
