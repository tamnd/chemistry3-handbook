"""S13, Chapter 5, fig:fla-problem-firework. A rocket in the night with three colours: a problem on which light the eye adds up."""

import math

from _s13 import page

from chb.figlib import FILL, FULL, figure

BURSTS = ((2.6, 3.5, 1.45, "#EF4444", "red"), (6.6, 4.0, 1.35, "#FACC15", "yellow"), (10.6, 3.5, 1.45, "#C084FC", "purple"))


@figure("s13-05-problem-firework", size=(FULL, 2.4), kind="drawing",
        alt="A night sky over the roofs of a town with three round bursts of sparks. The left one is red, the one in the middle is yellow and the right one is purple.")
def sky(c):
    page(c, FULL, 2.4)
    c.path([(0.1, 0.1), (13.1, 0.1), (13.1, 6.0), (0.1, 6.0)], closed=True, color=None, fill="#111827", layer=FILL)
    for k, (x, y, r, ink, name) in enumerate(BURSTS):
        for i in range(18):
            a = 2 * math.pi * (i + 0.3 * k) / 18
            for q0, q1 in ((0.25, 0.62), (0.72, 1.0)):
                c.segment((x + q0 * r * math.cos(a), y + q0 * r * math.sin(a)), (x + q1 * r * math.cos(a), y + q1 * r * math.sin(a) - 0.05), color=ink, width=1.8 if q0 < 0.5 else 1.0)
            c.point((x + 1.08 * r * math.cos(a), y + 1.08 * r * math.sin(a) - 0.08), color=ink, r=1.4)
        c.text((x, 1.5), rf"\strut {name}", gap=0, color="white")
    x = 0.1
    for w, h in ((1.3, 0.6), (0.9, 0.95), (1.7, 0.5), (1.1, 0.8), (1.5, 0.6), (0.8, 1.0), (1.6, 0.55), (1.2, 0.85), (1.4, 0.6), (1.5, 0.75)):
        c.path([(x, 0.1), (x + w, 0.1), (x + w, 0.1 + h), (x + w / 2, 0.1 + h + 0.25), (x, 0.1 + h)], closed=True, color=None, fill="#374151", layer=FILL)
        x += w
