"""P1, Chapter 6, fig:orb-sign-is-not-charge. A string with a hill and a valley beside the orbital 2p along its axis."""

import math

from _p1_06 import A0, SHADE, page
from _p1_06d import MINUS, PLUS, RING

from chb import orbitals
from chb.figlib import FULL, figure, tint

TOP = max(abs(float(orbitals.radial(2, 1, x / 10))) for x in range(1, 100))


@figure("p1-06-sign-is-not-charge", size=(FULL, 1.75), kind="graph",
        alt="Left: a string between two walls with one hill marked plus, one valley marked minus and a point at rest between "
            "them. Right: a curve of the orbital 2p along its axis, with a hill marked plus on one side of the nucleus, a "
            "valley marked minus on the other side, and zero at the nucleus.")
def sign(c):
    page(c, 13.46, 4.45)
    for x0, x1, curve, title, mid in (
            (0.5, 5.7, lambda q: math.sin(2 * math.pi * q), "a string, seen at one moment", "at rest"),
            (7.3, 13.0, lambda q: -math.copysign(float(orbitals.radial(2, 1, abs(q - 0.5) * 24)), q - 0.5) / TOP,
             "2p along its axis", "nucleus")):
        y, h = 2.45, 1.25
        for lo, hi, colour, s in ((0, 0.5, PLUS, "+"), (0.5, 1, MINUS, "-")):
            pts = [(x0 + (x1 - x0) * (lo + (hi - lo) * k / 80), y + h * curve(lo + (hi - lo) * k / 80)) for k in range(81)]
            c.path([(x0 + (x1 - x0) * lo, y), *pts, (x0 + (x1 - x0) * hi, y)], color=None, fill=tint(colour, 0.85), closed=True)
            c.path(pts, color=colour, width=1.7)
            top = max(pts, key=lambda p: abs(p[1] - y))
            c.label((top[0], (top[1] + y) / 2), s, pos="center", gap=0, color=colour)
        c.segment((x0, y), (x1, y), color=SHADE, width=0.6, dash="dashed")
        c.circle(((x0 + x1) / 2, y), 0.07, color=None, fill=RING, layer=3)
        c.text(((x0 + x1) / 2, y + 0.1), mid, pos="above right", gap=4, size="footnotesize")
        c.text(((x0 + x1) / 2, 0.3), title, pos="center", gap=0)
        if x0 < 1:
            for x in (x0, x1):
                c.segment((x, y - 1.3), (x, y + 1.3), color="ink", width=2.2)
    s = 5.7 / 24 / A0                      # cm for 1 pm
    c.segment((12.95 - 300 * s, 3.75), (12.95, 3.75), color=SHADE, width=1.2)
    c.text((12.95 - 150 * s, 3.75), "300 pm", pos="above", gap=2, size="footnotesize")
