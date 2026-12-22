"""P1, Chapter 5, fig:lin-grating-paths. Light goes through a row of slits. In the direction theta the ray from one slit
has a longer way than the ray from the next, and the extra way is d sin(theta). Drawn for an extra way of one wavelength."""

import math

from _p1_05 import SHADE, colour

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them

D, TH = 2.6, math.radians(24.2)          # distance of the slits in the drawing, and the angle of the red line
LAMBDA = D * math.sin(TH)
assert abs(1600 * math.sin(TH) - 656) < 0.5


@figure("p1-05-grating-paths", size=(FULL, 2.6), kind="apparatus",
        alt="A plane wave comes from the left to a plate with narrow slits at equal distances d. Two neighbouring slits send "
            "a ray to the upper right, at the angle theta to the straight direction. A line at a right angle to both rays "
            "cuts off a short piece of the lower ray. This piece is the extra way, one wavelength long.")
def grating_paths(c):
    red = colour(640)
    x0 = 4.2
    slits = [k * D for k in range(3)]
    top = slits[-1] + 0.9
    ys = [-0.9] + [s for y in slits for s in (y - 0.13, y + 0.13)] + [top]
    for a, b in zip(ys[::2], ys[1::2], strict=True):
        c.polygon([(x0 - 0.09, a), (x0 + 0.09, a), (x0 + 0.09, b), (x0 - 0.09, b)], color=None, fill=SHADE)
    for i in range(4):
        x = x0 - 1.0 - i * LAMBDA
        c.segment((x, -0.7), (x, top - 0.2), color=red, width=1.3)
    c.text((x0 - 1.0 - 1.5 * LAMBDA, top - 0.2), "light comes in", pos="above", gap=3)
    u = (math.cos(TH), math.sin(TH))
    for y in slits:
        far = 5.6 if y < 2 * D else 3.4
        c.arrow((x0, y), (x0 + far * u[0], y + far * u[1]), color=red, width=1.2)
    p, q = (x0, D), (x0, 0.0)                               # neighbouring slits, upper and lower
    foot = (q[0] + LAMBDA * u[0], q[1] + LAMBDA * u[1])
    c.segment(p, foot, color="ink", width=0.7, dash="dashed")
    c.segment(q, foot, color="ink", width=2.6)
    c.path([(x0 + 0.55, 0.12), (x0 + 0.9, -0.42), (x0 + 1.3, -0.42)], color="muted", width=0.5)
    c.text((x0 + 1.3, -0.42), "extra way: one wavelength", pos="right", gap=3)
    c.segment(q, (x0 + 3.1, 0), color="muted", width=0.6, dash="dashed")
    arc = [(x0 + 2.6 * math.cos(TH * i / 20), 2.6 * math.sin(TH * i / 20)) for i in range(21)]
    c.path(arc, color="ink", width=0.6)
    c.label((x0 + 2.75, 0.55), r"\theta", pos="right", gap=1)
    ph.dimension(c, (x0 - 0.35, 0), (x0 - 0.35, D), "d")
    c.text((x0 + 5.75 * u[0], D + 5.6 * u[1]), "all to one far place", pos="right", gap=3)
    c.text((x0 + 5.75 * u[0], D + 5.6 * u[1] - 0.5), "on the wall", pos="right", gap=3)
