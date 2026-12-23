"""S13, Chapter 2, fig:foi-zoom. Four of the frames of the moving figure interactive/zoom-ring-to-nucleus, side by side: a
ring, its atoms, one atom, and the nucleus. Under each stands the width of the frame."""

import math

from _s13 import ELECTRON, PROTON
from _s13_02 import GOLD, cloud

from chb.figlib import BACK, FULL, figure, tint

ATOM, NUCLEUS = 2.57e-7, 1.404e-11          # mm
assert round(ATOM / NUCLEUS, -2) == 18300


@figure("s13-02-zoom-ring-to-nucleus", size=(FULL, 1.65), panels=4, kind="drawing",
        alt="Four round frames. First a gold ring, 2 cm. Then round gold atoms side by side, some ten thousand thousand times "
            "nearer. Then one atom as a cloud of dots with nothing to see in the middle. Then the nucleus as a red ball.")
def zoom(*panels):
    for c in panels:
        c.view(-1.15, 1.15, -1.25, 1.15)
        c.circle((0, 0), 1.1, color="muted", width=0.8, layer=BACK, fill="white")
    a, b, d, e = panels
    a.circle((0, 0), 0.82, color="#8A6414", width=7.5)
    a.circle((0, 0), 0.82, color=GOLD, width=5.5)
    r = 0.2
    for i in range(-5, 6):
        for j in range(-5, 6):
            x, y = 2 * r * (i + 0.5 * (j % 2)), math.sqrt(3) * r * j
            if math.hypot(x, y) < 1.12 - r:
                b.circle((x, y), r, fill=tint(GOLD, 0.55), color=GOLD, width=0.7)
    d.circle((0, 0), 0.95, fill=tint(ELECTRON, 0.92), color=None)
    cloud(d, 0, 0, 0.93, 130, 9)
    e.circle((0, 0), 0.8, fill=tint(PROTON, 0.35), color=PROTON, width=0.8)
    for x, y in ((-0.3, 0.3), (0.35, 0.25), (0, -0.05), (-0.35, -0.3), (0.3, -0.35)):
        e.segment((x - 0.1, y), (x + 0.1, y), color="white", width=1.4)
        e.segment((x, y - 0.1), (x, y + 0.1), color="white", width=1.4)
    a.caption, b.caption, d.caption, e.caption = "ring", "its atoms", "one atom", "its nucleus"
