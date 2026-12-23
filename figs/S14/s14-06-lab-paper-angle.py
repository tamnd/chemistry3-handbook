"""S14, Chapter 6, fig:shp-lab-paper-angle. The corner of a sheet, the gauge of the lab, and the gauge behind two balloons."""

import math

import numpy as np
from _s14 import page
from _s14_06 import balloon

from chb.figlib import FULL, figure, models, tint

COLOURS = "real"
TOP = 2 * math.degrees(math.atan(7.05 / 5.0))
assert abs(TOP - 109.5) < 0.25                             # 109.3 degrees
PAPER = tint("#E0A33A", 0.8)


def gauge(c, x, y, k, **line):
    """The triangle with its top at (x, y). k is centimetres of the page for a centimetre of the lab."""
    c.path([(x, y), (x - 7.05 * k, y - 5.0 * k), (x + 7.05 * k, y - 5.0 * k)], closed=True, **line)


@figure("s14-06-lab-paper-angle", size=(FULL, 1.9), kind="drawing",
        alt="Left, a corner of a sheet of paper with 90 degrees. Middle, a paper triangle with a base of 14.1 centimetres, a height of 5.0 "
            "centimetres and 109.5 degrees at the top. Right, two balloons tied at one point, with the triangle behind them and its top at "
            "the knot. The edges of the triangle lie along the middle lines of the balloons.")
def paper(c):
    page(c, FULL, 1.9)
    c.polygon([(0.5, 1.2), (2.6, 1.2), (2.6, 3.4), (0.5, 3.4)], fill=PAPER, color=None)
    c.path([(2.6, 1.2), (0.5, 1.2), (0.5, 3.4)], width=1.4)
    c.right_angle((0.5, 1.2), (2.6, 1.2), (0.5, 3.4), s=9)
    c.label((0.95, 1.65), r"90^\circ", pos="above right", gap=0)
    x, y, k = 5.9, 3.0, 0.27
    gauge(c, x, y, k, fill=PAPER, color="ink", width=1.4)
    c.helper((x, y), (x, y - 5 * k))
    c.angle((x, y), (x - 7.05 * k, y - 5 * k), (x + 7.05 * k, y - 5 * k), r=13)
    c.label((x, y), r"109.5^\circ", pos="above", gap=4)
    c.text((x + 0.1, y - 3.4 * k), "5.0 cm", pos="right", size="footnotesize")
    c.arrow((x - 7.05 * k, y - 5 * k - 0.22), (x + 7.05 * k, y - 5 * k - 0.22), both=True, width=0.8)
    c.text((x, y - 5 * k - 0.5), "14.1 cm", size="footnotesize")
    x, y, k = 11.0, 3.75, 0.13
    a = math.radians(TOP / 2)
    gauge(c, x, y, k, fill=PAPER, color=None)
    for s, colour in ((-1, "#C8553D"), (1, "#3F7CAC")):
        view = {"turn": 0.0, "tilt": 0.0, "at": (x, y), "scale": 1.0}
        balloon(c, (s * math.sin(a), -math.cos(a), 0), view, colour, length=2.35, width=0.78, start=0.1)[1]()
    gauge(c, x, y, k, color="ink", width=1.1, dash="dashed")
    c.circle((x, y), 0.08, fill="ink", color=None)
    c.text((x, y + 0.12), "knot", pos="above", size="footnotesize")
    c.segment((x, y - 5 * k), (x, 1.1), color="muted", width=0.6)
    c.text((x, 0.95), "gauge, behind", size="footnotesize")
    for u, t in ((1.55, "a corner"), (5.9, "the gauge"), (11.0, "how to hold it")):
        c.text((u, 0.35), t, size="small")
    assert np.isclose(models.EYE, 14.0)
