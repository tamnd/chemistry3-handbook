"""O1, Chapter 7, fig:hil-landscape-two-valleys. Two valleys and a pass from a formula: a map with lines of equal height, and the height along the lowest way."""

import numpy as np

from _o1_07 import HILL, WARM, page, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph


def height(x, y):
    """The height in kJ/mol: a double valley along a bent way, with walls beside it."""
    way = 0.45 * (1 - x * x)
    return 60 * (x * x - 1) ** 2 - 10 * (x + 1) + 90 * (y - way) ** 2


XS = np.linspace(-1.02, 1.05, 120)
LINE = [(float(x), 0.45 * (1 - float(x) ** 2)) for x in XS]
ALONG = [height(x, y) for x, y in LINE]
TOP = int(np.argmax(ALONG))
assert abs(height(*LINE[TOP]) - 50) < 1 and height(LINE[TOP][0], LINE[TOP][1] + 0.2) > ALONG[TOP]


@figure("o1-07-landscape-two-valleys", size=(FULL, 2.7), kind="graph",
        alt="Left: a map with lines of equal height. Two valleys lie at the left and the right, with a pass between them, and a red line goes bent from one to the other over the pass. "
            "Right: the height along this line, a profile with a hill of 50 and an end 20 kilojoule per mole below the start.")
def map_(c):
    page(c, FULL, 2.7)
    x0, y0, s = 3.55, 2.75, 2.15

    def on(p):
        return x0 + s * p[0], y0 + s * p[1]

    box = (-1.5, 1.5, -0.75, 1.15)
    for n, level in enumerate((-15, -5, 10, 25, 40, 50, 60, 80, 110, 150)[::-1]):
        for line in ph.contour(height, box, level, 120):
            pts = [on(p) for p in line]
            low = level < 45
            c.path(pts, color=HILL if low else "#A8A29E", width=0.9 if level == 50 else 0.6, layer=BACK, fill=tint(HILL, 0.92 - 0.06 * (n - 6)) if low else None)
    a, b, d, e = on((box[0], box[2])), on((box[1], box[2])), on((box[1], box[3])), on((box[0], box[3]))
    c.path([a, b, d, e], color="muted", width=0.6, closed=True)
    c.path([on(p) for p in LINE], color=WARM, width=1.8)
    c.circle(on(LINE[TOP]), 0.1, color=WARM, fill="white", width=1.1)
    c.text((on(LINE[TOP])[0], on(LINE[TOP])[1] + 0.1), "pass", pos="above", gap=3, color=WARM)
    c.text((on((-1, 0))[0], on((-1, 0))[1] - 0.1), "valley", pos="below", gap=2)
    c.text((on((1, 0))[0], on((1, 0))[1] - 0.1), "valley", pos="below", gap=2)
    c.text((3.55, 0.6), "the map", pos="center")
    f = ph.Frame(c, (-1.02, 1.05), (-25, 62), box=(7.9, 1.15, 13.2, 5.25))
    c.segment(f(-1.02, -25), f(1.05, -25), color="ink", width=0.6)
    c.segment(f(-1.02, -25), f(-1.02, 62), color="ink", width=0.6)
    c.path([f(x, h) for (x, _), h in zip(LINE, ALONG, strict=True)], color=WARM, width=1.8)
    c.circle(f(LINE[TOP][0], ALONG[TOP]), 0.1, color=WARM, fill="white", width=1.1)
    for h in (0, 25, 50):
        c.label(f(-1.02, h), str(h), pos="left", gap=3, size="footnotesize", tick=True)
    c.text((7.3, 5.7), "height (kJ/mol)", pos="right", gap=0)
    c.text((10.55, 0.6), "the way along the red line", pos="center")
