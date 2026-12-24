"""F7, Chapter 1, fig:kal-lab-setup. Two mirrors on a sheet with a dot and a thick line, from the front and from the top."""

import math

from _f7 import MIRROR, page
from _f7_01 import DARK, mirror_top, polar

from chb.figlib import FULL, figure

ANGLE, FAR = 72, 5.0                                                          # degrees, and the distance of the line from the dot in cm


@figure("f7-01-lab-hinge-setup", size=(FULL, 2.7), kind="apparatus",
        alt="Left, two upright mirrors with a strip of tape between them stand open like a book on a sheet of paper. A thick line lies on the paper before them. Right, the same from the top: two orange mirrors meet at a dot, the angle between them is named, and a thick line 5 centimetres from the dot meets both mirrors at the same angle.")
def setup(c):
    page(c, FULL, 2.7)
    view = lambda x, y, z: (3.3 + 0.36 * x + 0.06 * y, 3.1 + 0.17 * y + 0.36 * z)
    c.path([view(*p, 0) for p in ((-7, -9), (7, -9), (7, 3), (-7, 3))], closed=True, color="muted", fill="white", width=0.8)
    half, long, high = math.radians(ANGLE / 2), 9.0, 7.0
    ends = [(s * long * math.sin(half), -long * math.cos(half)) for s in (-1, 1)]
    for x, y in ends:
        c.path([view(0, 0, 0), view(x, y, 0), view(x, y, high), view(0, 0, high)], closed=True, color=MIRROR, fill="#F1F5F9", width=1.6)
    c.segment(view(0, 0, 0), view(0, 0, high), color="muted", width=5.0)
    w = FAR * math.tan(half)
    c.segment(view(-w, -FAR, 0), view(w, -FAR, 0), color=DARK, width=2.6)
    c.text(view(0.3, 0, high), "tape", pos="above", gap=4)
    c.text((3.3, 0.35), "from the front")
    c.segment((6.6, 0.3), (6.6, 6.5), color="light", width=0.8)
    at, s = (9.9, 5.5), 0.62
    for side in (-1, 1):
        mirror_top(c, at, -90 + side * ANGLE / 2, 5.4, inner=side)
    a, b = (polar(s * FAR / math.cos(half), -90 + side * ANGLE / 2, at) for side in (-1, 1))
    c.segment(a, b, color=DARK, width=2.6)
    c.segment(at, (at[0], at[1] - s * FAR), color="muted", width=0.8, dash="dashed")
    c.text((at[0], at[1] - 0.68 * s * FAR), "5 cm", pos="right", gap=4)
    c.circle(at, 0.11, fill=DARK, color=None)
    c.text(at, "dot, with the hinge", pos="above", gap=5)
    for p, start in ((a, 0), (b, 180 - 90 + ANGLE / 2)):
        t = [math.radians(start + (90 - ANGLE / 2) * j / 12) for j in range(13)]
        c.path([(p[0] + 0.55 * math.cos(u), p[1] + 0.55 * math.sin(u)) for u in t], color=MIRROR, width=1.0)
    c.text((at[0], a[1]), "thick line", pos="below", gap=5)
    c.text((at[0], 0.35), "from the top")
