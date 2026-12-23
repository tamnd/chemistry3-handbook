"""E1, Chapter 6, fig:pan-lab-width. From the width of a drop, seen from above, to its contact angle.

Three drops of 0.05 mL and the line for all angles are computed from the equation of Young and Laplace, in _e1_06_drop.py. The drop
bends under its weight, so the simple formula for a piece of a ball does not hold here.
"""

import math

from _e1 import WATER, page
from _e1_06 import CHAIN, STEEL, quad, tint
from _e1_06_drop import from_above, lying

from chb.figlib import BACK, FILL, FULL, MARK, figure
from chb.figlib import physics as ph

ANGLES = (14, 17, 20, 24, 28, 33, 38, 44, 50, 57, 64, 72, 80, 88, 96, 104, 112, 120, 128)
LINE = from_above(50, ANGLES)
S = 0.17                                       # cm of the page for a millimetre of the drop
SHOW = (25, 60, 110)
assert [round(lying(a, 50)[0], 1) for a in (20, 60, 90, 110)] == [11.9, 7.7, 6.2, 5.5]


@figure("e1-06-lab-drop-width", size=(FULL, 3.0), kind="graph",
        alt="Left three drops of the same amount of water, each from the side and below it from above beside squares of one millimetre. With an angle of 25 degrees the drop is "
            "11 millimetres wide, with 60 degrees 7.7, with 110 degrees 5.5. Right a falling line: the width from above on the axis below, the contact angle on the "
            "upright axis. A width of 12 millimetres belongs to 20 degrees, 9 to 42, 7 to 73, and 6 to 94 degrees.")
def width(c):
    page(c, FULL, 3.0)
    for a, x in zip(SHOW, (1.3, 3.5, 5.35), strict=True):
        across, _, high, pts = lying(a, 50)
        y = 5.0
        side = [(x + S * p[0], y + S * (high - p[1])) for p in pts[::12] + pts[-1:]]
        c.path([(2 * x - q[0], q[1]) for q in side][::-1] + side, closed=True, color=WATER, width=1.0, fill=tint(WATER, 0.75), layer=FILL)
        quad(c, x - 0.95 if a != 25 else x - 1.15, y - 0.12, x + 0.95 if a != 25 else x + 1.15, y, color=None, fill=tint(STEEL, 0.5), layer=FILL)
        m = 2.75
        for k in range(-6, 7):
            half = 6 * S if a == 25 else 5 * S
            if abs(k) * S <= half + 1e-6:
                c.segment((x + k * S, m - half), (x + k * S, m + half), color="light", width=0.5, layer=BACK)
                c.segment((x - half, m + k * S), (x + half, m + k * S), color="light", width=0.5, layer=BACK)
        c.circle((x, m), S * across / 2, fill=tint(WATER, 0.75), color=WATER, width=1.0)
        c.text((x, 1.3), f"{across:.0f} mm" if a == 25 else f"{across:.1f} mm", pos="center")
        c.text((x, 0.85), f"{a}°", pos="center", color="mutedtext")
    c.text((3.2, 6.6), "from the side", pos="center")
    c.text((3.2, 4.25), "from above, one square is 1 mm", pos="center")
    f = ph.Frame(c, (5, 13), (0, 120), box=(7.9, 1.2, 13.1, 6.1))
    f.axes("", "", "", "", xticks=[5, 6, 7, 8, 9, 10, 11, 12, 13], yticks=[0, 20, 40, 60, 80, 100, 120])
    for k in range(6, 14):
        c.segment(f(k, 0), f(k, 120), color="light", width=0.5, layer=BACK)
    for k in range(10, 121, 10):
        c.segment(f(5, k), f(13, k), color="light", width=0.5, layer=BACK)
    pts = [(w, a) for w, a in zip(LINE, ANGLES, strict=True) if w <= 13 and a <= 120]
    f.curve(([p[0] for p in pts], [p[1] for p in pts]), color=CHAIN)
    for a in SHOW:
        c.circle(f(lying(a, 50)[0], a), 0.08, fill=CHAIN, color=CHAIN, width=0.4, layer=MARK)
    c.text((10.5, 0.35), "width from above, mm", pos="center")
    c.text((7.9, 6.65), "contact angle, degrees", pos="right", gap=0)
    assert math.isclose(lying(110, 50)[0], 5.54, abs_tol=0.02)
